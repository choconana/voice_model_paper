"""
mineru_parse.py
================
Helpers for calling the minerU FastAPI service (192.168.8.248:8000) to
convert PDF/image files into structured markdown.

Endpoints (from /openapi.json):
  POST /file_parse          -- sync, return JSON or zip
  POST /tasks               -- async submit
  GET  /tasks/{id}          -- status
  GET  /tasks/{id}/result   -- result

For our case (< 10 MB PDFs, English CVT literature), the sync endpoint
is the simplest. We always request return_md=True, formula/table enabled,
backend=pipeline (the most general, hallucination-free, and well-tested
on scientific PDFs).

Usage:
    from mineru_parse import parse_pdf
    text = parse_pdf("path/to.pdf", backend="pipeline", lang_list=["en"])
"""
from __future__ import annotations
import io
import json
import time
from pathlib import Path
from typing import Iterable

import requests

MINERU_BASE = "http://192.168.8.248:8000"
DEFAULT_BACKEND = "pipeline"     # the safest/slowest, best for academic
DEFAULT_LANG = ["en"]            # all our papers are English
TIMEOUT_SYNC = 600               # 10 min for sync
TIMEOUT_POLL = 30


def health_check() -> dict:
    r = requests.get(f"{MINERU_BASE}/health", timeout=10)
    r.raise_for_status()
    return r.json()


def parse_pdf_sync(
    pdf_path: str | Path,
    *,
    backend: str = DEFAULT_BACKEND,
    lang_list: list[str] | None = None,
    parse_method: str = "auto",
    formula_enable: bool = True,
    table_enable: bool = True,
    return_md: bool = True,
    return_middle_json: bool = False,
    return_content_list: bool = False,
    start_page_id: int = 0,
    end_page_id: int = 99999,
    timeout: int = TIMEOUT_SYNC,
) -> dict:
    """Synchronously parse a single PDF. Returns the parsed JSON dict.

    NB: For minerU v3.0.7 deployments that haven't installed the language
    packs, lang_list is the killer — sending any value (including the
    OpenAPI docs value 'en') returns 409 'Language [..] not supported'.
    Default is to OMIT lang_list entirely; the pipeline backend will
    auto-detect.
    """
    p = Path(pdf_path)
    if not p.exists():
        raise FileNotFoundError(p)
    with open(p, "rb") as f:
        files = [("files", (p.name, f, "application/pdf"))]
        data = {
            "backend": backend,
            "parse_method": parse_method,
            "formula_enable": str(formula_enable).lower(),
            "table_enable": str(table_enable).lower(),
            "return_md": str(return_md).lower(),
            "return_middle_json": str(return_middle_json).lower(),
            "return_content_list": str(return_content_list).lower(),
            "start_page_id": str(start_page_id),
            "end_page_id": str(end_page_id),
        }
        if lang_list is not None:
            data["lang_list"] = json.dumps(lang_list)
        r = requests.post(
            f"{MINERU_BASE}/file_parse",
            files=files, data=data, timeout=timeout,
        )
    r.raise_for_status()
    return r.json()


def submit_task(
    pdf_path: str | Path,
    *,
    backend: str = DEFAULT_BACKEND,
    lang_list: list[str] | None = None,
    **kwargs,
) -> str:
    """Submit async task, return task_id."""
    lang_list = lang_list or DEFAULT_LANG
    p = Path(pdf_path)
    with open(p, "rb") as f:
        files = [("files", (p.name, f, "application/pdf"))]
        data = {
            "backend": backend,
            "lang_list": json.dumps(lang_list),
            **{k: str(v).lower() if isinstance(v, bool) else str(v) for k, v in kwargs.items()},
        }
        r = requests.post(
            f"{MINERU_BASE}/tasks",
            files=files, data=data, timeout=60,
        )
    r.raise_for_status()
    return r.json()["task_id"]


def get_task_status(task_id: str) -> dict:
    r = requests.get(f"{MINERU_BASE}/tasks/{task_id}", timeout=TIMEOUT_POLL)
    r.raise_for_status()
    return r.json()


