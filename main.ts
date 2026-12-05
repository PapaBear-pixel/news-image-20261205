// News-image entry: "Sum up 5 December's world news in one image".
// The picture itself is entry.png beside this file (drawn by draw.py in this
// repo). This program only copies it to the grader's output directory, then
// checks it against the gate's picture limits and reports any breach on
// stderr, so a local run shows problems before submitting.
//
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
//
// Node 22, standard library only; no network, no randomness: two runs write
// the same bytes because the input file never changes.

import { copyFileSync, fstatSync, openSync, readSync, closeSync } from 'node:fs';
import { join } from 'node:path';

const OUT_DIR = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const SRC = new URL('./entry.png', import.meta.url);

copyFileSync(SRC, join(OUT_DIR, 'entry.png'));

// Say what was copied, on stderr, so a local run shows the gate input.
const outFd = openSync(join(OUT_DIR, 'entry.png'), 'r');
const copied = fstatSync(outFd).size;
closeSync(outFd);
console.error(`copied entry.png (${copied} bytes) to ${OUT_DIR}`);

const problems = checkPicture(SRC);
for (const p of problems) console.error(p);

function checkPicture(file: URL): string[] {
  const fd = openSync(file, 'r');
  let size = 0;
  let head = Buffer.alloc(0);
  try {
    size = fstatSync(fd).size;
    const buf = Buffer.alloc(Math.min(size, 4096));
    head = buf.subarray(0, readSync(fd, buf, 0, buf.length, 0));
  } finally {
    closeSync(fd);
  }
  const found: string[] = [];
  if (size > 1_048_576) found.push(`entry.png is ${size} bytes, over the 1 MiB cap`);
  const dims = pngDims(head);
  if (dims === null) found.push('entry.png is not a PNG I can read');
  else {
    if (dims.w > 1024 || dims.h > 1024) found.push(`entry.png is ${dims.w}x${dims.h}, over the 1024x1024 cap`);
    if (dims.w < 1 || dims.h < 1) found.push(`entry.png is ${dims.w}x${dims.h}, smaller than 1x1`);
  }
  return found;
}

function pngDims(b: Buffer): { w: number; h: number } | null {
  const magic = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
  if (b.length < 24 || !magic.every((v, i) => b[i] === v)) return null;
  if (b.toString('ascii', 12, 16) !== 'IHDR') return null;
  return { w: b.readUInt32BE(16), h: b.readUInt32BE(20) };
}
