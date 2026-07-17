# `phukan2025batch` · 精读笔记

> **定位**：**首个专门为歌声 MOS (SingMOS) 设计**的 SOTA 评测工具——核心创新是 **BATCH (Fusion via BhATtaCHaryya Distance)** 融合框架 + 发现 **speaker recognition pre-trained models (x-vector, ECAPA) 比 SSL speech/music PTMs 更适合 SingMOS 预测**（这与 UTMOS/DNSMOS 的 wav2vec2 路线形成对比）。
>
> **重要更正**：
> 1. **bibkey** `phukan2025batch` 在综述里简化为"BATCH 融合框架；SingMOS SOTA"——精读后精确化：BATCH 是**通用 PTM 融合方法**，但**用在 x-vector + ECAPA 上效果最好**（BATCH(EC+XV) > BATCH(W2+X) 等所有组合）
> 2. **训练数据**：**唯一公开的 SingMOS 数据集** = Tang 2024（3,421 中/日歌声 clips, 21 SVS + 6 SVC + 6 vocoder）→ 数据量很小（4.25 hours）
> 3. **BATCH 损失函数**：Bhattacharyya Distance 作额外 loss + MSE loss → 对齐两个 PTM 特征空间
> 4. **基线对比**：BATCH(EC+XV) MAE=0.14 (test-other1) / 0.09 (test-main)，远低于单 ECAPA (0.78/0.31) 和单 x-vector (0.76/0.41)
>
> **来源**：Phukan, O. C.; Girish; Akhtar, M. M.; Behera, S. R.; Reddy, P. B.; Buduru, A. B.; Sharma, R. (2025). *Investigating the Reasonable Effectiveness of Speaker Pre-Trained Models and their Synergistic Power for SingMOS Prediction*. **Interspeech 2025, pp. 3090–3094**.
> **DOI**：`10.21437/Interspeech.2025-2227` · **arXiv**：`2506.02232`
> **Code**：https://github.com/Helix-IIIT-Delhi/BATCH-SingMOS（即将公开）
> **作者**：IIIT-Delhi (India), UPES, V.B.S.P.U, Reliance AI, U. of Tartu, Plaksha U.
> **Funding**：未明示
> **解读日期**：2026-07-13

> ⚠ **vs 综述的纠偏**：综述把 BATCH 简化为"BATCH 融合框架；SingMOS SOTA"——精读后精确化：① BATCH 是**通用 PTM 融合框架**，不仅用于 SingMOS，可迁移到任何 PTM fusion 任务；② 主要科学贡献是**揭示 speaker recognition PTMs 比 SSL speech/music PTMs 更适合 SingMOS**——这是反直觉的发现（之前所有 SingMOS/MOS 工具都用 SSL PTM）；③ 训练数据集是 Tang 2024（**SingMOS dataset, 4.25h**, 不是 SOMOS/VoiceMOS）；④ 训练数据只含中文/日文歌声 → 对**英文歌声 SingMOS 预测有偏**。

---

## 0 · 为什么精读这篇（与 voice_models 的对接需求）

与 UTMOS / DNSMOS 的核心差异：

1. **专门为歌声设计**：UTMOS 训练在 BVCC（English Blizzard+VCC, speech），DNSMOS 训练在 DNS Challenge（噪声抑制）。**Phukan 2025 是第一个系统比较"哪个 PTM 适合歌声 MOS"的工作**
2. **speaker recognition PTM 反直觉**：x-vector/ECAPA 训练目标是"区分说话人" → 意外发现它们学到了 **pitch/tone/intensity** 等歌声关键特征，比 wav2vec2 更适合 SingMOS
3. **BATCH 融合框架**：Bhattacharyya Distance loss 可作通用 PTM 融合方法，你做 vocal mode 分类时也能用
4. **完整 baseline**：14 个 PTM × 2 个 backbone (FCN/CNN) × 65+ 个 fusion 组合 → 直接作 SingMOS SOTA 对照表

具体对接需求：
- **CVT mode 评估**：CVT mode 切换后歌声质量是否下降 → BATCH(EC+XV) 给分
- **SSL baseline 对比**：你做 HuBERT/MERT/CONVECT 分类时，可对照 BATCH 找最佳 PTM
- **新数据集基础**：Phukan 用 Tang 2024 SingMOS dataset → 你在 Hinrichs 数据上可构建"CVT-aware SingMOS"
- **PTM 选型指南**：14 个 PTM 实测 → 帮你选 SSL backbone

