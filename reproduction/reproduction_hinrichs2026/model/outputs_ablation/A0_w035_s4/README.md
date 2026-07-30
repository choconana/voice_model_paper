---
# CVT 多任务声乐模式识别模型卡 (ModelScope)
# CVT Multi-task Vocal Mode Recognition Model Card
# 字段命名遵循 ModelScope 通用模型卡约定，license 字符串在 ModelScope 后台对应 CC-BY-NC-4.0 限制项。
license: CC-BY-NC-4.0
license_name: Creative Commons Attribution Non-Commercial 4.0 International
license_link: https://creativecommons.org/licenses/by-nc/4.0/deed.zh
tags:
  - audio
  - audio-classification
  - vocal-mode
  - cvt
  - hubert
  - multi-task
tasks:
  - audio-classification
task_categories:
  - audio-classification
frameworks:
  - pytorch
  - transformers
library_name: mode-encoder-v3-1
base_model: facebook/hubert-base-ls960
model_name: cvt_mode_encoder_035
chinese_name: CVT 声乐模式多任务识别模型
author: conana
---

# CVT 声乐模式多任务识别模型 (cvt_mode_encoder_035)

> 这是一个上传 ModelScope 用的模型卡，原始训练代码与复现报告在
> `paper/reproduction/reproduction_hinrichs2026/`，请优先阅读 `REPRODUCTION_REPORT_ZH.md`。
> This model card is prepared for ModelScope. For training details, see
> `paper/reproduction/reproduction_hinrichs2026/REPRODUCTION_REPORT_ZH.md`.

## 1. 一句话简介

基于 HuBERT-base 的 14 头多输出声乐模式识别模型，主任务为 **Complete Vocal Technique (CVT)**
四类声乐模式分类 (Neutral / Curbing / Overdrive / Edge)，同时预测 11 维声门/声道/频谱控制
参数与 3 维离散辅助 (元音 / 麦克风 / 歌手)。

## 2. 任务类型与适用场景

- 任务类型：语音 / 音频分类 (4 分类) + 连续控制参数回归。
- 适用场景：声乐教学辅助、CVT 模式反馈、智能设备端的歌声分析原型。
- 不适用场景：实时低延迟 (CPU 上每 6 s 窗口约 200–400 ms)、未见歌手直接部署、连读歌词分析。

## 3. 模型结构与权重

| 项目 | 数值 |
| --- | --- |
| 参数量 | 94,477,065 (≈ 94.5 M) |
| 主干 | HuBERT-base (768 维, facebook/hubert-base-ls960, Apache-2.0) |
| 头数 | 14 (1 主 + 11 回归 + 3 离散) |
| 主任务 head 权重 | 0.35 |
| 商业核心回归 head 权重 | pitch/loudness 0.10，hnr/alpha 0.08 |
| 中等回归 head 权重 | spectral_tilt/lt_high 0.05 |
| 辅助回归 head 权重 | wsn/mps/sffcc/formant_ratio 0.03，duration 0.02 |
| 离散辅助 head 权重 | vowel 0.03，mic 0.01，singer 0.01 |
| 输入采样率 | 16 kHz，单声道 |
| 窗口长度 | 6 s，超过则截断，< 1 s 则零填充 |
| 归一化 | 训练时 wav 内部 z-score 化；回归 head 用 `REGRESSION_NORM` 字典常数 |

> 注意：本模型上传的 `best.pt` 中只保存 `model_state_dict` 与训练元信息，
> **不包含** HuBERT 原始权重，运行时需要网络拉取 `facebook/hubert-base-ls960`
> (Apache-2.0)。第一次推理时会自动下载。

## 4. 训练数据

| 项 | 数值 |
| --- | --- |
| 数据集 | Hinrichs 2026 "A Dataset for Automatic Vocal Mode Classification" |
| 音频 | 13,335 条 WAV，由 3,752 次独立发声 × 最多 4 个麦克风同步采集 |
| 歌手 | 4 位 (s1, s2, s3, s4)，其中 3 位 CVT 经验职业歌手 |
| 内容 | 持续元音 / 琶音切片，覆盖完整音域，非完整歌曲 |
| 标签 | 三位 CVT 经验标注者合并后的主标签 (Undecidable 已被剔除) |
| 划分 | 验证集 = subject `s4` (按歌手划分避免泄漏) |
| 训练集大小 | 11,370 样本；验证集大小 | 1,965 样本 |
| 数据许可 | **CC BY-NC 4.0** (Zenodo record 14276415) |

## 5. 真实验证指标

下表为本次 `best.pt` 在验证集 (`s4`，1,965 样本) 上由训练脚本直接记录的结果，
**非论文 ResNet18 的 81.3%**。README 与模型卡中请使用这组数字。

| 指标 | 数值 |
| --- | --- |
| 主任务 accuracy (mode_acc) | **0.7746** |
| 主任务 balanced accuracy (4 类平均 recall) | **0.6158** |
| 主任务 macro-F1 | **0.6316** |
| 验证 val_loss (加权 14 头) | 0.4797 |
| 训练时主任务 accuracy (epoch 1) | 0.7580 |
| Best epoch | 1 / 20 |

