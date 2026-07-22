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


class CVTTrainingLoss(nn.Module):
    """v3.1 商业优先权重: 35% 主 + 4×商业核心 + 2×中等 + 5×辅助 + 3×离散 = 100%."""

    def __init__(self):
        super().__init__()
        self.ce_mode = nn.CrossEntropyLoss()
        self.mse = nn.MSELoss()
        self.ce_vowel = nn.CrossEntropyLoss()
        self.ce_mic = nn.CrossEntropyLoss()
        self.ce_singer = nn.CrossEntropyLoss()

    def forward(self, outs: dict, targets: dict) -> tuple[torch.Tensor, dict]:
        """Return (loss, dict of per-head losses for logging)."""
        losses = {}

        # === 主任务 (35%) ===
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

        # === 加权求和 (v3.1 商业优先) ===
        total = (
            0.35 * losses["mode"]
            + 0.10 * losses["pitch"]
            + 0.10 * losses["loudness"]
            + 0.08 * losses["hnr"]
            + 0.08 * losses["alpha"]
            + 0.05 * losses["spectral_tilt"]
            + 0.05 * losses["lt_high"]
            + 0.03 * losses["wsn"]
            + 0.03 * losses["mps"]
            + 0.03 * losses["sffcc"]
            + 0.03 * losses["formant_ratio"]
            + 0.02 * losses["duration"]
            + 0.03 * losses["vowel"]
            + 0.01 * losses["mic"]
            + 0.01 * losses["singer"]
        )
        return total, losses