# the-rag-skill 🧠🌍

A **100% language-agnostic**, GitHub-ready AI Agent Skill for building, searching, and continuously growing a structured local **RAG (Retrieval-Augmented Generation)** knowledge base and **Mind Map**.

Because it uses universal **JSON (`rag/index.json`) + Markdown (`rag/mindmap.md`)**, it works out of the box in **any language or platform**: Browser/Web (HTML/JS/TS/React/Vite), Node.js, Python, Godot (GDScript), Unity (C#), Go, or pure AI agent workflows!

## Package Contents

```text
the-rag-skill/
├── SKILL.md                    # Core language-agnostic skill instructions
├── README.md                   # Universal install & usage guide
├── scripts/
│   ├── rag_manager.js          # Optional Node.js / Browser-compatible helper
│   └── rag_manager.py          # Optional zero-dependency Python helper
└── assets/
    ├── index.template.json     # Universal JSON schema for rag/index.json
    └── mindmap.template.md     # Universal Markdown map for rag/mindmap.md
```

## Quick Install

- **MiniMax Code (`MCode`):** Extract `the-rag-skill/` into `C:\Users\<USER>\.minimax\skills\the-rag-skill\` and restart.
- **Google Antigravity / Any AI IDE:** Place `the-rag-skill/` in your project's skills folder and reference `SKILL.md`.
- **Browser / Web App Usage (Zero Backend):**
  ```js
  import { searchChunks } from './scripts/rag_manager.js';
  const res = await fetch('/rag/index.json');
  const rag = await res.json();
  const matches = searchChunks(rag, 'firewall');
  ```
