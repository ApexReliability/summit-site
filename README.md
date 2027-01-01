# summit-reliability.fr

Website of Summit RMS, published with GitHub Pages from the root of the `main` branch.

- `index.html` is the French home page, `en/` the English page, `404.html` the page for unknown addresses.
- `modules/<slug>/` and `en/modules/<slug>/` are the five module pages, linked from the home page features.
- `articles/<slug>/` and `en/articles/<slug>/` are the articles, linked from their module page (the first one from the maintenance plan and spares module).
- `fonts/` holds IBM Plex, served from the site itself (SIL Open Font License, see `fonts/OFL.txt`).
- `og-fr.png` and `og-en.png` are the link-preview images; `robots.txt` and `sitemap.xml` are for search engines.
- `source/` builds everything. Home page text lives in `source/content.py`, shared styles and layout in `source/common.py`, the module page engine in `source/modpages.py` and each module's text and screens in `source/mods/m_*.py`, the article page engine in `source/artpages.py` and each article's text in `source/arts/a_*.py` (listed in `ARTS`).

## Rebuild

```
cd source
python3 build.py out --with-modules   # pages, preview and out/deploy/, module pages included
node og.js out/deploy                 # link-preview images (needs Playwright)
cp -r out/deploy/. ..                 # copy the published files to the repo root
```

`python3 modpages.py out` builds the module pages alone, with a side-by-side preview in `out/modules-preview.html`.
`python3 artpages.py out` builds the articles alone, with a preview in `out/article-preview.html`.

© 2026 Apex Reliability SRL
