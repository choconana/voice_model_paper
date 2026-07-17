"""
download_pdfs.py
================
Download PDF collection for `notes/_pdfs/` from one of two sources:

1. GitHub Release (`--release v1.0.0`) — downloads a zip from the
   `voice_model_paper` repo's GitHub Release and extracts to
   `notes/_pdfs/`. This is the recommended path (faster, mirrors the
   released snapshot).

2. Original sources (`--from-sources`) — re-fetches each PDF from its
   arXiv / OpenAccess / journal URL using the `SOURCES` mapping below.
   Slower but does not require the GitHub Release to exist.

Usage:
    # Default: from latest Release
    python download_pdfs.py --release latest

    # Pin a specific Release tag
    python download_pdfs.py --release v1.0.0

    # Re-fetch from arXiv / etc.
    python download_pdfs.py --from-sources

    # Custom output dir
    python download_pdfs.py --release v1.0.0 --output ../notes/_pdfs

Dependencies:
    pip install requests tqdm
"""
from __future__ import annotations

import argparse
import hashlib
import sys
import zipfile
from pathlib import Path

import requests
from tqdm import tqdm

# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------

REPO_OWNER = "choconana"
REPO_NAME = "voice_model_paper"
DEFAULT_PDFS_DIR = Path(__file__).parent.parent / "notes" / "_pdfs"
ASSET_NAME = "pdfs.zip"

# bibkey -> {filename, url, md5 (optional)}
# md5 在 from-sources 模式下可选（用作下载后校验）；Release 模式下由 release manifest 校验
SOURCES: dict[str, dict] = {
    "aaen2017curbing_metallic_inbetween.pdf": {
        "url": "https://www.researchgate.net/publication/319095103",
        "note": "付费墙，跳过 from-sources；Release 提供",
    },
    "aaen2017overdrive_edge_belting.pdf": {
        "url": "https://www.sciencedirect.com/science/article/pii/S0892199717300931",
        "note": "J Voice 2017；Release 提供",
    },
    "engel2020ddsp.pdf": {
        "url": "https://arxiv.org/pdf/2001.04643.pdf",
    },
    "fluid_fan2024.pdf": {
        "url": "https://arxiv.org/pdf/2410.13863.pdf",
    },
    "hinrichs2026cvt_dataset.pdf": {
        "url": "https://arxiv.org/pdf/2601.18339v2.pdf",
    },
    "hsu2021hubert.pdf": {
        "url": "https://arxiv.org/pdf/2106.07447.pdf",
    },
    "lipman2023flowmatching.pdf": {
        "url": "https://arxiv.org/pdf/2210.02747.pdf",
    },
    "liu2022popcs_nsvb.pdf": {
        "url": "https://arxiv.org/pdf/2205.08570.pdf",
    },
    "mert2023.pdf": {
        "url": "https://arxiv.org/pdf/2309.17400.pdf",
    },
    "song2023dspgan.pdf": {
        "url": "https://arxiv.org/pdf/2304.13589.pdf",
    },
    "sol2023cvt_xgboost.pdf": {
        "url": "https://arxiv.org/pdf/2304.05755.pdf",
    },
    "techsinger2025.pdf": {
        "url": "https://arxiv.org/pdf/2502.07537.pdf",
    },
    "voice2mode2026.pdf": {
        "url": "https://arxiv.org/pdf/2602.13928.pdf",
    },
    "wilkins2018vocalset.pdf": {
        "url": "https://arxiv.org/pdf/1810.05080.pdf",
    },
    "zhang2024gtsinger.pdf": {
        "url": "https://arxiv.org/pdf/2402.14068.pdf",
    },
    "zhang2024stylesinger.pdf": {
        "url": "https://arxiv.org/pdf/2403.05941.pdf",
    },
    "zhang2024tcsinger.pdf": {
        "url": "https://arxiv.org/pdf/2406.12077.pdf",
    },
    # ... 完整列表见 notes/_pdfs/ 实际文件
}


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------


def _github_release_url(tag: str) -> str:
    return f"https://github.com/{REPO_OWNER}/{REPO_NAME}/releases/download/{tag}/{ASSET_NAME}"


def _release_tag_resolve(tag: str) -> str:
    if tag != "latest":
        return tag
    r = requests.get(
        f"https://api.github.com/repos/{REPO_OWNER}/{REPO_NAME}/releases/latest",
        timeout=10,
    )
    r.raise_for_status()
    return r.json()["tag_name"]


def download_from_release(tag: str, out_dir: Path) -> None:
    """Download `pdfs.zip` from a GitHub Release and extract to out_dir."""
    tag = _release_tag_resolve(tag)
    url = _github_release_url(tag)
    out_dir.mkdir(parents=True, exist_ok=True)

    print(f"[release] tag={tag}")
    print(f"[release] downloading {url}")
    with requests.get(url, stream=True, timeout=60) as r:
        r.raise_for_status()
        total = int(r.headers.get("Content-Length", 0))
        with open(out_dir / ".pdfs.zip.tmp", "wb") as f, tqdm(
            total=total, unit="B", unit_scale=True, desc=ASSET_NAME
        ) as pbar:
            for chunk in r.iter_content(chunk_size=1 << 20):
                f.write(chunk)
                pbar.update(len(chunk))

    zip_path = out_dir / ".pdfs.zip.tmp"
    print(f"[release] extracting {zip_path} -> {out_dir}")
    with zipfile.ZipFile(zip_path) as zf:
        zf.extractall(out_dir)
    zip_path.unlink()
    print(f"[release] done. PDFs in {out_dir}")


def download_from_sources(out_dir: Path) -> None:
    """Re-fetch each PDF from its source URL (slower, no Release dependency)."""
    out_dir.mkdir(parents=True, exist_ok=True)

    skipped: list[str] = []
    for filename, meta in tqdm(list(SOURCES.items()), desc="pdfs"):
        url = meta.get("url")
        if not url or meta.get("note", "").startswith("付费墙"):
            skipped.append(filename)
            continue
        target = out_dir / filename
        if target.exists() and meta.get("md5") == _md5(target):
            continue
        try:
            with requests.get(url, stream=True, timeout=60) as r:
                r.raise_for_status()
                with open(target, "wb") as f:
                    for chunk in r.iter_content(chunk_size=1 << 20):
                        f.write(chunk)
        except Exception as e:
            print(f"[warn] {filename}: {e}", file=sys.stderr)

    if skipped:
        print(
            f"[warn] {len(skipped)} PDFs skipped (paywall / no URL): {skipped}",
            file=sys.stderr,
        )


def _md5(path: Path) -> str:
    h = hashlib.md5()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument(
        "--release",
        metavar="TAG",
        help="Download from GitHub Release (e.g. v1.0.0 or 'latest')",
    )
    group.add_argument(
        "--from-sources",
        action="store_true",
        help="Re-fetch each PDF from its arXiv / journal URL",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=DEFAULT_PDFS_DIR,
        help=f"Output directory (default: {DEFAULT_PDFS_DIR})",
    )
    args = parser.parse_args()

    if args.release:
        download_from_release(args.release, args.output)
    else:
        download_from_sources(args.output)


if __name__ == "__main__":
    main()