# cv

Thaynara Mendes' CV as code: one YAML file rendered into a bilingual static site and A4 PDFs.

**Live:** [thaycafe.github.io/cv](https://thaycafe.github.io/cv/) (EN) · [/cv/pt/](https://thaycafe.github.io/cv/pt/) (PT-BR)
· PDF [EN](https://thaycafe.github.io/cv/ThaynaraMendes_CV_en.pdf) / [PT](https://thaycafe.github.io/cv/ThaynaraMendes_CV_pt.pdf)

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

WeasyPrint needs Pango >= 1.44 (it loads glib/gobject/pango at runtime):

```sh
brew install pango                                   # macOS
sudo apt install libpango-1.0-0 libpangoft2-1.0-0    # Debian/Ubuntu
```

The Python version is pinned in `.python-version` (read by pyenv and by CI):

```sh
pyenv install --skip-existing        # installs the version from .python-version
python -m venv .venv                 # pyenv shim resolves to the pinned version
source .venv/bin/activate
pip install -r requirements.txt

python build.py                      # html + pdf
python build.py --no-pdf             # html only, faster
python -m http.server -d dist 8000   # http://localhost:8000
```

To change the version, edit `.python-version` (or `pyenv local 3.13`) and recreate `.venv`.
If `python -V` inside the repo does not match `.python-version`, pyenv is not
initialised in your shell (`eval "$(pyenv init -)"` in `~/.zshrc`).

### Troubleshooting

`OSError: cannot load library 'libgobject-2.0-0'` means Pango/GLib is missing or
not on the loader path. Install it as above; if it is installed but still not found:

```sh
export DYLD_FALLBACK_LIBRARY_PATH="$(brew --prefix)/lib:$DYLD_FALLBACK_LIBRARY_PATH"
```

## Output

- `dist/index.html`, `dist/pt/index.html`
- `dist/ThaynaraMendes_CV_en.pdf`, `dist/ThaynaraMendes_CV_pt.pdf`
- `dist/ThaynaraMendes_CV.pdf`: copy of the EN PDF, keeps the old URL working

## Deploy

GitHub Pages with **Settings → Pages → Source: GitHub Actions**. The workflow in
`.github/workflows/pages.yml` runs on push to `main` (deploy), on pull requests
(build only) and manually via *Run workflow*.

## License

Code (build script, templates, styles) under the [MIT License](LICENSE). Fonts
under the SIL Open Font License. The CV content in `content.yml` is personal
information © Thaynara Mendes, not licensed for reuse.
