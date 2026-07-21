"""Conceptual reimplementation of the paper's scratch ResNet18 baseline.

Reported by the paper:
  * 128-bin log-Mel spectrogram input
  * ResNet18 adapted from RGB to one input channel and four output classes
  * waveform loudness normalization followed by energy normalization
  * SGD, initial learning rate 5e-5, batch size 128
  * learning-rate factor 0.8 after three epochs without training-loss improvement
  * five leakage-safe 90/10 splits, evaluated with balanced accuracy

The paper does not report sample rate, STFT settings, fixed input duration,
epoch count, SGD momentum/weight decay, loss weighting, or seeds. The choices
below are explicit implementation assumptions, not claims about author code.
"""

from __future__ import annotations

import argparse
import functools
import json
import math
import os
import platform
import random
import shutil
import time
from collections import defaultdict
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
import scipy
import soundfile as sf
import torch
import torch.nn as nn
import torchvision
from scipy.signal import resample_poly
from sklearn.metrics import balanced_accuracy_score, confusion_matrix
from torch.utils.data import DataLoader, Dataset
from torchvision.models import ResNet18_Weights, resnet18
from tqdm import tqdm


LABELS = ["Neutral", "Curbing", "Overdrive", "Edge"]
PAPER_ANNOTATED_RESNET18 = 81.3


def seed_everything(seed: int, deterministic: bool) -> None:
    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)
    torch.cuda.manual_seed_all(seed)
    if torch.backends.cudnn.is_available():
        torch.backends.cudnn.benchmark = not deterministic
        torch.backends.cudnn.deterministic = deterministic


def normalize_audio(y: np.ndarray) -> np.ndarray:
    y = y.astype(np.float32, copy=False)
    y = y - np.mean(y)
    peak = float(np.max(np.abs(y)))
    if peak > 0:
        y = y / peak
    energy = float(np.sqrt(np.sum(np.square(y), dtype=np.float64)))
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


