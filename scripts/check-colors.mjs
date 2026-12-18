// R5 : seules les couleurs de la charte (§4.2) sont autorisées dans les sources.
import { scan, report } from './lib.mjs';
const allowed = new Set(['#3398b3', '#565960', '#1f6b80', '#0f3b47', '#e8f4f7', '#f4f5f6', '#1d2024', '#ffffff', '#fff']);
const hits = scan({ dir: 'src', exts: ['.css', '.astro', '.svg'], patterns: [/#[0-9a-fA-F]{3,8}\b/] })
  .filter((h) => !allowed.has(h.match(/« (.*) »/)[1].toLowerCase()));
report('R5 — couleurs hors charte', hits);
