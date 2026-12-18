# APC Expertise Comptable — site web

Site vitrine du cabinet APC Expertise Comptable (Saint-Grégoire et Dol-de-Bretagne), conçu en story scrolling.

## État actuel : prototype de la page d'accueil

`prototype/index.html` est une page autonome (polices et carte intégrées). Ouvrez-la dans un navigateur et faites défiler.

- Animations 100 % CSS liées au défilement (`animation-timeline`), sans JavaScript.
- Désactivées si le visiteur demande moins de mouvement (`prefers-reduced-motion`) ; page statique et lisible sur les navigateurs qui ne les gèrent pas.
- Charte : couleurs de l'ancien site (bleu APC `#3398b3`, gris `#565960` et dérivés), typographie Montserrat auto-hébergée.
- Les contenus manquants sont signalés par `[À FOURNIR]` ou `[À CONFIRMER]` : rien n'est inventé.

## Régénérer le prototype

```bash
npm install
npm run build:proto   # écrit prototype/index.html depuis prototype/src/template.html
```

`prototype/scripts/build-map.py` régénère `prototype/data/bretagne.json` à partir des contours open data des départements (gregoiredavid/france-geojson, licence Etalab 2.0).

## Étapes suivantes

Passage au projet Astro décrit dans le cahier des charges (lot 1 : socle, tokens, en-tête, pied de page, scripts de contrôle), en reprenant les animations du prototype.
