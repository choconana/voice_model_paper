# B1 best.pt — Vocal Mode Classifier (HuBERT-base, multi-task)

## 模型概述

| 维度 | 数值 |
|---|---|
| **架构** | HuBERT-base (90M params) + mean-pool + 14 个输出 head |
| **主任务** | 4-class vocal mode 分类（Neutral / Curbing / Overdrive / Edge）|
| **辅任务** | 10 个回归 + 3 个辅助分类（共 14 head） |
| **主任务 loss 权重** | 0.60（默认 0.35） |
| **总参数量** | ~95M（含 HuBERT-base）|
| **最佳 epoch** | 4（共训练 5 epoch）|
| **最佳 val 指标** | acc=0.883 / balanced_acc=0.875 / macro_f1=0.862 |
| **训练耗时** | 54.5 min（单卡 RTX 5060，CUDA）|
| **推理速度（GPU）** | ~18 ms/window（6s 16kHz） |
| **推理速度（IPhone 泛化测试）** | ~60 ms/wav |

## 训练数据

### 数据源

- **数据集**：Hinrichs 2026 公开数据集（Zenodo DOI: 14276415），CC BY-NC 4.0
- **路径**：`D:\projects\codes\voice_models\data\v3_zenodo_14276415\`
- **结构**：4 麦克风 × 4 歌手 × 4 mode，共 64 个子目录

### 歌手 × 麦克风 交叉矩阵

| source | behringer | iphone | messmikrofon | motorolaone | 合计 |
|---|---|---|---|---|---|
| **s1** | 816 | 816 | 816 | 816 | 3264 |
| **s2** | 1039 | 1039 | 1039 | 1039 | 4156 |
| **s3** | 1242 | 733 | 1242 | 733 | 3950 |
| **s4** | 655 | **0** | 655 | 655 | 1965 |

> 注：s4 完全没录 iphone（数据本身限制）；s3 部分 iphone。

### 训练 / 验证切分

**采用 stratified 切分**（B1 vs 旧 A 系列的关键区别）：

- 按 `(subject × source × mode)` 三维分组
- 每个 group 留 10% 给 val
- 切分后 train/val **mode 分布几乎一致**（因为每个 group 按相同比例切）
- val 覆盖 4 mic × 4 singer × 5 mode（除 s4 没 iphone）

| 集合 | 帧数 | wav 数 | wav 总时长 |
|---|---|---|---|
| **train** | **12,003** | 12,003 | **4.82 h** (289.1 min) |
| **val** | **1,332** | 1,332 | 0.53 h (31.9 min) |
| 全部 | 13,335 | 13,335 | 5.35 h (321.1 min) |

### Mode 总体分布

| mode | 样本数 | 占比 |
|---|---|---|
| Neutral | 5,853 | 43.9% |
| Edge | 3,168 | 23.8% |
| Overdrive | 2,120 | 15.9% |
| Curbing | 2,085 | 15.6% |
| Undecidable | 109 | 0.8% |

## 训练配置

### 超参数

| 参数 | 值 |
|---|---|
| 优化器 | AdamW（weight_decay=0.01）|
| 学习率 | 3e-5 |
| 调度器 | CosineAnnealingLR（T_max=5×1500, eta_min=3e-7）|
| batch_size | 8 |
| 窗口长度 | 6.0 s (96,000 样本 @ 16 kHz) |
| hop（推理时） | 1.0 s |
| 梯度裁剪 | max_norm=1.0 |
| 训练 epoch | 5 |
| 随机种子 | 42 |
| 设备 | CUDA (RTX 5060) |
| DataLoader workers | 2 |

### Loss 权重分配（mode_weight=0.60）

| Head | 类型 | 权重 |
|---|---|---|
| **mode** | classification | **0.60** |
| pitch | regression | 0.062 |
| loudness | regression | 0.062 |
| hnr | regression | 0.049 |
| alpha | regression | 0.049 |
| spectral_tilt | regression | 0.031 |
| lt_high | regression (4-dim) | 0.031 |
| wsn | regression (64-dim) | 0.018 |
| mps | regression (32-dim) | 0.018 |
| sffcc | regression (13-dim) | 0.018 |
| formant_ratio | regression | 0.018 |
| duration | regression | 0.012 |
| vowel | classification (5) | 0.018 |
| mic | classification (4) | 0.006 |
| singer | classification (4) | 0.006 |

### Class-balanced sampler

训练时启用 `WeightedRandomSampler(replacement=True)`：

```
class_weights (train set): [0.469, 1.335, 1.316, 0.880]
                            Neutral Curbing Overdrive Edge