混淆矩阵 (行=真值, 列=预测，类别顺序 Neutral/Curbing/Overdrive/Edge)：

```text
                Neutral  Curbing  Overdrive  Edge
Neutral         1010     29       19         4
Curbing          175     28       11         5
Overdrive         94      9      170        27
Edge              18      5       47        314
```

> 重要提示：模型在 Neutral 类严重过拟合 (1010/1062=95.1% recall)，
> 而 Curbing 仅 28/219=12.8% recall。建议在真实场景中先做类平衡或后处理，
> 而不是直接宣称 4 类能力。论文 ResNet18 报告的 81.3% balanced accuracy
> **不能** 用于说明本模型表现。

## 6. 重要保留 (Important Caveats)

1. **歌手覆盖有限**：训练仅含 4 位歌手，验证歌手 `s4` 已被排除在训练外，
   部署到新歌手时性能会下降，泛化上限不明。
2. **内容范围有限**：仅持续元音 / 琶音切片，未在真实旋律、歌词、起音 / 尾音上测试。
3. **辅助头有捷径风险**：离散辅助头 `singer` (4 分类) 与 `vowel` (5 分类) 可能
   让模型利用训练集歌手 / 元音分布捷径，需要在外部集上重新校准。
4. **训练-评估协议**：训练 20 epoch 中只有第 1 epoch 最优 (val_mode_acc 0.7746)；
   后续 19 epoch 主任务指标持续下降至 0.73 附近，呈现明显过拟合。
   如果需要更稳定的模型，应在更长训练 + 早期停止 / 正则化上继续消融。
5. **数据许可强约束**：原始音频为 CC BY-NC 4.0，**禁止任何商业用途**，
   本模型权重延续同一限制。

## 7. 加载与推理 (Python)

```python
# pip install torch transformers==5.13.0 librosa==0.9.1 numpy
import json, pathlib, numpy as np, torch, librosa
from transformers import HubertModel

REGRESSION_NORM = {
    "pitch_hz":      (260.0, 80.0),
    "loudness_db":   (-30.0, 12.0),
    "duration_s":    (1.4, 1.0),
    "hnr":           (12.0, 5.0),
    "spectral_tilt": (-3.0, 8.0),
    "alpha_ratio":   (-30.0, 12.0),
    "formant_ratio": (-18.0, 12.0),
    "lt_high":       (-50.0, 12.0),
}
MODE_NAMES = ["Neutral", "Curbing", "Overdrive", "Edge"]


class ModeEncoder(torch.nn.Module):
    """与训练脚本 model/model.py 完全一致，不做修改。"""

    def __init__(self, hubert_name: str = "facebook/hubert-base-ls960"):
        super().__init__()
        self.hubert = HubertModel.from_pretrained(hubert_name)
        d = 768
        self.head_mode_class = torch.nn.Linear(d, 4)
        self.head_pitch = torch.nn.Linear(d, 1)
        self.head_loudness = torch.nn.Linear(d, 1)
        self.head_hnr = torch.nn.Linear(d, 1)
        self.head_alpha = torch.nn.Linear(d, 1)
        self.head_spectral_tilt = torch.nn.Linear(d, 1)
        self.head_lt_high = torch.nn.Linear(d, 4)
        self.head_wsn = torch.nn.Linear(d, 64)
        self.head_mps = torch.nn.Linear(d, 32)
        self.head_sffcc = torch.nn.Linear(d, 13)
        self.head_formant_ratio = torch.nn.Linear(d, 1)
        self.head_duration = torch.nn.Linear(d, 1)
        self.head_vowel = torch.nn.Linear(d, 5)
        self.head_mic = torch.nn.Linear(d, 4)
        self.head_singer = torch.nn.Linear(d, 4)

    def forward(self, input_values, attention_mask=None):
        out = self.hubert(input_values=input_values, attention_mask=attention_mask)
        if attention_mask is not None:
            m = attention_mask.unsqueeze(-1).float()
            h = (out.last_hidden_state * m).sum(dim=1) / m.sum(dim=1).clamp(min=1)
        else:
            h = out.last_hidden_state.mean(dim=1)
        return {
            "mode_logits": self.head_mode_class(h),
            "pitch_pred": self.head_pitch(h).squeeze(-1),
            "loudness_pred": self.head_loudness(h).squeeze(-1),
            "hnr_pred": self.head_hnr(h).squeeze(-1),
            "alpha_pred": self.head_alpha(h).squeeze(-1),
            "spectral_tilt_pred": self.head_spectral_tilt(h).squeeze(-1),
            "lt_high_pred": self.head_lt_high(h),
            "formant_ratio_pred": self.head_formant_ratio(h).squeeze(-1),
            "duration_pred": self.head_duration(h).squeeze(-1),
            "vowel_logits": self.head_vowel(h),
            "mic_logits": self.head_mic(h),
            "singer_logits": self.head_singer(h),
        }


def denorm(name, z):
    mu, sigma = REGRESSION_NORM[name]
    return z * sigma + mu


def load_cvt_encoder(checkpoint_path: str | pathlib.Path,
                     device: str = "cpu") -> tuple[ModeEncoder, dict]:
    ckpt = torch.load(checkpoint_path, map_location="cpu", weights_only=False)
    model = ModeEncoder()
    model.load_state_dict(ckpt["model_state_dict"])
    model.eval().to(device)
    return model, ckpt


def infer(model: ModeEncoder, wav_path: str, sr: int = 16000,
          max_sec: float = 6.0, device: str = "cpu") -> dict:
    y, _ = librosa.load(wav_path, sr=sr, mono=True)
    if len(y) > max_sec * sr:
        y = y[: int(max_sec * sr)]
    elif len(y) < sr:
        y = np.pad(y, (0, sr - len(y)))
    wav_t = torch.from_numpy(y.astype(np.float32)).unsqueeze(0).to(device)
    with torch.no_grad():
        outs = model(wav_t)
    mode_id = int(outs["mode_logits"][0].argmax().cpu())
    return {
        "mode_name": MODE_NAMES[mode_id],
        "mode_id": mode_id,
        "pitch_hz": denorm("pitch_hz", float(outs["pitch_pred"][0].cpu())),
        "loudness_db": denorm("loudness_db", float(outs["loudness_pred"][0].cpu())),
        "hnr": denorm("hnr", float(outs["hnr_pred"][0].cpu())),
        "alpha_ratio": denorm("alpha_ratio", float(outs["alpha_pred"][0].cpu())),
        "duration_s": denorm("duration_s", float(outs["duration_pred"][0].cpu())),
    }


if __name__ == "__main__":
    model, ckpt = load_cvt_encoder("best.pt", device="cpu")
    print("loaded ckpt epoch =", ckpt.get("epoch"),
          "val_mode_acc =", ckpt.get("val_mode_acc"))
    print(infer(model, "sample.wav"))
```

