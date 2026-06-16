#!/usr/bin/env node

import { existsSync, readFileSync } from 'node:fs';
import { spawn } from 'node:child_process';
import { dirname, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const scriptDir = dirname(fileURLToPath(import.meta.url));
const repoRoot = resolve(scriptDir, '..', '..');
const envPath = resolve(repoRoot, '.env');

function parseApiKey() {
  const direct = process.env.FIRECRAWL_API_KEY?.trim();
  if (direct) {
    return direct;
  }

  if (!existsSync(envPath)) {
    return '';
  }

  const lines = readFileSync(envPath, 'utf8').split(/\r?\n/);
  for (const line of lines) {
    const trimmed = line.trim();
    if (!trimmed || trimmed.startsWith('#')) {
      continue;
    }

    const match = trimmed.match(/^\s*FIRECRAWL_API_KEY\s*=\s*(.*)\s*$/);
    if (!match) {
      continue;
    }

    let value = match[1].trim();
    if (
      (value.startsWith('"') && value.endsWith('"')) ||
      (value.startsWith("'") && value.endsWith("'"))
    ) {
      value = value.slice(1, -1);
    }

    return value.trim();
  }

  return '';
}

const apiKey = parseApiKey();
if (!apiKey) {
  console.error('FIRECRAWL_API_KEY not found.');
  process.exit(1);
}

const child = spawn('npx', ['-y', 'firecrawl-mcp'], {
  cwd: repoRoot,
  env: {
    ...process.env,
    FIRECRAWL_API_KEY: apiKey,
  },
  stdio: 'inherit',
});

child.on('error', (error) => {
  console.error(`Failed to start firecrawl-mcp: ${error.message}`);
  process.exit(1);
});

child.on('exit', (code, signal) => {
  if (signal) {
    console.error(`firecrawl-mcp exited due to signal ${signal}`);
    process.exit(1);
  }

  process.exit(code ?? 1);
});
