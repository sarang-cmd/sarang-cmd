// Refresh the four project screenshots used by README.md.
// Run with: node scripts/refresh_screenshots.mjs
// Needs playwright and sharp: npm install --no-save --no-package-lock playwright sharp
import { mkdir } from 'node:fs/promises';
import path from 'node:path';
import sharp from 'sharp';

const OUT = path.resolve('docs/screenshots');
const WIDTH = 1100;
const QUALITY = 65;

// Real screenshots that already live in the project repos.
const FROM_REPOS = [
  {
    name: 'lm-subs.webp',
    url: 'https://raw.githubusercontent.com/sarang-cmd/lm-subs/main/docs/assets/screenshots/01-player-subtitles.png',
  },
  {
    name: 'sarang-md.webp',
    url: 'https://raw.githubusercontent.com/sarang-cmd/sarang.md/master/docs/screenshots/home.png',
  },
  {
    name: 'study-with-sarang.webp',
    url: 'https://raw.githubusercontent.com/sarang-cmd/study-with-sarang/main/landing/assets/studio-light.png',
  },
];

// Pages captured from the live site. The live Study With Sarang page opens a
// welcome tour on a first visit, so its screenshot comes from the repo above.
const LIVE = [
  { name: 'postbox.webp', url: 'https://postbox-mcp.vercel.app/', scheme: 'dark' },
];

async function grab(url) {
  const response = await fetch(url, { redirect: 'follow' });
  if (!response.ok) throw new Error(`${response.status} for ${url}`);
  return Buffer.from(await response.arrayBuffer());
}

async function save(name, buffer) {
  const file = path.join(OUT, name);
  await sharp(buffer).resize({ width: WIDTH }).webp({ quality: QUALITY, effort: 6 }).toFile(file);
  const meta = await sharp(file).metadata();
  console.log(`${name}: ${meta.width}x${meta.height}`);
}

await mkdir(OUT, { recursive: true });

for (const shot of FROM_REPOS) {
  await save(shot.name, await grab(shot.url));
}

const { chromium } = await import('playwright');
const browser = await chromium.launch();
try {
  for (const shot of LIVE) {
    const context = await browser.newContext({
      viewport: { width: 1440, height: 900 },
      deviceScaleFactor: 1.5,
      colorScheme: shot.scheme || 'light',
    });
    const page = await context.newPage();
    await page.goto(shot.url, { waitUntil: 'networkidle', timeout: 60000 });
    await page.waitForTimeout(2000);
    await save(shot.name, await page.screenshot());
    await context.close();
  }
} finally {
  await browser.close();
}
