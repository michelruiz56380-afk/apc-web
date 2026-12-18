// R4 : aucune note, étoile ni donnée structurée d'avis.
import { scan, report } from './lib.mjs';
report('R4 — notations', scan({
  dir: 'dist',
  exts: ['.html', '.json', '.xml'],
  patterns: [/★/, /☆/, /AggregateRating/, /"Review"/, /ratingValue/, /sur 5\b/i, /étoile/i],
}));
