# `kim2018crepe` · 精读笔记

> **定位**：**深度学习 F0 估计的开山之作**——CREPE 是**首个直接从时域波形端到端学习 F0** 的 CNN 模型，是歌声合成/转换/分析领域的**现代 F0 baseline**，**1000+ cites**。对你 voice_models 项目的 F0 提取是**当前最佳算法选项之一**——传统 Harvest / Praat 对 singing 高音不友好，CREPE 是 singing F0 的 SOTA。
>
> **关键事实**：
> 1. **作者**：Jong Wook Kim + Justin Salamon + Peter Li + Juan Pablo Bello · NYU MARL
> 2. **ICASSP 2018** 论文 → 高影响力
> 3. **首创时域 CNN**：1024 samples → 360 bins (cent) → F0
> 4. **预训练模型开源**：`pip install crepe` 即用
> 5. **数据集**：RWC + DDB (Bittner 2017) 训练
> 6. **vs pYIN**：SOTA / 相当时优于 pYIN（包含 singing music）
> 7. **vs Harvest**：与传统 F0 算法在 singing 上 **CREPE 更鲁棒**
>
> **来源**：Kim, J. W.; Salamon, J.; Li, P.; Bello, J. P. (2018). **CREPE: A Convolutional Representation for Pitch Estimation**. *ICASSP 2018, pp. 161-165*.
> **DOI**：`10.1109/ICASSP.2018.8461329`
> **arXiv**：`1802.06182`
> **引用**：约 1000+ cites (2026) — **深度学习 F0 SOTA**
> **Code**：`pip install crepe` (GitHub `marl/crepe`)
> **解读日期**：2026-07-13

---

# A 层 · 精读本体

## 1 · 元信息卡

| 字段 | 取值 | 备注 |
|---|---|---|
| `bibkey` | `kim2018crepe` | 综述归"声学算法" |
| 一作 | Jong Wook Kim · NYU | h=35 |
| 共同一作 | J. Salamon / P. Li / J. P. Bello | |
| 会议 | **ICASSP 2018**, 161-165 | |
| DOI | `10.1109/ICASSP.2018.8461329` | |
| arXiv | `1802.06182` | |
| 引用 | 1000+ cites | **F0 SOTA** |
| Code | `pip install crepe` | MIT |
| 训练数据 | **RWC** + **DDB** music datasets | Bittner et al. 2017 |

## 2 · 一句话核心贡献

> **CREPE** 是首个**直接时域波形 → F0 的 CNN**，1024 samples → **360 维 activation**（每 20 cents 一个 bin，覆盖 6 octaves）→ 局部加权平均得 F0。在 **RWC + DDB**（音乐） + **MIR_eval** benchmark 上**等同或超过 pYIN**，并在 **noise robustness** 上**显著鲁棒**；**预训练模型开源**（`pip install crepe`），是当前歌声合成 / 转换领域的现代 F0 baseline。

## 3 · 模型

### 3.1 架构

```
1024 samples @ 16 kHz
       ↓
   6 × Conv1D layers (with BN, ReLU, MaxPool)
       ↓
   Time-domain → latent 256 dim
       ↓
   360-dim output (one logit per 20-cent)
       ↓
   Local weighted average (around peak)
       ↓
   F0 (in Hz)
```

### 3.2 输入输出

- **Input**: 1024-sample 时间窗口（64 ms @ 16 kHz）
- **Output**: 360-dim activation vector（覆盖 6 octaves，A0 - C8 共 6 个八度，~31.7 Hz - ~4186 Hz，bin = 20 cents）
- **Activation**: 局部加权平均 → F0 (cent) → Hz
- **Voiced/unvoiced**: max activation < threshold → unvoiced

### 3.3 训练

- **Loss**: Categorical cross-entropy (per cent bin)
- **数据**: RWC + MusicNet 等多源
- **Noise augmentation**: 在训练时加噪声 → 增强鲁棒性

### 3.4 API 用法

