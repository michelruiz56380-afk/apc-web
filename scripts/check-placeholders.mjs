// R8 : contenus manquants. Avertissement par défaut ; échec si APC_STRICT=1 (mise en production réelle).
import { scan, report } from './lib.mjs';
const strict = process.env.APC_STRICT === '1';
report('Contenus [À FOURNIR] / [À CONFIRMER]', scan({ dir: 'dist', exts: ['.html'], patterns: [/\[À FOURNIR[^\]]*\]/, /\[À CONFIRMER[^\]]*\]/, /\[N° À FOURNIR\]/] }), { fail: strict });