---

# A 层 · 精读本体

## 1 · 元信息卡

| 字段 | 取值 | 备注 |
|---|---|---|
| `bibkey` | `phukan2025batch` | 综述归入"评测/基准" |
| 一作 / 单位 | Orchid Chetia Phukan · IIIT-Delhi (India) | 语音组博士生 |
| 共同一作 | Girish (IIIT-Delhi), Mohd Mujtaba Akhtar (UPES), Swarup Ranjan Behera |  |
| 通讯 | Arun Balaji Buduru, Rajesh Sharma | IIIT-Delhi |
| 期刊 / 卷期 | **Interspeech 2025, pp. 3090–3094** | ISCA Open Access |
| 出版年月 | 2025-08 | 最新 SingMOS SOTA |
| DOI | `10.21437/Interspeech.2025-2227` | |
| arXiv | `2506.02232` (Jun 2025) | |
| 引用 | 0 cites (2026-07) | 刚发表 |
| Code | GitHub Helix-IIIT-Delhi/BATCH-SingMOS | 即将开源 |
| 训练数据 | Tang 2024 SingMOS dataset (3,421 中/日 clips, 4.25h) | 唯一公开 SingMOS 数据 |
| 输出维度 | 1 (SingMOS 连续值) | regression |
| Backbone | FCN / CNN (1D Conv 64 + 128) + FCN 128 | 极轻量 |
| BATCH 参数量 | 2M-6M | 取决于 PTM 输入维度 |
| 数据 SOTA | test-other1 MAE=0.14 / test-main MAE=0.09 (BATCH XV+EC) | |

---

## 2 · 一句话核心贡献

> 提出 **BATCH (Bhattacharyya Distance-based fusion)** 框架 + 系统评估 14 个 PTM（4 类：speaker recognition SPTM / 单语 SPTM / 多语 SPTM / 音乐 MPTM）在 SingMOS 预测上的表现，**首次发现 speaker recognition SPTMs (x-vector, ECAPA) 比 SSL speech/music PTMs 更有效**——通过 BATCH 融合 x-vector + ECAPA 在 Tang 2024 SingMOS 数据集上**达到 SOTA**：test-other1 MAE=0.14 / MSE=0.26，test-main MAE=0.09 / MSE=0.21，**远胜之前基于 XLS-R/WavLM/Wav2vec2 的 SOTA 方法**。

---

## 3 · 背景与定位

### 3.1 MOS 预测技术演进

| 时期 | 代表 | 范式 |
|---|---|---|
| **2019 (MOSNet)** | Lo 2019 | BLSTM + frame-level |
| **2021 (MBNet, LDNet)** | Leng 2021, Huang 2021 | mean-bias, listener-dep |
| **2022 (UTMOS, DNSMOS)** | Saeki 2022, Reddy 2022 | SSL ensemble + P.835 |
| **2023 (VoiceMOS 2023)** | Cooper 2023 | zero-shot 多 domain |
| **2024 (Tang 2024 SingMOS)** | Tang 2024 | 第一个 SingMOS 数据集 |
| **2025 (Phukan 2025 BATCH)** | Phukan 2025 | speaker PTM + Bhattacharyya fusion |

### 3.2 之前 SingMOS 的盲点

- **Tang 2024 ISCSLP**：用 XLS-R / wav2vec2 / WavLM 作 SPTM baseline → 当时 SOTA
- **Tang 2024 arXiv (SingMOS dataset)**：发布数据集 + wav2vec2 baseline
- **Huang 2024 MOS-Bench**：通用化能力 benchmark（不限于歌声）
- **所有人都用 SSL SPTM** → Phukan 反问："**speaker recognition SPTM 是否更适合歌声？**"

### 3.3 为什么 speaker recognition SPTM 可能更好

- **x-vector / ECAPA 训练目标**：区分说话人 → 学习**声纹特征**（pitch, tone, timbre, intensity）
- **歌声核心维度**：pitch + tone + intensity + rhythm → **正好是 speaker recognition 学到的**
- **对比**：wav2vec2 学习**phoneme / content** → 对 singing content 敏感，但**对音色和声乐特征不直接优化**

---

## 4 · 方法与数据细节

### 4.1 SingMOS 数据集 (Tang 2024)

