// R1 : le mot « audit » n'apparaît nulle part dans le site publié, sauf dans les mentions légales.
import { scan, report } from './lib.mjs';
const hits = scan({
  dir: 'dist',
  exts: ['.html', '.xml', '.json', '.txt', '.svg', '.js', '.css'],
  patterns: [/audit/i],
  scanNames: true,
  skip: (rel) => rel.startsWith('mentions-legales/'),
});
report('R1 — mot « audit »', hits);