## 8. 复现命令 (本地)

```bash
# 在仓库根目录
python paper/reproduction/reproduction_hinrichs2026/prepare_manifest.py \
  --data-root data/v3_zenodo_14276415 \
  --output paper/reproduction/reproduction_hinrichs2026/outputs/manifest.csv

python paper/reproduction/reproduction_hinrichs2026/model/train.py \
  --features paper/reproduction/reproduction_hinrichs2026/v3_1_features/outputs/features_hinrichs_v3_1.parquet \
  --output-dir paper/reproduction/reproduction_hinrichs2026/model/outputs_ablation/A0_w035_s4 \
  --epochs 20 --batch-size 8 --lr 3e-5 \
  --val-subjects s4 --mode-weight 0.35 --seed 42
```

## 9. License

- **本模型权重与代码**：**CC BY-NC 4.0**。允许在署名前提下进行非商用研究、教学、复现；
  任何商业用途需另行获得数据与代码作者的许可。
- **基座模型** `facebook/hubert-base-ls960`：**Apache License 2.0**。
- **训练数据** Hinrichs 2026 数据集：**CC BY-NC 4.0** (Zenodo 14276415)。

由于命令行 `-lic` 暂未提供 CC-BY-NC-4.0 选项 (目前只支持
Apache-2.0 / GPL / LGPL / AFL / ECL / MIT)，ModelScope 后台 License 字段请先
选择 **Apache License 2.0** 以通过创建，再在本 README 与模型详情中**显式声明**
本仓库实际遵循 CC BY-NC 4.0。

## 10. 引用

### 数据集

```bibtex
@inproceedings{VocalModeDataset,
  title  = {A Dataset for Automatic Vocal Mode Classification},
  author = {Hinrichs, Reemt and Stephan, Sonja and Lange, Alexander and Ostermann, J{\"o}rn},
  booktitle = {International Conference on Computational Intelligence in Music, Sound, Art and Design (EvoStar)},
  year   = {2026},
  organization = {Springer}
}
```

数据集 DOI: <https://doi.org/10.5281/zenodo.14276415>，
论文 DOI: <https://doi.org/10.1007/978-3-032-24350-8_8>，
arXiv: <https://arxiv.org/abs/2601.18339>。

### 基座模型

```bibtex
@article{hsu2021hubert,
  title  = {HuBERT: Self-Supervised Speech Representation Learning by Masked Prediction of Hidden Units},
  author = {Hsu, Wei-Ning and Bolte, Benjamin and Tsai, Yao-Hung Hubert and Lakhotia, Kushal and Salakhutdinov, Ruslan and Mohamed, Abdelrahman},
  journal= {IEEE/ACM Transactions on Audio, Speech, and Language Processing},
  volume = {29},
  pages   = {3451--3460},
  year    = {2021}
}
```

### 本仓库训练脚本

> conana. *mode_encoder v3.1: HuBERT-base + 14 头多输出 CVT 声乐模式识别器*。
> 内部复现仓库。2026-07。
