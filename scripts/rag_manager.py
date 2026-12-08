#!/usr/bin/env python3
"""Optional zero-dependency Python CLI for the-rag-skill."""

import argparse
import datetime
import json
import os
import sys

RAG_DIR = "rag"
INDEX_PATH = os.path.join(RAG_DIR, "index.json")
MINDMAP_PATH = os.path.join(RAG_DIR, "mindmap.md")


def utc_now() -> str:
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def load_index() -> dict:
    if not os.path.exists(INDEX_PATH):
        return {"version": "1.0", "chunks": []}
    with open(INDEX_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


def save_index(data: dict) -> None:
    os.makedirs(RAG_DIR, exist_ok=True)
    with open(INDEX_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    lines = ["# RAG Knowledge Mind Map", ""]
    for ch in data.get("chunks", []):
        tags = ", ".join(f"`{t}`" for t in ch.get("tags", []))
        lines.append(f"- **{ch['topic']}** (`{ch['id']}`) - tags: {tags}")
    with open(MINDMAP_PATH, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")


def main() -> None:
    p = argparse.ArgumentParser(description="Manage local RAG knowledge base.")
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
    sub.add_parser("validate")
    args = p.parse_args()

    data = load_index()
    if args.cmd == "init":
        save_index(data)
        print(f"Initialized {INDEX_PATH} and {MINDMAP_PATH}.")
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
                save_index(data)
                print(f"Updated chunk: {entry['id']}")
                return
        chunks.append(entry)
        save_index(data)
        print(f"Added chunk: {entry['id']}")
    elif args.cmd == "search":
        q = args.query.lower().strip()
        res = [c for c in data.get("chunks", []) if q in json.dumps(c, ensure_ascii=False).lower()]
        print(json.dumps(res, indent=2, ensure_ascii=False))
    elif args.cmd == "validate":
        seen = set()
        for ch in data.get("chunks", []):
            cid = ch.get("id", "")
            if not cid or cid in seen or not ch.get("source_url") or not ch.get("updated_at"):
                print(f"ERROR: invalid chunk '{cid}'", file=sys.stderr)
                sys.exit(1)
            seen.add(cid)
        print(f"OK: {len(seen)} chunks validated.")


if __name__ == "__main__":
    main()
