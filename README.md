<div align="center">

<img src="./assets/banner.svg" alt="the-rag-skill banner" width="100%" />

# 🧠 the-rag-skill

**A 100% language-agnostic AI skill to build, visualize as an interactive web map, and auto-grow a lightweight local RAG knowledge base — with minimal tokens.**

[![Language Agnostic](https://img.shields.io/badge/Language-Agnostic-00d4ff?style=for-the-badge)](./SKILL.md)
[![Zero Dependencies](https://img.shields.io/badge/Dependencies-Zero-10b981?style=for-the-badge)](#package-contents)
[![Interactive Map](https://img.shields.io/badge/Interactive-Knowledge%20Map-a78bfa?style=for-the-badge)](#interactive-knowledge-map)
[![License: MIT](https://img.shields.io/badge/License-MIT-f59e0b?style=for-the-badge)](./LICENSE)

*Works out of the box across **Web/JS/TS**, **Python**, **Android (APK)**, **Windows/Mac (EXE)**, **Godot**, **Unity**, and **AI Agents**.*

</div>

---

## ✨ Why `the-rag-skill`?

Most RAG setups require heavy vector databases, cloud servers, or complex CLI dependencies. **`the-rag-skill`** replaces that bloat with three zero-dependency, portable files:

- **`rag/mindmap.md`** — A compact topic & tag index so AI agents locate exact chunk IDs in **one glance** without reading the whole database.
- **`rag/index.json`** — Deduplicated, source-verified knowledge chunks (`< 200` words each) ready to `fetch()`, bundle, or query offline.
- **`rag/graph.html`** — A standalone **Interactive Knowledge Map** website where you can pan, zoom, search, filter by tag, and click any node to inspect facts & verified links.

### 📊 Real-World Benchmark
Tested on a **30-topic Defensive Cybersecurity Knowledge Base** (OWASP, MITRE D3FEND, NIST, CISA + 84-tag reverse index):
- **`rag/index.json`**: `31.5 KB` (30 verified chunks, 0 duplicates)
- **`rag/mindmap.md`**: `11.9 KB` (full category map + tag index)
- **Total Footprint**: **`43.4 KB`** — smaller than a single thumbnail image, runnable on any mid-range laptop or mobile device.

---

## 🗺️ Interactive Knowledge Map

Turn any `rag/index.json` into a live, clickable Mind Map website with **zero backend**:

- **Drag & Drop / Auto-Fetch (`assets/viewer.html`):** Open `assets/viewer.html` in any browser and drop your `index.json` file to explore nodes immediately.
- **One-Command Standalone Export (`rag/graph.html`):**
  ```bash
  python scripts/rag_manager.py --path ./rag export-html
  ```
  Double-click the generated `rag/graph.html` — your knowledge base opens as an interactive force-directed graph with live search, tag hubs, and a fact inspector drawer.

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
│   └── rag_manager.py          # Zero-dependency Python CLI + export-html
└── assets/
    ├── banner.svg              # Clean vector project banner
    ├── viewer.html             # Interactive Knowledge Map web viewer
    ├── index.template.json     # Universal JSON schema for rag/index.json
    └── mindmap.template.md     # Universal Markdown map for rag/mindmap.md
```

---

## ⚡ Quick Install & Usage

### 1. AI Agents & IDEs (Google Antigravity, MiniMax Code, Cursor, etc.)
Place the `the-rag-skill/` folder in your skills directory (e.g. `~/.gemini/config/skills/the-rag-skill/` or `~/.minimax/skills/the-rag-skill/`) and reference `SKILL.md`.

Ask your agent:
> *"Use `the-rag-skill` to build a local `rag/` knowledge base about [your topic] and export `rag/graph.html`."*

### 2. Browser / Web App (Zero Backend)
```js
import { searchChunks } from './scripts/rag_manager.js';

const res = await fetch('/rag/index.json');
const rag = await res.json();
const matches = searchChunks(rag, 'firewall');
console.log(matches);
```

### 3. Python CLI (Validate, Search & Export Interactive Map)
```bash
python scripts/rag_manager.py --path ./rag validate
python scripts/rag_manager.py --path ./rag search "homoglyph"
python scripts/rag_manager.py --path ./rag export-html
```

---

<div align="center">

**If this skill saved you tokens, time, or database headaches — give it a ⭐ Star!**

</div>
