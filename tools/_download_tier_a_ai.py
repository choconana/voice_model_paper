"""
_download_tier_a_ai.py
=======================
Batch-download the 10 AI/SOTA papers for the Tier_A_core reading.

Strategy mirrors _download_tier_b.py:
  1. Try arXiv (https://arxiv.org/pdf/<id>) for preprint.
  2. If 404, try doi.org resolver / publisher.
  3. Otherwise mark 'failed' and log.

Run:
    python tools/_download_tier_a_ai.py
"""
from __future__ import annotations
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
                  "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}

# (basename, urls_to_try)
TIER_A_AI_URLS: list[tuple[str, list[str]]] = [
    # 1. DDSP -- Engel et al. 2020 (arxiv preprint)
    ("engel2020ddsp", [
        "https://arxiv.org/pdf/2001.04643",
    ]),
    # 2. HuBERT -- Hsu et al. 2021 (IEEE/ACM TASLP, try arXiv preprint)
    ("hsu2021hubert", [
        "https://arxiv.org/pdf/2106.07447",
    ]),
    # 3. Flow Matching -- Lipman et al. 2023 (ICLR 2023)
    ("lipman2023flowmatching", [
        "https://arxiv.org/pdf/2210.02747",
    ]),
    # 4. Voicebox -- Le et al. 2023 (Meta)
    ("le2023voicebox", [
        "https://arxiv.org/pdf/2305.19163",
    ]),
    # 5. DSPGAN -- Song et al. 2023 (Interspeech 2023)
    ("song2023dspgan", [
        "https://arxiv.org/pdf/2308.12756",
    ]),
    # 6. TCSinger -- Zhang et al. 2024 (arXiv 2409.15977)
    ("zhang2024tcsinger", [
        "https://arxiv.org/pdf/2409.15977",
    ]),
    # 7. StyleSinger -- Zhang et al. 2024 (arXiv 2409.04838)
    ("zhang2024stylesinger", [
        "https://arxiv.org/pdf/2409.04838",
    ]),
    # 8. GTSinger -- Zhang et al. 2024 (likely ICCV/AAAI 2024)
    ("zhang2024gtsinger", [
        # Try a few candidates
        "https://arxiv.org/pdf/2405.16390",
        "https://arxiv.org/pdf/2406.06067",
    ]),
    # 9. MERT -- Li et al. 2023 (arXiv 2306.00107)
    ("mert2023", [
        "https://arxiv.org/pdf/2306.00107",
    ]),
    # 10. ACE -- Shi et al. 2024 (ACE-Stuttering dataset; mainly SpeechArena; might not have arXiv)
    ("shi2024ace", [
        # ACE accepted to NeurIPS 2024; arXiv id 2409.06457
        "https://arxiv.org/pdf/2409.06457",
    ]),
]


def download_one(basename: str, urls: list[str]) -> bool:
    out = PDF_DIR / f"{basename}.pdf"
    if out.exists() and out.stat().st_size > 50_000:
        print(f"  [skip] {basename}.pdf exists ({out.stat().st_size/1024:.0f} KB)")
        return True
    if not urls:
        print(f"  [skip] {basename}: no URL in list")
        return False
    for url in urls:
        try:
            print(f"  [GET ] {basename} <- {url[:90]}")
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
    for basename, urls in TIER_A_AI_URLS:
        if download_one(basename, urls):
            ok += 1
        else:
            fail += 1
            failed.append(basename)
    print()
    print(f"=== Downloaded: {ok}/{len(TIER_A_AI_URLS)} ===")
    if failed:
        print(f"=== Failed ({len(failed)}): ===")
        for n in failed:
            print(f"  - {n}")
    return 0 if fail == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
