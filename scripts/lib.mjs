// Outils partagés des contrôles du cahier des charges (§11.1).
import { readdirSync, readFileSync, statSync } from 'node:fs';
import { join, relative } from 'node:path';

export function walk(dir, exts) {
  const out = [];
  for (const name of readdirSync(dir)) {
    const p = join(dir, name);
    if (statSync(p).isDirectory()) out.push(...walk(p, exts));
    else if (!exts || exts.some((e) => p.endsWith(e))) out.push(p);
  }
  return out;
}

export function scan({ dir, exts, patterns, skip = () => false, scanNames = false }) {
  const hits = [];
  for (const file of walk(dir, exts)) {
    const rel = relative(dir, file);
    if (skip(rel)) continue;
    if (scanNames) for (const re of patterns) if (re.test(rel)) hits.push(`${rel} (nom de fichier) : ${re}`);
    const text = readFileSync(file, 'utf8');
    for (const re of patterns) {
      const g = new RegExp(re.source, re.flags.includes('g') ? re.flags : re.flags + 'g');
      for (const m of text.matchAll(g)) {
        const line = text.slice(0, m.index).split('\n').length;
        hits.push(`${rel}:${line} : « ${m[0]} »`);
      }
    }
  }
  return hits;
}

export function report(title, hits, { fail = true } = {}) {
  if (hits.length === 0) {
    console.log(`✔ ${title} : 0 occurrence`);
    return;
  }
  console[fail ? 'error' : 'warn'](`${fail ? '✘' : '⚠'} ${title} : ${hits.length} occurrence(s)`);
  for (const h of hits.slice(0, 50)) console[fail ? 'error' : 'warn'](`  - ${h}`);
  if (fail) process.exit(1);
}
