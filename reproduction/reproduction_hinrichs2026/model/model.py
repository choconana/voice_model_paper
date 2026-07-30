"""mode_encoder v3.1: HuBERT-7 backbone + 14-head multi-output predictor.

Backbone: HuBERT-base (768-dim)
Heads:
  - 主任务 (1):   head_mode_class (4-class CE, 35%)
  - 商业核心 (4): pitch / loudness / hnr / alpha (MSE, 8-10%)
  - 中等 (2):     spectral_tilt / lt_high (MSE, 5%)
  - 辅助 (5):     wsn / mps / sffcc / formant_ratio / duration (MSE, 2-3%)
  - 离散辅助 (3): vowel / mic / singer (CE, 1-3%)
"""
from __future__ import annotations

import torch
import torch.nn as nn
from transformers import HubertModel


class ModeEncoder(nn.Module):
    """HuBERT-base + 14 head 多输出预测器 (1 主 + 11 回归 + 3 离散)."""

    def __init__(self, hubert_name: str = "facebook/hubert-base-ls960"):
        super().__init__()
        self.hubert = HubertModel.from_pretrained(hubert_name)
        d = 768  # HuBERT-base hidden size

        # === 主任务 (35%) ===
        self.head_mode_class = nn.Linear(d, 4)            # 4-mode CE

        # === 商业核心 (×4 × 8-10%) ===
        self.head_pitch = nn.Linear(d, 1)
        self.head_loudness = nn.Linear(d, 1)
        self.head_hnr = nn.Linear(d, 1)
        self.head_alpha = nn.Linear(d, 1)

        # === 中等 (×2 × 5%) ===
        self.head_spectral_tilt = nn.Linear(d, 1)
        self.head_lt_high = nn.Linear(d, 4)               # 4 bins

        # === 辅助 (×5 × 2-3%) ===
        self.head_wsn = nn.Linear(d, 64)
        self.head_mps = nn.Linear(d, 32)
        self.head_sffcc = nn.Linear(d, 13)
        self.head_formant_ratio = nn.Linear(d, 1)
        self.head_duration = nn.Linear(d, 1)

        # === 离散辅助 (×3 × 1-3%) ===
        # vowel_ipa 词汇表：a, e, i, o, u (从文件名解析的 5 元音)
        self.head_vowel = nn.Linear(d, 5)
        # mic: behringer, messmikrofon, motorolaone, iphone
        self.head_mic = nn.Linear(d, 4)
        # singer: s1, s2, s3, s4
        self.head_singer = nn.Linear(d, 4)

    def forward(self, input_values: torch.Tensor, attention_mask: torch.Tensor | None = None) -> dict:
        """Forward: (B, T_wav) → dict of 14 head outputs.

        Returns dict with all logits/predictions; loss is computed externally.
        """
        out = self.hubert(input_values=input_values, attention_mask=attention_mask)
        # mean-pool over time (B, d=768)
        if attention_mask is not None:
            mask = attention_mask.unsqueeze(-1).float()
            h = (out.last_hidden_state * mask).sum(dim=1) / mask.sum(dim=1).clamp(min=1)
        else:
            h = out.last_hidden_state.mean(dim=1)

        return {
            # 主
            "mode_logits": self.head_mode_class(h),
            # 商业核心
            "pitch_pred": self.head_pitch(h).squeeze(-1),
            "loudness_pred": self.head_loudness(h).squeeze(-1),
            "hnr_pred": self.head_hnr(h).squeeze(-1),
            "alpha_pred": self.head_alpha(h).squeeze(-1),
            # 中等
            "spectral_tilt_pred": self.head_spectral_tilt(h).squeeze(-1),
            "lt_high_pred": self.head_lt_high(h),
            # 辅助
            "wsn_pred": self.head_wsn(h),
            "mps_pred": self.head_mps(h),
            "sffcc_pred": self.head_sffcc(h),
            "formant_ratio_pred": self.head_formant_ratio(h).squeeze(-1),
            "duration_pred": self.head_duration(h).squeeze(-1),
            # 离散辅助
            "vowel_logits": self.head_vowel(h),
            "mic_logits": self.head_mic(h),
            "singer_logits": self.head_singer(h),
        }


# v3.1 默认商业优先权重: 35% 主 + 4×商业核心 + 2×中等 + 5×辅助 + 3×离散 = 100%
DEFAULT_LOSS_WEIGHTS: dict[str, float] = {
    "mode": 0.35,
    "pitch": 0.10,
    "loudness": 0.10,
    "hnr": 0.08,
    "alpha": 0.08,
    "spectral_tilt": 0.05,
    "lt_high": 0.05,
    "wsn": 0.03,
    "mps": 0.03,
    "sffcc": 0.03,
    "formant_ratio": 0.03,
    "duration": 0.02,
    "vowel": 0.03,
    "mic": 0.01,
    "singer": 0.01,
}

# 全部 head 名（与 losses 字典 key 对应）
ALL_HEAD_NAMES: list[str] = list(DEFAULT_LOSS_WEIGHTS.keys())


