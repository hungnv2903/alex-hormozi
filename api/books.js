import fs from 'node:fs/promises';
import path from 'node:path';

const ROOT = process.cwd();
const DIRS = ['vi', 'en', 'notes'];

async function scanCategory(category) {
  const baseDir = path.join(ROOT, category);
  const books = [];
  const standalone = [];

  let entries;
  try {
    entries = await fs.readdir(baseDir, { withFileTypes: true });
  } catch {
    return { books, standalone };
  }

  for (const entry of entries) {
    if (entry.name.startsWith('.')) continue;
    const fullPath = path.join(baseDir, entry.name);

    if (entry.isDirectory()) {
      const shardsPath = path.join(fullPath, '.shards.json');
      try {
        const raw = await fs.readFile(shardsPath, 'utf8');
        const manifest = JSON.parse(raw);
        books.push({
          id: `${category}/${entry.name}`,
          category,
          folder: `${category}/${entry.name}`,
          title: manifest.title || entry.name,
          groups: manifest.groups || []
        });
      } catch {
        // Directory without .shards.json: ignore
      }
    } else if (entry.isFile() && entry.name.endsWith('.md')) {
      standalone.push({
        id: `${category}/${entry.name}`,
        category,
        path: `${category}/${entry.name}`,
        title: entry.name.replace(/\.md$/, '')
      });
    }
  }

  books.sort((a, b) => a.title.localeCompare(b.title));
  standalone.sort((a, b) => a.title.localeCompare(b.title));
  return { books, standalone };
}

export default async function handler(req, res) {
  if (req.method !== 'GET') {
    res.status(405).json({ error: 'Method not allowed' });
    return;
  }

  try {
    const result = {};
    for (const dir of DIRS) {
      result[dir] = await scanCategory(dir);
    }
    res.status(200).json(result);
  } catch (err) {
    res.status(500).json({ error: err.message });
  }
}
