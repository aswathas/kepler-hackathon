"""Build the combined Kepler hackathon PDF from the two markdown sources.

Usage:  python scripts/build_hackathon_pdf.py
Output: docs/hackathon/kepler-hackathon-plan.pdf
"""
import os
import re
import sys

import markdown
from xhtml2pdf import pisa

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SPECS = os.path.join(ROOT, "docs", "superpowers", "specs")
OUT_DIR = os.path.join(ROOT, "docs", "hackathon")
OUT_PDF = os.path.join(OUT_DIR, "kepler-hackathon-plan.pdf")
OUT_HTML = os.path.join(OUT_DIR, "kepler-hackathon-plan.html")

DESIGN = os.path.join(SPECS, "2026-12-02-kepler-hackathon-design.md")
MASTER = os.path.join(SPECS, "2026-12-02-kepler-hackathon-master-plan.md")

FONT_DIR = os.path.join(ROOT, "docs", "hackathon", "fonts")
FONTS = """
@font-face { font-family: 'KFont'; src: url('fonts/segoeui.ttf'); }
@font-face { font-family: 'KFont'; src: url('fonts/segoeuib.ttf'); font-weight: bold; }
@font-face { font-family: 'KFont'; src: url('fonts/segoeuii.ttf'); font-style: italic; }
@font-face { font-family: 'KFont'; src: url('fonts/segoeuiz.ttf'); font-weight: bold; font-style: italic; }
@font-face { font-family: 'KMono'; src: url('fonts/consola.ttf'); }
@font-face { font-family: 'KMono'; src: url('fonts/consolab.ttf'); font-weight: bold; }
@font-face { font-family: 'KMono'; src: url('fonts/consolai.ttf'); font-style: italic; }
""".replace("{FONT_DIR}", FONT_DIR.replace("\\", "/"))

CSS = """
@page {
  size: a4 portrait;
  margin: 1.6cm 1.4cm 1.8cm 1.4cm;
  @frame footer_frame {
    -pdf-frame-content: footer;
    margin: 1cm;
    bottom: 0.6cm;
  }
}
body { font-family: 'KFont', sans-serif; font-size: 9.2pt; line-height: 1.42; color: #111; }
h1 { font-size: 19pt; color: #0b2545; margin-top: 6pt; margin-bottom: 8pt; page-break-after: avoid; }
h2 { font-size: 14pt; color: #0b2545; border-bottom: 1.4pt solid #0b2545; padding-bottom: 3pt;
     margin-top: 16pt; margin-bottom: 8pt; page-break-after: avoid; }
h3 { font-size: 11.4pt; color: #13315c; margin-top: 12pt; margin-bottom: 5pt; page-break-after: avoid; }
h4 { font-size: 10pt; color: #333; margin-top: 9pt; margin-bottom: 4pt; page-break-after: avoid; }
p { margin-top: 3pt; margin-bottom: 5pt; }
ul, ol { margin-top: 3pt; margin-bottom: 6pt; }
li { margin-bottom: 2.5pt; }
table { border-collapse: collapse; width: 100%; margin: 6pt 0 10pt 0; font-size: 7.9pt; }
th { background-color: #0b2545; color: #ffffff; text-align: left; padding: 3.4pt;
     border: 0.5pt solid #0b2545; font-weight: bold; }
td { border: 0.5pt solid #b9c2d0; padding: 3.2pt; vertical-align: top; }
tr { page-break-inside: avoid; }
thead { display: table-header-group; }
blockquote { border-left: 2.5pt solid #7f9bc4; background-color: #f3f6fb;
             margin: 6pt 0; padding: 5pt 8pt; font-size: 8.6pt; }
blockquote p { margin: 2pt 0; }
code { font-family: 'KMono', monospace; font-size: 8.2pt; background-color: #eef1f6; padding: 0.5pt 1.5pt; }
pre { font-family: 'KMono', monospace; font-size: 8pt; background-color: #eef1f6;
      border: 0.5pt solid #c8d2e0; padding: 5pt; white-space: pre-wrap; word-wrap: break-word; }
hr { color: #b9c2d0; height: 1pt; margin: 10pt 0; }
strong { color: #0b2545; }
.toc-title { font-size: 15pt; color: #0b2545; margin-bottom: 8pt; }
.cover { text-align: center; margin-top: 60pt; margin-bottom: 30pt; }
.cover h1 { font-size: 26pt; border: none; }
.cover .sub { font-size: 12pt; color: #444; margin-top: 6pt; }
.cover .meta { font-size: 9.5pt; color: #666; margin-top: 22pt; }
.pagebreak { page-break-after: always; }
.footer { font-size: 7.4pt; color: #777; text-align: center; }
"""


def read(path):
    with open(path, encoding="utf-8") as handle:
        return handle.read()


def strip_front_matter(text):
    """Drop a leading H1 title block so the combined doc has one cover."""
    lines = text.split("\n")
    out = []
    for line in lines:
        if line.startswith("# "):
            continue
        out.append(line)
    return "\n".join(out).strip()


def build_html():
    design = strip_front_matter(read(DESIGN))
    master = strip_front_matter(read(MASTER))

    body = []
    body.append(
        '<div class="cover">'
        "<h1>Build using Kepler</h1>"
        '<div class="sub">Kepler National Hackathon 2026&ndash;27 &mdash; '
        "Design and Master Plan</div>"
        '<div class="meta">'
        "AiCharge Labs &nbsp;&middot;&nbsp; Kepler / KeplerCrew<br/>"
        "Online &middot; India only &middot; National<br/>"
        "2 December 2026 to 1 January 2027 &nbsp;&middot;&nbsp; 31 days<br/><br/>"
        "Build window opens 9 December 2026 &middot; Submissions close "
        "30 December 2026, 23:59 IST<br/>"
        "Judging 31 December &middot; Winners and showcase live 1 January 2027"
        "</div></div>"
        '<div class="pagebreak"></div>'
    )

    body.append("<h1>Part I &mdash; Design</h1>")
    body.append(design)
    body.append('<div class="pagebreak"></div>')
    body.append("<h1>Part II &mdash; Master Plan</h1>")
    body.append(master)

    raw = "\n".join(body)
    html_body = markdown.markdown(
        raw,
        extensions=["tables", "fenced_code", "sane_lists", "toc", "attr_list"],
    )
    html = (
        '<html><head><meta charset="utf-8"/>'
        "<style>%s</style></head><body>%s"
        '<div style="display: none">footer</div>'
        "</body></html>" % (CSS, html_body)
    )
    return html


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    os.chdir(OUT_DIR)
    html = build_html()
    with open(OUT_HTML, "w", encoding="utf-8") as handle:
        handle.write(html)

    with open(OUT_HTML, "rb") as src, open(OUT_PDF, "wb") as dest:
        pdf = pisa.CreatePDF(src, dest=dest, encoding="utf-8")
    if pdf.err:
        print("PDF errors:", pdf.err, file=sys.stderr)
        return 1
    print("PDF  ", OUT_PDF, os.path.getsize(OUT_PDF))
    print("HTML ", OUT_HTML, os.path.getsize(OUT_HTML))
    return 0


if __name__ == "__main__":
    sys.exit(main())
