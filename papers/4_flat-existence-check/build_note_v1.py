r"""Build the First Domino paper: Markdown -> styled HTML -> PDF (Edge headless). Local only."""
import pathlib, subprocess, markdown
here = pathlib.Path(__file__).parent
md = (here / "FlatCheck_v1.md").read_text(encoding="utf-8")
body = markdown.markdown(md, extensions=["tables", "md_in_html", "attr_list", "sane_lists"])
import re
for a_, b_ in (("d_f", "d<sub>f</sub>"), ("d_w", "d<sub>w</sub>"), ("D_eff", "D<sub>eff</sub>")): body = re.sub(r"(?<![\w`])" + a_ + r"(?!\w)", b_, body)
css = r"""
@page { size: A4; margin: 20mm 19mm 20mm 19mm;
  @bottom-center { content: counter(page); font: 8.5pt 'Segoe UI', sans-serif; color: #8a929c; }
  @top-right { content: "The tensor step inside the Langlands release, checked without Lean · note v1"; font: 7.5pt 'Segoe UI', sans-serif; color: #a3aab3; } }
@page :first { @top-right { content: none; } }
:root { --ink:#1f2328; --ink2:#5b6470; --accent:#1757ac; --rule:#d9dde2; --tint:#f3f6fa; }
html { font-family: 'Cambria', 'Georgia', serif; font-size: 10.4pt; line-height: 1.5; color: var(--ink); }
body { margin: 0; hyphens: auto; text-align: justify; text-rendering: optimizeLegibility; }
h1, h2, h3, .kicker, .subtitle, .author, figcaption, th { font-family: 'Segoe UI', 'Helvetica Neue', Arial, sans-serif; text-align: left; }
.titleblock { text-align: center; margin: 6mm 0 7mm; padding-bottom: 6mm; border-bottom: 1.5px solid var(--ink); }
.kicker { font-size: 7.8pt; letter-spacing: .14em; text-transform: uppercase; color: #b4501c; margin: 0 0 4mm; text-align: center; }
h1 { font-size: 25pt; line-height: 1.12; font-weight: 600; letter-spacing: -.01em; margin: 0 0 3mm; text-align: center; }
.subtitle { font-size: 11.5pt; color: var(--ink2); font-weight: 400; line-height: 1.4; margin: 0 auto 4mm; max-width: 150mm; text-align: center; }
.author { font-size: 9.5pt; color: var(--ink); margin: 0; text-align: center; }
h2 { font-size: 13.5pt; font-weight: 600; color: var(--ink); margin: 7mm 0 2.5mm; padding-top: 2mm; border-top: 1px solid var(--rule); break-after: avoid; }
h3 { font-size: 10.8pt; font-weight: 600; color: var(--accent); margin: 5mm 0 1.5mm; break-after: avoid; }
p { margin: 0 0 2.4mm; orphans: 3; widows: 3; }
ul, ol { margin: 0 0 2.6mm; padding-left: 5.5mm; } li { margin: 0 0 .9mm; }
li > ul { margin-top: .8mm; }
strong { font-weight: 700; }
code { font-family: 'Cascadia Mono', Consolas, monospace; font-size: 8.6pt; background: #eef1f4; padding: 0 1.2mm; border-radius: 2px; }
.abstract { background: var(--tint); border-left: 3px solid var(--accent); padding: 3.5mm 5mm 2mm; margin: 0 0 4mm; font-size: 9.6pt; line-height: 1.45; }
.claims { margin: 0 0 4mm; font-size: 9.6pt; } .claims table { margin-top: 2mm; }
.eq { font-family: 'Cambria Math', 'Cambria', serif; font-size: 11.6pt; text-align: center; margin: 3mm 0 3.5mm; padding: 2.5mm; background: var(--tint); border-radius: 3px; }
table { width: 100%; border-collapse: collapse; margin: 2mm 0 4mm; font-size: 8.5pt; line-height: 1.35; text-align: left; } tr { break-inside: avoid; } thead { display: table-header-group; }
thead th { background: #e8edf3; color: var(--ink); font-weight: 600; font-size: 8.1pt; padding: 1.6mm 2mm; border-bottom: 1.2px solid #9aa4b0; vertical-align: bottom; }
td { padding: 1.4mm 2mm; border-bottom: .6px solid var(--rule); vertical-align: top; }
tbody tr:nth-child(even) td { background: #fafbfc; }
figure { margin: 4mm 0 5mm; break-inside: avoid; }
figure img { width: 92%; display: block; margin: 0 auto; }
figcaption { font-size: 8.4pt; line-height: 1.4; color: var(--ink2); margin-top: 1.5mm; padding-top: 1.5mm; border-top: .6px solid var(--rule); }
figcaption b { color: var(--ink); }
hr { border: 0; border-top: 1.5px solid var(--ink); margin: 7mm 0 2mm; }
.refs ol { font-size: 8.5pt; line-height: 1.4; padding-left: 6mm; } .refs li { margin-bottom: .5mm; text-align: left; }
"""
html = f"<!DOCTYPE html><html lang='en'><head><meta charset='utf-8'><title>The Tensor Step Inside the Langlands Release, Checked Without Lean (DPIT note v1)</title><style>{css}</style></head><body>{body}</body></html>"
out = here / "FlatCheck_v1.html"; out.write_text(html, encoding="utf-8")
edge = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
pdf = here / "FlatCheck_v1.pdf"
subprocess.run([edge, "--headless=new", "--disable-gpu", "--no-pdf-header-footer", f"--print-to-pdf={pdf}", out.resolve().as_uri()], check=True, timeout=180)
from pypdf import PdfReader
print("pages:", len(PdfReader(str(pdf)).pages), pdf)
