"""Download 3 PDF files for the conditioning-methods deep-reading batch."""
from __future__ import annotations
import hashlib
import os
import sys
import urllib.request

OUT_DIR = r"d:\projects\codes\voice_models\paper\notes\_pdfs"
os.makedirs(OUT_DIR, exist_ok=True)

# (filename, url)
TARGETS = [
    ("perez2018film.pdf", "https://arxiv.org/pdf/1707.03017"),
    ("houlsby2019adapter.pdf", "https://arxiv.org/pdf/1902.00751"),
    ("pasad2023layerwise.pdf", "https://arxiv.org/pdf/2211.03929"),
]

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36",
}


def sha1_of(path: str, chunk: int = 65536) -> tuple[str, int]:
    h = hashlib.sha1()
    size = 0
    with open(path, "rb") as f:
        while True:
            b = f.read(chunk)
            if not b:
                break
            h.update(b)
            size += len(b)
    return h.hexdigest(), size


def fetch(url: str, dst: str) -> None:
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=60) as r, open(dst, "wb") as f:
        while True:
            chunk = r.read(65536)
            if not chunk:
                break
            f.write(chunk)


for fname, url in TARGETS:
    dst = os.path.join(OUT_DIR, fname)
    try:
        fetch(url, dst)
        digest, size = sha1_of(dst)
        print(f"OK  {fname:40s} {size:>10d} bytes  sha1={digest}")
    except Exception as exc:  # noqa: BLE001
        print(f"FAIL {fname:40s} {type(exc).__name__}: {exc}", file=sys.stderr)
