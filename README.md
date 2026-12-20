# CHARA TECH website

Static site served by GitHub Pages at https://yazan-alaa.github.io/chara/

- `index.html` – Arabic page (default)
- `en/index.html` – English page
- `assets/site.css`, `assets/site.js` – shared styles and script
- `og.png`, `og-en.png` – link preview images

Both pages are generated from one template so they stay in sync. Edit the text in
`scripts/build.py` (every string is written as `T(arabic, english)`), then run:

```bash
python3 scripts/build.py
```
