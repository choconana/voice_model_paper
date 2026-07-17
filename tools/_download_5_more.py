"""
_download_5_more.py
===================
Download 5 additional audio algorithm core papers:
  1. reddy2024wsn_phonation        - Reddy & Alku 2024 JASA Express Letters  (acris.aalto.fi)
  2. liu2025vocal_strain           - Liu et al. 2025 J Voice                  (acris.aalto.fi)
  3. alku2011gif_review            - Alku 2011 Sadhana                        (ias.ac.in)
  4. kreiman2012voice_quality      - Kreiman et al. 2012 JASA                 (phonetics.ucla.edu)
  5. garellek2016voice_quality     - Garellek et al. 2016 JASA                (uclahealth.org)
"""
from __future__ import annotations
import sys
import os
from pathlib import Path

import requests

NOTES_ROOT = Path(__file__).parent.parent
PDF_DIR = NOTES_ROOT / "notes" / "_pdfs"
PDF_DIR.mkdir(parents=True, exist_ok=True)

TIMEOUT = 60
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                  "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Accept": "application/pdf,text/html,*/*",
    "Accept-Language": "en-US,en;q=0.9",
}

NEW_URLS: list[tuple[str, list[str]]] = [
    ("reddy2024wsn_phonation", [
        "https://acris.aalto.fi/ws/portalfiles/portal/148757646/065201_1_10.0026241.pdf",
        "https://acris.aalto.fi/ws/portalfiles/portal/148757646/065201_1_5.0026241.pdf",
    ]),
    ("liu2025vocal_strain", [
        "https://acris.aalto.fi/ws/portalfiles/portal/182447532/1-s2.0-S0892199725001080-main.pdf",
    ]),
    ("alku2011gif_review", [
        "https://www.ias.ac.in/article/fulltext/sadh/036/05/0623-0650",
        "https://link.springer.com/content/pdf/10.1007/s12046-011-0041-5",
    ]),
    ("kreiman2012voice_quality", [
        "https://www.phonetics.ucla.edu/voiceproject/Publications/Kreiman%20Shue%20et%20al%202012%20JASA.pdf",
    ]),
    ("garellek2016voice_quality", [
        "https://www.uclahealth.org/sites/default/files/documents/2016%20Garellek%20Modeling%20the%20voice%20source%20in%20terms%20of%20spectral%20slopes.pdf",
    ]),
]


def download_one(basename: str, urls: list[str]) -> bool:
    out = PDF_DIR / f"{basename}.pdf"
    # delete existing corrupt file if not %PDF-
    if out.exists():
        with open(out, 'rb') as f:
            head = f.read(10)
        if not head.startswith(b'%PDF'):
            print(f"  [purge] removing corrupt {out.name}")
            out.unlink()
    if out.exists() and out.stat().st_size > 50_000:
        print(f"  [skip] {basename}.pdf exists ({out.stat().st_size/1024:.0f} KB)")
        return True
    for url in urls:
        try:
            print(f"  [GET ] {basename} <- {url[:120]}")
            r = requests.get(url, headers=HEADERS, timeout=TIMEOUT, allow_redirects=True)
            ct = r.headers.get("Content-Type", "")
            size = len(r.content)
            is_pdf = r.content[:5].startswith(b'%PDF-')
            if r.status_code == 200 and size > 50_000 and (is_pdf or "pdf" in ct.lower()):
                out.write_bytes(r.content)
                print(f"  [ok  ] {basename}.pdf -> {size/1024:.0f} KB  (ct={ct[:30]})")
                return True
            else:
                print(f"  [fail] status={r.status_code}, ct={ct[:40]}, size={size}")
        except Exception as e:
            print(f"  [err ] {basename}: {type(e).__name__}: {e}")
    return False


def main():
    ok, fail = 0, 0
    failed = []
    for basename, urls in NEW_URLS:
        if download_one(basename, urls):
            ok += 1
        else:
            fail += 1
            failed.append(basename)
    print()
    print(f"=== Downloaded: {ok}/{len(NEW_URLS)} ===")
    if failed:
        print(f"=== Failed ({len(failed)}): ===")
        for n in failed:
            print(f"  - {n}")
    return 0 if fail == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
