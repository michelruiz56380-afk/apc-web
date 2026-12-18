// R3 : aucun formulaire ni champ de saisie.
import { scan, report } from './lib.mjs';
report('R3 — formulaires', scan({ dir: 'dist', exts: ['.html'], patterns: [/<form\b/i, /<input\b/i, /<textarea\b/i, /<select\b/i] }));