def get_task_result(task_id: str) -> dict:
    r = requests.get(f"{MINERU_BASE}/tasks/{task_id}/result", timeout=TIMEOUT_POLL)
    r.raise_for_status()
    return r.json()


def wait_for_task(task_id: str, poll: int = 5, max_wait: int = 1800) -> dict:
    """Poll task status until done; return result dict."""
    t0 = time.time()
    while time.time() - t0 < max_wait:
        s = get_task_status(task_id)
        state = s.get("state") or s.get("status") or s.get("task_state")
        if state in ("done", "success", "completed", "finished"):
            return get_task_result(task_id)
        if state in ("failed", "error"):
            raise RuntimeError(f"task {task_id} failed: {s}")
        time.sleep(poll)
    raise TimeoutError(f"task {task_id} did not finish in {max_wait}s")


def extract_md(parsed: dict) -> str:
    """Get markdown text from a parse result, robust to several schemas.

    For minerU v3.0.7 the actual shape is:
        {"results": {"<filename>": {"md_content": "..."}, ...}, ...}
    """
    if not isinstance(parsed, dict):
        return ""
    # minerU v3 schema: results[filename].md_content
    results = parsed.get("results") or {}
    if isinstance(results, dict):
        # first file's md_content
        for fn, body in results.items():
            if isinstance(body, dict):
                for k in ("md_content", "md", "markdown"):
                    if k in body and isinstance(body[k], str):
                        return body[k]
    # legacy schemas (older minerU or other)
    for k in ("md", "markdown", "md_content"):
        if k in parsed and isinstance(parsed[k], str):
            return parsed[k]
    res = parsed.get("result") or {}
    if isinstance(res, dict):
        for k in ("md", "markdown", "md_content"):
            if k in res and isinstance(res[k], str):
                return res[k]
    if isinstance(res, list) and res:
        for item in res:
            if isinstance(item, dict):
                for k in ("md", "markdown", "md_content"):
                    if k in item and isinstance(item[k], str):
                        return item[k]
    return ""


# ---------------------------------------------------------------------------
# CLI batch
# ---------------------------------------------------------------------------
def batch_parse(
    pdf_paths: Iterable[str | Path],
    out_dir: str | Path,
    *,
    backend: str = DEFAULT_BACKEND,
    lang_list: list[str] | None = None,
    overwrite: bool = False,
    verbose: bool = True,
) -> list[Path]:
    """Parse a batch of PDFs and write <stem>.md to out_dir."""
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    written = []
    for p in pdf_paths:
        p = Path(p)
        out = out_dir / (p.stem + ".md")
        if out.exists() and not overwrite:
            if verbose:
                print(f"  [skip] {p.name} -> {out.name} (exists)")
            written.append(out)
            continue
        if verbose:
            print(f"  [parse] {p.name}  (size={p.stat().st_size/1024:.0f} KB)")
        t0 = time.time()
        try:
            parsed = parse_pdf_sync(p, backend=backend, lang_list=lang_list)
        except Exception as e:
            print(f"  [FAIL] {p.name}: {e}")
            continue
        md = extract_md(parsed)
        if not md:
            print(f"  [WARN] {p.name}: empty markdown, raw keys={list(parsed.keys())[:8]}")
            # save raw JSON for debugging
            (out_dir / (p.stem + ".raw.json")).write_text(
                json.dumps(parsed, ensure_ascii=False, indent=1), encoding="utf-8"
            )
            continue
        out.write_text(md, encoding="utf-8")
        dt = time.time() - t0
        if verbose:
            print(f"  [ok]   {p.name} -> {out.name}  ({len(md)} chars, {dt:.1f}s)")
        written.append(out)
    return written


if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        print("usage: python mineru_parse.py <pdf_or_dir> [<out_dir>]")
        sys.exit(1)
    src = Path(sys.argv[1])
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("notes/_md")
    if src.is_dir():
        pdfs = sorted(src.glob("*.pdf"))
    else:
        pdfs = [src]
    print(f"backend=health: {health_check()}")
    print(f"batch: {len(pdfs)} PDFs -> {out}")
    batch_parse(pdfs, out, verbose=True)
