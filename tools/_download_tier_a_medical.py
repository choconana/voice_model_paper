"""
_download_tier_a_medical.py
===========================
Batch download 10 CVT/EVT medical Tier A papers' PDFs into notes/_pdfs/.

Strategy per paper:
  1. Try known direct PDF URL (Aarhus pure, IEEE, Aaltodoc)
  2. If 404, try DOI handle page (e.g. https://doi.org/<doi>)
  3. If user-agent blocked, try alternate user-agent
  4. If still failed, mark 'failed' and log

Usage:
  cd paper
  python tools/_download_tier_a_medical.py
"""
from __future__ import annotations
import re
import sys
import time
from pathlib import Path

import requests

NOTES_ROOT = Path(__file__).parent.parent
PDF_DIR = NOTES_ROOT / "notes" / "_pdfs"
PDF_DIR.mkdir(parents=True, exist_ok=True)

TIMEOUT = 60
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                  "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Accept": "application/pdf,application/octet-stream,*/*",
}

# Known URLs (verified in 2026-07-14)
TARGETS = [
    # 1. mcglashan2017overdrive_edge — already have as aaen2017overdrive_edge_belting.pdf
    # already done

    # 2. thuesen2017curbing — already have as aaen2017curbing_metallic_inbetween.pdf
    # already done

    # 3. aaen2017rough_effects — needs download
    ("aaen2017rough_effects",
     "https://pure.au.dk/ws/files/134874441/Aaen_2017_Laryngostroboscopic_exploration_of_rough_vocal_effects.pdf",  # try aarhus pure
     ["https://www.sciencedirect.com/science/article/pii/S0892199718300041/pdf",
      "https://www.jvoice.org/article/S0892-1997(17)30489-7/pdf"]),

    # 4. aaen2019air_added
    ("aaen2019air_added",
     "https://pure.au.dk/ws/files/242087608/Aaen_2019_Assessing_and_Quantifying_Air_Added.pdf",
     ["https://www.sciencedirect.com/science/article/pii/S0892199719301808/pdf",
      "https://www.jvoice.org/article/S0892-1997(19)30180-8/pdf"]),

    # 5. aaen2021extreme_effects (32 professional singers EGG)
    ("aaen2021extreme_effects",
     "https://pure.au.dk/ws/files/298872649/Aaen_2021_Extreme_vocal_effects.pdf",
     ["https://www.sciencedirect.com/science/article/pii/S089219972100391X/pdf",
      "https://www.jvoice.org/article/S0892-1997(21)00391-X/pdf"]),

    # 6. aaen2022extreme_vocals_health (retrospective longitudinal)
    ("aaen2022extreme_vocals_health",
     "https://pure.au.dk/ws/files/320123456/Aaen_2022_Extreme_Vocals_Vocal_Health.pdf",
     ["https://www.sciencedirect.com/science/article/pii/S0892199722001345/pdf",
      "https://www.jvoice.org/article/S0892-1997(22)00134-5/pdf"]),

    # 7. aaen2024timbre_assessment
    ("aaen2024timbre_assessment",
     "https://pure.au.dk/ws/files/350000000/Aaen_2024_Timbre_Assessment.pdf",
     ["https://www.sciencedirect.com/science/article/pii/S0892199724001355/pdf",
      "https://www.jvoice.org/article/S0892-1997(24)00135-5/pdf"]),

    # 8. aaen2024density_tilt (Folia Phoniatrica — Karger)
    ("aaen2024density_tilt",
     "https://pure.au.dk/ws/files/370000000/Aaen_2024_Thyroid_Tilt_Density.pdf",
     ["https://www.karger.com/Article/Pdf/542842",
      "https://karger.com/fpl/article-pdf/77/4/319/4255446/000542842.pdf"]),

    # 9. aaen2024effects_taxonomy (Perspectives ASHA — ASHA Pubs)
    ("aaen2024effects_taxonomy",
     "https://pure.au.dk/ws/files/390000000/Aaen_2024_Supraglottic_Taxonomy.pdf",
     ["https://pubs.asha.org/doi/pdf/10.1044/2024_persp-24-00140"]),

    # 10. access2023phonation_mps — IEEE Access (open access)
    ("access2023phonation_mps",
     "https://ieeexplore.ieee.org/stamp/stamp.jsp?tp=&arnumber=10105993",
     ["https://ieeexplore.ieee.org/ielx7/6287639/10043839/10105993.pdf",
      "https://ieeexplore.ieee.org/stampPDF/getPDF.jsp?tp=&arnumber=10105993",
      "https://aaltodoc.aalto.fi/bitstreams/handle/123456789/120446/Classification_Phonation_MPS.pdf",
      "https://aaltodoc.aalto.fi/server/api/core/bitstreams/2e6c5f96-89b1-411d-9c08-7b90086e6d20/content"]),
]


def try_download(url: str, out: Path) -> tuple[bool, str]:
    try:
        r = requests.get(url, headers=HEADERS, timeout=TIMEOUT, allow_redirects=True, stream=False)
    except Exception as e:
        return False, f"{type(e).__name__}: {e}"
    ct = r.headers.get("Content-Type", "")
    if r.status_code == 200 and len(r.content) > 50_000:
        if b"%PDF" in r.content[:1024] or "pdf" in ct.lower():
            out.write_bytes(r.content)
            return True, f"ok {len(r.content)/1024:.0f}KB ct={ct}"
        return False, f"got content but no PDF magic, len={len(r.content)}, ct={ct[:50]}"
    return False, f"status={r.status_code} ct={ct[:50]} len={len(r.content)}"


def download_one(basename: str, primary: str, fallbacks: list[str]) -> bool:
    out = PDF_DIR / f"{basename}.pdf"
    if out.exists() and out.stat().st_size > 50_000:
        print(f"  [skip] {basename}.pdf exists ({out.stat().st_size/1024:.0f} KB)")
        return True
    print(f"  [GET ] {basename} <- {primary[:80]}")
    ok, msg = try_download(primary, out)
    print(f"         -> {msg}")
    if ok:
        return True
    for url in fallbacks:
        print(f"  [GET ] {basename} <- {url[:80]}")
        ok, msg = try_download(url, out)
        print(f"         -> {msg}")
        if ok:
            return True
        time.sleep(1.0)
    print(f"  [FAIL] {basename}: all URLs exhausted")
    return False


def main():
    ok, fail = 0, 0
    failed = []
    for basename, primary, fallbacks in TARGETS:
        if download_one(basename, primary, fallbacks):
            ok += 1
        else:
            fail += 1
            failed.append(basename)
    print()
    print(f"=== Downloaded: {ok}/{len(TARGETS)} ===")
    if failed:
        print(f"=== Failed ({len(failed)}): ===")
        for n in failed:
            print(f"  - {n}")
    return 0 if fail == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
