# APC Expertise Comptable — site web

Site vitrine du cabinet APC Expertise Comptable (Saint-Grégoire et Dol-de-Bretagne), conçu en story scrolling.

## Le site (Astro)

```bash
npm install
npm run dev          # http://localhost:4321
npm run build        # génère dist/
npm run check:all    # contrôles du cahier des charges (R1, R3, R4, R5, contenus à fournir)
```

- Contenus modifiables sans développement : `src/data/*.json` (accroche, bureaux, outils de l'espace clients, expertises, valeurs).
- Accueil en story scrolling : `src/pages/index.astro` et `src/components/home/`, styles dans `src/styles/story.css`.
- Hébergement Netlify : `netlify.toml` (build, en-têtes de sécurité, redirections des anciennes URL).
- `APC_STRICT=1` fait échouer le build tant qu'il reste des contenus `[À FOURNIR]` : à activer pour la vraie mise en production.

## Prototype d'origine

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

`scripts/build-map.py` régénère la carte (`src/data/bretagne.json`) à partir des contours open data des départements (gregoiredavid/france-geojson, licence Etalab 2.0).

## Étapes suivantes

Lot 2 (schémas de contenus équipe, témoignages, expertises), lot 3 (carte), puis pages Contact, Espace clients et Le cabinet.
