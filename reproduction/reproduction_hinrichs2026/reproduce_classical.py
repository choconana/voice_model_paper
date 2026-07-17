"""Reproduce the paper's 40-MFCC classical-classifier baselines.

The paper does not disclose the MFCC frame settings, exact normalization
operators, split seeds, or library versions. Those choices are made explicit
here and recorded with the output so that this is a transparent reimplementation.
"""

from __future__ import annotations

import argparse
import functools
import json
import math
import platform
from collections import defaultdict
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
import scipy
import sklearn
import soundfile as sf
from scipy.fft import dct
from scipy.signal import resample_poly
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import balanced_accuracy_score, confusion_matrix
from sklearn.neighbors import KNeighborsClassifier
from sklearn.svm import SVC
from tqdm import tqdm


LABELS = ["Neutral", "Curbing", "Overdrive", "Edge"]
PAPER_RESULTS = {
    "annotated": {
        "XGBoost": 78.2,
        "Random Forest": 75.7,
        "KNN-1": 74.8,
        "KNN-3": 75.2,
        "KNN-5": 76.1,
        "KNN-7": 76.7,
        "SVM (Poly.)": 53.7,
        "SVM (RBF)": 69.6,
        "SVM (Lin.)": 50.2,
    },
    "nominal": {
        "XGBoost": 92.8,
        "Random Forest": 89.9,
        "KNN-1": 88.2,
        "KNN-3": 87.4,
        "KNN-5": 86.2,
        "KNN-7": 87.0,
        "SVM (Poly.)": 64.1,
        "SVM (RBF)": 78.2,
        "SVM (Lin.)": 57.7,
    },
}


def normalize_audio(y: np.ndarray) -> np.ndarray:
    """DC removal, peak normalization, then unit-energy normalization."""
    y = y.astype(np.float32, copy=False)
    y = y - np.mean(y)
    peak = np.max(np.abs(y))
    if peak > 0:
        y = y / peak
    energy = np.sqrt(np.sum(np.square(y), dtype=np.float64))
    if energy > 0:
        y = y / energy
    return y


