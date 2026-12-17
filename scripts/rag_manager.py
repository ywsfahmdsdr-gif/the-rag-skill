#!/usr/bin/env python3
"""Zero-dependency Advanced RAG CLI for the-rag-skill (Hybrid BM25 + 3-gram + RRF + Eval)."""

import argparse
import collections
import datetime
import json
import math
import os
import re
import sys

RAG_DIR = "rag"
VIEWER_TEMPLATE = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "viewer.html")


def utc_now() -> str:
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def tokenize(text: str) -> list:
    return re.findall(r"[\w\u0600-\u06FF]+", (text or "").lower())


def char_ngrams(text: str, n: int = 3) -> set:
    s = re.sub(r"\s+", " ", (text or "").lower()).strip()
    if len(s) < n:
        return {s} if s else set()
    return {s[i : i + n] for i in range(len(s) - n + 1)}


def load_index(rag_dir: str = RAG_DIR) -> dict:
    path = os.path.join(rag_dir, "index.json")
    if not os.path.exists(path):
        return {"version": "1.0", "chunks": []}
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def save_index(data: dict, rag_dir: str = RAG_DIR) -> None:
    os.makedirs(rag_dir, exist_ok=True)
    idx_path = os.path.join(rag_dir, "index.json")
    map_path = os.path.join(rag_dir, "mindmap.md")
    with open(idx_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    lines = ["# RAG Knowledge Mind Map", ""]
    for ch in data.get("chunks", []):
        tags = ", ".join(f"`{t}`" for t in ch.get("tags", []))
        lines.append(f"- **{ch['topic']}** (`{ch['id']}`) - tags: {tags}")
    with open(map_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")


def hybrid_search(chunks: list, query: str, top_k: int = 5, tag_filter: str = "") -> list:
    pool = chunks
    if tag_filter:
        tf = tag_filter.lower().strip()
        pool = [c for c in chunks if any(tf in t.lower() for t in c.get("tags", []))]
    if not pool:
        return []

    sub_queries = [q.strip() for q in re.split(r"[?؟,;]+|\band\b|\bو\b", query) if q.strip()] or [query]
    docs_tokens = []
    df = collections.Counter()
    for ch in pool:
        weighted = (
            tokenize(ch.get("topic", "")) * 3
            + tokenize(" ".join(ch.get("tags", []))) * 2
            + tokenize(ch.get("summary", ""))
            + tokenize(" ".join(ch.get("key_facts", [])))
        )
        docs_tokens.append(weighted)
        for tok in set(weighted):
            df[tok] += 1

    n_docs = len(pool)
    avgdl = sum(len(d) for d in docs_tokens) / max(1, n_docs)
    rrf_scores = collections.defaultdict(float)

    for sq in sub_queries:
        q_toks = tokenize(sq)
        q_grams = char_ngrams(sq, 3)
        scored = []
        for idx, ch in enumerate(pool):
            dtoks = docs_tokens[idx]
            tf_map = collections.Counter(dtoks)
            bm25 = 0.0
            for t in q_toks:
                if t not in tf_map:
                    continue
                idf = math.log(1 + (n_docs - df[t] + 0.5) / (df[t] + 0.5))
                f = tf_map[t]
                bm25 += idf * (f * 2.2) / (f + 1.2 * (0.25 + 0.75 * (len(dtoks) / max(1.0, avgdl))))
            hay = f"{ch.get('topic','')} {' '.join(ch.get('tags',[]))} {ch.get('summary','')}"
            d_grams = char_ngrams(hay, 3)
            jaccard = len(q_grams & d_grams) / max(1, len(q_grams | d_grams)) if q_grams else 0.0
            exact_bonus = 1.5 if sq.lower() in hay.lower() else 0.0
            total = bm25 + (jaccard * 3.0) + exact_bonus
            if total > 0.01:
                scored.append((idx, total))
        scored.sort(key=lambda x: x[1], reverse=True)
        for rank, (idx, _) in enumerate(scored):
            rrf_scores[idx] += 1.0 / (60 + rank + 1)

    ranked = sorted(rrf_scores.items(), key=lambda x: x[1], reverse=True)[:top_k]
    out = []
    for idx, score in ranked:
        item = dict(pool[idx])
        item["_score"] = round(score, 4)
        out.append(item)
    return out


def export_html(data: dict, rag_dir: str = RAG_DIR, out_path: str = "") -> str:
    if not os.path.exists(VIEWER_TEMPLATE):
        raise FileNotFoundError(f"Viewer template not found: {VIEWER_TEMPLATE}")
    with open(VIEWER_TEMPLATE, "r", encoding="utf-8") as f:
        tpl = f.read()
    payload = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    html = tpl.replace("/*__RAG_DATA_PLACEHOLDER__*/null", payload, 1)
    os.makedirs(rag_dir, exist_ok=True)
    target = out_path or os.path.join(rag_dir, "graph.html")
    with open(target, "w", encoding="utf-8") as f:
        f.write(html)
    return target


def main() -> None:
    p = argparse.ArgumentParser(description="Manage Advanced local RAG knowledge base.")
    p.add_argument("--path", default=RAG_DIR, help="Path to rag directory (default: rag)")
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("init")

    up = sub.add_parser("upsert")
    up.add_argument("--id", required=True)
    up.add_argument("--topic", required=True)
    up.add_argument("--tags", default="")
    up.add_argument("--summary", required=True)
    up.add_argument("--facts", default="")
    up.add_argument("--source", required=True)

    sr = sub.add_parser("search")
    sr.add_argument("query")
    sr.add_argument("--top-k", type=int, default=5)
    sr.add_argument("--tag", default="")

    ev = sub.add_parser("eval")
    ev.add_argument("--spec", required=True, help="JSON list of {question, expected_id}")
    ev.add_argument("--top-k", type=int, default=3)

    sub.add_parser("validate")
    eh = sub.add_parser("export-html")
    eh.add_argument("--out", default="", help="Optional output HTML path")
    sub.add_parser("stats")
    args = p.parse_args()

    rag_dir = args.path
    data = load_index(rag_dir)

    if args.cmd == "init":
        save_index(data, rag_dir)
        print(f"Initialized {os.path.join(rag_dir, 'index.json')} and {os.path.join(rag_dir, 'mindmap.md')}.")
    elif args.cmd == "upsert":
        chunks = data.setdefault("chunks", [])
        entry = {
            "id": args.id.strip().lower(),
            "topic": args.topic.strip(),
            "tags": [t.strip() for t in args.tags.split(",") if t.strip()],
            "summary": args.summary.strip(),
            "key_facts": [f.strip() for f in args.facts.split("|") if f.strip()],
            "source_url": args.source.strip(),
            "updated_at": utc_now(),
        }
        for i, ch in enumerate(chunks):
            if ch.get("id") == entry["id"] or ch.get("topic", "").lower() == entry["topic"].lower():
                chunks[i] = entry
                save_index(data, rag_dir)
                print(f"Updated chunk: {entry['id']}")
                return
        chunks.append(entry)
        save_index(data, rag_dir)
        print(f"Added chunk: {entry['id']}")
    elif args.cmd == "search":
        res = hybrid_search(data.get("chunks", []), args.query, top_k=args.top_k, tag_filter=args.tag)
        print(json.dumps(res, indent=2, ensure_ascii=False))
    elif args.cmd == "eval":
        with open(args.spec, "r", encoding="utf-8") as f:
            cases = json.load(f)
        hits = 0
        details = []
        for c in cases:
            res = hybrid_search(data.get("chunks", []), c["question"], top_k=args.top_k)
            found_ids = [r["id"] for r in res]
            ok = c["expected_id"] in found_ids
            hits += int(ok)
            details.append({"question": c["question"], "expected": c["expected_id"], "top_ids": found_ids, "hit": ok})
        print(json.dumps({"recall_at_k": f"{hits}/{len(cases)}", "pct": round((hits / max(1, len(cases))) * 100, 1), "details": details}, indent=2, ensure_ascii=False))
    elif args.cmd == "validate":
        seen = set()
        for ch in data.get("chunks", []):
            cid = ch.get("id", "")
            if not cid or cid in seen or not ch.get("source_url") or not ch.get("updated_at"):
                print(f"ERROR: invalid chunk '{cid}'", file=sys.stderr)
                sys.exit(1)
            seen.add(cid)
        print(f"OK: {len(seen)} chunks validated.")
    elif args.cmd == "export-html":
        target = export_html(data, rag_dir, args.out)
        print(f"Exported interactive knowledge map: {target}")
    elif args.cmd == "stats":
        chunks = data.get("chunks", [])
        tags = {t for c in chunks for t in c.get("tags", [])}
        idx_size = os.path.getsize(os.path.join(rag_dir, "index.json")) if os.path.exists(os.path.join(rag_dir, "index.json")) else 0
        print(json.dumps({"chunks": len(chunks), "unique_tags": len(tags), "index_bytes": idx_size}, indent=2))


if __name__ == "__main__":
    main()