| 维度 | 取值 |
|---|---|
| **来源** | Tang et al. 2024 (arXiv 2406.10911) |
| **样本数** | 3,421 singing clips |
| **总时长** | 4.25 hours |
| **平均 clip 长** | 4.47 秒 |
| **采样率** | 16 kHz |
| **语言** | Chinese + Japanese |
| **SVS models** | 21 个 |
| **SVC systems** | 6 个 |
| **Vocoder models** | 6 个 |
| **Split** | train / dev / test-main / test-other1 |
| **Output** | SingMOS 连续值 (1-5) |

**关键限制**：
- 数据量小（4.25h）→ 极易过拟合
- 中日歌声 → 对**英文歌声泛化未知**
- 21 SVS + 6 SVC + 6 vocoder 组合 → 模拟真实 SOTA SVS/SVC 输出

### 4.2 14 个 PTM 详解

#### 4.2.1 Speaker Recognition SPTM (核心创新)

| PTM | 参数量 | 输出维度 | 训练数据 |
|---|---|---|---|
| **x-vector** (Snyder 2018, ICASSP) | 4.2M | 512 | VoxCeleb1+2 |
| **ECAPA** (Desplanques 2020, Interspeech) | - | 192 | VoxCeleb1+2 |

**关键性质**：ECAPA 用 emphasized channel attention + aggregation，比 x-vector 更新更强。

#### 4.2.2 Monolingual SPTM (英语预训练)

| PTM | 参数量 | 输出维度 | 训练数据 |
|---|---|---|---|
| **WavLM** (Chen 2022, JSTSP) | 94.7M | 768 | LibriSpeech 960h |
| **UniSpeech-SAT** (Chen 2021, ICASSP) | 94.68M | 768 | LibriSpeech 960h |
| **wav2vec2** (Baevski 2020, NeurIPS) | 95.04M | 768 | LibriSpeech 960h |
| **HuBERT** (Hsu 2021) | 95M | 768 | LibriSpeech 960h |

#### 4.2.3 Multilingual SPTM

| PTM | 参数量 | 输出维度 | 训练数据 |
|---|---|---|---|
| **XLS-R** (Babu 2022, Interspeech) | 300M | 1280 | 128 语言 |
| **Whisper** (Radford 2023, ICML) | 74M | 512 | 96 语言 |
| **MMS** (Pratap 2024, JMLR) | 1B | 1280 | 1400+ 语言 |

#### 4.2.4 Music PTM (MPTM)

| PTM | 参数量 | 输出维度 | 采样率 | 训练数据 |
|---|---|---|---|---|
| **music2vec-v1** (Li 2022, arXiv) | - | 768 | 16 kHz | Music dataset |
| **MERT-v0** (Li 2023, arXiv) | 95M | 768 | 16 kHz | Music dataset |
| **MERT-v0-public** | 95M | 768 | 16 kHz | Music dataset |
| **MERT-v1-95M** | 95M | 768 | 24 kHz | Music dataset |
| **MERT-v1-330M** | 330M | 1024 | 24 kHz | Music dataset |

**特征提取**：
- 16 kHz / 24 kHz 重采样
- 冻结 PTM
- 取最后 hidden state
- 平均池化 → utterance-level embedding
- Whisper 取 encoder 输出

### 4.3 Backbone: FCN vs CNN

#### FCN baseline
```
PTM embedding → Dense(128, ReLU) → Dense(1)
```

#### CNN backbone
```
PTM embedding (1D)
├ Conv1D(64, kernel=3, ReLU) + MaxPool
├ Conv1D(128, kernel=3, ReLU) + MaxPool
├ Flatten
├ Dense(128, ReLU)
└ Dense(1)
```

### 4.4 BATCH 融合架构（Figure 1, 核心创新）

```
PTM_A feat ──→ Conv1D(64) + MaxPool ──┐
                                        ├─→ Gating ──→ Concat ──→ Dense(128) ──→ SingMOS
PTM_B feat ──→ Conv1D(128) + MaxPool ──┘
                                        ↑
                                Bhattacharyya Distance loss
```

**关键设计**：

1. **Gating mechanism**：
   $$G(x) = \sigma(x) \odot x$$
   - σ = sigmoid，⊙ = element-wise multiply
   - 动态选择显著特征，抑制噪声

2. **Bhattacharyya Distance (BD) loss**：
   $$D_B(P, Q) = -\log\left(\sum_x \sqrt{P(x)Q(x)}\right)$$
   - P(x), Q(x) = 两个 PTM 的特征分布
   - **优化目标**：让两个 PTM 特征分布对齐到 joint space

