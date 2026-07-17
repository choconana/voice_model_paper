"""Build a leakage-safe manifest for the Hinrichs et al. vocal-mode dataset."""

from __future__ import annotations

import argparse
import csv
from collections import Counter
from pathlib import Path

from openpyxl import load_workbook


def production_id(filename: str) -> str:
    """Remove the microphone/source token while retaining the take number."""
    stem = Path(filename).stem
    prefix, _source, repetition = stem.rsplit("_", 2)
    return f"{prefix}_{repetition}"


def nominal_mode(filename: str) -> str:
    return Path(filename).stem.split("_", 2)[1].title()


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--data-root", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    root = args.data_root.resolve()
    annotation_path = root / "Annotation_AllRaters.xlsx"
    workbook = load_workbook(annotation_path, read_only=True, data_only=True)
    sheet = workbook.active

    annotations: dict[str, str] = {}
    for filename, mode in sheet.iter_rows(min_row=2, values_only=True):
        if filename and mode:
            annotations[production_id(str(filename))] = str(mode).title()

    rows: list[dict[str, str]] = []
    unmatched: list[str] = []
    for wav_path in sorted(root.rglob("*.wav")):
        if "ExcludedSamples" in wav_path.parts:
            continue
        group = production_id(wav_path.name)
        if group not in annotations:
            unmatched.append(str(wav_path.relative_to(root)))
            continue
        rows.append(
            {
                "path": str(wav_path.resolve()),
                "file": wav_path.name,
                "production_id": group,
                "subject": wav_path.name.split("_", 1)[0],
                "source": wav_path.name.rsplit("_", 2)[1].lower(),
                "annotated_mode": annotations[group],
                "nominal_mode": nominal_mode(wav_path.name),
            }
        )

    args.output.parent.mkdir(parents=True, exist_ok=True)
    fields = [
        "path",
        "file",
        "production_id",
        "subject",
        "source",
        "annotated_mode",
        "nominal_mode",
    ]
    with args.output.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)

    print(f"manifest={args.output}")
    print(f"audio_files={len(rows)} unique_productions={len({r['production_id'] for r in rows})}")
    print(f"annotated={dict(sorted(Counter(r['annotated_mode'] for r in rows).items()))}")
    print(f"nominal={dict(sorted(Counter(r['nominal_mode'] for r in rows).items()))}")
    print(f"sources={dict(sorted(Counter(r['source'] for r in rows).items()))}")
    print(f"unmatched={len(unmatched)}")
    if unmatched:
        print("first_unmatched=" + unmatched[0])


if __name__ == "__main__":
    main()