def crop_or_pad(y: np.ndarray, target_length: int) -> np.ndarray:
    if len(y) > target_length:
        start = (len(y) - target_length) // 2
        return y[start : start + target_length]
    if len(y) < target_length:
        difference = target_length - len(y)
        return np.pad(y, (difference // 2, difference - difference // 2))
    return y


def calculate_logmel(y: np.ndarray, sample_rate: int, duration: float) -> np.ndarray:
    win_length = int(round(0.025 * sample_rate))
    hop_length = int(round(0.010 * sample_rate))
    n_fft = 1 << (win_length - 1).bit_length()
    n_mels = 128
    y = crop_or_pad(y, int(round(sample_rate * duration)))
    y = np.pad(y, (n_fft // 2, n_fft // 2), mode="reflect")
    frame_count = 1 + (len(y) - win_length) // hop_length
    shape = (frame_count, win_length)
    strides = (y.strides[0] * hop_length, y.strides[0])
    frames = np.lib.stride_tricks.as_strided(y, shape=shape, strides=strides).copy()
    frames *= np.hanning(win_length).astype(np.float32)
    spectrum = np.fft.rfft(frames, n=n_fft, axis=1)
    power = (np.abs(spectrum) ** 2) / n_fft
    mel_energy = power @ mel_filterbank(sample_rate, n_fft, n_mels).T
    logmel = 10.0 * np.log10(np.maximum(mel_energy, np.finfo(np.float32).eps))
    logmel -= np.max(logmel)
    logmel = np.clip(logmel, -80.0, 0.0) / 80.0
    return logmel.T.astype(np.float16)


def extract_one(path: str, sample_rate: int, duration: float) -> np.ndarray:
    y, original_rate = sf.read(path, dtype="float32", always_2d=False)
    if y.ndim == 2:
        y = np.mean(y, axis=1)
    if original_rate != sample_rate:
        divisor = math.gcd(int(original_rate), sample_rate)
        y = resample_poly(y, sample_rate // divisor, int(original_rate) // divisor)
    return calculate_logmel(normalize_audio(y), sample_rate, duration)


def load_or_extract_logmels(
    frame: pd.DataFrame,
    cache: Path,
    sample_rate: int,
    duration: float,
    jobs: int,
    chunk_size: int,
) -> np.ndarray:
    paths = frame["path"].astype(str).tolist()
    win_length = int(round(0.025 * sample_rate))
    hop_length = int(round(0.010 * sample_rate))
    n_fft = 1 << (win_length - 1).bit_length()
    frames = 1 + (int(round(sample_rate * duration)) + n_fft - win_length) // hop_length
    shape = (len(paths), 1, 128, frames)
    cache.parent.mkdir(parents=True, exist_ok=True)
    signature_file = cache.with_suffix(cache.suffix + ".signature.json")
    state_file = cache.with_suffix(cache.suffix + ".state.json")
    signature = {
        "paths": paths,
        "sample_rate": sample_rate,
        "duration": duration,
        "shape": shape,
        "stft": {"n_fft": n_fft, "win_length": win_length, "hop_length": hop_length},
        "normalization": "DC -> peak -> unit L2; log-Mel ref=max, top_db=80, divided by 80",
    }
    signature_text = json.dumps(signature, ensure_ascii=False)

    if cache.exists():
        if not signature_file.exists() or signature_file.read_text(encoding="utf-8") != signature_text:
            raise RuntimeError("Log-Mel cache signature mismatch; choose a new cache path.")
        features = np.lib.format.open_memmap(cache, mode="r+", dtype=np.float16, shape=shape)
        completed = json.loads(state_file.read_text(encoding="utf-8"))["completed"] if state_file.exists() else 0
    else:
        features = np.lib.format.open_memmap(cache, mode="w+", dtype=np.float16, shape=shape)
        signature_file.write_text(signature_text, encoding="utf-8")
        completed = 0

    if completed >= len(paths):
        print(f"Using completed log-Mel cache: {cache}", flush=True)
        return features

    progress = tqdm(total=len(paths), initial=completed, desc="log-Mel extraction")
    for start in range(completed, len(paths), chunk_size):
        end = min(start + chunk_size, len(paths))
        chunk = joblib.Parallel(n_jobs=jobs, prefer="threads")(
            joblib.delayed(extract_one)(path, sample_rate, duration) for path in paths[start:end]
        )
        features[start:end, 0] = np.stack(chunk)
        features.flush()
        state_file.write_text(json.dumps({"completed": end}), encoding="utf-8")
        progress.update(end - start)
    progress.close()
    return features


def make_group_splits(
    frame: pd.DataFrame,
    seeds: list[int],
    test_fraction: float = 0.1,
    strategy: str = "stratified",
) -> list[tuple[np.ndarray, np.ndarray]]:
    groups = frame.drop_duplicates("production_id")[["production_id", "annotated_mode"]]
    splits = []
    for seed in seeds:
        rng = np.random.default_rng(seed)
        test_groups: set[str] = set()
        if strategy == "stratified":
            for _label, part in groups.groupby("annotated_mode"):
                values = part["production_id"].to_numpy(copy=True)
                rng.shuffle(values)
                test_groups.update(
                    values[: max(1, int(round(len(values) * test_fraction)))].tolist()
                )
        elif strategy == "random":
            values = groups["production_id"].to_numpy(copy=True)
            rng.shuffle(values)
            count = max(1, int(round(len(values) * test_fraction)))
            test_groups.update(values[:count].tolist())
        else:
            raise ValueError(f"Unsupported split strategy: {strategy}")
        test_mask = frame["production_id"].isin(test_groups).to_numpy()
        splits.append((np.flatnonzero(~test_mask), np.flatnonzero(test_mask)))
    return splits


class LogMelDataset(Dataset):
    def __init__(
        self,
        features: np.ndarray,
        labels: np.ndarray,
        indices: np.ndarray,
        feature_indices: np.ndarray,
    ):
        self.features = features
        self.labels = labels
        self.indices = indices
        self.feature_indices = feature_indices

    def __len__(self) -> int:
        return len(self.indices)

    def __getitem__(self, item: int) -> tuple[torch.Tensor, torch.Tensor]:
        index = int(self.indices[item])
        feature_index = int(self.feature_indices[index])
        feature = torch.from_numpy(np.asarray(self.features[feature_index]))
        return feature, torch.tensor(self.labels[index], dtype=torch.long)


def build_model(pretrained: bool) -> nn.Module:
    weights = ResNet18_Weights.IMAGENET1K_V1 if pretrained else None
    model = resnet18(weights=weights)
    old = model.conv1
    model.conv1 = nn.Conv2d(
        1,
        old.out_channels,
        kernel_size=old.kernel_size,
        stride=old.stride,
        padding=old.padding,
        bias=False,
    )
    if pretrained:
        with torch.no_grad():
            model.conv1.weight.copy_(old.weight.mean(dim=1, keepdim=True))
    model.fc = nn.Linear(model.fc.in_features, len(LABELS))
    return model


@torch.inference_mode()
def predict(model: nn.Module, loader: DataLoader, device: torch.device) -> tuple[np.ndarray, np.ndarray]:
    model.eval()
    true, predicted = [], []
    for inputs, targets in loader:
        inputs = inputs.to(device, non_blocking=True).contiguous(memory_format=torch.channels_last)
        with torch.amp.autocast("cuda", enabled=device.type == "cuda"):
            logits = model(inputs)
        true.append(targets.numpy())
        predicted.append(logits.argmax(dim=1).cpu().numpy())
    return np.concatenate(true), np.concatenate(predicted)


def train_fold(
    fold: int,
    seed: int,
    features: np.ndarray,
    feature_indices: np.ndarray,
    labels: np.ndarray,
    production_ids: np.ndarray,
    sources: np.ndarray,
    train_indices: np.ndarray,
    test_indices: np.ndarray,
    args: argparse.Namespace,
    device: torch.device,
) -> dict[str, object]:
    seed_everything(seed, args.deterministic)
    train_loader = DataLoader(
        LogMelDataset(features, labels, train_indices, feature_indices),
        batch_size=args.batch_size,
        shuffle=True,
        num_workers=args.workers,
        pin_memory=args.pin_memory and device.type == "cuda",
        drop_last=False,
    )
    test_loader = DataLoader(
        LogMelDataset(features, labels, test_indices, feature_indices),
        batch_size=args.batch_size,
        shuffle=False,
        num_workers=args.workers,
        pin_memory=args.pin_memory and device.type == "cuda",
    )
    model = build_model(args.pretrained).to(device).to(memory_format=torch.channels_last)
    criterion = nn.CrossEntropyLoss()
    optimizer = torch.optim.SGD(
        model.parameters(),
        lr=args.learning_rate,
        momentum=args.momentum,
        weight_decay=args.weight_decay,
    )
    scheduler = torch.optim.lr_scheduler.ReduceLROnPlateau(
        optimizer, mode="min", factor=0.8, patience=3
    )
    scaler = torch.amp.GradScaler("cuda", enabled=device.type == "cuda")
    model_kind = "pretrained" if args.pretrained else "scratch"
    run_tag = args.run_tag or f"{model_kind}_sr{args.sample_rate}_{args.duration:.1f}s"
    checkpoint = args.output_dir / f"resnet18_{run_tag}_fold{fold + 1}.pt"
    history = []
    start_epoch = 0
    if args.resume and checkpoint.exists():
        try:
            payload = torch.load(checkpoint, map_location=device, weights_only=False)
            model.load_state_dict(payload["model"])
            if "optimizer" in payload:
                optimizer.load_state_dict(payload["optimizer"])
                scheduler.load_state_dict(payload["scheduler"])
                scaler.load_state_dict(payload["scaler"])
            else:
                print(
                    f"fold {fold + 1}: lightweight checkpoint; optimizer restarts at configured LR",
                    flush=True,
                )
            history = payload["history"]
            start_epoch = payload["epoch"] + 1
            print(f"fold {fold + 1}: resume at epoch {start_epoch + 1}", flush=True)
        except (RuntimeError, EOFError, OSError) as error:
            corrupt = checkpoint.with_name(
                f"{checkpoint.stem}.corrupt-{time.strftime('%Y%m%d-%H%M%S')}{checkpoint.suffix}"
            )
            shutil.move(checkpoint, corrupt)
            print(
                f"fold {fold + 1}: corrupt checkpoint moved to {corrupt.name}; "
                f"restarting fold ({error})",
                flush=True,
            )

    for epoch in range(start_epoch, args.epochs):
        model.train()
        total_loss = 0.0
        total_correct = 0
        total_examples = 0
        started = time.perf_counter()
        for inputs, targets in train_loader:
            inputs = inputs.to(device, non_blocking=True).contiguous(memory_format=torch.channels_last)
            targets = targets.to(device, non_blocking=True)
            optimizer.zero_grad(set_to_none=True)
            with torch.amp.autocast("cuda", enabled=device.type == "cuda"):
                logits = model(inputs)
                loss = criterion(logits, targets)
            scaler.scale(loss).backward()
            scaler.step(optimizer)
            scaler.update()
            total_loss += float(loss.detach()) * len(targets)
            total_correct += int((logits.argmax(dim=1) == targets).sum())
            total_examples += len(targets)
        train_loss = total_loss / total_examples
        train_accuracy = total_correct / total_examples
        scheduler.step(train_loss)
        row = {
            "epoch": epoch + 1,
            "train_loss": train_loss,
            "train_accuracy": train_accuracy,
            "learning_rate": optimizer.param_groups[0]["lr"],
            "seconds": time.perf_counter() - started,
        }
        history.append(row)
        if (epoch + 1) % args.checkpoint_every == 0 or (epoch + 1) == args.epochs:
            checkpoint_payload = {
                "epoch": epoch,
                "model": {key: value.detach().cpu() for key, value in model.state_dict().items()},
                "optimizer": optimizer.state_dict(),
                "scheduler": scheduler.state_dict(),
                "scaler": scaler.state_dict(),
                "rng_python": random.getstate(),
                "rng_numpy": np.random.get_state(),
                "rng_torch": torch.get_rng_state(),
                "rng_cuda": torch.cuda.get_rng_state_all() if device.type == "cuda" else None,
                "history": history,
                "seed": seed,
                "assumptions": vars(args),
                "lightweight": False,
            }
            temporary_checkpoint = checkpoint.with_suffix(checkpoint.suffix + ".tmp")
            torch.save(checkpoint_payload, temporary_checkpoint)
            os.replace(temporary_checkpoint, checkpoint)
            del checkpoint_payload
        print(
            f"fold {fold + 1}/{args.folds} epoch {epoch + 1}/{args.epochs} "
            f"loss={train_loss:.4f} train_acc={train_accuracy * 100:.2f}% "
            f"lr={optimizer.param_groups[0]['lr']:.2e} time={row['seconds']:.1f}s",
            flush=True,
        )

    true, predicted = predict(model, test_loader, device)
    score = balanced_accuracy_score(true, predicted) * 100
    matrix = confusion_matrix(true, predicted, labels=range(len(LABELS)))
    print(f"fold {fold + 1}: test balanced accuracy={score:.2f}%", flush=True)

    test_productions = production_ids[test_indices]
    test_sources = sources[test_indices]
    predictions_path = args.output_dir / f"resnet18_{run_tag}_fold{fold + 1}_predictions.csv"
    pd.DataFrame(
        {
            "index": test_indices,
            "production_id": test_productions,
            "source": test_sources,
            "true_label": [LABELS[index] for index in true.tolist()],
            "predicted_label": [LABELS[index] for index in predicted.tolist()],
            "predicted_index": predicted.tolist(),
        }
    ).to_csv(predictions_path, index=False)

    return {
        "fold": fold + 1,
        "seed": seed,
        "train_samples": len(train_indices),
        "test_samples": len(test_indices),
        "balanced_accuracy_pct": float(score),
        "confusion_matrix": matrix.tolist(),
        "history": history,
        "predictions_path": str(predictions_path.relative_to(args.output_dir)),
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--manifest", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--logmel-cache", type=Path)
    parser.add_argument("--sample-rate", type=int, default=44100)
    parser.add_argument("--duration", type=float, default=2.0)
    parser.add_argument("--jobs", type=int, default=8)
    parser.add_argument("--chunk-size", type=int, default=256)
    parser.add_argument("--batch-size", type=int, default=128)
    parser.add_argument("--workers", type=int, default=0)
    parser.add_argument("--checkpoint-every", type=int, default=5)
    parser.add_argument("--pin-memory", action=argparse.BooleanOptionalAction, default=False)
    parser.add_argument("--epochs", type=int, default=50)
    parser.add_argument("--folds", type=int, default=5)
    parser.add_argument("--seeds", default="13,29,47,71,101")
    parser.add_argument("--learning-rate", type=float, default=5e-5)
    parser.add_argument("--momentum", type=float, default=0.9)
    parser.add_argument("--weight-decay", type=float, default=1e-4)
    parser.add_argument("--pretrained", action="store_true")
    parser.add_argument("--resume", action=argparse.BooleanOptionalAction, default=True)
    parser.add_argument("--deterministic", action="store_true")
    parser.add_argument("--split-strategy", choices=("stratified", "random"), default="stratified")
    parser.add_argument("--run-tag", default=None)
    parser.add_argument("--seed-source", default="preregistered-2026-07-20")
    args = parser.parse_args()

    args.output_dir.mkdir(parents=True, exist_ok=True)
    cache = args.logmel_cache or (args.output_dir / f"logmel128_{args.sample_rate}_{args.duration:.1f}s.npy")
    raw_frame = pd.read_csv(args.manifest)
    valid = raw_frame["annotated_mode"].isin(LABELS).to_numpy()
    frame = raw_frame.loc[valid].reset_index(drop=True)
    all_features = load_or_extract_logmels(
        raw_frame, cache, args.sample_rate, args.duration, args.jobs, args.chunk_size
    )
    features = all_features
    feature_indices = np.flatnonzero(valid)
    label_to_int = {label: index for index, label in enumerate(LABELS)}
    labels = frame["annotated_mode"].map(label_to_int).to_numpy(dtype=np.int64)
    seeds = [int(value) for value in args.seeds.split(",")][: args.folds]
    splits = make_group_splits(frame, seeds, strategy=args.split_strategy)
    for train_indices, test_indices in splits:
        train_groups = set(frame.iloc[train_indices]["production_id"])
        test_groups = set(frame.iloc[test_indices]["production_id"])
        if train_groups & test_groups:
            raise RuntimeError("production_id leakage detected")
    if len(set(seeds)) != len(seeds):
        raise RuntimeError(f"Duplicate seeds in pre-registered list: {seeds}")

    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    if device.type == "cuda":
        if args.deterministic:
            torch.backends.cudnn.benchmark = False
        else:
            torch.backends.cudnn.benchmark = True
    print(
        f"device={device} gpu={torch.cuda.get_device_name(0) if device.type == 'cuda' else None} "
        f"cache={features.shape} valid_features={len(feature_indices)} folds={args.folds} "
        f"seeds={seeds} split_strategy={args.split_strategy} deterministic={args.deterministic}",
        flush=True,
    )

    fold_results = []
    model_kind = "pretrained" if args.pretrained else "scratch"
    run_tag = args.run_tag or f"{model_kind}_sr{args.sample_rate}_{args.duration:.1f}s"
    args.run_tag = run_tag
    production_ids = frame["production_id"].to_numpy()
    sources = frame["source"].to_numpy()
    for fold, ((train_indices, test_indices), seed) in enumerate(zip(splits, seeds)):
        fold_results.append(
            train_fold(
                fold,
                seed,
                features,
                feature_indices,
                labels,
                production_ids,
                sources,
                train_indices,
                test_indices,
                args,
                device,
            )
        )
        partial = {"folds": fold_results}
        (args.output_dir / f"resnet18_{run_tag}_results.partial.json").write_text(
            json.dumps(partial, indent=2, ensure_ascii=False), encoding="utf-8"
        )

    matrices = np.sum([np.asarray(row["confusion_matrix"]) for row in fold_results], axis=0)
    recalls = np.diag(matrices) / np.maximum(matrices.sum(axis=1), 1)
    aggregate = float(np.mean(recalls) * 100)
    scores = [row["balanced_accuracy_pct"] for row in fold_results]
    result = {
        "paper_balanced_accuracy_pct": PAPER_ANNOTATED_RESNET18,
        "reproduced_aggregate_balanced_accuracy_pct": aggregate,
        "difference_pp": aggregate - PAPER_ANNOTATED_RESNET18,
        "fold_mean_pct": float(np.mean(scores)),
        "fold_std_pct": float(np.std(scores, ddof=1)) if len(scores) > 1 else None,
        "fold_scores_pct": scores,
        "aggregate_confusion_matrix": matrices.tolist(),
        "label_order": LABELS,
        "reported_settings": {
            "input": "128-bin log-Mel",
            "model": "single-channel ResNet18, four outputs, random initialization",
            "optimizer": "SGD",
            "initial_lr": 5e-5,
            "scheduler": "factor 0.8 after three epochs without training-loss improvement",
            "batch_size": 128,
            "split": "90/10, production-group leakage prevention, five repetitions",
        },
        "derived_assumptions": {
            "sample_rate": args.sample_rate,
            "duration_seconds": args.duration,
            "stft": (
                f"n_fft={1 << (int(round(0.025 * args.sample_rate)) - 1).bit_length()}, "
                f"win={int(round(0.025 * args.sample_rate))}, "
                f"hop={int(round(0.010 * args.sample_rate))}, Hann, 128 Mel bins"
            ),
            "log_scaling": "power dB relative to per-sample maximum, clipped to -80 dB, divided by 80",
            "crop": "center crop or symmetric zero pad",
            "epochs": args.epochs,
            "momentum": args.momentum,
            "weight_decay": args.weight_decay,
            "loss": "unweighted cross entropy",
            "model_selection": "final epoch; test set never used for checkpoint selection",
            "seeds": seeds,
        },
        "environment": {
            "python": platform.python_version(),
            "torch": torch.__version__,
            "torchvision": torchvision.__version__,
            "scipy": scipy.__version__,
            "gpu": torch.cuda.get_device_name(0) if device.type == "cuda" else None,
        },
        "folds": fold_results,
        "folds_metadata": {
            "seed_source": args.seed_source,
            "split_strategy": args.split_strategy,
            "seeds": seeds,
            "test_productions_per_fold": [len(set(frame.iloc[test_idx]["production_id"])) for _, test_idx in splits],
            "test_rows_per_fold": [len(test_idx) for _, test_idx in splits],
            "train_rows_per_fold": [len(train_idx) for train_idx, _ in splits],
        },
        "test_label_distribution_per_fold": [
            dict(sorted(pd.Series(frame.iloc[test_idx]["annotated_mode"]).value_counts().to_dict().items()))
            for _, test_idx in splits
        ],
    }
    output_json = args.output_dir / f"resnet18_{run_tag}_results.json"
    output_json.write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8")
    pd.DataFrame(
        [
            {
                "paper_balanced_accuracy_pct": PAPER_ANNOTATED_RESNET18,
                "reproduced_aggregate_balanced_accuracy_pct": aggregate,
                "difference_pp": aggregate - PAPER_ANNOTATED_RESNET18,
                "fold_mean_pct": result["fold_mean_pct"],
                "fold_std_pct": result["fold_std_pct"],
                **{f"fold_{index + 1}_pct": score for index, score in enumerate(scores)},
            }
        ]
    ).to_csv(args.output_dir / f"resnet18_{run_tag}_comparison.csv", index=False)
    print(json.dumps({key: result[key] for key in list(result)[:6]}, indent=2), flush=True)


if __name__ == "__main__":
    main()
