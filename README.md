# cv

Thaynara Mendes' CV as code: one YAML file rendered into a bilingual static site and A4 PDFs.

**Live:** [thaycafe.com](https://thaycafe.com/) (EN) · [/pt/](https://thaycafe.com/pt/) (PT-BR)
· PDF [EN](https://thaycafe.com/ThaynaraMendes_CV_en.pdf) / [PT](https://thaycafe.com/ThaynaraMendes_CV_pt.pdf)

![preview](docs/preview.png)

## How it works

`content.yml` is the single source of truth and the only file to edit. `build.py`
renders it with Jinja2 into static HTML and, with WeasyPrint, into A4 PDFs. GitHub
Actions builds on every push to `main` and deploys to GitHub Pages, so the site and
the PDF never drift apart.

```
content.yml               content (any string can be {en: ..., pt: ...})
templates/index.html.j2   page markup
static/style.css          screen (light/dark) + print styles
static/fonts/             JetBrains Mono + IBM Plex Sans (OFL), vendored
build.py                  -> dist/
.github/workflows/        build + deploy to GitHub Pages
```

- Light theme by default; the toolbar toggle switches to dark and remembers the
  choice (localStorage). That toggle is the only JavaScript; without JS the page
  just stays light.
- No external requests: fonts are served from the repo.
- The PDF is always light, 2 pages, with the site URL in the header.

## Editing

```sh
vim content.yml
python build.py && python -m http.server -d dist 8000   # http://localhost:8000
git commit -am "fix(content): ..." && git push          # CI publishes
```

Dates are `YYYY-MM`; omit `end` for the current role. After content changes, check
the PDFs are still 2 pages.

## Local build

```
python build.py                      # html + pdf
python build.py --no-pdf             # html only, faster
python -m http.server -d dist 8000   # http://localhost:8000
```


## License

Code (build script, templates, styles) under the [MIT License](LICENSE). Fonts
under the SIL Open Font License. The CV content in `content.yml` is personal
information © Thaynara Mendes, not licensed for reuse.
