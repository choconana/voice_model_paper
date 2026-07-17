"""Re-download known-bad PDFs (those that turned out to be wrong papers)."""
import requests
from pathlib import Path

PDF_DIR = Path("d:/projects/codes/voice_models/paper/notes/_pdfs")

# (basename, url)
FIXES = [
    ("lee2020kvt", "https://jongpillee.github.io/assets/images/taslp2020_singing_tag.pdf"),
]

for basename, url in FIXES:
    out = PDF_DIR / f"{basename}.pdf"
    print(f"GET {basename} <- {url}")
    r = requests.get(url, headers={"User-Agent": "Mozilla/5.0"}, timeout=60, allow_redirects=True)
    ct = r.headers.get("Content-Type", "")
    print(f"  status={r.status_code}, ct={ct[:30]}, size={len(r.content)}")
    if r.status_code == 200 and "pdf" in ct.lower() and len(r.content) > 50_000:
        out.write_bytes(r.content)
        print(f"  saved -> {out}")
    else:
        print(f"  FAILED")