@functools.lru_cache(maxsize=8)
def mel_filterbank(sample_rate: int, n_fft: int, n_mels: int) -> np.ndarray:
    def hz_to_mel(frequency: np.ndarray | float) -> np.ndarray:
        return 2595.0 * np.log10(1.0 + np.asarray(frequency) / 700.0)

    def mel_to_hz(mel: np.ndarray) -> np.ndarray:
        return 700.0 * (np.power(10.0, mel / 2595.0) - 1.0)

    mel_points = np.linspace(hz_to_mel(0.0), hz_to_mel(sample_rate / 2), n_mels + 2)
    bins = np.floor((n_fft + 1) * mel_to_hz(mel_points) / sample_rate).astype(int)
    bins = np.clip(bins, 0, n_fft // 2)
    filters = np.zeros((n_mels, n_fft // 2 + 1), dtype=np.float32)
    for index in range(n_mels):
        left, center, right = bins[index : index + 3]
        if center > left:
            filters[index, left:center] = (np.arange(left, center) - left) / (center - left)
        if right > center:
            filters[index, center:right] = (right - np.arange(center, right)) / (right - center)
    return filters


def calculate_mfcc(y: np.ndarray, sample_rate: int) -> np.ndarray:
    n_fft, win_length, hop_length, n_mels = 512, 400, 160, 128
    if len(y) < win_length:
        y = np.pad(y, (0, win_length - len(y)))
    frame_count = 1 + (len(y) - win_length) // hop_length
    shape = (frame_count, win_length)
    strides = (y.strides[0] * hop_length, y.strides[0])
    frames = np.lib.stride_tricks.as_strided(y, shape=shape, strides=strides).copy()
    frames *= np.hanning(win_length).astype(np.float32)
    spectrum = np.fft.rfft(frames, n=n_fft, axis=1)
    power = (np.abs(spectrum) ** 2) / n_fft
    mel_energy = power @ mel_filterbank(sample_rate, n_fft, n_mels).T
    log_mel = np.log(np.maximum(mel_energy, np.finfo(np.float32).eps))
    coefficients = dct(log_mel, type=2, axis=1, norm="ortho")[:, :40]
    return np.mean(coefficients, axis=0).astype(np.float32)


def extract_one(path: str, sample_rate: int) -> np.ndarray:
    y, original_rate = sf.read(path, dtype="float32", always_2d=False)
    if y.ndim == 2:
        y = np.mean(y, axis=1)
    if original_rate != sample_rate:
        divisor = math.gcd(int(original_rate), sample_rate)
        y = resample_poly(y, sample_rate // divisor, int(original_rate) // divisor)
    y = normalize_audio(y)
    return calculate_mfcc(y, sample_rate)


def load_or_extract_features(
    manifest: pd.DataFrame, cache: Path, sample_rate: int, jobs: int, chunk_size: int
) -> np.ndarray:
    paths = manifest["path"].astype(str).tolist()
    cache.parent.mkdir(parents=True, exist_ok=True)
    paths_file = cache.with_suffix(cache.suffix + ".paths.txt")
    state_file = cache.with_suffix(cache.suffix + ".state.json")
    path_text = "\n".join(paths)

    if cache.exists():
        if not paths_file.exists() or paths_file.read_text(encoding="utf-8") != path_text:
            raise RuntimeError("Feature cache paths do not match the manifest; delete cache sidecars.")
        X = np.lib.format.open_memmap(cache, mode="r+", dtype=np.float32, shape=(len(paths), 40))
        completed = json.loads(state_file.read_text(encoding="utf-8"))["completed"] if state_file.exists() else 0
    else:
        X = np.lib.format.open_memmap(cache, mode="w+", dtype=np.float32, shape=(len(paths), 40))
        paths_file.write_text(path_text, encoding="utf-8")
        completed = 0

    if completed >= len(paths):
        print(f"Using completed feature cache: {cache}")
        return np.asarray(X)

    print(f"Extracting features from row {completed}/{len(paths)}")
    progress = tqdm(total=len(paths), initial=completed, desc="MFCC extraction")
    for start in range(completed, len(paths), chunk_size):
        end = min(start + chunk_size, len(paths))
        features = joblib.Parallel(n_jobs=jobs, prefer="threads")(
            joblib.delayed(extract_one)(path, sample_rate) for path in paths[start:end]
        )
        X[start:end] = np.vstack(features)
        X.flush()
        state_file.write_text(json.dumps({"completed": end}), encoding="utf-8")
        progress.update(end - start)
    progress.close()
    return np.asarray(X)


def make_group_splits(
    frame: pd.DataFrame, label_column: str, seeds: list[int], test_fraction: float
) -> list[tuple[np.ndarray, np.ndarray]]:
    """Stratify at production level, keeping all microphones in one partition."""
    group_rows = frame.drop_duplicates("production_id")[["production_id", label_column]]
    splits = []
    for seed in seeds:
        rng = np.random.default_rng(seed)
        test_groups: set[str] = set()
        for _label, part in group_rows.groupby(label_column):
            groups = part["production_id"].to_numpy(copy=True)
            rng.shuffle(groups)
            count = max(1, int(round(len(groups) * test_fraction)))
            test_groups.update(groups[:count].tolist())
        is_test = frame["production_id"].isin(test_groups).to_numpy()
        splits.append((np.flatnonzero(~is_test), np.flatnonzero(is_test)))
    return splits


def classifiers(seed: int, jobs: int) -> dict[str, object]:
    import xgboost

    return {
        "XGBoost": xgboost.XGBClassifier(
            n_estimators=100,
            max_depth=6,
            learning_rate=0.3,
            subsample=1.0,
            colsample_bytree=1.0,
            objective="multi:softprob",
            eval_metric="mlogloss",
            random_state=seed,
            n_jobs=jobs,
        ),
        "Random Forest": RandomForestClassifier(max_depth=30, random_state=seed, n_jobs=jobs),
        "KNN-1": KNeighborsClassifier(n_neighbors=1, n_jobs=jobs),
        "KNN-3": KNeighborsClassifier(n_neighbors=3, n_jobs=jobs),
        "KNN-5": KNeighborsClassifier(n_neighbors=5, n_jobs=jobs),
        "KNN-7": KNeighborsClassifier(n_neighbors=7, n_jobs=jobs),
        "SVM (Poly.)": SVC(kernel="poly"),
        "SVM (RBF)": SVC(kernel="rbf"),
        "SVM (Lin.)": SVC(kernel="linear"),
    }


def evaluate(
    X: np.ndarray,
    frame: pd.DataFrame,
    target: str,
    seeds: list[int],
    jobs: int,
) -> tuple[list[dict[str, object]], dict[str, list[list[int]]]]:
    label_column = f"{target}_mode"
    label_to_int = {name: index for index, name in enumerate(LABELS)}
    valid = frame[label_column].isin(LABELS).to_numpy()
    target_frame = frame.loc[valid].reset_index(drop=True)
    target_X = X[valid]
    y = target_frame[label_column].map(label_to_int).to_numpy()
    splits = make_group_splits(target_frame, label_column, seeds, test_fraction=0.1)
    fold_scores: dict[str, list[float]] = defaultdict(list)
    all_true: dict[str, list[np.ndarray]] = defaultdict(list)
    all_pred: dict[str, list[np.ndarray]] = defaultdict(list)

    for fold, (train_index, test_index) in enumerate(splits):
        print(f"{target}: fold {fold + 1}/{len(splits)} train={len(train_index)} test={len(test_index)}")
        for name, model in classifiers(seeds[fold], jobs).items():
            model.fit(target_X[train_index], y[train_index])
            prediction = model.predict(target_X[test_index])
            score = balanced_accuracy_score(y[test_index], prediction) * 100
            fold_scores[name].append(float(score))
            all_true[name].append(y[test_index])
            all_pred[name].append(prediction)
            print(f"  {name:15s} {score:6.2f}%")

    rows = []
    matrices = {}
    for name, scores in fold_scores.items():
        true = np.concatenate(all_true[name])
        pred = np.concatenate(all_pred[name])
        aggregate = balanced_accuracy_score(true, pred) * 100
        matrices[name] = confusion_matrix(true, pred, labels=range(len(LABELS))).tolist()
        paper = PAPER_RESULTS[target][name]
        rows.append(
            {
                "target": target,
                "classifier": name,
                "paper_balanced_accuracy_pct": paper,
                "reproduced_aggregate_balanced_accuracy_pct": float(aggregate),
                "difference_pp": float(aggregate - paper),
                "fold_mean_pct": float(np.mean(scores)),
                "fold_std_pct": float(np.std(scores, ddof=1)),
                "fold_scores_pct": json.dumps([round(value, 4) for value in scores]),
            }
        )
    return rows, matrices


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--manifest", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--feature-cache", type=Path)
    parser.add_argument("--sample-rate", type=int, default=16000)
    parser.add_argument("--jobs", type=int, default=4)
    parser.add_argument("--chunk-size", type=int, default=256)
    parser.add_argument("--seeds", default="13,29,47,71,101")
    parser.add_argument("--targets", default="annotated,nominal")
    args = parser.parse_args()

    args.output_dir.mkdir(parents=True, exist_ok=True)
    cache = args.feature_cache or (args.output_dir / "mfcc40_features.npy")
    frame = pd.read_csv(args.manifest)
    X = load_or_extract_features(frame, cache, args.sample_rate, args.jobs, args.chunk_size)
    seeds = [int(value) for value in args.seeds.split(",")]

    results = []
    confusion_matrices = {}
    for target in args.targets.split(","):
        target_rows, matrices = evaluate(X, frame, target.strip(), seeds, args.jobs)
        results.extend(target_rows)
        confusion_matrices[target.strip()] = matrices

    result_frame = pd.DataFrame(results).sort_values(["target", "classifier"])
    result_frame.to_csv(args.output_dir / "comparison.csv", index=False)
    import xgboost

    metadata = {
        "python": platform.python_version(),
        "platform": platform.platform(),
        "numpy": np.__version__,
        "pandas": pd.__version__,
        "scipy": scipy.__version__,
        "scikit_learn": sklearn.__version__,
        "xgboost": xgboost.__version__,
        "sample_rate": args.sample_rate,
        "mfcc": {
            "n_mfcc": 40,
            "n_fft": 512,
            "win_length": 400,
            "hop_length": 160,
            "n_mels": 128,
            "aggregation": "temporal mean",
        },
        "normalization": "DC removal -> peak normalization -> unit L2 energy",
        "split": "five seeded, class-stratified 90/10 splits at production_id level",
        "seeds": seeds,
        "samples": len(frame),
        "unique_productions": int(frame["production_id"].nunique()),
        "confusion_label_order": LABELS,
        "confusion_matrices": confusion_matrices,
    }
    (args.output_dir / "run_metadata.json").write_text(
        json.dumps(metadata, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    print(result_frame.to_string(index=False))


if __name__ == "__main__":
    main()
