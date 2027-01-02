import fs from 'node:fs/promises';
import path from 'node:path';

const LOCAL_FILE = path.join(process.cwd(), 'bookmarks.json');
const GITHUB_FILE_PATH = 'bookmarks.json';

function getGitHubConfig() {
  const token = process.env.GITHUB_TOKEN;
  const owner = process.env.GITHUB_OWNER;
  const repo = process.env.GITHUB_REPO;
  const branch = process.env.GITHUB_BRANCH || 'reader-tool';
  if (!token || !owner || !repo) return null;
  return { token, owner, repo, branch };
}

async function readFromGitHub(cfg) {
  const url = `https://api.github.com/repos/${cfg.owner}/${cfg.repo}/contents/${GITHUB_FILE_PATH}?ref=${encodeURIComponent(cfg.branch)}`;
  const res = await fetch(url, {
    headers: {
      Authorization: `Bearer ${cfg.token}`,
      Accept: 'application/vnd.github+json',
      'User-Agent': 'alex-hormozi-books-reader'
    }
  });
  if (res.status === 404) {
    return { data: { lastRead: null, bookmarks: [] }, sha: null };
  }
  if (!res.ok) {
    throw new Error(`GitHub GET failed: ${res.status} ${await res.text()}`);
  }
  const json = await res.json();
  const decoded = Buffer.from(json.content, 'base64').toString('utf8');
  return { data: JSON.parse(decoded), sha: json.sha };
}

async function writeToGitHub(cfg, data, sha) {
  const url = `https://api.github.com/repos/${cfg.owner}/${cfg.repo}/contents/${GITHUB_FILE_PATH}`;
  const content = Buffer.from(JSON.stringify(data, null, 2) + '\n', 'utf8').toString('base64');
  const body = {
    message: 'chore(reader): update bookmarks.json',
    content,
    branch: cfg.branch
  };
  if (sha) body.sha = sha;

  const res = await fetch(url, {
    method: 'PUT',
    headers: {
      Authorization: `Bearer ${cfg.token}`,
      Accept: 'application/vnd.github+json',
      'Content-Type': 'application/json',
      'User-Agent': 'alex-hormozi-books-reader'
    },
    body: JSON.stringify(body)
  });

  if (!res.ok) {
    throw new Error(`GitHub PUT failed: ${res.status} ${await res.text()}`);
  }
  return await res.json();
}

export default async function handler(req, res) {
  const cfg = getGitHubConfig();

  if (req.method === 'GET') {
    try {
      if (cfg) {
        const { data } = await readFromGitHub(cfg);
        res.status(200).json({ ...data, syncMode: 'github' });
      } else {
        const raw = await fs.readFile(LOCAL_FILE, 'utf8').catch(() => '{"lastRead":null,"bookmarks":[]}');
        res.status(200).json({ ...JSON.parse(raw), syncMode: 'local' });
      }
    } catch (err) {
      res.status(500).json({ error: err.message });
    }
    return;
  }

  if (req.method === 'POST') {
    try {
      const payload = typeof req.body === 'string' ? JSON.parse(req.body) : req.body;
      const nextData = {
        lastRead: payload.lastRead ?? null,
        bookmarks: Array.isArray(payload.bookmarks) ? payload.bookmarks : []
      };

      if (cfg) {
        const { sha } = await readFromGitHub(cfg);
        await writeToGitHub(cfg, nextData, sha);
        res.status(200).json({ ...nextData, syncMode: 'github' });
      } else {
        await fs.writeFile(LOCAL_FILE, JSON.stringify(nextData, null, 2) + '\n', 'utf8');
        res.status(200).json({ ...nextData, syncMode: 'local' });
      }
    } catch (err) {
      res.status(500).json({ error: err.message });
    }
    return;
  }

  res.status(405).json({ error: 'Method not allowed' });
}
