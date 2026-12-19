"""Entry: writes the CSV-dedupe Node program text to /output/entry.txt."""
import os
from pathlib import Path

PROGRAM = '''const { readFileSync, writeFileSync } = require("node:fs");

// CSV dedupe: header printed once unchanged; exact duplicate data rows
// removed keeping the first occurrence; rows compared as whole lines; a
// single trailing empty line ignored; every output line newline-terminated.
// One pass, one Set: O(n) with no per-row parsing.
const id = process.argv[2] ?? "0";
const lines = readFileSync(`/input/${id}.in`, "latin1").split("\\n");
if (lines.at(-1) === "") lines.pop(); // single trailing empty line
const seen = new Set();
const out = [lines[0]]; // header, printed once
for (let i = 1; i < lines.length; i++) {
  const line = lines[i];
  if (!seen.has(line)) { seen.add(line); out.push(line); }
}
writeFileSync(`/output/${id}.out`, out.join("\\n") + "\\n");
'''

out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(PROGRAM, encoding="utf-8")
