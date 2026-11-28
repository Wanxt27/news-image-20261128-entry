// News-image entry: copies the front page drawn by build_entry.py to
// the grader's output directory, byte for byte, after checking it is a
// whole PNG inside the competition's size limit.
import { mkdirSync, readFileSync, statSync, writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const MAX_BYTES = 1048576;
const PNG_MAGIC = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);

const here = dirname(fileURLToPath(import.meta.url));
const source = join(here, "entry.png");
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "out";
const target = join(outDir, "entry.png");

const png = readFileSync(source);
if (!png.subarray(0, 8).equals(PNG_MAGIC)) {
  throw new Error("entry.png does not start with the PNG signature");
}
if (png.length < 33 || png.toString("ascii", 12, 16) !== "IHDR") {
  throw new Error("entry.png has no IHDR chunk where a PNG must");
}
const width = png.readUInt32BE(16);
const height = png.readUInt32BE(20);
if (width > 1024 || height > 1024) {
  throw new Error(`entry.png is ${width}x${height}, over the 1024x1024 limit`);
}
if (png.length > MAX_BYTES) {
  throw new Error(`entry.png is ${png.length} bytes, over the 1 MiB limit`);
}

mkdirSync(outDir, { recursive: true });
writeFileSync(target, png);
const written = statSync(target);
if (written.size !== png.length) {
  throw new Error(`wrote ${written.size} bytes, expected ${png.length}`);
}
const back = readFileSync(target);
if (!back.equals(png)) {
  throw new Error("the written file does not match entry.png byte for byte");
}
console.log(`wrote ${target} (${width}x${height}, ${png.length} bytes)`);
