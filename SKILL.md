---
name: the-rag-skill
description: Language-agnostic skill to build, maintain, and continuously grow a structured local RAG (Retrieval-Augmented Generation) knowledge base and mind map from research in any programming language or stack (Web/JS/TS, Python, Godot, C#, Go, etc.). Use whenever the user asks to create a RAG, turn research or web searches into a reusable knowledge base, update or expand an existing RAG file, or build an app with an auto-growing local knowledge store.
---
# The RAG Skill (Language-Agnostic)

Build and incrementally grow a lightweight, universal local RAG knowledge base and mind map using standard JSON and Markdown so it works seamlessly in any programming language, browser app, game engine, or AI agent workflow.

## When to Use

- The user asks to build a RAG knowledge base for any project (web app, browser site, game, CLI, or study guide) in any language.
- The user wants research or web search findings saved into a persistent, searchable knowledge store.
- The user wants an existing RAG file expanded automatically with new verified information over time.

## Universal Data Format (Works in Every Language)

Store knowledge in two plain, portable files readable by any runtime (JavaScript/TypeScript, Python, GDScript, C#, Go, Rust, or pure browser `fetch()`):

- `rag/index.json`: Master JSON array of compact chunks (`id`, `topic`, `tags`, `summary`, `key_facts`, `source_url`, `updated_at`).
- `rag/mindmap.md`: Compact Markdown map linking each topic and tags to its chunk `id`, letting an agent or app locate relevant chunks without loading the whole store.

## Steps

1. Initialize the universal RAG files if they do not exist yet:

   - Create `rag/index.json` (with `{"version":"1.0","chunks":[]}`) and `rag/mindmap.md`.
   - Use whatever language the current project already uses (for example, `scripts/rag_manager.js` for Web/Node, `scripts/rag_manager.py` for Python, or direct JSON/Markdown editing in any stack).

2. Research and verify new information before storing it:

   - Gather facts only from reliable, public, legal, and relevant sources.
   - Distill each finding into small, focused chunks (one concept or subtopic per chunk, under 200 words) instead of dumping raw pages.

3. Merge and grow the RAG cleanly (never overwrite valid history):

   - Check `rag/index.json` for an existing chunk matching the same `id` or `topic`.
   - If a match exists, update its `key_facts`, `source_url`, and `updated_at` in place to prevent duplicates.
   - If the topic is new, append a new chunk with a clean kebab-case `id` and search `tags`.
   - Regenerate `rag/mindmap.md` so every chunk in `rag/index.json` appears in the map.

4. Retrieve efficiently in any runtime:

   - For AI agents: read `rag/mindmap.md` first, then load only the matching chunk IDs from `rag/index.json` to save tokens.
   - For browser/web/game apps: load `rag/index.json` once (or cache in `localStorage`/`IndexedDB`) and filter chunks by keyword/tag match offline with zero backend required.

5. Validate after every update:

   - Confirm `rag/index.json` is valid JSON with zero duplicate IDs and every entry includes `source_url` and `updated_at`.
   - Confirm every chunk `id` in `rag/index.json` is listed in `rag/mindmap.md`.

## Gotchas

- Never tie the RAG format to a specific language or database engine; keep `rag/index.json` and `rag/mindmap.md` plain and portable.
- Do not dump entire raw web pages into chunks; keep each chunk concise so both token cost and browser load time stay tiny.
- Always deduplicate by topic before appending, and never store API keys, passwords, or private credentials inside RAG files.
