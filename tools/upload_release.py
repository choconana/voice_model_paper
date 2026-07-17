"""
upload_release.py
=================
Create (or update) a GitHub Release for `voice_model_paper` and attach
`pdfs.zip` so it can be downloaded by `tools/download_pdfs.py --release`.

Why a script instead of a one-liner?
  - we need to create the release (or reuse if exists)
  - upload the asset (multipart/form-data)
  - both steps require a GitHub Personal Access Token with `repo` scope

Usage:
    # Make sure pdfs.zip exists (run `tools/_zip_pdfs.py` first if not)
    ls pdfs.zip

    # Set your token (NEVER commit this)
    $env:GITHUB_TOKEN = "ghp_xxx..."

    python upload_release.py --tag v1.0.0
    python upload_release.py --tag v1.0.0 --asset pdfs.zip

Dependencies:
    pip install requests
"""
from __future__ import annotations

import argparse
import mimetypes
import os
import sys
from pathlib import Path

import requests

REPO_OWNER = "choconana"
REPO_NAME = "voice_model_paper"
DEFAULT_ASSET = Path(__file__).parent.parent / "pdfs.zip"


def _api_base() -> str:
    return f"https://api.github.com/repos/{REPO_OWNER}/{REPO_NAME}"


def _auth_headers() -> dict:
    token = os.environ.get("GITHUB_TOKEN")
    if not token:
        sys.exit(
            "GITHUB_TOKEN env var not set. "
            "Create a PAT at https://github.com/settings/tokens/new "
            "(scope: public_repo or repo for private repos) and "
            "`$env:GITHUB_TOKEN='ghp_xxx'`"
        )
    return {
        "Authorization": f"Bearer {token}",
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
    }


def ensure_release(tag: str, name: str, body: str) -> int:
    """Create release if missing, else return existing release id."""
    r = requests.get(f"{_api_base()}/releases/tags/{tag}", headers=_auth_headers())
    if r.status_code == 200:
        print(f"[release] tag {tag} already exists (id={r.json()['id']})")
        return r.json()["id"]
    if r.status_code != 404:
        r.raise_for_status()

    payload = {
        "tag_name": tag,
        "target_commitish": "main",
        "name": name,
        "body": body,
        "draft": False,
        "prerelease": False,
    }
    r = requests.post(f"{_api_base()}/releases", json=payload, headers=_auth_headers())
    r.raise_for_status()
    print(f"[release] created {tag} (id={r.json()['id']})")
    return r.json()["id"]


def upload_asset(release_id: int, asset_path: Path) -> None:
    url = f"{_api_base()}/releases/{release_id}/assets?name={asset_path.name}"
    mime, _ = mimetypes.guess_type(str(asset_path))
    mime = mime or "application/octet-stream"

    with open(asset_path, "rb") as f:
        r = requests.post(
            url,
            data=f.read(),
            headers={**_auth_headers(), "Content-Type": mime},
            params={"name": asset_path.name},
        )
    r.raise_for_status()
    print(f"[asset] uploaded {asset_path.name} ({asset_path.stat().st_size / 1e6:.1f} MB)")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tag", required=True, help="Release tag, e.g. v1.0.0")
    parser.add_argument("--name", default="PDF collection (~95 MB)", help="Release name")
    parser.add_argument(
        "--body",
        default="Pre-built PDF collection for `notes/_pdfs/`. "
        "Download via `python tools/download_pdfs.py --release latest`.",
        help="Release notes (markdown)",
    )
    parser.add_argument(
        "--asset",
        type=Path,
        default=DEFAULT_ASSET,
        help="Path to asset to upload (default: pdfs.zip at repo root)",
    )
    args = parser.parse_args()

    if not args.asset.exists():
        sys.exit(f"Asset not found: {args.asset}")

    release_id = ensure_release(args.tag, args.name, args.body)
    upload_asset(release_id, args.asset)
    print(
        f"\nDone. Users can now run:\n"
        f"  python tools/download_pdfs.py --release {args.tag}"
    )


if __name__ == "__main__":
    main()