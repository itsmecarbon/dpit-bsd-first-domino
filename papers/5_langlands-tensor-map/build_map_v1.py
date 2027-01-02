r"""Build the PDF of the map: README.md + chains.md -> styled HTML -> PDF (Edge headless), and the data zip. Local only."""
import pathlib, subprocess, re, zipfile, markdown
here = pathlib.Path(__file__).parent
t = (here / "README.md").read_text(encoding="utf-8"); c = (here / "chains.md").read_text(encoding="utf-8")
title, rest = t.split("\n", 1); byline, rest = rest.strip().split("\n", 1)
assert title.startswith("# ") and byline.startswith("Ajay Andrews")
def rep(s, a, b):
    assert s.count(a) >= 1, a
    return s.replace(a, b)
rest = rep(rest, "[chains.md](chains.md)", "the appendix")
rest = rep(rest, "(../4_flat-existence-check)", "(https://doi.org/10.5281/zenodo.25776475)")
rest = rep(rest, "This page", "This note"); rest = rep(rest, "checked this page", "checked this note")
head = ('<div class="titleblock" markdown="1">\n\n<p class="kicker">DPIT (Dimensional Perception–Inference Theory) · Note · 2 January 2027 · Version 1</p>\n\n'
  "# How the Tensor Step Reaches Langlands Reciprocity: A Readable Map\n\n"
  '<p class="subtitle">One kind of argument, proved three times, traced step by step beneath both directions of reciprocity in the anonymous Lean release constantterm/gln</p>\n\n'
  '<p class="author">Ajay Andrews · Carbon AI Labs (independent researcher), India · ORCID 0009-0005-6387-8894<br>doi:10.5281/zenodo.25884937</p>\n\n</div>\n\n')
app = c.split("\n", 1)[1]; app = re.sub(r"(?m)^## ", "### ", app)
# the shared code base URL is stated once; link texts keep file and line
md = head + rest + '\n\n<div class="app" markdown="1">\n\n## Appendix. The shortest routes, step by step\n' + app + "\n</div>\n"
md = re.sub(r"(?m)^(\*\*[^\n]+\*\*)\n- ", r"\1\n\n- ", md)
body = markdown.markdown(md, extensions=["tables", "md_in_html", "attr_list", "sane_lists"])
css = re.search(r'css = r"""(.*?)"""', (here.parent / "4_flat-existence-check" / "build_note_v1.py").read_text(encoding="utf-8"), re.S)[1]
css = rep(css, "The tensor step inside the Langlands release, checked without Lean · note v1", "How the tensor step reaches Langlands reciprocity · v1")
css += """
a { color: var(--accent); text-decoration: none; } code { overflow-wrap: anywhere; } td a { overflow-wrap: anywhere; }
blockquote { margin: 3mm 0 4mm; padding: 2.5mm 5mm; background: var(--tint); border-left: 3px solid var(--accent); font-size: 11.5pt; } blockquote p { margin: 0; }
.app { break-before: page; }
html { font-size: 10pt; line-height: 1.44; } h2 { margin-top: 5mm; } .titleblock { margin-top: 2mm; } .app h2 { border-top: 0; margin-top: 0; }
.app table { font-size: 7.4pt; table-layout: fixed; } .app code { font-size: 7.2pt; padding: 0; background: none; }
.app th:first-child { width: 9mm; } .app th:nth-child(2) { width: 47%; } .app td { padding: .8mm 1.6mm; }
"""
out = here / "LanglandsTensorMap_v1.html"
out.write_text(f"<!DOCTYPE html><html lang='en'><head><meta charset='utf-8'><title>How the Tensor Step Reaches Langlands Reciprocity: A Readable Map</title><style>{css}</style></head><body>{body}</body></html>", encoding="utf-8", newline="\n")
pdf = here / "LanglandsTensorMap_v1.pdf"
subprocess.run([r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe", "--headless=new", "--disable-gpu", "--no-pdf-header-footer", f"--print-to-pdf={pdf}", out.resolve().as_uri()], check=True, timeout=90)
with zipfile.ZipFile(here / "LanglandsTensorMap_v1_data.zip", "w", zipfile.ZIP_DEFLATED) as z:
    for f in [here / "README.md", here / "chains.md"] + sorted(p for p in (here / "data").rglob("*") if p.is_file()): z.write(f, f.relative_to(here).as_posix())
