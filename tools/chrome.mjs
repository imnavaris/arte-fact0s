import { existsSync, readdirSync } from 'node:fs';
import { homedir, tmpdir } from 'node:os';
import { join } from 'node:path';

const CANDIDATOS = [
  '/usr/bin/google-chrome',
  '/usr/bin/google-chrome-stable',
  '/usr/bin/chromium',
  '/usr/bin/chromium-browser',
  'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe',
  'C:\\Program Files (x86)\\Google\\Chrome\\Application\\chrome.exe',
];

function playwright() {
  const base = join(homedir(), '.cache', 'ms-playwright');
  if (!existsSync(base)) return null;
  const versiones = readdirSync(base).filter((n) => /^chromium-\d+$/.test(n)).sort().reverse();
  for (const v of versiones) {
    for (const sub of ['chrome-linux64/chrome', 'chrome-linux/chrome']) {
      const p = join(base, v, sub);
      if (existsSync(p)) return p;
    }
  }
  return null;
}

export const CHROME = process.env.CHROME || CANDIDATOS.find(existsSync) || playwright() || 'chrome';

export const perfil = (nombre) => join(tmpdir(), `opencode-cdp-${nombre}`);