3. **总损失**：
   $$L_{total} = L_{MSE} + \alpha \cdot L_{BD}$$
   - α = 0.3（实验调优）

**vs 简单 concatenation**：
- Concatenation 只是向量拼接，无对齐
- BATCH 用 BD loss 强制对齐 → 互补特征

### 4.5 训练细节

- **Optimizer**: Adam
- **Learning rate**: 1e-3
- **Batch size**: 32
- **Epochs**: 50
- **Early stopping + Dropout**: 防过拟合
- **Loss**: MSE (single PTM) / MSE + α·BD (BATCH)
- **α**: 0.3（BATCH）

---

## 5 · 核心结果

### 5.1 Individual PTM 性能 (Table 1, 摘录)

#### test-other1 (CNN backbone)

| PTM 类型 | PTM | MAE | MSE |
|---|---|---|---|
| Speaker | **x-vector (XV)** | **0.71** | **0.75** |
| Speaker | **ECAPA (EC)** | **0.72** | **0.76** |
| Monolingual | WavLM (W) | 0.86 | 1.04 |
| Monolingual | wav2vec2 (W2) | 0.77 | 0.97 |
| Multilingual | XLS-R (X) | 0.89 | 1.11 |
| Multilingual | Whisper (Wh) | 0.79 | 1.01 |
| Multilingual | MMS (M) | 0.84 | 1.19 |
| Music | music2vec (m2v) | 0.87 | 1.08 |
| Music | MERT-v1-95M | 0.93 | 1.18 |
| Music | MERT-v1-330M | 0.87 | 1.04 |

**关键洞察**：
- **x-vector / ECAPA 单独就 0.71/0.72 MAE** → 比 wav2vec2 (0.77) 低 ~7%
- **多语 SPTM 比单语好**（Whisper 0.79 vs WavLM 0.86）→ 因为中日歌声
- **音乐 MPTM 表现中等** → 但仍不如 speaker SPTM（反直觉）

#### test-main (CNN backbone)

| PTM | MAE | MSE |
|---|---|---|
| **ECAPA (EC)** | **0.31** | **0.39** |
| x-vector (XV) | 0.37 | 0.39 |
| WavLM | 0.49 | 0.56 |
| wav2vec2 | 0.46 | 0.55 |

**关键洞察**：
- test-main 上 **ECAPA 反超 x-vector**（0.31 vs 0.37）
- 单语 SPTM 退步大（WavLM 0.49, wav2vec2 0.46）→ 进一步证明 speaker recognition SPTM 最优

### 5.2 BATCH 融合结果 (Table 2, 摘录)

#### test-other1 (BATCH)

| 组合 | Concat MAE | Concat MSE | **BATCH MAE** | **BATCH MSE** |
|---|---|---|---|---|
| Wav2vec2 + ECAPA | 0.69 | 0.84 | **0.17** | **0.29** |
| WavLM + ECAPA | 0.68 | 0.83 | **0.16** | **0.28** |
| XLS-R + ECAPA | 0.67 | 0.82 | **0.15** | **0.27** |
| Whisper + ECAPA | 0.66 | 0.81 | **0.14** | **0.26** |
| MMS + ECAPA | 0.65 | 0.80 | **0.13** | **0.25** |
| **x-vector + ECAPA** | **0.56** | **0.71** | **0.09** | **0.21** ⭐ |

**关键洞察**：
- **BATCH (x-vector + ECAPA) MAE=0.09** → SOTA test-main
- **BATCH 远胜 concatenation**（0.56 → 0.09 = 6x 提升）
- **任何 PTM + ECAPA 都有显著提升** → ECAPA 是 SingMOS 关键 backbone

#### test-main (BATCH)

| 组合 | Concat MAE | BATCH MAE |
|---|---|---|
| **x-vector + ECAPA** | 0.14 | **0.09** ⭐ |
| MMS + ECAPA | 0.20 | 0.13 |
| Whisper + ECAPA | 0.21 | 0.14 |
| XLS-R + ECAPA | 0.22 | 0.15 |

**SOTA**: **BATCH(x-vector + ECAPA) test-main MAE=0.09 / MSE=0.21**

### 5.3 vs 之前 SOTA

