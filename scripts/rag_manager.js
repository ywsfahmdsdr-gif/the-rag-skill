/**
 * Universal zero-dependency RAG helper (works in Browser ES Modules AND Node.js).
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

export function searchChunks(data, query) {
  const q = String(query || '').trim().toLowerCase();
  if (!q) return data.chunks || [];
  return (data.chunks || []).filter((ch) => {
    const hay = [
      ch.id,
      ch.topic,
      ...(ch.tags || []),
      ch.summary,
      ...(ch.key_facts || []),
    ]
      .join(' ')
      .toLowerCase();
    return hay.includes(q);
  });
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
