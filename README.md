# Dead Sector: website

Story, arsenal, loot, map, roadmap and devlog of the game Dead Sector, in English, Czech, Polish and German.

Live: https://skriptyrobert.github.io/dead-sector-docs/

- `docs/*.md` is English, `docs/cs`, `docs/pl` and `docs/de` are the translations. Change all four together.
- `docs/.vitepress/theme/items.json` holds the numbers of weapons, parts, ammunition and loot, `words.ts` their names in each language.
- `pictures.py <game project> <asset repository>` prepares the pictures.

```
npm install
npm run dev
npm run build
```

A push to `main` publishes the site.
