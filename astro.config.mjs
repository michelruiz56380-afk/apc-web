// @ts-check
import { defineConfig } from 'astro/config';
import sitemap from '@astrojs/sitemap';

// URL de production provisoire : à remplacer par le futur nom de domaine (décision C15).
export default defineConfig({
  site: 'https://neweb-apc.netlify.app',
  output: 'static',
  trailingSlash: 'always',
  integrations: [sitemap()],
  build: { inlineStylesheets: 'auto' },
  // Scripts toujours en fichiers externes : compatible avec la CSP script-src 'self' (§8.7).
  // CSS non minifiée : la minification Lightning CSS fusionne animation-timeline dans le raccourci animation et casse les animations de défilement.
  vite: { build: { assetsInlineLimit: 0, cssMinify: false } },
});
