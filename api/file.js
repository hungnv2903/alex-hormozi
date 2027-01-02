import fs from 'node:fs/promises';
import path from 'node:path';

const ROOT = process.cwd();
const ALLOWED_PREFIXES = ['vi/', 'en/', 'notes/'];

function isSafePath(relPath) {
  if (!relPath || typeof relPath !== 'string') return false;
  const normalized = relPath.replace(/\\/g, '/').replace(/^\/+/, '');
  if (normalized.includes('..')) return false;
  return ALLOWED_PREFIXES.some((prefix) => normalized.startsWith(prefix)) && normalized.endsWith('.md');
}

export default async function handler(req, res) {
  if (req.method !== 'GET') {
    res.status(405).json({ error: 'Method not allowed' });
    return;
  }

  const relPath = req.query?.path;
  if (!isSafePath(relPath)) {
    res.status(400).json({ error: 'Invalid or disallowed file path' });
    return;
  }

  const fullPath = path.resolve(ROOT, relPath);
  if (!fullPath.startsWith(ROOT)) {
    res.status(403).json({ error: 'Forbidden' });
    return;
  }

  try {
    const content = await fs.readFile(fullPath, 'utf8');
    res.status(200).json({ path: relPath, content });
  } catch (err) {
    if (err.code === 'ENOENT') {
      res.status(404).json({ error: 'File not found' });
    } else {
      res.status(500).json({ error: err.message });
    }
  }
}
