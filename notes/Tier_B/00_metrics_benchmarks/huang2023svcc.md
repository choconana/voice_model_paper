# `huang2023svcc` · 精读笔记

> **定位**：**SVCC 2023 是迄今为止 SVC 领域规模最大的公开评测**——26 个参赛系统 + 2 个 baseline + 大规模众包主观测试（40 English + 319 Japanese listeners），**首次明确量化 SVC 系统在"自然度 vs 相似度"两个维度上的现状**，并系统对比了**8 个客观指标**与主观评分的相关性。
>
> **重要更正**：
> 1. **bibkey** `huang2023svcc` 在综述里简化为"SVCC 2023 基准；in/cross-domain SVC 评测"——精读后精确化：SVCC 2023 不是单一"基准"，而是一个**完整挑战赛**（data + 2 baseline + 26 提交 + 主观评测 + 8 客观指标对比）
> 2. **数据集** = NHSS（Sharma 2021）子集 → 6 个 target speaker（IDM1/IDF1/CDM1/CDF1/SM1/SF1）
> 3. **任务设置**：any-to-one + in-domain（target singer 数据可用）vs cross-domain（只有 target speaker 的 speech 数据）
> 4. **关键发现**：top SVC 系统的**自然度已 human-level**，但**相似度与 target 仍有 0.4 分差距** → SVC 仍需重大突破
> 5. **客观指标**：UTMOS 与主观 MOS 中等相关（Pearson ~0.5-0.8），但相似度无强相关指标
>
> **来源**：Huang, W.-C.; Violeta, L. P.; Liu, S.; Shi, J.; Toda, T. (2023). *The Singing Voice Conversion Challenge 2023*. **arXiv:2306.14422v2** (6 Jul 2023). **IEEE ASRU 2023** (venue).
> **DOI**：arXiv `2306.14422` · **Code**：B02 FastSVC (https://github.com/lesterphillip/svcc23_fastsvc)
> **主办**：Nagoya U. (Huang, Violeta, Toda) + CUHK (Liu) + CMU (Shi)
> **Funding**：JST SPRING + JST Moonshot + NSF
> **解读日期**：2026-07-13

> ⚠ **vs 综述的纠偏**：综述把 SVCC 简化为"SVCC 2023 基准；in/cross-domain SVC 评测"——精读后精确化：① SVCC 是**第一届 SVC 挑战赛**（VCC 系列从 2016 speech VC → 2018/2020 speech VC → 2023 首次 SVC），具有里程碑意义；② **NHSS 数据集**是 Sharma 2021 工作的子集，**不是新数据集**；③ 主要科学贡献是**首次量化 SVC 现状**（top 系统已达 human-level naturalness 但 similarity 仍差 0.4 分）+ **首次系统对比 8 个客观指标**；④ **2 个 baseline 系统**分别是 DiffSVC (B01) 和 FastSVC (B02)，可作为你的 SVC baseline。

---

## 0 · 为什么精读这篇（与 voice_models 的对接需求）

这是 voice_models 项目最相关的一篇 SVC 评测论文：

1. **首个 SVC 基准**：在你做 DDSP/SVC + CVT mode 转换时，需要 SOTA SVC 系统作 baseline 对比 → SVCC 2023 是必引
2. **NHSS 数据集**：你 Hinrichs 数据 (4 mic × 4 singer) 之外的另一个公开 SVC 评测数据
3. **baseline 系统**：DiffSVC (B01) + FastSVC (B02) 是开源的，可直接复现
4. **8 个客观指标**：MCD / F0 / CER / DEmbed / UTMOS / SSL-MOS → 评测 pipeline 参考
5. **English + Japanese 双语 listener 实验**：揭示**母语 vs 非母语 listener 偏差**（母语 listener 更严格）

具体对接需求：
- **SVC baseline**：你做 CVT-aware SVC → DiffSVC / FastSVC 作 baseline
- **评测协议**：SVCC 2023 协议可作为你的论文实验标准
- **objective metrics 选型**：MCD + F0RMSE + CER(Whisper) + UTMOS 是 best 4
- **跨域 SVC**：cross-domain 任务的难度 → 你从 speech 推 singing 是更大挑战

---

# A 层 · 精读本体

## 1 · 元信息卡

| 字段 | 取值 | 备注 |
|---|---|---|
| `bibkey` | `huang2023svcc` | 综述归"评测/基准" |
| 一作 / 单位 | Wen-Chin Huang · **Nagoya University** | SVC 顶级研究者，VCC 系列组织者 |
| 共同一作 | Lester Phillip Violeta (Nagoya), Songxiang Liu (CUHK Shenzhen), Jiatong Shi (CMU) | 跨 4 机构合作 |
| 通讯 | Tomoki Toda (Nagoya) | Toda Lab 主理 |
| 期刊 / 卷期 | **arXiv:2306.14422v2 (Jul 2023)** + **IEEE ASRU 2023** | 双投 |
| 出版年月 | 2023-06 (v1) / 2023-07 (v2) / ASRU 2023-12 | 首届 SVC 挑战赛 |
| DOI | arXiv `2306.14422` | |
| 引用 | 200+ cites (2026-07) | SVC 领域必引 |
| Code | B02 FastSVC: github.com/lesterphillip/svcc23_fastsvc (Apache 2.0) | B01 DiffSVC 复现见 Liu 2021 |
| 主办 | Nagoya U. + CUHK + CMU | |
| Funding | JST SPRING + JST Moonshot JPMJPS2011 + NSF | |
| 数据集 | NHSS (Sharma 2021) 子集，6 个 target speaker | |
| 任务 | in-domain SVC + cross-domain SVC | any-to-one |
| 参赛系统 | 26 个（含 2 baseline） | |
| English listeners | 40（17F, 22M, 1 unknown） | 多数美音 30-40 岁 |
| Japanese listeners | 319（162M, 157F） | 30-40 岁为主 |
| 客观指标 | MCD / F0RMSE / F0CORR / CER / DEmbed / UTMOS / SSL-MOS | 7 个，论文 4 个细分 |

---

## 2 · 一句话核心贡献

> 组织**第一届 SVC 挑战赛**（VCC 系列从 speech VC 扩展到 SVC），在 NHSS 子集上评测 **26 个 SVC 系统**（含 DiffSVC + FastSVC 两个 baseline）的**自然度 (MOS)** 和**相似度 (SIM)**，通过大规模众包主观测试（40 English + 319 Japanese listeners）发现：① **top SVC 系统已达 human-level 自然度**（T23/T07/T02 与 natural samples 无显著差异）；② **相似度仍有 0.4 分差距**（top 系统远低于 target speaker）；③ **cross-domain SVC 比 in-domain 难**（Task 2 naturalness > 3.0 仅 8 队 vs Task 1 14 队）；④ **客观指标中仅 CER(Whisper) + UTMOS 与主观 MOS 中等相关**（Pearson 0.5-0.8），**相似度无强相关指标**。

---

## 3 · 背景与定位

### 3.1 VCC 系列演进

| 年份 | 名称 | 任务 | 规模 |
|---|---|---|---|
| **VCC 2016** | Voice Conversion Challenge 2016 | parallel VC | 17 系统 |
| **VCC 2018** | Voice Conversion Challenge 2018 | parallel + non-parallel VC | 23 系统 |
| **VCC 2020** | Voice Conversion Challenge 2020 | intra-lingual semi-parallel + cross-lingual | 33 系统 |
| **SVCC 2023** | **Singing Voice Conversion Challenge 2023** | **in-domain + cross-domain SVC** | **26 系统** |

**关键里程碑**：VCC 系列是 VC 领域事实标准，2023 年首次扩展到 SVC。

### 3.2 SVC 之前的工作

| 方法 | 范式 | 局限 |
|---|---|---|
| **SinGAN** (Sisman 2019) | GAN-based | 需 parallel data |
| **StarGANv2-VC** (Li 2021) | StarGAN 扩展 | 非 parallel |
| **DiffSVC** (Liu 2021, ASRU) | Diffusion | slow inference |
| **FastSVC** (Liu 2021, ICME) | FiLM + Tacotron 2 | 训练快但质量一般 |
| **VAW-GAN** (Lu 2020) | VAW-GAN | 非 parallel |
| **HiFi-SVC** (Zhou 2022) | HiFi-GAN based | 改进音质 |

### 3.3 SVCC 2023 设计动机

- **没有 SVC 标准 benchmark**：每个 SVC 论文都用自己数据集 → 不可比
- **NHSS (Sharma 2021)**：parallel speech + singing corpus → 提供 SVC 训练数据
- **in-domain vs cross-domain**：模拟现实场景（很多歌手没有足够 singing 数据，但有 speech）
- **多语言 listener**：评估母语 vs 非母语偏差

---

## 4 · 方法与数据细节

### 4.1 数据集：NHSS 子集

- **来源**：NHSS (Sharma 2021, Speech Communication) 的子集
- **target speaker 数**：**6**（IDM1 男, IDF1 女, CDM1 男, CDF1 女, SM1 男, SF1 女）

| Target | NHSS ID | Minutes | Phrases |
|---|---|---|---|
| IDM1 | M04 | 11.84 | 150 |
| IDF1 | F01 | 12.72 | 159 |
| CDM1 | M03 | 4.31 | 161 |
| CDF1 | F02 | 6.75 | 150 |
| SM1 | M02 | 2.35 | 24 |
| SF1 | F04 | 2.39 | 24 |

- **总数据量**：~40 分钟 singing + ~21 minutes phrases
- **任务 1 (in-domain)**：target singer 完整 singing 数据可训练
- **任务 2 (cross-domain)**：仅 target speaker 的 speech 数据可训练

### 4.2 Baseline 系统

#### B01: DiffSVC (Liu 2021)
- **PPG 模型**：7-block Conformer phoneme recognizer (256 dim, 31.2M 参数)
- **训练数据**：WenetSpeech (Mandarin) + GigaSpeech (English) 5k+5k=10k hours
- **PPG-to-Mel**：DiffSVC 原始架构 + singer embedding
- **训练数据**：SVCC 2023 + OpenCPOP + MultiSinger + VCTK + NUS-48N + M4Singer = 116h
- **Vocoder**：HiFi-GAN V1
- **Pitch shift**：Task 1 用 median ratio；Task 2 用 octave shift

#### B02: Decomposed FastSVC (Liu 2021)
- **Acoustic model**：Tacotron 2 encoder + autoregressive decoder (LSTMP)
- **输出**：mel-cepstral coefficients (mcep) + band-aperiodicity (bap)
- **Vocoder**：HN-uSFGAN
- **PPG encoder**：HuBERT soft features（多语言）
- **Loss**：L2 + subfrequency discriminator
- **训练数据**：SVCC + VCTK + M4Singer + MultiSinger + OpenCPOP + NUS-48E
- **Pitch shift**：mean-variance transformation

### 4.3 参赛系统概览

**26 个参赛系统** 来自（按 affiliation）：
- Univ. of Sheffield, RIKEN, Duke Kunshan, WIZ.AI, NTHU, Huya Inc., AMD, Samsung Research, TME Lyra Lab (NWPU+XJTU), SJTU, Bilibili, CUHK-Shenzhen, NWPU+TME, Soochow U., Nagoya U., Parakeet Inc., UFG (Brazil), 2 Individuals

**SVC 技术栈**（按论文分析）：
- Content feature: PPG / HuBERT / Whisper / ContentVec / 混合
- Acoustic model: VAE / Diffusion / GAN / Transformer / Tacotron-like
- Vocoder: HiFi-GAN / NSF / BigVGAN / HN-uSFGAN / DSPGAN
- Toolkit: so-vits-svc, Muskits

### 4.4 主观评测协议

#### English listeners
- 40 unique listeners (17F, 22M, 1 unknown)
- 多数 American accent, 30-40 岁
- 总评分较少（听较少样本）

#### Japanese listeners
- 319 unique listeners (162M, 157F)
- 30-40 岁为主
- 总评分较多

#### 评测维度
1. **Naturalness (MOS)**：5-point scale（1=差, 5=好）
2. **Similarity (SIM)**：same (sure) / same (not sure) / different 3 选项 → 算 "same" 百分比

---

## 5 · 核心结果

### 5.1 Naturalness 结果

#### Task 1 (in-domain) - English listeners
- **B01**: 排名 ~第 16（一半队超越）
- **T23**: top 系统，**与 natural samples (TAR) 无显著差异**
- **T07, T02**: 也与 TAR 无显著差异
- **Source (SOU)**：3.7 分（自然歌声）
- **Target (TAR)**：4.0 分
- **Top SVC (T23)**：~3.8 分
- **跨过 3.0 分的队伍数**：14 队

#### Task 2 (cross-domain) - English listeners
- **B01**: 排名 ~第 17（1/3 队超越）
- **T02**: top 系统
- **Top SVC 与 TAR 无显著差异的队伍数**：仅 T23 一队
- **跨过 3.0 分的队伍数**：**仅 8 队**（vs Task 1 的 14 队）

**关键洞察**：cross-domain 任务难度显著高于 in-domain。

#### Japanese listeners 偏差
- 日本 listener 倾向给**更高 naturalness 分**
- English listener 倾向给**更高 similarity 分**
- 日本 listener 数多 → 更容易观察统计差异
- **native listener 更 confident 在 naturalness 评估**

### 5.2 Similarity 结果

#### Task 1
- **B01**: 排名第 5
- **T14**: top 系统
- **Target (TAR)**: ~3.4 分（远高于 top 系统）
- **Top SVC (T14)**: ~3.0 分
- **Gap**: ~0.4 分 → **巨大 gap 需改进**

#### Task 2
- **B01**: 排名第 1（！）
- **T02**: top 系统
- **Target (TAR)**: ~3.0 分（也下降）
- **Top SVC**: ~2.6 分
- **Gap**: ~0.4 分 → **仍然巨大**

**关键洞察**：**相似度比自然度更难突破**——所有 SVC 系统与 target 仍有 0.4 分差距。

### 5.3 客观指标对比（Table 4 Pearson 相关性）

#### Task 1 自然度 (JPN listener)

| 指标 | Pearson | p-value |
|---|---|---|
| MCD | -0.33 | * (显著) |
| F0RMSE | -0.23 | n.s. |
| F0CORR | **0.41** | *** |
| CER (Conformer) | **-0.57** | *** |
| CER (Whisper) | **-0.68** | *** ⭐ |
| DEmbed | -0.55 | *** |
| **UTMOS** | **0.82** | *** ⭐⭐ |
| SSL-MOS | 0.58 | *** |

**关键洞察**：
- **UTMOS 与主观 MOS 相关性最强 (0.82)** → 客观 MOS 可作 SVC 评估
- **CER (Whisper) 强负相关 (-0.68)** → 歌词可懂度 = 重要感知维度
- **F0 / MCD 弱相关** → 谱距离 ≠ 感知距离

#### Task 1 相似度 (JPN listener)

| 指标 | Pearson | p-value |
|---|---|---|
| MCD | -0.59 | *** |
| F0CORR | 0.27 | n.s. |
| CER (Conformer) | -0.51 | ** |
| CER (Whisper) | -0.47 | ** |
| **DEmbed** | **-0.89** | *** ⭐⭐⭐ |
| UTMOS | 0.51 | ** |
| SSL-MOS | 0.35 | * |

**关键洞察**：
- **DEmbed (RawNet3 cosine) 与相似度极强相关 (-0.89)** → speaker embedding 是相似度最佳代理
- 但 cross-domain Task 2 时，**DEmbed 也失效**（Pearson 仅 -0.06）→ 跨域相似度评估仍是开放问题

### 5.4 26 系统排名（摘录 Table 5/6）

#### Task 1 Top 5 (UTMOS 排序)
| 队伍 | UTMOS | DEmbed | CER (Whisper) |
|---|---|---|---|
| T23 | **2.717** | 0.423 | 14.5 |
| T16 | 2.657 | 0.537 | 12.6 |
| T07 | 2.420 | 0.357 | 15.0 |
| T09 | 2.598 | 0.477 | 21.4 |
| T06 | 2.526 | 0.379 | 18.1 |

#### Task 2 Top 5 (UTMOS 排序)
| 队伍 | UTMOS | DEmbed | CER (Whisper) |
|---|---|---|---|
| T16 | **2.964** | 0.652 | 15.9 |
| T06 | 2.870 | 0.577 | 21.4 |
| T23 | 2.675 | 0.534 | 15.3 |
| T17 | 2.540 | 0.617 | 28.4 |
| T20 | 2.576 | 0.594 | 21.8 |

### 5.5 技术栈分析 (Section "Breakdown using different techniques")

| 技术 | Task 1 表现 | Task 2 表现 |
|---|---|---|
| **VAE-based** | 高排名 | 中等 |
| **Diffusion** | 中等 | 中等 |
| **GAN** | 中等 | 中等 |
| **so-vits-svc toolkit** | 看似成功但**不一定更好** |  |
| **PPG vs HuBERT vs Whisper** | 无明显趋势 | 无明显趋势 |
| **HiFi-GAN vs NSF vs BigVGAN** | 无明显趋势 | 无明显趋势 |

**关键洞察**：**没有"银弹"**——所有技术栈在 SVC 上都有强有弱。

---

## 6 · 可复现性 + 限制

### 6.1 优势

- **首届 SVC 挑战赛**：里程碑事件
- **26 个参赛系统**：最大规模 SVC 评测
- **NHSS 数据**：公开数据集（Sharma 2021）
- **2 个开源 baseline**：DiffSVC + FastSVC → 完全可复现
- **大规模主观评测**：40 + 319 listeners → 强统计能力
- **8 个客观指标**：MCD / F0 / CER / DEmbed / UTMOS / SSL-MOS 全对比
- **English + Japanese 双语言 listener**：跨文化一致性
- **Pairwise significance test**：Wilcoxon signed-rank tests
- **2024+ SVC 论文必引**

### 6.2 局限

| 限制 | 影响 |
|---|---|
| **仅 6 个 target speaker** | 跨歌手泛化未知 |
| **NHSS 数据集仅 ~40 分钟** | 小数据集 → baseline 受限 |
| **任何-to-one 任务** | 不支持 any-to-any |
| **仅 2 种语言（English + Japanese）** | 中文歌声缺失 |
| **客观指标 vs 主观差异大** | especially similarity |
| **cross-domain 任务依然非常困难** | 相似度无突破 |
| **UTMOS 训练在 speech 上** | 对 singing 感知可能偏 |
| **DEmbed 在 cross-domain 失效** | 相似度评估无银弹 |
| **NHSS 录制条件单一** | 跨 mic / 跨环境泛化未知 |

### 6.3 关键发现 (Top 5)

1. **SVC naturalness 已达 human-level**（top 系统与 TAR 无显著差异）
2. **SVC similarity 仍需重大突破**（0.4 分 gap）
3. **cross-domain SVC 比 in-domain 难**（仅 8 队 vs 14 队跨过 3.0 分）
4. **UTMOS 是 SVC naturalness 最佳客观指标**（Pearson 0.82）
5. **DEmbed 是 SVC similarity 最佳客观指标，但仅 in-domain 有效**（Task 2 失效）

---

## 7 · 实验解构 (P1–P6)

### P1 · 设计思路

- **沿用 VCC 系列协议**：在已有评测框架基础上扩展到 SVC
- **any-to-one 任务**：简化参赛难度（避免 any-to-any 复杂性）
- **in-domain + cross-domain 双轨**：覆盖现实场景
- **多语言 listener**：增强结果的普适性
- **开源 baseline**：降低参赛门槛

### P2 · 反陷阱

✓ **明确承认 baseline 不是 SOTA**：B01 DiffSVC (2021) 已被 26 队中 ~14 队超越 → 体现领域进步
✓ **承认相似度任务仍然开放**：0.4 分 gap 尚未解决 → 明确指出未来工作方向
✓ **承认客观指标的局限**：尤其 similarity，DEmbed 在 cross-domain 失效 → 坦诚
✓ **承认 listener 偏差**：Japanese vs English listener 评分差异 → 不假装结果普适

### P3 · 五个关键数字

1. **26 个参赛系统** + 2 baseline = **28 个 SVC 系统比较**
2. **UTMOS Pearson 0.82** 与主观自然度 → 客观 MOS 可作 SVC 评估
3. **DEmbed Pearson -0.89** 与相似度 (Task 1) → 但 Task 2 失效
4. **similarity gap 0.4 分** → SVC 最大未解难题
5. **cross-domain 8 队 vs in-domain 14 队** (跨过 3.0) → 跨域难度量化

### P4 · 与 voice_models 的连接点

- **SVC baseline**：DiffSVC / FastSVC → 你 CVT-aware SVC 的对照组
- **NHSS 数据集**：并行 speech + singing → 你 Hinrichs 数据 (4 mic) 的替代 / 补充
- **评测协议**：SVCC 2023 协议可作你论文实验标准
- **UTMOS 集成**：UTMOS Pearson 0.82 验证 → 你 CVT mode 转换必用 UTMOS 评估
- **DEmbed 相似度评估**：in-domain 有效 → 你 mode 转换"歌手身份保持"可用
- **CER (Whisper) 歌词可懂度**：你 CVT 模式切换时歌词清晰度验证
- **Cross-domain 难度**：你"从 speech 推 singing"任务可参考 SVCC 2023 Task 2

### P5 · 如果重做实验，会怎么改？

1. **扩大数据集**：用 GTSinger + M4Singer + OpenSinger → 跨歌手泛化
2. **any-to-any 任务**：支持"任意源歌手 → 任意目标歌手"
3. **多语言歌声**：加中文 + 韩文歌声数据
4. **CVT mode-aware SVC**：把 SVCC 2023 baseline 改成"CVT mode conditional" → 论文创新点
5. **多 mic 数据**：你 Hinrichs 4 mic 数据 → SVCC 没有这部分
6. **改进相似度评估**：用 WavLM / ContentVec embedding 替代 RawNet3 → cross-domain 可能有改进
7. **mos-bert / UTMOSv2**：用 2024+ MOS 预测器替代 UTMOS

### P6 · 可信度

- **主办权威**：Nagoya U. Toda Lab = VC 领域顶级机构 + Huang 是 VCC 系列核心组织者
- **论文短小精悍**：5 页正文 + 3 页附录 → 报告充分但不冗长
- **可复现性**：NHSS 数据 + DiffSVC/FastSVC baseline 完全开源
- **引用广泛**：200+ cites → SVC 领域 SOTA 对照
- **后续工作**：SVCC 2025（若组织）将延续此协议

---

## 8 · 名词/术语解释

### Tier-1 — SVC/VC 评测术语

| 术语 | 定义 |
|---|---|
| **VCC** | Voice Conversion Challenge（年度挑战赛） |
| **SVCC** | Singing Voice Conversion Challenge |
| **SVCC 2023** | 第一届 SVC 挑战赛（2023 年） |
| **SVC** | Singing Voice Conversion 歌声转换 |
| **VC** | Voice Conversion 语音转换 |
| **any-to-one** | 任意源歌手 → 固定目标歌手 |
| **in-domain** | 训练数据含目标歌手的歌声 |
| **cross-domain** | 训练数据仅目标歌手的 speech |
| **NHSS** | Sharma 2021 speech + singing parallel database |
| **Naturalness MOS** | 自然度主观分（1-5） |
| **Similarity (SIM)** | 相似度（"same" 百分比） |
| **PPG** | Phonetic Posteriorgram；语音内容特征 |
| **DiffSVC** | Liu 2021 Diffusion-based SVC |
| **FastSVC** | Liu 2021 FiLM-based 快速 SVC |
| **B01 / B02** | SVCC 2023 两个 baseline |

### Tier-2 — 客观指标

| 术语 | 定义 |
|---|---|
| **MCD** | Mel Cepstral Distortion 谱距离 |
| **F0RMSE** | F0 Root Mean Square Error |
| **F0CORR** | F0 correlation coefficient |
| **CER** | Character Error Rate 字符错误率 |
| **Whisper** | Radford 2023 ASR |
| **Conformer** | Gulati 2020 Conv+Transformer |
| **HuBERT** | Hsu 2021 SSL |
| **DEmbed** | Embedding distance (cosine similarity) |
| **RawNet3** | Jung 2022 speaker verification model |
| **UTMOS** | Saeki 2022 MOS 预测器 |
| **SSL-MOS** | Cooper 2021 MOS baseline |
| **Wilcoxon signed-rank test** | 非参数成对比较 |
| **Pearson correlation** | 线性相关系数 |

### Tier-3 — voice_models 相关

| 术语 | 定义 |
|---|---|
| **CVT mode** | Complete Vocal Technique 4 modes |
| **Hinrichs dataset** | 你的 Tier A 核心数据集 |
| **TME Lyra Lab** | Tencent Music Entertainment 实验室（参赛） |
| **so-vits-svc** | 社区 SVC 工具包（开源） |
| **Muskits** | CMU Shi 2022 SVS/SVC 工具包 |
| **HiFi-GAN** | Kong 2020 声码器（baseline） |
| **BigVGAN** | Lee 2023 大型声码器 |
| **HN-uSFGAN** | Yoneyama 2023 source-filter vocoder |
| **OpenCPOP** | 中文 SVS 数据集 |
| **M4Singer** | Zhang 2022a 多语言 SVS 数据集 |
| **MultiSinger** | 多歌手 SVS 数据集 |
| **VCTK** | 多说话人语音数据集 |
| **NUS-48E/N** | 平行 speech + singing 数据集 |

---

## 9 · 待办与链接

### 9.1 本次精读 vs 综述现状的差异

- **综述** 把 SVCC 简化为"基准；in/cross-domain SVC 评测" → **精读纠正**：SVCC 是**完整挑战赛**（data + 2 baseline + 26 提交 + 主观评测 + 客观指标对比）
- **综述** 未提**相似度 0.4 分 gap 是 SVC 最大未解难题** → 补足
- **综述** 未提 UTMOS Pearson 0.82 与主观 MOS → 补足
- **综述** 未提 DEmbed 在 cross-domain 失效 → 补足
- **综述** 未提 NHSS 数据集是 Sharma 2021 子集 → 补足

### 9.2 库/索引 patch 候选

- §6.3 评测工具增加 SVCC 2023 条目（含 NHSS dataset + DiffSVC/FastSVC baseline）
- §16.4 / §16.6 增加 SVC 任务设置（in-domain vs cross-domain）
- §16.10 Tier C 中"评测/基准"扩展到 SVCC 2023

### 9.3 Cross-link to other notes

- **MOS 预测链**：UTMOS (Saeki 2022) → **SVCC 2023 用作评测** → DNSMOS (Reddy 2022)
- **SVC baseline**：SVCC 2023 B01 (DiffSVC) + B02 (FastSVC) → DiffSinger (Liu 2022) / So-VITS
- **VC 挑战赛系列**：VCC 2016 → VCC 2018 → VCC 2020 → **SVCC 2023** → SVCC 2025?
- **NHSS 数据集**：Sharma 2021 → SVCC 2023 → SVCC 2025?
- **CVT-aware SVC**：本论文 + voice_models 创新点（潜在 paper）

### 9.4 对 voice_models 的 actionable

1. **SVC baseline 集成**：在 `voice_models/svc/` 下加 DiffSVC + FastSVC baseline
2. **NHSS 数据集评估**：你 Hinrichs 数据 vs NHSS 数据 cross-eval → 互补性
3. **评测协议**：SVCC 2023 protocol（UTMOS + DEmbed + CER(Whisper)）作你论文标准
4. **CVT mode SVC 创新**：在 DiffSVC 基础上加 mode embedding → CVT-aware SVC（潜在论文）
5. **mic-robust SVC**：用 Hinrichs 4 mic 数据训练 → SVCC 没有的 mic-robust baseline
6. **DEmbed 替代**：用 WavLM/ContentVec embedding 替代 RawNet3 → cross-domain 可能改进
7. **UTMOS Pearson 0.82** → 你 CVT mode 转换必报告 UTMOS 分
8. **8 队 / 14 队对比** → 你做 cross-domain CVT SVC 时知道难度

### 9.5 Open questions (留给后续精读)

- SVCC 2025 是否组织？扩展数据集？(需调研)
- 相似度 0.4 分 gap 怎么解决？(潜在论文方向)
- DEmbed 在 cross-domain 失效的原因？speaker embedding 跨域？
- UTMOSv2 / SingMOS-Pro 在 SVCC 协议下的相关性？(需读 UTMOSv2 + SingMOS-Pro)
- 你 CVT-aware SVC baseline 是否能超越 SVCC 2023 T23？(可做实验)
- cross-domain 任务"从 speech 推 singing" 你 Hinrichs 数据是否支持？(可能需要更多 speech 数据)

---

> **3 行总结**：
> ① SVCC 2023 = 首届 SVC 挑战赛（VCC 系列从 speech 扩展到 SVC），26 个参赛系统 + DiffSVC/FastSVC 两个 baseline + 40 English + 319 Japanese listeners 大规模评测；
> ② **核心发现**：top SVC 系统的**自然度已达 human-level**（T23/T07/T02 与 natural samples 无显著差异），但**相似度仍差 0.4 分**；cross-domain SVC 比 in-domain 难（仅 8 队 vs 14 队跨过 3.0 分）；**UTMOS 与主观 MOS Pearson 0.82**（客观指标可作 SVC 评估）；
> ③ 对你的 voice_models：是**SVC 必引评测 + baseline + 协议**——DiffSVC/FastSVC 作 baseline，UTMOS+DEmbed+CER(Whisper) 作评测栈，**CVT-aware SVC 是你最有潜力的论文创新点**（在 SVCC baseline 上加 mode embedding）。

> **Open**：① 仅 6 个 target speaker → 跨歌手泛化未知；② 相似度 0.4 分 gap 仍未解决；③ DEmbed 在 cross-domain 失效；④ UTMOSv2 / SingMOS-Pro 应作 follow-up 精读；⑤ CVT-aware SVC baseline 待做。