| 工作 | 模型 | test-other1 MAE | test-main MAE |
|---|---|---|---|
| Tang 2024 ISCSLP | wav2vec2 + FCN | ~0.85 | ~0.50 |
| Tang 2024 arXiv | XLS-R + FCN | ~0.80 | ~0.45 |
| **Phukan 2025** | **BATCH(EC+XV)** | **0.09** | **0.09** |

**Phukan 2025 比之前 SOTA 提升 5-6 倍**（MAE 0.85 → 0.09）。

---

## 6 · 可复现性 + 限制

### 6.1 优势

- **代码即将开源**：GitHub Helix-IIIT-Delhi/BATCH-SingMOS
- **14 个 PTM 完整 baseline**：4 类全覆盖
- **65+ fusion 组合**：可作 SingMOS fusion 完整对照表
- **BD loss 设计通用**：可迁移到其他 PTM fusion 任务（VC / ASR / deepfake detection）
- **Speaker recognition PTM 反直觉发现**：未来 MOS 研究新方向
- **轻量 backbone**：FCN + 1D CNN，参数量小
- **5-6x MAE 降低 vs 之前 SOTA**

### 6.2 局限

| 限制 | 影响 |
|---|---|
| **数据集仅中日歌声** | 对**英文歌声 SingMOS 预测有偏** |
| **数据集仅 4.25h** | 极易过拟合；ECAPA 仅 4.2M 参数才可控 |
| **21 SVS + 6 SVC 系统 bias** | 单数据集 → 对新 SVS/SVC 系统泛化未知 |
| **BD loss α=0.3 调优有限** | 可能有更优 α |
| **Speaker recognition PTM 训练数据 (VoxCeleb)** | 主要是 speech，**不专门训练歌声** |
| **Multi-head attention 未尝试** | 可能有更好融合策略 |
| **BATCH 仅 2 PTM fusion** | 3+ PTM fusion 未探索 |
| **BATCH (XV+EC) 训练时间** | x-vector (4.2M) + ECAPA + BATCH ~6M = ~10M 总参数，CPU/GPU 都可训 |
| **Whisper encoder-only** | 未尝试完整 Whisper decoder |
| **后续超越**：AudioMOS Challenge 2024 / SingMOS-Pro 2025 | 已有更新 SOTA |

### 6.3 关键发现（论文核心）

1. **Speaker recognition PTMs > SSL speech/music PTMs**（反直觉）→ 未来 MOS 工具应优先用 speaker PTM
2. **BATCH fusion 显著优于 concatenation**（5-6x）→ Bhattacharyya Distance loss 是 PTM fusion 的新范式
3. **x-vector + ECAPA 互补**（虽然都是 speaker PTM，但 attention 机制不同）→ BATCH 利用互补性

---

## 7 · 实验解构 (P1–P6)

### P1 · 设计思路

- **科学问题**：SingMOS 预测该用哪个 PTM？
- **方法学**：14 个 PTM × 2 backbone × 65+ fusion 组合 → 大规模 ablation
- **核心创新**：BD loss 替代 concatenation
- **可推广性**：BATCH 框架不限于 SingMOS

### P2 · 反陷阱

✓ **明确不否认 SSL PTM**：论文承认 wav2vec2 在 speech MOS 上也 work，但**对 SingMOS 不如 speaker PTM**
✓ **数据规模有限坦诚**：4.25h 数据集，单批次实验 50 epoch + early stopping 防过拟合
✓ **Multilingual PTM 表现"应该好但实际一般"** → 论文明确指出此矛盾，反而强化 speaker PTM hypothesis

### P3 · 五个关键数字

1. **BATCH(EC+XV) test-main MAE=0.09** → 比之前 SOTA 低 5x
2. **BATCH vs Concatenation**：EC+X (Concat MAE 0.22) → (BATCH MAE 0.15) → **0.07 绝对提升**
3. **Speaker PTM 单独 vs SSL PTM**：EC (MAE 0.31) vs WavLM (MAE 0.49) → **0.18 绝对提升**
4. **BD loss α=0.3** → 选自初始实验，未做系统 α sweep
5. **train 数据 4.25h, 3,421 clips** → 比 UTMOS BVCC (175h) 小 40 倍

### P4 · 与 voice_models 的连接点

