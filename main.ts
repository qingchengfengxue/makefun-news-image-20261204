// Entry for make.fun news-image-20261204.
// The image is committed beside this file; the program copies it to /output/entry.png.
// Node 22, standard library only, no network, deterministic byte-for-byte.
import { copyFileSync, mkdirSync, openSync, readSync, closeSync, statSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { dirname, join } from 'node:path';

const here = dirname(fileURLToPath(import.meta.url));
const source = join(here, 'entry.png');
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const target = join(outDir, 'entry.png');

mkdirSync(outDir, { recursive: true });
copyFileSync(source, target);

const bytes = statSync(target).size;
if (bytes > 1048576) throw new Error(`entry.png is ${bytes} bytes, over the 1 MiB cap`);

// Read the PNG IHDR to confirm the pixel cap before the grader does.
const fd = openSync(target, 'r');
const head = Buffer.alloc(24);
readSync(fd, head, 0, 24, 0);
closeSync(fd);
if (head.subarray(0, 8).toString('hex') !== '89504e470d0a1a0a') throw new Error('entry.png is not a PNG');
const width = head.readUInt32BE(16);
const height = head.readUInt32BE(20);
if (width > 1024 || height > 1024) throw new Error(`entry.png is ${width}x${height}, over the 1024 cap`);
console.log(`copied entry.png (${bytes} bytes, ${width}x${height}) to ${target}`);
