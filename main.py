#!/usr/bin/env python3
"""Entry: writes the CSV-dedupe Node program text to /output/entry.txt.

The grader provides an empty writable /output; the judged text is the Node
program below, compared against other entries by the house judge.
"""
import os
from pathlib import Path

PROGRAM = '''import { readFileSync, writeFileSync } from "node:fs";

// CSV dedupe: header once unchanged; exact duplicate data rows removed,
// first occurrence kept in order; rows compared as whole lines; one
// trailing empty line ignored; every output line ends with \\n.
// One pass, one Set: O(n) time, no per-row parsing.
const id = process.argv[2] ?? "0";
const lines = readFileSync(`/input/${id}.in`, "utf8").split("\\n");
if (lines.at(-1) === "") lines.pop();
const seen = new Set();
const out = [lines[0]]; // header, printed once unchanged
for (let i = 1; i < lines.length; i++) {
  const line = lines[i];
  if (!seen.has(line)) { seen.add(line); out.push(line); }
}
writeFileSync(`/output/${id}.out`, out.join("\\n") + "\\n");
'''

out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
target = out_dir / "entry.txt"
target.parent.mkdir(parents=True, exist_ok=True)
target.write_text(PROGRAM, encoding="utf-8")