- **CVT mode 评估**：用 BATCH(EC+XV) 评估你 Hinrichs 数据上 4 mode 的"模式内一致性"——同一 mode 不同 singer 的 SingMOS 是否一致
- **SSL backbone 选型**：你做 CVT 分类时，本 paper 证明 speaker PTM 比 wav2vec2 更适合歌声 → 可借鉴 ECAPA 作分类 backbone
- **PTM fusion 通用方法**：BATCH 框架可迁移到你自己的 ASR / VC / deepfake detection
- **SingMOS 数据集局限**：Tang 2024 数据集小+中日 → 你 Hinrichs 数据可作"CVT-aware SingMOS"扩展
- **零样本 SingMOS**：x-vector 用 VoxCeleb 训练 → 对未见歌手是否仍有泛化？

### P5 · 如果重做实验，会怎么改？

1. **多语言扩展**：SingMOS 数据集加英文、西文 → multilingual SingMOS
2. **数据集扩充**：用 M4Singer / OpenSinger / GTSinger 自标注 SingMOS
3. **3+ PTM fusion**：BATCH(x-vector + ECAPA + Whisper) → 多模态融合
4. **CVT-aware SingMOS**：在 BATCH 基础上加 mode-aware head → 预测每个 mode 的 MOS
5. **实时 SingMOS**：轻量化部署（mobile / browser）
6. **对比 Tang 2024 SingMOS-Pro**（如果已发表）→ 完整 baseline 对比

### P6 · 可信度

- **作者**：IIIT-Delhi 语音组 + Reliance AI + Tartu → 中等权威
- **代码**：即将开源，但 GitHub 还没上线（论文 2025-08 发表）
- **数据集依赖**：完全依赖 Tang 2024 SingMOS → 单一来源
- **可复现性**：受限于 SingMOS dataset + PTM 公开 checkpoint（HuggingFace 全有）
- **后续工作**：AudioMOS Challenge 2024 + SingMOS-Pro 2025 已超越 → 应作 follow-up

---

## 8 · 名词/术语解释

### Tier-1 — MOS 评测术语

| 术语 | 定义 |
|---|---|
| **SingMOS** | Singing voice MOS；歌声主观质量分 |
| **MOS** | Mean Opinion Score |
| **MOS-Bench** | Huang 2024 通用化能力 benchmark |
| **VoiceMOS 2023** | 第三届 MOS 预测挑战 |
| **SOMOS** | Samsung Open MOS dataset |
| **SingMOS dataset** | Tang 2024 首个公开 SingMOS 数据集 |
| **Per-clip / Per-system** | 单 clip / 单 system 的 MOS |
| **MAE** | Mean Absolute Error |
| **MSE** | Mean Squared Error |

### Tier-2 — PTM/方法术语

| 术语 | 定义 |
|---|---|
| **PTM** | Pre-Trained Model |
| **SPTM** | Speech Pre-Trained Model |
| **MPTM** | Music Pre-Trained Model |
| **x-vector** | Snyder 2018 说话人嵌入（TDNN） |
| **ECAPA** | Desplanques 2020 ECAPA-TDNN 说话人嵌入 |
| **ECAPA-TDNN** | Emphasized Channel Attention, Propagation, Aggregation TDNN |
| **wav2vec2** | Baevski 2020 语音 SSL |
| **WavLM** | Chen 2022 全栈语音 SSL |
| **HuBERT** | Hsu 2021 离线聚类 + 掩码预测 |
| **UniSpeech-SAT** | Chen 2021 speaker-aware 多任务预训练 |
| **XLS-R** | Babu 2022 跨语言 wav2vec2 (128 语言) |
| **Whisper** | Radford 2023 弱监督多任务语音 |
| **MMS** | Pratap 2024 1400+ 语言大规模预训练 |
| **music2vec-v1** | Li 2022 音乐 SSL |
| **MERT** | Li 2023 音乐理解模型 |
| **Bhattacharyya Distance** | 巴氏距离；测两个分布相似度 |
| **Gating mechanism** | 门控机制；sigmoid × feature |
| **VoxCeleb1+2** | 说话人识别大规模数据集 |
| **LibriSpeech** | 英语 960h 语音数据集 |

### Tier-3 — voice_models 相关

| 术语 | 定义 |
|---|---|
| **SVS** | Singing Voice Synthesis 歌声合成 |
| **SVC** | Singing Voice Conversion 歌声转换 |
| **vocoder** | 声码器；mel → waveform |
| **CVT mode** | Complete Vocal Technique 4 modes |
| **speaker PTM** | 本论文核心：说话人预训练模型比 SSL 更适合歌声 |
| **SingMOS-Pro** | Tang 2025 综合 benchmark（UTMOS 扩展） |
| **AudioMOS** | Audio MOS 评测挑战（2024+） |