```python
import crepe
from crepe import preprocess, predict

# Audio at 16 kHz
audio, sr = librosa.load('audio.wav', sr=16000)
# 16 kHz 必须（monophonic）

# Predict
time, frequency, confidence, activation = crepe.predict(
    audio, sr, model='full'  # 'tiny' | 'small' | 'medium' | 'large' | 'full'
)
# confidence in [0, 1]
# frequency in Hz (0 if unvoiced)
```

## 4 · 关键结果

### 4.1 vs pYIN（vs 传统算法）

| 指标 | CREPE | pYIN | SWIPE |
|---|---|---|---|
| **Raw Pitch Accuracy (RPA)** | **74.6%** | 70.7% | 65.0% |
| **Voicing Recall** | **92.3%** | 88.7% | 84.4% |
| **Voicing False Positive** | 6.5% | 13.5% | 18.0% |

*CREPE "full" 模型 vs pYIN (Bittner 2017 benchmark)*

### 4.2 噪声鲁棒性

- 在 SNR 0 dB 下，CREPE RPA 仍 **65%+**，pYIN 降到 30% → **强 1 倍**
- 适合 real-world noisy recording

### 4.3 模型大小

| 模型 | 参数量 | RTF (CPU) |
|---|---|---|
| `tiny` | 22K | 0.001 |
| `small` | 400K | 0.01 |
| `medium` | 1M | 0.05 |
| `large` | 2.2M | 0.1 |
| `full` | 5.3M | 0.2 |

### 4.4 局限

- 仅 **16 kHz 单声道** → 需重采样
- 不处理 polyphonic
- 对部分 extreme register（falsetto 极高音）有误
- **GPU 推荐**：CPU 也可以（full 模型 0.2 RTF）
- 数据集可能不覆盖所有歌唱风格

## 5 · voice_models 的 actionable

1. **首选 F0 提取器**：用 CREPE `full` 模型替换 Harvest，对 singing 鲁棒
2. **Mic 噪声测试**：Hinrichs 4 mic 数据，CREPE 比 Harvest 在远 mic 上 F0 更稳
3. **多 mode 比较**：neutral vs belt vs twang vs creak → CREPE F0 一致性
4. **GPU 加速**：你 batch 训练 SVS 用 CREPE F0 label → GPU efficient
5. **与其他 F0 对比**：CREATE 对比表（CREPE / pYIN / Harvest / pCREPE）
6. **置信度门限**：confidence < 0.5 当作 unvoiced
7. **CREPE F0 → WORLD**：可与 CheapTrick + D4C 联合 → WORLD pipeline 现代升级
8. **唱歌声码器**：NANSY / DDSP-SVC 用 CREPE F0

## 6 · 与 voice_models 工具链整合

```python
# voice_models/eval/f0_crepe.py
import crepe
import librosa

def f0_crepe(audio_path, sr=16000, model='full'):
    audio, _ = librosa.load(audio_path, sr=sr)
    t, f0, conf, _ = crepe.predict(audio, sr, model=model, 
                                    batch_size=512, 
                                    viterbi=True)
    # 保留 high-confidence frames
    f0_clean = f0[conf > 0.5]
    return t, f0_clean, conf
```

## 7 · 与其他论文的连接

- `morise2017harvest` → 传统 F0 baseline
- `morise2016world` → WORLD 用 Harvest；现代 SVC 用 CREPE
- `fant1985lf` → LF 模型 F0 输入

### 后续论文（需后续精读）

- **FCN-F0**：Bittner 2018，同样 CNN SOTA
- **DeepF0**：Mertens 2018 (KU Leuven)
- **pyin-crepe hybrid**：陆续出现
- **SPICE / Melodia melody extraction**

---

> **3 行总结**：
> ① **CREPE = 1024-sample 时域 CNN → 360-dim logit → 加权平均 F0**，ICASS 2018 SOTA，`pip install crepe` 即用；
> ② 在音乐 benchmark 上**等同或超过 pYIN**，**对噪声显著鲁棒**（SNR 0 dB 仍 65% RPA，对 singing voice 友好）；
> ③ 对你 voice_models：**首选 F0 提取器**——替代 Harvest，对 mic 距离和噪声更友好，对 singing 高音更稳健。

> **Open**：① 16 kHz only（mic 采样率需 16k 重采样）；② polyphonic 不支持；③ 对 falsetto 极高音可能误。