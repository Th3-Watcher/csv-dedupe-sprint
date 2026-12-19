import { readFileSync, writeFileSync, mkdirSync } from 'node:fs';

// CSV dedupe: header once unchanged, exact duplicate rows removed keeping the
// first occurrence in order, rows compared as whole lines, one trailing empty
// line ignored, every output line newline-terminated. One pass over the data
// with a Set for O(1) row lookups — no per-row parsing, no needless work.
const id = process.argv[2] ?? '0';
const input = readFileSync(`/input/${id}.in`, 'utf8');
const lines = input.split('\n');
if (lines.length > 0 && lines[lines.length - 1] === '') lines.pop();
const seen = new Set();
const out = [lines[0]]; // header, printed once unchanged
for (let i = 1; i < lines.length; i++) {
  const line = lines[i];
  if (!seen.has(line)) { seen.add(line); out.push(line); }
}
mkdirSync('/output', { recursive: true });
writeFileSync(`/output/${id}.out`, out.join('\n') + '\n');
