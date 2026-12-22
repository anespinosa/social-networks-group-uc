"""Add canonical and hreflang links to the rendered pages, and write robots.txt.

Run from the repository root after rendering both languages.
A new page needs its English/Spanish pair added to PAIRS.
"""
from pathlib import Path

BASE = "https://socialnetworksuc.cl"
SITE = Path("_site")
PAIRS = {
    "index": "index",
    "about": "sobre-el-grupo",
    "team": "equipo",
    "research": "investigacion",
    "publications": "publicaciones",
    "news": "noticias",
    "teaching": "docencia",
    "collaboration": "vinculacion",
    "prospective-students": "futuros-estudiantes",
    "contact": "contacto",
}

for lang, names in (("en", PAIRS.keys()), ("es", PAIRS.values())):
    missing = {p.stem for p in Path(lang).glob("*.qmd")} - set(names)
    if missing:
        raise SystemExit(f"Pages without a pair in shared/seo.py: {lang} {sorted(missing)}")

for en, es in PAIRS.items():
    urls = {"en": f"{BASE}/en/{en}.html", "es": f"{BASE}/es/{es}.html"}
    for lang, name in (("en", en), ("es", es)):
        page = SITE / lang / f"{name}.html"
        html = page.read_text(encoding="utf-8")
        if 'rel="canonical"' in html:
            continue
        links = (
            f'<link rel="canonical" href="{urls[lang]}">\n'
            f'<link rel="alternate" hreflang="en" href="{urls["en"]}">\n'
            f'<link rel="alternate" hreflang="es" href="{urls["es"]}">\n'
            f'<link rel="alternate" hreflang="x-default" href="{urls["en"]}">\n'
        )
        page.write_text(html.replace("</head>", links + "</head>", 1), encoding="utf-8")

(SITE / "robots.txt").write_text(
    "User-agent: *\nAllow: /\n\n"
    f"Sitemap: {BASE}/en/sitemap.xml\nSitemap: {BASE}/es/sitemap.xml\n",
    encoding="utf-8",
)
