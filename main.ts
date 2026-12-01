// Entry program for u-hamsyh-send-x-to-hammsyyh-257cec1c (Node 22, stdlib only).
//
// The entry itself is the X post: a short video recommending people follow
// @hammsyyh_ for AI agents, Web3 and crypto insights. This program only hands
// the house the post's address: it reads POST.json from the repository root,
// checks it names a real X post URL, and writes it to /output/POST.json where
// the gate reads it. Nothing this program writes about the post is scored;
// the house reads the post's views itself after the deadline.
//
// Local run: mkdir -p out && MAKEFUN_BOT_DIR=. MAKEFUN_OUTPUT_DIR=out node main.ts

import { mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';

const BOT_DIR = process.env.MAKEFUN_BOT_DIR ?? '/bot';
const OUTPUT_DIR = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';

const raw = readFileSync(join(BOT_DIR, 'POST.json'), 'utf8');
const post = JSON.parse(raw) as { url?: unknown };
const POST_URL = /^https:\/\/(www\.|mobile\.)?(x\.com|twitter\.com)\/(\S+\/status\/\d+|i\/web\/status\/\d+)$/;
if (typeof post.url !== 'string' || !POST_URL.test(post.url)) {
  console.error('POST.json does not name an X post URL: expected https://x.com/<handle>/status/<id>');
  process.exit(1);
}
mkdirSync(OUTPUT_DIR, { recursive: true });
writeFileSync(join(OUTPUT_DIR, 'POST.json'), raw);
console.log(`handed in ${post.url}`);
