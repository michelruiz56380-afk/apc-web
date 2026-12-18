# Règles permanentes du projet APC Expertise Comptable

- R1 : le mot « audit » n'apparaît nulle part (textes, balises, alt, URL, noms de fichiers, données structurées), sauf la dénomination sociale dans `/mentions-legales/`. Contrôle : `npm run check:audit`.
- R2 : nom affiché « APC Expertise Comptable ».
- R3 : aucun formulaire (`<form>`, `<input>`, `<textarea>`, `<select>`). Contact par `mailto:` et `tel:` uniquement.
- R4 : aucune note, étoile, avis noté ni donnée structurée `Review`/`AggregateRating`.
- R5 : couleurs de la charte uniquement (`src/styles/tokens.css`). Ni rouge, ni orange, ni jaune, ni fluo.
- R6 : WCAG 2.1 AA ; jamais d'information portée par la couleur seule (un collaborateur est daltonien).
- R7 : aucun cookie, traceur ni ressource tierce (polices auto-hébergées, pas d'iframe).
- R8 : aucune donnée inventée sur le cabinet. Toute donnée manquante est un placeholder visible `[À FOURNIR : …]` dans `src/data/*.json`, jamais en dur dans un composant.

## Décisions de la direction (18/12/2026)

- Story scrolling ambitieux : la règle « fondu discret uniquement » du cahier des charges (§4.5) est levée.
- Charte de l'ancien site : bleu APC `#3398b3`, gris `#565960` et dérivés ; typographie Montserrat partout.
- Animations en CSS natif (`animation-timeline`), sans JavaScript, coupées sous `prefers-reduced-motion`, page statique si non prise en charge.

## Pièges techniques

- La minification CSS (Lightning CSS) fusionne `animation-timeline` dans le raccourci `animation` et casse les animations : `cssMinify: false` dans `astro.config.mjs`.
- Les scripts restent externes (`assetsInlineLimit: 0`) pour respecter la CSP `script-src 'self'`.

## Avant chaque livraison

`npm run build && npm run check:all && npx astro check`
