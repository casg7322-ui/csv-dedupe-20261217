import os
from pathlib import Path

TEXT = """// main.mjs - one read, one pass, one write; whole lines in a Set.
// Header is seeded first: it prints once, a repeated header row drops.
import {readFileSync, writeFileSync, readdirSync, mkdirSync} from 'node:fs';
import {basename} from 'node:path';
const arg = process.argv[2];
const ids = arg ? [basename(arg).replace(/\\.in$/, '')]
  : readdirSync('/input').filter(f => f.endsWith('.in')).map(f => f.slice(0, -3));
mkdirSync('/output', {recursive: true});
for (const id of ids) {
  const s = readFileSync(`/input/${id}.in`, 'utf8');
  const seen = new Set(), out = [];
  let i = 0;
  while (i < s.length) {  // trailing newline: no phantom row
    let j = s.indexOf('\\n', i);
    if (j < 0) j = s.length;
    let line = s.slice(i, j);
    if (line.endsWith('\\r')) line = line.slice(0, -1);  // CRLF compares as LF
    if (!seen.has(line)) { seen.add(line); out.push(line); }
    i = j + 1;
  }
  writeFileSync(`/output/${id}.out`, out.length ? out.join('\\n') + '\\n' : '');
}
"""

out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(TEXT, encoding="utf-8")
