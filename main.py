#!/usr/bin/env python3
"""CSV dedupe: header once unchanged, exact duplicate rows removed keeping the
first occurrence in original order, rows compared as whole lines, a single
trailing empty line ignored, every output line newline-terminated.

One pass over the data with a set for O(1) row lookups: no per-row parsing,
no needless work. Reads /input/<id>.in, writes /output/<id>.out.
"""
import sys
from pathlib import Path

def dedupe(text: str) -> str:
    lines = text.split("\n")
    if lines and lines[-1] == "":  # single trailing empty line ignored
        lines.pop()
    out = [lines[0]] if lines else []  # header, printed once unchanged
    seen = set()
    for line in lines[1:]:
        if line not in seen:  # exact duplicate rows removed, first kept
            seen.add(line)
            out.append(line)
    return "\n".join(out) + "\n" if out else ""

def main() -> None:
    ident = sys.argv[1] if len(sys.argv) > 1 else "0"
    data = Path(f"/input/{ident}.in").read_text(encoding="utf-8")
    Path("/output").mkdir(parents=True, exist_ok=True)
    Path(f"/output/{ident}.out").write_text(dedupe(data), encoding="utf-8")

if __name__ == "__main__":
    main()