def build_loss_weights(
    mode_weight: float = 0.35,
    disabled_heads: list[str] | None = None,
    base_weights: dict[str, float] | None = None,
) -> dict[str, float]:
    """构造一个 sum=1.0 的 loss 权重字典。

    Args:
        mode_weight: 想要分配给 mode 主任务的权重。
        disabled_heads: 需要禁用（权重置 0）的 head 名列表。
        base_weights: 自定义基线权重表，默认使用 ``DEFAULT_LOSS_WEIGHTS``。

    Returns:
        一个 key 覆盖 ``ALL_HEAD_NAMES`` 的权重字典，sum=1.0。
    """
    base = dict(base_weights or DEFAULT_LOSS_WEIGHTS)
    disabled = set(disabled_heads or [])

    # 1. 禁用 head 权重置 0
    for h in disabled:
        base[h] = 0.0

    # 2. mode 强制为 mode_weight
    base["mode"] = mode_weight

    # 3. 其余 head 在剩余 (1 - mode_weight) 区间内按 base 比例分配
    residual_budget = max(0.0, 1.0 - mode_weight)
    other_keys = [k for k in ALL_HEAD_NAMES if k != "mode" and k not in disabled]
    other_total = sum(max(0.0, base[k]) for k in other_keys)

    weights: dict[str, float] = {}
    if mode_weight >= 1.0 or residual_budget == 0.0 or other_total == 0.0:
        for k in ALL_HEAD_NAMES:
            weights[k] = mode_weight if k == "mode" else 0.0
    else:
        scale = residual_budget / other_total
        for k in ALL_HEAD_NAMES:
            if k == "mode":
                weights[k] = mode_weight
            elif k in disabled:
                weights[k] = 0.0
            else:
                weights[k] = max(0.0, base[k]) * scale

    # 4. 浮点误差保护
    s = sum(weights.values())
    if s > 0 and abs(s - 1.0) > 1e-6:
        for k in weights:
            weights[k] = weights[k] / s
    return weights


class CVTTrainingLoss(nn.Module):
    """多任务 CVT 训练损失。

    通过 ``loss_weights`` 字典配置各 head 的权重；未列出的 head 视为 0（不参与训练）。
    """

    def __init__(self, loss_weights: dict[str, float] | None = None):
        super().__init__()
        self.ce_mode = nn.CrossEntropyLoss()
        self.mse = nn.MSELoss()
        self.ce_vowel = nn.CrossEntropyLoss()
        self.ce_mic = nn.CrossEntropyLoss()
        self.ce_singer = nn.CrossEntropyLoss()
        self.loss_weights: dict[str, float] = dict(loss_weights or DEFAULT_LOSS_WEIGHTS)

    def set_weights(self, loss_weights: dict[str, float]) -> None:
        """热更新损失权重。"""
        self.loss_weights = dict(loss_weights)

    def forward(self, outs: dict, targets: dict) -> tuple[torch.Tensor, dict]:
        """Return (loss, dict of per-head losses for logging)."""
        losses: dict[str, torch.Tensor] = {}

        # === 主任务 ===
        losses["mode"] = self.ce_mode(outs["mode_logits"], targets["mode_id"])

        # === 商业核心 (×4) ===
        losses["pitch"] = self.mse(outs["pitch_pred"], targets["pitch_hz"])
        losses["loudness"] = self.mse(outs["loudness_pred"], targets["loudness_db"])
        losses["hnr"] = self.mse(outs["hnr_pred"], targets["hnr"])
        losses["alpha"] = self.mse(outs["alpha_pred"], targets["alpha_ratio"])

        # === 中等 (×2) ===
        losses["spectral_tilt"] = self.mse(outs["spectral_tilt_pred"], targets["spectral_tilt"])
        losses["lt_high"] = self.mse(outs["lt_high_pred"], targets["lt_high"])

        # === 辅助 (×5) ===
        losses["wsn"] = self.mse(outs["wsn_pred"], targets["wsn"])
        losses["mps"] = self.mse(outs["mps_pred"], targets["mps"])
        losses["sffcc"] = self.mse(outs["sffcc_pred"], targets["sffcc"])
        losses["formant_ratio"] = self.mse(outs["formant_ratio_pred"], targets["formant_ratio"])
        losses["duration"] = self.mse(outs["duration_pred"], targets["duration_s"])

        # === 离散辅助 (×3) ===
        losses["vowel"] = self.ce_vowel(outs["vowel_logits"], targets["vowel_id"])
        losses["mic"] = self.ce_mic(outs["mic_logits"], targets["mic_id"])
        losses["singer"] = self.ce_singer(outs["singer_logits"], targets["singer_id"])

        # === 加权求和 ===
        total = torch.zeros((), device=outs["mode_logits"].device)
        for name, w in self.loss_weights.items():
            if w == 0.0:
                continue
            total = total + float(w) * losses[name]
        return total, losses