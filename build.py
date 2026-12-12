#!/usr/bin/env python3
"""Build the CV: content.yml -> dist/{index.html, pt/index.html, *.pdf}."""

import shutil
import sys
from datetime import date
from pathlib import Path

import yaml
from jinja2 import Environment, FileSystemLoader

ROOT = Path(__file__).resolve().parent
DIST = ROOT / "dist"
LANGS = {"en": "", "pt": "pt/"}  # lang -> output subdir
PDF_NAME = "ThaynaraMendes_CV_{lang}.pdf"
LEGACY_PDF = "ThaynaraMendes_CV.pdf"

UI = {
    "en": {
        "summary": "about", "skills": "skills", "experience": "experience",
        "projects": "projects", "certifications": "certifications",
        "education": "education", "languages": "languages", "other": "other",
        "present": "present", "download": "download pdf",
        "theme": "toggle dark mode", "dark": "dark", "light": "light",
        "source": "built from content.yml", "updated": "updated",
        "months": "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(),
    },
    "pt": {
        "summary": "sobre", "skills": "competências", "experience": "experiência",
        "projects": "projetos", "certifications": "certificações",
        "education": "formação", "languages": "idiomas", "other": "outros",
        "present": "atual", "download": "baixar pdf",
        "theme": "alternar modo escuro", "dark": "escuro", "light": "claro",
        "source": "gerado a partir do content.yml", "updated": "atualizado em",
        "months": "jan fev mar abr mai jun jul ago set out nov dez".split(),
    },
}


def localize(node, lang):
    """Resolve {en: .., pt: ..} maps recursively into plain values."""
    if isinstance(node, dict):
        if node and set(node) <= set(LANGS):
            return node[lang]
        return {k: localize(v, lang) for k, v in node.items()}
    if isinstance(node, list):
        return [localize(v, lang) for v in node]
    return node


def fmt_date(value, lang):
    if value is None:
        return UI[lang]["present"]
    text = str(value)
    if "-" not in text:
        return text
    year, month = text.split("-")[:2]
    return f"{UI[lang]['months'][int(month) - 1]} {year}"


def sort_key(job):
    return max(str(r["start"]) for r in job["roles"])


def render(lang, data, env, site_url):
    cv = localize(data, lang)
    cv["experience"].sort(key=sort_key, reverse=True)
    prefix = "../" if LANGS[lang] else ""
    html = env.get_template("index.html.j2").render(
        cv=cv, lang=lang, ui=UI[lang], prefix=prefix, langs=LANGS,
        pdf=PDF_NAME.format(lang=lang), site_url=site_url,
        updated=date.today().isoformat(),
        fmt=lambda v: fmt_date(v, lang),
    )
    out = DIST / LANGS[lang] / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")
    return out


def main():
    want_pdf = "--no-pdf" not in sys.argv
    data = yaml.safe_load((ROOT / "content.yml").read_text(encoding="utf-8"))
    site_url = data.get("site_url", "")
    env = Environment(
        loader=FileSystemLoader(ROOT / "templates"),
        autoescape=True,
        trim_blocks=True, lstrip_blocks=True,
    )
    if DIST.exists():
        shutil.rmtree(DIST)
    shutil.copytree(ROOT / "static", DIST / "static")
    (DIST / ".nojekyll").touch()

    for lang in LANGS:
        page = render(lang, data, env, site_url)
        print(f"html  {page.relative_to(ROOT)}")
        if want_pdf:
            from weasyprint import HTML  # heavy import, only when needed

            pdf = DIST / PDF_NAME.format(lang=lang)
            HTML(filename=str(page), media_type="print").write_pdf(pdf)
            print(f"pdf   {pdf.relative_to(ROOT)}")
            if lang == "en":  # keep the old public URL working
                shutil.copy(pdf, DIST / LEGACY_PDF)


if __name__ == "__main__":
    main()
