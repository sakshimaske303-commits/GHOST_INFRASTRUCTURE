"""
build_docs_pdf.py  --  turn the project documents (Markdown) into PDFs.

Run from the repository root:   python scripts/build_docs_pdf.py docs/GI_Research_Paper.md [more .md files]
Each file becomes a PDF with the same name next to it. Images are loaded relative to the Markdown file,
as GitHub shows them (the documents in docs/ use ../outputs/...).

Needs: pip install markdown, and Google Chrome or Chromium (used headless to print the page).
Set the CHROME environment variable if Chrome is not found automatically.
"""
import os
import shutil
import subprocess
import sys
import tempfile

import markdown

CSS = """
@page { size: A4; margin: 20mm 18mm 20mm 18mm; }
body { font-family: 'Segoe UI', 'Noto Sans', 'DejaVu Sans', Arial, sans-serif; font-size: 10.5pt;
       line-height: 1.55; color: #1f2328; }
h1 { font-size: 21pt; font-weight: 400; border-bottom: 1px solid #1f2328; padding-bottom: 6px; margin: 0 0 14px; }
h2 { font-size: 15pt; font-weight: 400; margin: 20px 0 8px; }
h3 { font-size: 12pt; font-weight: 600; margin: 16px 0 6px; }
a { color: #0645ad; text-decoration: none; }
code { font-family: Consolas, 'DejaVu Sans Mono', monospace; font-size: 9.5pt; background: #f3f4f6; padding: 0 3px; }
table { border-collapse: collapse; margin: 8px 0 12px; font-size: 9.5pt; }
th, td { border: 1px solid #d0d7de; padding: 4px 8px; vertical-align: top; }
th { background: #f6f8fa; }
img { max-width: 100%; }
ul { padding-left: 22px; }
li { margin: 3px 0; }
"""


def find_chrome():
    for name in [os.environ.get("CHROME"), "google-chrome", "chromium", "chromium-browser", "chrome",
                 r"C:\Program Files\Google\Chrome\Application\chrome.exe",
                 r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe"]:
        if name and (shutil.which(name) or os.path.exists(name)):
            return shutil.which(name) or name
    raise SystemExit("Chrome or Chromium not found. Set the CHROME environment variable to its path.")


def build(md_path, chrome):
    with open(md_path, encoding="utf-8") as f:
        body = markdown.markdown(f.read(), extensions=["tables", "fenced_code", "sane_lists"])
    title = os.path.splitext(os.path.basename(md_path))[0]
    html = f"<!DOCTYPE html><html><head><meta charset='utf-8'><title>{title}</title><style>{CSS}</style></head><body>{body}</body></html>"
    root = os.path.abspath(os.path.dirname(md_path) or ".")
    with tempfile.NamedTemporaryFile("w", suffix=".html", dir=root, delete=False, encoding="utf-8") as tmp:
        tmp.write(html)
    pdf_path = os.path.splitext(md_path)[0] + ".pdf"
    try:
        subprocess.run([chrome, "--headless", "--disable-gpu", "--no-sandbox", "--no-pdf-header-footer",
                        f"--print-to-pdf={os.path.abspath(pdf_path)}", "file:///" + tmp.name.replace(os.sep, "/")],
                       check=True, capture_output=True)
    finally:
        os.remove(tmp.name)
    print("saved:", pdf_path)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        raise SystemExit("usage: python scripts/build_docs_pdf.py FILE.md [FILE.md ...]")
    chrome = find_chrome()
    for path in sys.argv[1:]:
        build(path, chrome)