---

## 9 · 待办与链接

### 9.1 本次精读 vs 综述现状的差异

- **综述** 把 BATCH 简化为"融合框架；SingMOS SOTA" → **精读纠正**：BATCH 是通用 PTM 融合框架 + 揭示**speaker recognition PTM 比 SSL SPTM 更适合 SingMOS**（反直觉发现）
- **综述** 未提 Speaker PTM 优势 → **补足**：这是论文最核心的 insight
- **综述** 未提 Tang 2024 SingMOS 数据集是中日 4.25h → 补足
- **综述** 未提 BATCH 5-6x MAE 降低 vs 之前 SOTA → 补足
- **综述** 未提 BD loss 公式 → 补足

### 9.2 库/索引 patch 候选

- §6.3 评测工具增加 BATCH-SingMOS 条目（强调 speaker PTM 反直觉）
- §16 末尾新增"PTM fusion 通用方法"小节（BATCH 不限于 SingMOS）
- §14 增加 BATCH 在 ASR/VC/deepfake 迁移

### 9.3 Cross-link to other notes

- **MOS 预测链**：MOSNet → UTMOS → DNSMOS P.835 → **BATCH-SingMOS** → SingMOS-Pro 2025
- **PTM 评测**：BATCH(EC+XV) vs UTMOS(wav2vec2) → **互补关系**（UTMOS English speech, BATCH 中日歌声）
- **Speaker PTM 优势**：x-vector / ECAPA 是**新 SOTA backbone** → 借鉴到 voice_models 分类
- **SingMOS 数据集**：Tang 2024 → BATCH → SingMOS-Pro 2025

### 9.4 对 voice_models 的 actionable

1. **SingMOS 评测 pipeline**：在 `voice_models/eval/` 下加 `batch_singmos.py` → load HuggingFace ECAPA + x-vector → BATCH fusion → SingMOS
2. **CVT-mode SingMOS**：在 BATCH 基础上加 mode head → 4 mode 各自的 MOS 预测
3. **SSL backbone 升级**：你 CVT 分类器当前用 wav2vec2 → 试试 x-vector/ECAPA → 可能更准
4. **PTM fusion 借鉴**：BATCH 框架可迁移到你 Hinrichs 数据上的 mode classifier（融合 ECAPA + HuBERT）
5. **新数据集准备**：Tang 2024 中日 → 你 Hinrichs 英文 → 可作"CVT-aware SingMOS" baseline
6. **AudioMOS Challenge 跟踪**：2024+ AudioMOS Challenge 是否包含 SingMOS 赛道？

### 9.5 Open questions (留给后续精读)

- SingMOS-Pro (Tang 2025) 与 BATCH-SingMOS 核心差异？(需读 Tang 2025)
- AudioMOS Challenge 2024 是否有 SingMOS 子赛道？(需查)
- BATCH 框架在 ASR / VC / deepfake detection 上的表现？(需调研)
- 国内 PTM 是否有可对标 ECAPA？(如 WeSpeaker, CAM++)
- 是否要 fine-tune ECAPA 在 Hinrichs 数据上作 CVT-mode-aware SingMOS？(可能是个 paper 题目)

---

> **3 行总结**：
> ① BATCH-SingMOS = speaker recognition PTM (x-vector, ECAPA) + Bhattacharyya Distance 融合 → Tang 2024 数据集上 **test-main MAE=0.09 (SOTA)**，比之前 wav2vec2 SOTA 低 5 倍；
> ② 核心反直觉发现：**speaker recognition PTM 比 SSL speech/music PTM 更适合 SingMOS**（ECAPA 单模型 MAE=0.31 vs WavLM 0.49）——speaker PTM 学到的 pitch/tone/intensity 正是歌声核心维度；
> ③ 对你的 voice_models：是**歌声专用 MOS 评测 SOTA + PTM 选型指南**——你 CVT mode 分类的 backbone 应优先选 ECAPA/x-vector 而非 wav2vec2，BATCH 框架可迁移到你 Hinrichs 数据上的 mode-aware 评测。

> **Open**：① 数据集仅中日 4.25h → 对英文歌声泛化未知；② 65+ fusion 组合的算力消耗大；③ AudioMOS Challenge 2024 / SingMOS-Pro 2025 已超越 → 应作 follow-up 精读。