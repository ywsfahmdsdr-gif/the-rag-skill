---
name: the-rag-skill
description: Language-agnostic Advanced RAG skill to build, maintain, hybrid-search (BM25 + 3-gram + RRF), evaluate (Recall@K), visualize as an interactive web knowledge map, and continuously grow a structured local RAG knowledge base and mind map from research in any programming language or stack. Use whenever the user asks to create a RAG, upgrade a RAG to Advanced RAG, turn research into a reusable knowledge base, evaluate RAG accuracy, or build an interactive RAG map.
---
# The RAG Skill (Language-Agnostic • Advanced RAG)

Build, hybrid-search, evaluate, visualize, and incrementally grow a lightweight, zero-dependency **Advanced RAG** knowledge base and interactive mind map using portable JSON, Markdown, and offline HTML.

## When to Use

- The user asks to build or upgrade a RAG knowledge base (web app, EXE, CLI, game, or AI agent) in any language.
- The user wants research findings saved into a persistent store with source citations (`source_url`).
- The user needs **Advanced RAG** retrieval (BM25 + 3-gram fuzzy matching + Reciprocal Rank Fusion + Top-K reranking + Recall@K evaluation) without heavy vector-database infrastructure.
- The user wants an interactive visual knowledge map (`rag/graph.html`).

## Universal Data Format

- `rag/index.json`: Master JSON array of focused chunks (`id`, `topic`, `tags`, `summary`, `key_facts`, `source_url`, `updated_at`).
- `rag/mindmap.md`: Compact Markdown index linking every topic and tag to its chunk `id`.
- `rag/graph.html`: Standalone interactive HTML Knowledge Map exported from `assets/viewer.html`.

## Steps

1. Initialize or Load the RAG Store:

   - Run `python scripts/rag_manager.py --path rag init` (or use `scripts/rag_manager.js` in JS/TS).

2. Chunk and Merge Cleanly (Deduplicate by Topic):

   - Distill findings into focused chunks (under 200 words, one concept per chunk) with `source_url` and `updated_at`.
   - Upsert via `rag_manager.py upsert` so matching `id` or `topic` updates in place instead of creating duplicates.

3. Retrieve Using Advanced Hybrid Search & Reranking:

   - Run `python scripts/rag_manager.py --path rag search "<query>" --top-k 5` (optionally `--tag <tag>`).
   - Multi-part queries are automatically split, scored with field-weighted **BM25 + 3-gram fuzzy similarity**, and fused via **Reciprocal Rank Fusion (RRF)** so only the highest-signal Top-K chunks enter the LLM context.

4. Evaluate Retrieval Accuracy (`eval`):

   - Run `python scripts/rag_manager.py --path rag eval --spec eval_qa.json --top-k 3` to measure exact `Recall@K` before shipping.

5. Export the Interactive Map and Validate:

   - Run `python scripts/rag_manager.py --path rag export-html` and `validate` after updates.

## Gotchas

- Keep chunks concise (< 200 words) with strong `tags`; bloated chunks hurt both BM25 precision and token budget.
- Never store API keys, passwords, or private credentials inside `rag/index.json`.
