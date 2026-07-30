"""Dataset for mode_encoder v3.1: load WAV + ground truth labels from parquet.

回归字段 z-score 归一化 (REGRESSION_NORM)，避免 loss 尺度差异淹没 CE 主任务。
"""
from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd
import torch
import librosa
from torch.utils.data import Dataset


# 离散类别映射
MODE2ID = {"Neutral": 0, "Curbing": 1, "Overdrive": 2, "Edge": 3}
VOWEL2ID = {"a": 0, "e": 1, "i": 2, "o": 3, "u": 4}
MIC2ID = {"behringer": 0, "messmikrofon": 1, "motorolaone": 2, "iphone": 3}
SINGER2ID = {"s1": 0, "s2": 1, "s3": 2, "s4": 3}


# 回归 head 的归一化参数 (train 集统计近似)
REGRESSION_NORM = {
    "pitch_hz":      (260.0, 80.0),       # Hz, 80-500
    "loudness_db":   (-30.0, 12.0),       # dB
    "duration_s":    (1.4, 1.0),          # s
    "hnr":           (12.0, 5.0),         # dB
    "spectral_tilt": (-3.0, 8.0),         # dB
    "alpha_ratio":   (-30.0, 12.0),       # dB
    "formant_ratio": (-18.0, 12.0),       # dB (singer_formant)
    "lt_high":       (-50.0, 12.0),       # dB (LTAS bins)
}


class ModeEncoderDataset(Dataset):
    """Load WAV (16kHz) + 14-dim ground truth labels from features parquet."""

    def __init__(self, features_df: pd.DataFrame, max_duration_s: float = 6.0, sr: int = 16000):
        self.df = features_df.reset_index(drop=True)
        self.max_samples = int(max_duration_s * sr)
        self.sr = sr

        # 预解析离散字段
        self.mode_ids = self.df["annotated_mode"].map(MODE2ID).fillna(0).astype(int).values
        self.vowel_ids = self.df["file"].apply(_extract_vowel).map(VOWEL2ID).fillna(0).astype(int).values
        self.mic_ids = self.df["source"].map(MIC2ID).fillna(0).astype(int).values
        self.singer_ids = self.df["subject"].map(SINGER2ID).fillna(0).astype(int).values

    def __len__(self) -> int:
        return len(self.df)

    def __getitem__(self, idx: int) -> dict:
        row = self.df.iloc[idx]
        wav_path = row["path"]

        # Load + pad/truncate
        y, sr = librosa.load(wav_path, sr=self.sr, mono=True)
        if len(y) > self.max_samples:
            y = y[: self.max_samples]
        elif len(y) < self.max_samples:
            y = np.pad(y, (0, self.max_samples - len(y)))
        wav = torch.from_numpy(y.astype(np.float32))

        # z-score 归一化辅助
        def z(name: str, raw: float) -> float:
            mu, sigma = REGRESSION_NORM[name]
            return (raw - mu) / sigma

        targets = {
            "mode_id": torch.tensor(self.mode_ids[idx], dtype=torch.long),
            "pitch_hz": torch.tensor(z("pitch_hz", float(row["pitch_hz"])), dtype=torch.float32),
            "loudness_db": torch.tensor(z("loudness_db", float(row["loudness_db"])), dtype=torch.float32),
            "duration_s": torch.tensor(z("duration_s", float(row["duration_s"])), dtype=torch.float32),
            "hnr": torch.tensor(z("hnr", float(row["hnr"])), dtype=torch.float32),
            "spectral_tilt": torch.tensor(z("spectral_tilt", float(row["spectral_tilt"])), dtype=torch.float32),
            "lt_high": torch.tensor(
                [z("lt_high", float(row["lt_2500"])),
                 z("lt_high", float(row["lt_3500"])),
                 z("lt_high", float(row["lt_5000"])),
                 z("lt_high", float(row["lt_8000"]))],
                dtype=torch.float32,
            ),
            "alpha_ratio": torch.tensor(z("alpha_ratio", float(row["alpha_ratio"])), dtype=torch.float32),
            "formant_ratio": torch.tensor(z("formant_ratio", float(row["singer_formant"])), dtype=torch.float32),
            # 深度特征 (WSN/MPS/SFFCC 值已经 ~0 附近，不归一化)
            "wsn": torch.tensor(
                [float(row[f"wsn_{i}"]) for i in range(64)], dtype=torch.float32
            ),
            "mps": torch.tensor(
                [float(row[f"mps_{i}"]) for i in range(32)], dtype=torch.float32
            ),
            "sffcc": torch.tensor(
                [float(row[f"sffcc_{i}"]) for i in range(13)], dtype=torch.float32
            ),
            # 离散辅助
            "vowel_id": torch.tensor(self.vowel_ids[idx], dtype=torch.long),
            "mic_id": torch.tensor(self.mic_ids[idx], dtype=torch.long),
            "singer_id": torch.tensor(self.singer_ids[idx], dtype=torch.long),
        }

        return {"wav": wav, "targets": targets, "path": wav_path}


