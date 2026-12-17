/**
 * Universal zero-dependency Advanced RAG helper (Browser ES Modules & Node.js).
 * Includes Hybrid BM25 + 3-gram fuzzy matching + RRF reranking.
 */

export function buildMindmap(data) {
  const lines = ['# RAG Knowledge Mind Map', ''];
  for (const ch of data.chunks || []) {
    const tags = (ch.tags || []).map((t) => `\`${t}\``).join(', ');
    lines.push(`- **${ch.topic}** (\`${ch.id}\`) - tags: ${tags}`);
  }
  return lines.join('\n') + '\n';
}

export function upsertChunk(data, chunk) {
  const next = { version: data.version || '1.0', chunks: [...(data.chunks || [])] };
  const entry = {
    id: String(chunk.id || '').trim().toLowerCase(),
    topic: String(chunk.topic || '').trim(),
    tags: Array.isArray(chunk.tags) ? chunk.tags : [],
    summary: String(chunk.summary || '').trim(),
    key_facts: Array.isArray(chunk.key_facts) ? chunk.key_facts : [],
    source_url: String(chunk.source_url || '').trim(),
    updated_at: chunk.updated_at || new Date().toISOString(),
  };
  const idx = next.chunks.findIndex(
    (c) => c.id === entry.id || c.topic.toLowerCase() === entry.topic.toLowerCase()
  );
  if (idx >= 0) next.chunks[idx] = entry;
  else next.chunks.push(entry);
  return next;
}

function tokenize(text) {
  return (String(text || '').toLowerCase().match(/[\w\u0600-\u06FF]+/g) || []);
}

function charNgrams(text, n = 3) {
  const s = String(text || '').toLowerCase().replace(/\s+/g, ' ').trim();
  const out = new Set();
  if (!s) return out;
  if (s.length < n) { out.add(s); return out; }
  for (let i = 0; i <= s.length - n; i++) out.add(s.slice(i, i + n));
  return out;
}

export function searchChunks(data, query, { topK = 5, tag = '' } = {}) {
  let pool = data.chunks || [];
  if (tag) {
    const tf = tag.toLowerCase().trim();
    pool = pool.filter((c) => (c.tags || []).some((t) => t.toLowerCase().includes(tf)));
  }
  const q = String(query || '').trim();
  if (!q) return pool.slice(0, topK);

  const subQueries = q.split(/[?؟,;]+|\band\b|\bو\b/i).map((s) => s.trim()).filter(Boolean);
  const queries = subQueries.length ? subQueries : [q];
  const rrf = new Map();

  for (const sq of queries) {
    const qToks = tokenize(sq);
    const qGrams = charNgrams(sq, 3);
    const scored = pool.map((ch, idx) => {
      const weighted = [
        ...tokenize(ch.topic), ...tokenize(ch.topic), ...tokenize(ch.topic),
        ...tokenize((ch.tags || []).join(' ')), ...tokenize((ch.tags || []).join(' ')),
        ...tokenize(ch.summary),
        ...tokenize((ch.key_facts || []).join(' ')),
      ];
      const tf = new Map();
      for (const t of weighted) tf.set(t, (tf.get(t) || 0) + 1);
      let bm = 0;
      for (const t of qToks) {
        const f = tf.get(t) || 0;
        if (f > 0) bm += (f * 2.2) / (f + 1.2);
      }
      const hay = `${ch.topic || ''} ${(ch.tags || []).join(' ')} ${ch.summary || ''}`;
      const dGrams = charNgrams(hay, 3);
      let inter = 0;
      for (const g of qGrams) if (dGrams.has(g)) inter++;
      const union = qGrams.size + dGrams.size - inter;
      const jaccard = union > 0 ? inter / union : 0;
      const exact = hay.toLowerCase().includes(sq.toLowerCase()) ? 1.5 : 0;
      return { idx, score: bm + jaccard * 3 + exact };
    }).filter((x) => x.score > 0.01).sort((a, b) => b.score - a.score);

    scored.forEach((item, rank) => {
      rrf.set(item.idx, (rrf.get(item.idx) || 0) + 1 / (60 + rank + 1));
    });
  }

  return [...rrf.entries()]
    .sort((a, b) => b[1] - a[1])
    .slice(0, topK)
    .map(([idx, score]) => ({ ...pool[idx], _score: Math.round(score * 10000) / 10000 }));
}

export function validateRag(data) {
  const seen = new Set();
  for (const ch of data.chunks || []) {
    if (!ch.id || seen.has(ch.id)) return { ok: false, error: `Duplicate or missing id: ${ch.id}` };
    seen.add(ch.id);
    if (!ch.source_url || !ch.updated_at) {
      return { ok: false, error: `Missing source_url or updated_at on ${ch.id}` };
    }
  }
  return { ok: true, count: seen.size };
}

export function exportViewerHtml(data, viewerTemplateHtml) {
  const safeJson = JSON.stringify(data).replace(/<\//g, '<\\/');
  return String(viewerTemplateHtml).replace('/*__RAG_DATA_PLACEHOLDER__*/null', safeJson);
}