```

- 每个 batch 抽 12,003 个索引（带 replacement）
- 每 batch 的 4 mode 比例接近 1:1:1:1（少数类被过采样）
- 模拟 2000 次采样的实测分布：26.4% / 25.1% / 24.2% / 24.4%

## 训练结果

### 每个 epoch 指标

| epoch | train_loss | train_acc | val_loss | val_acc | val_balanced | val_macro_f1 |
|---|---|---|---|---|---|---|
| 1 | 0.5999 | 0.755 | 0.459 | 0.818 | 0.817 | 0.794 |
| 2 | 0.3960 | 0.849 | 0.411 | 0.842 | 0.817 | 0.809 |
| 3 | 0.3217 | 0.881 | 0.332 | 0.868 | 0.860 | 0.846 |
| **4** | 0.2779 | 0.902 | **0.321** | **0.883** | **0.875** | **0.862** ← best |
| 5 | 0.2488 | 0.914 | 0.317 | 0.883 | 0.872 | 0.861 |

### 最佳（epoch 4）

| 指标 | 值 |
|---|---|
| val_mode_acc | **0.883** |
| val_balanced_acc | **0.875** |
| val_macro_f1 | **0.862** |
| val_loss | 0.321 |

## 泛化能力验证

### 外部测试 1：IPhone 真人手机录音（完全没参与训练）

- **数据集**：`Retrieval-based-Voice-Conversion-WebUI\data\IPhone\`
- **样本数**：2,978 个 wav
- **类别分布**：Neutral 852 / Curbing 515 / Overdrive 554 / Edge 1057
- **推理耗时**：178.5 秒（59.9 ms/wav）

| 指标 | 训练时 val | **IPhone 泛化** | 变化 |
|---|---|---|---|
| Accuracy | 0.883 | **0.863** | -2.0 pp |
| Balanced Accuracy | 0.875 | **0.854** | -2.1 pp |
| Macro-F1 | 0.862 | **0.849** | -1.3 pp |

**Per-class**：

| mode | precision | recall | F1 |
|---|---|---|---|
| Neutral | 88.42% | **96.83%** | 92.44% |
| Curbing | 80.43% | 87.77% | 83.94% |
| Overdrive | 78.10% | 72.74% | 75.33% |
| Edge | 92.14% | 84.30% | 88.04% |

详细报告：`iphone_generalization_report.md`

### 外部测试 2：歌曲推理（《李佳薇 - 煎熬 live vocals》）

- **时长**：4.83 min (trim 后 4.41 min)
- **滑窗**：6s win / 1s hop / 259 windows
- **推理耗时**：4.5 秒
- **Dominant mode 分布**：84.2% Neutral + 13.9% Edge + 1.5% Curbing + 0.4% Overdrive
- **Edge 高峰**：20-30s（副歌起）+ 200-210s（副歌高潮）
- **时序概率图**：`song_inference/timeline.png`

详细报告：`song_inference/`

## 跨说话人真实能力

C0 实验（同配置，留 s3 整个歌手当 val，8 epoch）：

| epoch | val_acc | val_balanced | val_macro_f1 |
|---|---|---|---|
| 1 | 0.656 | 0.620 | 0.614 |
| 2 | 0.644 | 0.601 | 0.603 |
| **3** | **0.682** | **0.654** | **0.656** ← best |
| 4 | 0.634 | 0.583 | 0.581 |
| 5 | 0.668 | 0.620 | 0.619 |

**真实跨说话人泛化：val_balanced_acc ≈ 65%**（比 IPhone 真人数据低 20 个百分点）。

> 这说明 IPhone 真人录音虽然歌手不同，但说话风格相对单一；真正的"野生数据"会更难。

## 使用方法

### 加载模型

```python
import torch
import sys
sys.path.insert(0, "model")
from model import ModeEncoder