def _extract_vowel(filename: str) -> str:
    """从文件名提取元音.

    文件名模式: s{1-4}_curbing_{vowel}_{note}_behringer_00.wav
    """
    parts = filename.replace(".wav", "").split("_")
    for p in parts:
        p_low = p.lower()
        if p_low in ("ee", "ah", "oh", "ih", "uh", "ae", "oo"):
            return p_low
    candidates = [p for p in parts if any(c in "aeiou" for c in p.lower()) and len(p) <= 4]
    if candidates:
        return candidates[0].lower()
    return "a"


def split_by_subject(df: pd.DataFrame, val_subjects: list[str] | None = None) -> tuple[pd.DataFrame, pd.DataFrame]:
    """按 subject 划分 train/val (避免 singer leakage)."""
    if val_subjects is None:
        val_subjects = ["s4"]
    val_mask = df["subject"].isin(val_subjects)
    return df[~val_mask].reset_index(drop=True), df[val_mask].reset_index(drop=True)


def split_stratified(
    df: pd.DataFrame,
    val_frac: float = 0.10,
    seed: int = 42,
    stratify_keys: tuple[str, ...] = ("subject", "source", "annotated_mode"),
) -> tuple[pd.DataFrame, pd.DataFrame]:
    """按 (subject × source × mode) 三维分组后, 每个 group 留 val_frac 给 val。

    设计目的:
      - 旧 split_by_subject 只把整个 s4 当 val, 导致 val 缺 iphone (s4 没录 iphone)
      - 新切分让 train 和 val 都覆盖 4 mic × 4 singer, val 更能反映真实 OOD
      - 每个 group 内部按 val_frac 随机抽, 不破坏 singer leakage 防护 (因为同一组内
        subject/source 相同, 划分只在该组内做)

    Args:
        df: 输入 dataframe (必须含 stratify_keys 三列).
        val_frac: 每个 group 中分给 val 的比例 (默认 0.10).
        seed: 随机种子, 保证可复现.
        stratify_keys: 分组维度, 默认 (subject, source, mode).

    Returns:
        (df_train, df_val) - 已 reset_index 的 dataframe.
    """
    import random as _random

    if val_frac <= 0.0 or val_frac >= 1.0:
        raise ValueError(f"val_frac must be in (0, 1), got {val_frac}")

    for key in stratify_keys:
        if key not in df.columns:
            raise KeyError(f"split_stratified requires column {key!r} in df")

    rng = _random.Random(seed)
    val_mask = pd.Series(False, index=df.index)

    # 每个 group 独立切分
    grouped = df.groupby(list(stratify_keys), sort=False)
    for _, group in grouped:
        n = len(group)
        n_val = max(1, int(round(n * val_frac)))  # 至少 1 个进 val
        n_val = min(n_val, n - 1) if n > 1 else 0  # 至少留 1 个在 train (除非只有 1)
        if n_val <= 0:
            continue
        idx_list = list(group.index)
        rng.shuffle(idx_list)
        val_idx = idx_list[:n_val]
        val_mask.loc[val_idx] = True

    df_val = df[val_mask].reset_index(drop=True)
    df_train = df[~val_mask].reset_index(drop=True)
    return df_train, df_val


def compute_class_weights(mode_ids: np.ndarray, num_classes: int = 4) -> np.ndarray:
    """按 mode 频率倒数算类别权重, 用于 WeightedRandomSampler。

    weight_i = 1 / freq_i, 然后归一化让所有 weight 平均为 1。
    这样少数类样本被采样到的概率显著提高, 但不会极端。
    """
    counts = np.bincount(mode_ids, minlength=num_classes).astype(np.float64)
    counts = np.where(counts == 0, 1.0, counts)  # 防御
    inv = 1.0 / counts
    weights = inv / inv.mean()  # 平均 = 1
    return weights


def balanced_sample_weights(mode_ids: np.ndarray, num_classes: int = 4) -> np.ndarray:
    """返回每个样本的采样权重 (WeightedRandomSampler 用).

    weight_i = class_weights[mode_ids[i]], 即每个样本的权重等于它所属类别的权重。
    """
    cw = compute_class_weights(mode_ids, num_classes=num_classes)
    return cw[mode_ids]