<div align="center">

<img src="./assets/banner.jpg" alt="the-rag-skill banner" width="100%" />
<img width="3061" height="1312" alt="Gemini_Generated_Image_52e7rh52e7rh52e7" src="https://github.com/user-attachments/assets/1c3b2772-30a6-4b4f-a771-a9e560b11878" />

# 🧠 the-rag-skill

**A 100% language-agnostic AI skill to build, search, and continuously grow a lightweight local RAG knowledge base & Mind Map — with minimal tokens.**

[[https://img.shields.io/badge/Language-Agnostic-00d4ff?style=for-the-badge]](./SKILL.md)
[[https://img.shields.io/badge/Dependencies-Zero-10b981?style=for-the-badge]](#package-contents)
[[https://img.shields.io/badge/Tokens-Ultra%20Low-f59e0b?style=for-the-badge]](#how-it-works)
[[https://img.shields.io/badge/License-MIT-8b5cf6?style=for-the-badge]](./LICENSE)

*Works out of the box across **Web/JS/TS**, **Python**, **Android (APK)**, **Windows/Mac (EXE)**, **Godot**, **Unity**, and **AI Agents**.*

</div>

---

## ✨ Why `the-rag-skill`?

Most RAG setups require heavy vector databases, cloud servers, and expensive embedding pipelines. **`the-rag-skill`** replaces that bloat with two universal, human-readable files:

- **`rag/mindmap.md`** — A compact topic & tag index so AI agents locate exact chunk IDs in **one glance** without reading the whole database.
- **`rag/index.json`** — Deduplicated, source-verified knowledge chunks (`< 200` words each) ready to `fetch()`, bundle, or query offline.

### 📊 Real-World Benchmark
Tested on a **30-topic Defensive Cybersecurity Knowledge Base** (OWASP, MITRE D3FEND, NIST, CISA + 84-tag reverse index):
- **`rag/index.json`**: `31.5 KB` (30 verified chunks, 0 duplicates)
- **`rag/mindmap.md`**: `11.9 KB` (full category map + tag index)
- **Total Footprint**: **`43.4 KB`** — smaller than a single thumbnail image, runnable on any mid-range laptop or mobile device.

---

## 🌐 Supported Platforms

| Platform / Stack | How It Uses `the-rag-skill` | Backend Needed? |
| :--- | :--- | :---: |
| **Browser / Web** (`HTML`, `JS/TS`, `React`, `Vite`) | `fetch('/rag/index.json')` + `scripts/rag_manager.js` | ❌ None |
| **Mobile Apps** (`Android APK`, `Capacitor`, `React Native`) | Bundle `rag/index.json` locally as an offline asset | ❌ None |
| **Desktop Apps** (`EXE`, `Electron`, `Tauri`, `Python`) | Read local JSON/MD via `scripts/rag_manager.py` or JS | ❌ None |
| **Game Engines** (`Godot GDScript`, `Unity C#`) | Parse `rag/index.json` natively for NPCs, lore & guides | ❌ None |
| **AI Coding Agents** (`Google Antigravity`, `Gemini`, `Cursor`, `Claude`) | Read `mindmap.md` first → load only matching chunk IDs | ❌ None |

---

## 📦 Package Contents

```text
the-rag-skill/
├── SKILL.md                    # Core language-agnostic skill instructions
├── README.md                   # Documentation & quick-start guide
├── scripts/
│   ├── rag_manager.js          # Zero-dependency Node.js / Browser helper
│   └── rag_manager.py          # Zero-dependency Python helper
└── assets/
    ├── banner.jpg              # Project banner
    ├── index.template.json     # Universal JSON schema for rag/index.json
    └── mindmap.template.md     # Universal Markdown map for rag/mindmap.md
```

---

## ⚡ Quick Install & Usage

### 1. AI Agents & IDEs (Google Antigravity, MiniMax Code, Cursor, etc.)
Place the `the-rag-skill/` folder in your skills directory (e.g. `~/.gemini/config/skills/the-rag-skill/` or `~/.minimax/skills/the-rag-skill/`) and reference `SKILL.md`.

Ask your agent:
> *"Use `the-rag-skill` to build a local `rag/` knowledge base about [your topic] with verified sources."*

### 2. Browser / Web App (Zero Backend)
```js
import { searchChunks } from './scripts/rag_manager.js';

const res = await fetch('/rag/index.json');
const rag = await res.json();
const matches = searchChunks(rag, 'firewall');
console.log(matches);
```

### 3. Python CLI (Validate & Search)
```bash
python scripts/rag_manager.py validate --path ./rag
python scripts/rag_manager.py search "homoglyph" --path ./rag
```

---

## 🔄 How It Works

1. **Research & Deduplicate** — Extracts concise, fact-checked summaries with official `source_url` links.
2. **Map First, Load Second** — Agents read `rag/mindmap.md` to find relevant IDs, cutting token usage dramatically.
3. **Auto-Grow Anytime** — Run updates anytime to append new chunks without rebuilding or duplicating old knowledge.

---

<div align="center">

**If this skill saved you tokens, time, or database headaches — give it a ⭐ Star!**

</div>