ckpt = torch.load("best.pt", map_location="cpu", weights_only=False)
model = ModeEncoder()
model.load_state_dict(ckpt["model_state_dict"])
model.eval()
```

### 单窗口推理（6s wav）

```python
import librosa, numpy as np

y, _ = librosa.load("xxx.wav", sr=16000, mono=True)
if len(y) > 96000:
    y = y[:96000]
elif len(y) < 96000:
    y = np.pad(y, (0, 96000 - len(y)))
wav_t = torch.from_numpy(y.astype(np.float32)).unsqueeze(0)
with torch.no_grad():
    outs = model(wav_t)
mode_id = int(outs["mode_logits"][0].argmax())
MODE_NAMES = ["Neutral", "Curbing", "Overdrive", "Edge"]
print(MODE_NAMES[mode_id])
```

### 长音频滑窗推理

参考 `infer_song.py`，输出：
- `timeline.csv`（每窗口 4 mode 概率 + dominant mode）
- `timeline_bins10s.csv`（每 10s 聚合）
- `timeline.png`（三块图：4 曲线 + dominant 填色 + 10s 聚合堆叠）

### 泛化测试

参考 `generalize_iphone.py`，对一组 wav 文件夹跑 4-class 评估，输出：
- `iphone_predictions.csv`（每条 wav 的 true/pred/prob）
- `iphone_generalization_summary.json`
- `iphone_generalization_report.md`

## 与 A 系列的对比

| 指标 | A0（旧切分） | A1 | A3 | B0 | **B1** |
|---|---|---|---|---|---|
| split | subject (s4) | subject (s4) | subject (s4) | stratified | stratified |
| mode_weight | 0.35 | 0.60 | 1.00 | 0.35 | **0.60** |
| balanced_sampler | ✗ | ✗ | ✗ | ✓ | **✓** |
| val_acc | 0.823 | 0.852 | 0.864 | 0.878 | **0.883** |
| val_balanced_acc | ~0.30 | ~0.45 | ~0.50 | 0.858 | **0.875** |
| val_macro_f1 | ~0.20 | ~0.40 | ~0.45 | 0.854 | **0.862** |

**B1 的核心改进**：

1. **stratified 切分**：val 覆盖 4 mic × 4 singer，旧切分 val 只盯 s4
2. **balanced sampler**：每个 batch mode 1:1:1:1
3. **mode_weight=0.60**：主任务权重从 35% 提到 60%

## 局限与注意事项

1. **数据规模**：仅 4.82 h 训练 wav，远小于工业级模型（数千小时）
2. **跨说话人真实能力 ~65%**：不要声称模型可以"识别任何人"
3. **s4 没 iphone 数据**：val 里 s4 的 iphone 是 0
4. **Overdrive 是最弱的一类**：recall 72.7%，跟 Neutral/Edge 容易混淆
5. **Curbing 也偏弱**：precision 80.4%，常被误判为 Neutral
6. **歌曲场景下 Neutral 占绝大多数**（流行抒情 80% 时间是低能区）
7. **CC BY-NC 4.0**：禁止商用

## 文件清单

| 文件 | 说明 |
|---|---|
| `best.pt` | 最佳模型权重（epoch 4）|
| `b1_best.pt` | best.pt 的备份 |
| `config.json` | 训练配置（含 loss_weights 全部数值）|
| `summary.json` | 训练摘要（best epoch + 最佳指标）|
| `history.json` | 每个 epoch 的完整指标 |
| `train.log` | 训练日志（每 epoch 完整记录）|
| `generalize_iphone.py` | IPhone 外部泛化测试脚本 |
| `infer_song.py` | 歌曲滑窗推理脚本 |
| `iphone_generalization_report.md` | IPhone 泛化报告 |
| `song_inference/` | 《煎熬》推理产物（csv/json/png）|
| `_launch_b1.bat` | 重新训练启动脚本（Windows）|
| `_launch_gen.bat` | IPhone 泛化测试启动脚本 |
| `_launch_song.bat` | 歌曲推理启动脚本 |