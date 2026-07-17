"""
_batch_download_tier_b.py
=========================
Batch download Tier_B 20 papers' PDF into notes/_pdfs/.

Strategy:
  1. Try arXiv (https://arxiv.org/pdf/<id>) -- most reliable.
  2. If 404 or non-paper, try direct publisher URL.
  3. If neither, mark as 'failed' and log.

Usage:
  python tools/_download_tier_b.py
"""
from __future__ import annotations
import re
import sys
import time
from pathlib import Path

import requests

# Config
NOTES_ROOT = Path(__file__).parent.parent
PDF_DIR = NOTES_ROOT / "notes" / "_pdfs"
PDF_DIR.mkdir(parents=True, exist_ok=True)

TIMEOUT = 60
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                  "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}

# (basename, urls_to_try in order; first success wins)
TIER_B_URLS: list[tuple[str, list[str]]] = [
    # 00_metrics_benchmarks
    ("saeki2022utmos", [
        "https://arxiv.org/pdf/2204.02152",
    ]),
    ("reddy2021dnsmos", [
        "https://arxiv.org/pdf/2110.01763",  # P.835
    ]),
    ("phukan2025batch", [
        "https://arxiv.org/pdf/2506.02232",
    ]),
    ("huang2023svcc", [
        "https://arxiv.org/pdf/2306.14422",
    ]),
    # 01_feature_extraction_toolkit
    ("eyben2016egemaps", [
        "https://arxiv.org/pdf/1603.09155",  # author preprint
    ]),
    ("eyben2010opensmile", [
        # TUM mediaTum open-access archive (university copy)
        "https://mediatum.ub.tum.de/doc/1082431/1082431.pdf",
    ]),
    ("morise2016world", [
        "https://www.jstage.jst.go.jp/article/transinf/E99.D/10/E99.D_2015EDP7457/_article",
        "https://arxiv.org/pdf/1603.07895",
    ]),
    ("morise2017harvest", [
        "https://www.isca-archive.org/interspeech_2017/morise17b_interspeech.pdf",
    ]),
    ("kim2018crepe", [
        "https://arxiv.org/pdf/1802.06182",
    ]),
    # 02_glottal_source_fundamentals
    ("alku2011gif_review", [
        "https://www.ias.ac.in/article/fulltext/sedp/vol003p2011/Msadp_04_2011",
        "https://link.springer.com/content/pdf/10.1007/s12046-011-0041-5.pdf",
    ]),
    ("alku1992iaif", [
        "https://www.sciencedirect.com/science/article/pii/016763939290005R/pdf",
        # ISCA 1991 Eurospeech precursor (PSIAIF method first presented here)
        "https://www.isca-archive.org/eurospeech_1991/alku91_eurospeech.pdf",
    ]),
    ("fant1985lf", [
        # KTH Speech Music Hearing archive (Gunnar Fant's personal page)
        "https://www.speech.kth.se/gunnarfant/papers/1985_QPSR_4_001_Fant_Liljencrants_Lin.pdf",
        "https://www.speech.kth.se/prod/publications/files/qpsr/1985/1985_26_4_001-013.pdf",
    ]),
    ("kreiman2012voice_quality", [
        # J. Acoust. Soc. Am. 132, 1659 (2012) -- no public PDF
        "https://www.researchgate.net/publication/259634841_Toward_a_physiological_acoustically-relevant_description_of_voice_quality",
    ]),
    ("kreiman2015intraspeaker", [
        "https://www.isca-archive.org/interspeech_2015/kreiman15_interspeech.pdf",
        "https://linguistics.ucla.edu/people/keating/Kreiman-etal_Interspeech2015_final.pdf",
    ]),
    ("garellek2016voice_quality", [
        # J. Acoust. Soc. Am. 139, 1138 (2016) -- try author preprint
        "https://www.researchgate.net/publication/297679195_Toward_an_intuitive_psychoacoustic_model_of_voice_source_spectral_slope",
    ]),
    # 03_singing_technique_detection
    ("yamamoto2023primadnn", [
        "https://arxiv.org/pdf/2307.13484",
        "https://ieeexplore.ieee.org/stamp/stamp.jsp?tp=&arnumber=10290004",
    ]),
    # 04_singing_datasets
    ("huang2021opensinger", [
        "https://arxiv.org/pdf/2112.10358",
    ]),
    ("liu2022popcs_nsvb", [
        # ACL 2022 long paper
        "https://aclanthology.org/2022.acl-long.549.pdf",
    ]),
    ("sharma2021nhss", [
        # arXiv preprint 2012.00337 (same content as journal version)
        "https://arxiv.org/pdf/2012.00337",
        # Speech Communication 2021
        "https://www.sciencedirect.com/science/article/pii/S0167639321001032/pdf",
    ]),
    ("lee2020kvt", [
        # IEEE TASLP - try author preprint
        "https://arxiv.org/pdf/2005.10680",
        "https://ieeexplore.ieee.org/stamp/stamp.jsp?tp=&arnumber=9098760",
    ]),
]


def download_one(basename: str, urls: list[str]) -> bool:
    out = PDF_DIR / f"{basename}.pdf"
    if out.exists() and out.stat().st_size > 50_000:  # > 50KB = real PDF
        print(f"  [skip] {basename}.pdf exists ({out.stat().st_size/1024:.0f} KB)")
        return True
    if not urls:
        print(f"  [skip] {basename}: no URL in list")
        return False
    for url in urls:
        try:
            print(f"  [GET ] {basename} <- {url[:80]}")
            r = requests.get(url, headers=HEADERS, timeout=TIMEOUT, allow_redirects=True)
            ct = r.headers.get("Content-Type", "")
            if r.status_code == 200 and "pdf" in ct.lower() and len(r.content) > 50_000:
                out.write_bytes(r.content)
                print(f"  [ok  ] {basename}.pdf -> {len(r.content)/1024:.0f} KB")
                return True
            else:
                print(f"  [fail] status={r.status_code}, ct={ct[:40]}, size={len(r.content)}")
        except Exception as e:
            print(f"  [err ] {basename}: {type(e).__name__}: {e}")
    return False


def main():
    ok, fail = 0, 0
    failed = []
    for basename, urls in TIER_B_URLS:
        if download_one(basename, urls):
            ok += 1
        else:
            fail += 1
            failed.append(basename)
    print()
    print(f"=== Downloaded: {ok}/{len(TIER_B_URLS)} ===")
    if failed:
        print(f"=== Failed ({len(failed)}): ===")
        for n in failed:
            print(f"  - {n}")
    return 0 if fail == 0 else 1


if __name__ == "__main__":
    sys.exit(main())