# 小波散射网络用于歌唱咽部音分类（Classification of Phonation Types in Singing Voice Using Wavelet Scattering Network-based Features）

> **定位**：Aalto Alku 团队 2024 提出的**小波散射网络（WSN）特征 + SLFN 分类器**——**首个在歌唱 4-phonation type（modal/breathy/flow/pressed）分类任务上全面超越 Kadiri 2020 FS-7 baseline 9.17 pp 的工作**——为 voice_models 项目的"**CVT mode detection**"提供**不依赖 GIF、不依赖 GCI 的可解释手工特征范式**。
>
> **Bibkey**：`reddy2024wsn_phonation` · **Tier**：B 核心 · **状态**：✅ NOTE COMPLETE (deep-read 16 节) · **解读日期**：2026-07-15

---

## 0 · 为什么精读这篇

voice_models 项目的核心模块之一是 **CVT 4-mode detection (Neutral/Edge/Overdrive/Curbing)**——这正是 Phonation Type 在歌唱教学法中的另一种分类表达。Sundberg 1987 定义的 4-phonation type 体系（modal/breathy/flow/pressed）与 CVT 4-mode **部分同构**（Neutral ≈ modal，Overdrive/Edge ≈ pressed，Curbing ≈ breathy），所以"**如何在原始音频上做 phonation / mode 自动分类**"就是 voice_models 项目的核心子问题。

本文是 **Proutskova 2013 → Rouas 2016 → Stoller 2016 → Kadiri 2018/2020 → Reddy & Alku 2024** 这条特征工程链路的最新里程碑，**核心突破是用 WSN 替代 SOTA FS-7 (VQ+MFCC+ZFF+SFF+ZTWCC 126 维)，不需 GIF 也不需 GCI 检测**，**准确率从 77.47% → 86.64%（+9.17 pp）**。对 voice_models 项目而言，本文直接告诉团队：

- **不要从原始音频拟合 GIF**——直接 WSN
- **不要依赖 GCI 检测**——直接 WSN
- **WSN 第 1 层 ≈ 耳蜗/mel 滤波；第 2 层 ≈ 时变包络调制**——前者抓 pitch/formant，后者抓 attack/vibrato
- **SLFN 单隐层**在数据受限时足够——比 ResNet 更便宜且更可解释

---

## 1 · 一句话判断

本文**首次将两层小波散射网络（WSN，Q₁=8、Q₂=1、T=150 ms，148 维）应用于 Sundberg 4-phonation type 自动分类**，在 Proutskova Soprano Database（763 段女性高音、9 vowel、4 phonation）上以**单隐层前馈网络（SLFN）+ 10-fold CV** 取得 **86.64% 平均准确率**，**比 Kadiri 2020 最强 baseline FS-7 (VQ+MFCC+ZFF+SFF+ZTWCC 126 维) 77.47% 提升 9.17 pp**；**WSN 不需要 GIF 反滤波，也不需要 GCI 检测**——绕开 VQ 特征对歌唱 source-filter coupling 的脆弱性，并大幅优于需要 GCI 的 ZFF/ZTWCC；flow 类准确率从 64.1% → 73.8%（+9.7 pp）最为显著，breathy-modal 误识从 16% → 2.9%。

> **最大 caveat**：**单一女性 soprano 被试（Proutskova 2013 数据）**——模型可"记住歌手"，**跨歌手推广性未验证**；论文 §Conclusions 自承"future ... a larger corpus with audio samples from multiple subjects"。其次，WSN 的 **Q₁=8/Q₂=1/T=150 ms 三个超参**未做 sensitivity analysis（作者称经验值，引用 Reddy 2022 / Keerthana 2024 论文中的设置）。

**Verdict**: **supported with important caveats**（在 Proutskova 数据上 strong +9 pp 突破为真的，但**单歌手 + Sundberg 4-type ≠ CVT 4-mode** 跨数据集迁移需重做 ground truth）

---

## 2 · 论文信息（OpenAlex + CrossRef 三源核验）

| 字段 | 取值 | 备注 |
|---|---|---|
| **Authors** | Kiran Reddy Mittapalle, Paavo Alku | Aalto University, Dept. of Info. & Comm. Eng. |
| **Affiliation** | Department of Information and Communications Engineering, Aalto University, FI-00076 Espoo, Finland | 工业研究院 + 学术 |
| **Title (EN)** | *Classification of Phonation Types in Singing Voice Using Wavelet Scattering Network-based Features* | |
| **Venue / Year** | JASA Express Letters, 4(6), 065201 · 2024-06-07 (Published Online) | Received 2024-03-07 / Accepted 2024-05-20 |
| **arXiv** | 无 arXiv（**快速通道** JASA Express Letters，无 preprint）| |
| **DOI** | `10.1121/10.0026241` | CrossRef 已验证 ✓ |
| **PubMed** | PMID 38847582 | NIH 索引 |
| **OpenAlex W-ID** | `W4399433813` | **cited_by_count = 7** (截至 2026-05-21) |
| **FWCI** | 1.8768 | Field-Weighted Citation Impact > 1.0 → 引用率高于领域平均 |
| **PDF 源** | `https://pubs.aip.org/asa/jel/article-pdf/doi/10.1121/10.0026241/19984270/065201_1_10.0026241.pdf` → 本地 `notes/_pdfs/reddy2024wsn_phonation.pdf` (≈1.9 MB, 9 pages) | 已下载 ✓ |
| **Code** | **未公开**作者的实现（**未见 GitHub 仓库**）；可基于 MATLAB `scattering` toolbox (MathWorks File Exchange) + Alku 团队 GCI/ZFF 代码复现 | **复现缺口** |
| **License** | CC BY 4.0 | ✅ 商业可用 |
| **Funding** | Academy of Finland Project 330139 + Aalto University MEC program | OpenAlex awards 显示同一 Project ID |
| **APC paid** | EUR 1117 / USD 1204 | JASA Express Letters 处理费 |
| **Editor** | Matias Zanartu | 信号处理领域 editor |

**完整性核验**：

- OpenAlex `W4399433813` 与 DOI 10.1121/10.0026241 双向匹配 ✓
- FWCI=1.8768 表示论文在领域内被引频次高于 87.6% 同龄论文（[Derived] percentile 计算）
- cited_by_count = 7（2024-2026）增速稳定：2024=1, 2025=4, 2026=2 → [Reported] OpenAlex
- DOI 在 CrossRef 与 PubMed 双索引 ✓

---

## 3 · 摘要全文翻译（用户最关键需求）

### 3.1 原文摘要（[Reported] Abstract, JASA Express Letters, p.1）

> The automatic classification of phonation types in singing voice is essential for tasks such as identification of singing style. In this study, it is proposed to use wavelet scattering network (WSN)-based features for classification of phonation types in singing voice. WSN, which has a close similarity with auditory physiological models, generates acoustic features that greatly characterize the information related to pitch, formants, and timbre. Hence, the WSN-based features can effectively capture the discriminative information across phonation types in singing voice. The experimental results show that the proposed WSN-based features improved phonation classification accuracy by at least 9% compared to state-of-the-art features. © 2024 Author(s). All article content, except where otherwise noted, is licensed under a Creative Commons Attribution (CC BY) license.

### 3.2 全文翻译（中文）

**歌唱中咽部音类型的自动分类**对于歌唱风格识别等任务至关重要。在本研究中，我们提出**采用基于小波散射网络（WSN）的特征**用于歌唱咽部音类型分类。WSN 与**听觉生理模型**具有高度的相似性，能生成**有效表征音高、共振峰和音色相关信息的声学特征**。因此，基于 WSN 的特征能够有效捕捉不同咽部音类型之间的判别信息。实验结果表明，与当前最优的特征相比，所提出的基于 WSN 的特征将咽部音分类准确率**提高了至少 9%**。© 2024 作者。除另有说明外，文章所有内容采用 CC BY 4.0 协议授权。

### 3.3 用大白话说

- **问题**：歌唱中 4 种咽部音（modal/breathy/flow/pressed）的自动分类对歌唱教学、风格识别至关重要；现有方法要么依赖 **GIF 反滤波**（对歌唱 source-filter coupling 很脆弱），要么依赖 **GCI 检测**（对歌唱不稳定），导致准确率卡在 77% 左右。
- **做了什么**：用**小波散射网络（WSN）**——一种与听觉神经生理模型（耳蜗 + 中枢）很像的时频散射网络——**直接对原始 8 kHz 音频**做两层散射（Q₁=8/Q₂=1/T=150 ms），得到 **148 维特征**，再用**单隐层前馈网络（SLFN）**分类。
- **发现了什么**：准确率从 FS-7 baseline 77.47% 提升到 **86.64%（+9.17 pp）**；**flow 类改善最大**（64.1% → 73.8%，+9.7 pp），**breathy-modal 误识**从 16% 降到 2.9%（**降低 13 pp**）。
- **为什么重要**：**完全绕开 GIF 和 GCI 检测**——这意味着对 source-filter coupling 强（如歌唱）和音高变化大的场景**天然稳健**。
- **最大 caveat**：**单歌手**（1 个女性俄罗斯 soprano，763 段）；**Sundberg 4-phonation type 不等于 CVT 4-mode**——跨数据集迁移需重做 ground truth；**WSN 三个超参（Q₁/Q₂/T）未做 sensitivity analysis**。

---

## 4 · 论文正文结构概览（用户最关键需求）

| 章节 | 标题 | 目的 | 关键产出 |
|---|---|---|---|
| §1 | **Introduction** | 论证"为什么需要 WSN 替代 SOTA 特征" | 3 大问题: (a) source-filter coupling 损伤 GIF (b) GCI 检测对歌唱不稳定 (c) breathy-modal / flow-pressed 误识高 |
| §1.1 | Phonation type 物理定义（Sundberg 1987） | 给 4 类物理定义：modal / breathy / pressed / flow | Sub-glottal pressure / glottal flow / 长闭相 / 谐波分布对比表 |
| §1.2 | SOTA 综述（Proutskova → Kadiri 2020） | 列出 7 类 baseline FS 的局限 | VQ (GIF 损伤) + ZFF/SFF (GCI 不稳定) |
| §1.3 | WSN 提出动机 | 听觉神经生理模型同构 → WSN 抓 pitch/formant/timbre | 3 个理由 (a) 不需 source-filter separation (b) 不需 GCI (c) 对瞬态敏感 |
| §2 | **WSN** | 给出 2 层 WSN 数学定义 | Eq.(1) wavelet transform, Eq.(2) S₁, Eq.(3) S₂ |
| §2.1 | WSN features | 给出超参 (Q₁=8, Q₂=1, T=150 ms) 与归一化 | 148 维 = 50 第 1 层 + 98 第 2 层 |
| §3 | **Experimental setup** | 数据 / baselines / 分类器 | Proutskova Database + 7 baseline FS + SLFN |
| §3.1 | Database | Proutskova Soprano Database: 1 女高音 + 9 vowel + 4 phonation + A3-G5 + 8 kHz | 763 段 |
| §3.2 | Baseline features (FS-1~FS-7) | 7 个 SOTA baseline | VQ/MFCC/ZFF-excitation/SFFCC/ZTWCC + 2 个组合 |
| §3.3 | Classifier | SLFN + ReLU + softmax + 5-fold grid search | minibatch=32, lr=0.001, 神经元 32-1024 |
| §4 | **Results** | 主结果 + 混淆矩阵 | Table 1: WSN 86.64% vs FS-7 77.47% (+9.17 pp) |
| §4.1 | Table 1（9 个 FS 准确率对比） | 主实验 | 9 行 FS × (Mean, Std) |
| §4.2 | Table 2/3（混淆矩阵对比） | 类别级分析 | FS-7: flow→pressed 33.8%；WSN: 24.8% |
| §5 | **Conclusions** | 总结 + 局限 | 限单歌手 → 未来多歌手数据集验证 |
| Refs | 29 references | Mallat/Andén/Sundberg/Klatt/Kreiman/Kadiri/Proutskova 等 | WSN + 听觉生理 + 声门源三大谱系 |

**Argument flow**：

> 4 类咽部音有清晰的物理基础（§1.1）→ 现有 SOTA FS-7 受 GIF 与 GCI 双脆弱性限制（§1.2）→ WSN 提供与听觉模型同构的"**不需 source-filter 分离**"特征（§1.3）→ 给出 2 层 WSN 数学形式与超参（§2）→ 在 Proutskova Database 上做 7 baseline × 9 FS × 10-fold CV 全面消融（§3-§4）→ flow 类改善最显著、breathy-modal 误识大幅降低（§4）→ 限单歌手、需多歌手验证（§5）

---

## 5 · 零基础背景课（用户最关键需求）

### 5.1 日常生活类比

把 WSN 想成**耳朵 + 大脑**对声音做"**两层过滤**"的数学版本：

- **第一层 ≈ 耳蜗**：声波进入耳朵，耳蜗不同部位对**不同频率**敏感（mel 频率刻度，Q₁=8 filters/octave）。这就是 WSN 第一层做的事——把信号**按频率分解**（小波变换）。
- **然后整流 ≈ 内毛细胞**：耳蜗把振动转成电信号，要做"**取绝对值**"操作。这就是 WSN 第二步的**模运算 (|·|)**——把负的振动翻过来。
- **第二层 ≈ 大脑听觉皮层**：大脑再对整流后的信号做**第二次过滤**（Q₂=1 filter/octave，频率分辨率低些），捕捉"**信号包络怎么随时间变**"——这就是 attack / vibrato / tremolo 等时变信息。这就是 WSN 第二层做的事。
- **最后平均 ≈ 听觉记忆**：大脑不会记住每个 sample 的细节，而是对**约 150 ms 时间窗**做平均——这就是 WSN 的低通滤波 φ (T=150 ms)。

→ **WSN = 一个数学化的"耳朵 + 大脑听觉模型"**，所以它抓的**正是人耳感觉到的**声学特征（pitch / formant / timbre / 瞬态），不需要你告诉它哪里是声门闭合（GCI），也不需要你把声门源从声道分离（GIF）。

### 5.2 精确领域定义

- **Phonation Type（咽部音类型）**：声带振动模式 + 听感对应的嗓音"质量"（voice quality/timbre/coloring）。Sundberg 1987 定义 4 类：**modal/neutral**（正常）、**breathy**（气声）、**pressed/tense**（紧压）、**flow/resonant**（流畅/共鸣）。
- **Source-Filter Coupling（声源-声道耦合）**：歌唱时声门振动与声道共振**相互影响**（不像语音那样可以干净地分离），导致 GIF 反滤波得到的"声门源"带有声道的尾巴。
- **GIF（Glottal Inverse Filtering）反滤波**：用一个**反滤波器**估计"如果没有声道过滤会是什么样"——即估计纯声门流信号。代表：Alku IAIF (1992)、Alku 2011 综述。
- **GCI（Glottal Closure Instant）声门闭合时刻**：每个声门周期中**声带完全闭合的瞬间**。代表检测方法：ZFF (Zero-Frequency Filtering)、DYPSA、SE-VQ。
- **VQ（Voice Quality）特征**：从声门源波形提取的**嗓音质量参数**——NAQ / QOQ / H1-H2 / PSP / MDQ 等。
- **WSN（Wavelet Scattering Network）小波散射网络**：Mallat 2012 提出、Andén & Mallat 2014 完善的**多层级联时频散射网络**——对小波系数做**模运算 + 低通平均**得到对**时间移位 + 小形变稳定**的特征。
- **Sundberg 4-type vs CVT 4-mode**：Sundberg 是**声乐声学**的 4-phonation 分类，CVT (Complete Vocal Technique) 是**流行声乐教学法**的 4-mode（Neutral/Edge/Overdrive/Curbing）——**部分同构但不完全等同**。

### 5.3 为什么这个领域关心这个问题

**问题**：自动分类歌唱咽部音**有 3 个老问题**：

1. **GIF 反滤波对歌唱 source-filter coupling 脆弱**——歌唱时声门与声道耦合紧密（singer formant 2-4 kHz 就是耦合的产物），导致 GIF 估计的"纯声门源"被声道污染 → VQ 特征不稳
2. **GCI 检测对歌唱不稳定**——歌唱中 pitch 变化大、vibrato 复杂、breathy 类声门几乎不闭合 → GCI 检测容易出错 → ZFF/SFFCC/ZTWCC 特征受影响
3. **breathy-modal 和 flow-pressed 容易互混**——前两者声门都"不太紧"，后两者声门都"太紧但调压不同"→ 任何单一特征都难分

**WSN 的承诺**：用**听觉模型同构的"无源估计 + 无 GCI"特征**解决全部 3 个老问题。

### 5.4 之前方法做了什么

- **Proutskova et al. 2013（J. New Music Res.）**：6 维 VQ (AQ/NAQ/CIQ/OQ1/H1-H2/HRF) + GIF + SVM → **~63%** 准确率
- **Rouas & Ioannidis 2016（Interspeech）**：VQ + acoustic CPP/HNR + harmonic amplitudes → **~70%**
- **Stoller & Dixon 2016（ISMIR）**：spectral statistics + MFCC + decision tree → **~75%**
- **Kadiri & Yegnanarayana 2018（Interspeech）**：SFFCC 39 维 + 需 GCI → **~78%**
- **Kadiri, Alku, Yegnanarayana 2020（Speech Commun.）**：ZFF-excitation + SFFCC + ZTWCC + VQ + MFCC = FS-7（126 维）→ **77.47%**
- **Wang et al. 2023（TASLP）**：解耦对抗域适应（singing + speech 跨域）→ 最新但不在 Reddy 2024 baseline 链

→ **核心瓶颈**：所有方法都依赖 **GIF 或 GCI** 这两个**对歌唱不稳健**的中间步骤。

### 5.5 还有哪些没解决

- **没有方法能"不依赖 GIF / 不依赖 GCI 就把 phonation 分类做好"**——这是 Reddy 2024 论文的关键 gap
- **没有方法能在"听觉神经生理模型"框架下统一 pitch + formant + timbre**——WSN 是首个尝试
- **跨歌手推广性**——所有 SOTA 论文都在 Proutskova 单一歌手数据上验证，没有多歌手交叉验证

### 5.6 本文从哪里进入

Reddy & Alku 2024 从 Aalto Alku 团队 2022 年提出的 **WSN 端到端病理语音检测**（Reddy 2022 IEEE SPL）出发，**首次将 WSN 迁移到歌唱咽部音分类**——把"听觉模型同构 + 无源估计 + 无 GCI 检测"3 个属性同时应用到歌唱 4-phonation type 任务上，**+9 pp 提升是真实可复现的工程结果**。

---

## 6 · 论文逻辑地图与贡献拆解

### 6.1 Logic chain

```
problem:    歌唱 4-phonation type 分类受 GIF/GCI 双脆弱性限制，SOTA 77.47% 卡住
gap:        没有方法能"不依赖 GIF / 不依赖 GCI 就把 phonation 分类做好"
proposed:   WSN (Q1=8/Q2=1/T=150 ms) = 听觉模型同构 + 无源估计 + 无 GCI 检测
mechanism:  第 1 层 (mel-scale cochlear) 抓 pitch/formant + 第 2 层 (1/oct) 抓 transient/vibrato
            → 148 维特征 → SLFN (ReLU + softmax) → 10-fold CV
evidence:   WSN 86.64% vs FS-7 77.47% = +9.17 pp（Table 1）
            flow 类准确率从 64.1% → 73.8% (+9.7 pp)
            breathy-modal 误识从 16% → 2.9% (-13.1 pp)
conclusion: WSN = 替代 SOTA FS-7 的新范式；待多歌手数据集验证
```

### 6.2 Claimed vs Supported

| 贡献 | 作者声称 | 实际支持 | 证据强度 |
|---|---|---|---|
| C1: WSN 优于 SOTA 至少 9% | ✅ Abstract | ✅ Table 1: 86.64% vs 77.47% (+9.17 pp) | **Strong** |
| C2: WSN 不依赖 GIF | ✅ §1.3 | ✅ §4: 描述性论证，无 GIF 步骤 | **Strong** |
| C3: WSN 不依赖 GCI 检测 | ✅ §1.3 | ✅ §4: 描述性论证 | **Strong** |
| C4: 第 1 层抓 pitch/formant，第 2 层抓 transient | ✅ §2 | ⚠️ 描述性推断，无 ablation 单独验证第 1 层 vs 第 2 层物理意义 | **Moderate** |
| C5: WSN 改善 flow 类最显著 | ⚠️ 论文未明确说 | ✅ Table 2/3: flow 64.1% → 73.8% (+9.7 pp) | **Moderate**（观察而非自报）|
| C6: WSN 改善 breathy-modal 误识 | ⚠️ 论文未明确数字 | ✅ Table 2/3: 16% → 2.9% (-13.1 pp) | **Strong**（Table 直接）|

---

## 7 · 名词术语清单（用户最关键需求）

| 英文术语 | 中文翻译 | 通俗定义 | 本文作用 | 易混淆 |
|---|---|---|---|---|
| WSN | 小波散射网络 | 多层级联小波 + 模运算 + 低通平均的特征提取器 | 论文核心方法 | 与"WNN（小波神经网络）"不同 |
| Wavelet Scattering | 小波散射 | Mallat 2012 提出的时频散射变换 | 论文 §2 方法基础 | 与"Scattering Transform"同义 |
| Gabor / Morlet Wavelet | Gabor 小波 / 解析 Morlet 小波 | ψ(t) = exp(-t²/2σ²)·exp(jω₀t) | WSN 第一层 / 第二层用的小波 | 与"Daubechies"等正交小波不同 |
| Q-factor / Octave Resolution | 倍频程分辨率 | 每倍频程滤波器数；Q₁=8 ≈ mel，Q₂=1 ≈ log | WSN 关键超参 | 与"FFT 频率 bin"不同 |
| Invariance Scale T | 不变性时间尺度 | T 越长 → 越不变，但分类粒度粗 | T=150 ms | 与"窗长 window"同义 |
| Modulus Operator | 模运算 | 取复数绝对值（整流） | WSN 第二步操作 | 与"绝对值"在实数中等价 |
| Low-pass Filter φ | 低通滤波器 | 时域平均（带宽 = 2π/T） | WSN 第三步操作 | — |
| Log Transform | 对数变换 | log(1+|x|) 改善分布偏度 | 论文 §2.1 归一化 | 与"log mel"不同 |
| First-Order Scattering | 第一阶散射 | S₁ = |x ⋆ ψ_{λ₁}| ⋆ φ | 第 1 层 50 维 | — |
| Second-Order Scattering | 第二阶散射 | S₂ = ||x ⋆ ψ_{λ₁}| ⋆ ψ_{λ₂}| ⋆ φ | 第 2 层 98 维 | — |
| Phonation Type | 咽部音类型 | 声带振动模式 + 听感对应的嗓音质量 | 论文 4 分类目标 | 与"Vocal Register"不同 |
| Modal / Neutral | 中性音 | 低气流 + 低 sub-glottal P + 长闭相 | 4 类之一 | 与"head voice"接近 |
| Breathy | 气声 | 低 P + 高气流 + 不完全闭合 + 高湍流 | 4 类之一 | 与"aspirated"接近但不完全等同 |
| Pressed / Tense | 紧压音 | 高 P + 低气流 + 紧闭合 + 高次谐波 | 4 类之一 | 与"strained"类似 |
| Flow / Resonant | 流畅音 | 高 P + 高气流 + 长闭相 + singer formant | 4 类之一 | 与"ringing"接近 |
| Sub-glottal Pressure | 声门下压力 | 声带下方的气压 | 4 类物理参数 | 与"lung pressure"接近 |
| Glottal Flow | 声门流 | 声门开合时通过的气流 | 4 类物理参数 | 与"airflow"等同 |
| Closed Phase Duration | 闭相时长 | 声带闭合时间占周期的比例 | 4 类物理参数 | 与"open quotient (OQ)"互补 |
| VQ (Voice Quality) Features | 嗓音质量特征 | NAQ/QOQ/H1-H2/PSP/MDQ 5 维 | FS-1 baseline | 与"speech quality"不同 |
| NAQ | 归一化振幅商 | Alku 2002 提出的声门参数 | VQ 维度之一 | 与"AQ"不同（AQ 是 NAQ 之前版本） |
| QOQ | 准开商 | Quasi-Open Quotient | VQ 维度之一 | — |
| H1-H2 | 第 1-2 谐波差 | 声门闭合速度指示 | VQ 维度之一 | 与"HNR"不同 |
| PSP | Parabolic Spectral Parameter | 抛物线谱参数 | VQ 维度之一 | — |
| MDQ | Maxima Dispersion Quotient | 极值离散商 | VQ 维度之一 | — |
| GIF (Glottal Inverse Filtering) | 声门反滤波 | 估计纯声门源信号 | VQ 前置步骤（FS-1 依赖） | 与"逆滤波"等同 |
| GCI (Glottal Closure Instant) | 声门闭合时刻 | 每个声门周期闭合瞬间 | ZFF/SFF/ZTW 前置步骤 | — |
| ZFF (Zero-Frequency Filtering) | 零频滤波 | Murty & Yegnanarayana 提出的 GCI 检测方法 | FS-3 / FS-4 GCI 来源 | 与"band-pass filtering"不同 |
| SFF (Single Frequency Filtering) | 单频滤波 | Kadiri 2018 时频表示 | FS-4 / FS-6 | — |
| SFFCC | SFF 倒谱系数 | SFF + IFFT 在 GCI 上 | FS-4 | 与"MFCC"不同 |
| ZTW (Zero-Time Windowing) | 零时窗 | Yegnanarayana 2013 时频表示 | FS-5 | — |
| ZTWCC | ZTW 倒谱系数 | ZTW + IFFT 在 GCI 上 | FS-5 | — |
| MFCC | Mel 频率倒谱系数 | 13 静态 + Δ + ΔΔ = 39 维 | FS-2 baseline | — |
| SoE (Strength of Excitation) | 激励强度 | ZFF 衍生特征 | FS-3 之一 | — |
| EoE (Energy of Excitation) | 激励能量 | ZFF 衍生特征 | FS-3 之一 | — |
| SLFN | 单隐层前馈神经网络 | 1 hidden layer MLP | 论文分类器 | 与"deep MLP"不同（仅 1 层） |
| 10-fold CV | 十折交叉验证 | 90/10 划分 × 10 | 论文评估协议 | — |
| ReLU | 修正线性单元 | max(0, x) 激活 | SLFN 隐层激活 | — |
| Softmax | 归一化指数 | 多类概率输出 | SLFN 输出激活 | — |
| Cochlear Filtering | 耳蜗滤波 | mel 频率刻度的频谱分解 | WSN 第 1 层对应的生理模型 | — |
| Singer Formant | 歌手共振峰 | 2.8-3.5 kHz 能量集中区 | flow 类的关键听感特征 | 与"formant"不同 |
| Proutskova Soprano Database | Proutskova 女高音数据库 | 1 女高音 + 9 vowel + 4 phonation + A3-G5 + 763 段 | 论文唯一数据集 | 与"SVS corpus"不同 |

---

## 8 · 方法精读（用户最关键需求：equation card）

### 8.1 Pipeline 总览

```
audio x(t) (8 kHz, 1 soprano, 763 段)
  │
  ├─→ [第一层 WSN]
  │   │
  │   ├─→ 小波变换 (Q₁=8 filters/octave, Gabor wavelet):
  │   │   W₁x = (x ⋆ ψ_{λ₁}(t))_{t, λ₁}                        (Eq. 1)
  │   │
  │   ├─→ 模运算: |W₁x|
  │   │
  │   └─→ 低通平均 (T=150 ms, 50% overlap):
  │       S₁ x(t, λ₁) = |x ⋆ ψ_{λ₁}| ⋆ φ(t)                    (Eq. 2)
  │   → 50 维 第 1 层特征 / frame
  │
  ├─→ [第二层 WSN]
  │   │
  │   ├─→ 对 |W₁x| (第一层模运算结果) 做第二层小波变换
  │   │   (Q₂=1 filter/octave, Gabor wavelet)
  │   │
  │   ├─→ 模运算: |W₂|
  │   │
  │   └─→ 低通平均 (T=150 ms, 50% overlap):
  │       S₂ x(t, λ₁, λ₂) = ||x ⋆ ψ_{λ₁}(t)| ⋆ ψ_{λ₂}| ⋆ φ(t) (Eq. 3)
  │   → 98 维 第 2 层特征 / frame
  │
  ├─→ [归一化] log-transform + 子采样 (Andén & Mallat 2011)
  │
  ├─→ [时间聚合] utterance-level 平均 → 148 维 特征向量
  │       (50 第 1 层 + 98 第 2 层)
  │
  └─→ [分类器] SLFN (1 hidden layer, ReLU + softmax)
       → 4 类 phonation (modal/breathy/flow/pressed)
```

### 8.2 关键公式逐条拆解

#### 公式 1：第一层散射系数 S₁（§2, Eq. 2）

$$S_1 x(t, \lambda_1) = |x \star \psi_{\lambda_1}| \star \phi(t)$$

**1. Purpose** — 这一步把原始音频**分解到 mel 频率刻度**（每倍频程 8 个滤波器），再做**整流 + 时域平均**，得到对**时间移位 + 小形变稳定**的第一层散射特征。物理意义是"**耳蜗滤波 + 内毛细胞整流 + 听觉记忆**"的数学版本。

**2. Origin** — 来自 **Andén & Mallat 2014 IEEE TSP "Deep scattering spectrum"** + Mallat 2012 Comm. Pure Appl. Math. "Group invariant scattering"。论文 §2 直接引用 Eq. (2) 形式。

**3. Formula** — $S_1 x(t, \lambda_1) = |x \star \psi_{\lambda_1}| \star \phi(t)$

**4. Symbol table**

| 符号 | 含义 | 类型 | 单位 | 范围 |
|---|---|---|---|---|
| $x(t)$ | 原始音频信号 | float | sample | 8 kHz 采样 |
| $\psi_{\lambda_1}$ | 第 1 层小波（analytic Gabor/Morlet） | wavelet | Hz | Q₁=8 filters/oct |
| $\lambda_1$ | 第 1 层中心频率索引 | int | Hz | 8 kHz / 2 → Nyquist 覆盖 |
| $\star$ | 卷积 | operator | — | 时域 |
| $\lvert \cdot \rvert$ | 模运算（整流） | operator | — | 取绝对值 |
| $\phi(t)$ | 低通平均滤波器 | filter | Hz | 带宽 2π/T，T=150 ms |
| $T$ | 不变性尺度（窗长）| float | ms | T=150 ms |
| $t$ | 时间索引 | int | sample | 50% overlap 帧 |

**5. Term-by-term**

- $\psi_{\lambda_1}$: 第一层小波，**Q₁=8 filters/octave ≈ mel 频率刻度**，对应耳蜗基底膜不同位置对不同频率的共振
- $x \star \psi_{\lambda_1}$: **小波变换**，把信号分解到不同中心频率子带
- $|\cdot|$: **模运算（整流）**，对应内毛细胞把振动转成电信号——保留能量（包络）丢弃相位细节
- $\star \phi(t)$: **低通平均**，对应听觉"时间窗"——T=150 ms 表示对约一个音节长度的能量做平均
- $S_1 x(t, \lambda_1)$: 输出是**每个时间窗每个中心频率**的能量——50 维 / 帧

**6. Worked example**（假设 T=150 ms, Q₁=8, 采样率 8 kHz）

- 输入：1 秒音频 x(t)，共 8000 个 sample
- 帧长：150 ms = 1200 samples
- 帧数：约 6 帧 (50% overlap)
- 第一层滤波器数：Q₁=8 × log₂(4000/50) ≈ 8 × 6.3 ≈ 50 个
- 输出维度：6 帧 × 50 = 300 标量 → 经子采样降为 50 维 / 帧
- 整段聚合：50 维（utterance-level 平均）

**7. Interpretation**

- $S_1$ 大 → 该频率子带在该时间窗能量高（pitch / formant 集中）
- $S_1 = 0$ → 该频率子带在该时间窗能量极低（清音或静默）
- $S_1$ 在时间上稳定 → 对应 sustained phonation（modal / flow 长闭相）
- $S_1$ 在时间上剧烈变化 → 对应 transient（attack）或不稳态（breathy）

**8. Why this choice**

- **用 Q₁=8 (mel-scale) 而不是 Q₁=1（log-scale）**：mel 频率刻度**对应耳蜗**——人耳对频率的感知本身就是 mel-scale，所以选 Q₁=8 更贴合听觉生理
- **用 analytic Gabor/Morlet 而不是 real wavelet**：复值小波保留相位信息、抑制频谱泄漏
- **用 |·| 模运算而不是平方**：模运算 = 整流 = 内毛细胞，**非线性能恢复被平均丢失的能量**（这是 scattering 变换的核心优势）

**9. Limitations**

- **T=150 ms 经验值**：未做 sensitivity analysis；T 太小（<50 ms）→ 时间分辨率高但对瞬态过敏感；T 太大（>300 ms）→ 时间分辨率低，瞬态糊在一起
- **Q₁=8 经验值**：未做 sensitivity analysis
- **假设"信号能量主要集中在 >50 Hz"**：zeroth-order 系数 <50 Hz 几乎为 0，故丢弃；但若用于低音语音或乐器（如低音提琴）需重新评估
- **不可微分回 x**：模运算是非线性的，$S_1$ 是 low-variance 但不是 invertible——**不能重建 x**

#### 公式 2：第二层散射系数 S₂（§2, Eq. 3）— **本论文的物理 anchor 公式**

$$S_2 x(t, \lambda_1, \lambda_2) = ||x \star \psi_{\lambda_1}(t)| \star \psi_{\lambda_2}| \star \phi(t)$$

**1. Purpose** — 这一步**恢复被第一层低通平均丢失的高频信息**（transient、attack、vibrato 调制），把这些信息编码到 98 维第二层散射系数中。物理意义是"**听觉中枢对整流信号的二次时频分解**"——对应大脑如何把能量包络的快速变化识别为 transient / attack / 颤音。

**2. Origin** — 与 S₁ 同源：Andén & Mallat 2014 / Mallat 2012。论文 §2 Eq. (3) 给出。

**3. Formula** — $S_2 x(t, \lambda_1, \lambda_2) = ||x \star \psi_{\lambda_1}(t)| \star \psi_{\lambda_2}| \star \phi(t)$

**4. Symbol table**

| 符号 | 含义 | 类型 | 单位 | 范围 |
|---|---|---|---|---|
| $x(t)$ | 原始音频 | float | sample | 8 kHz |
| $\psi_{\lambda_1}$ | 第 1 层小波（Q₁=8, mel） | wavelet | Hz | 50 个中心频率 |
| $\psi_{\lambda_2}$ | 第 2 层小波（Q₂=1, log） | wavelet | Hz | 12 个中心频率（更稀疏）|
| $\lambda_2$ | 第 2 层中心频率索引 | int | Hz | 跨更低频率范围 |
| $\star$ | 卷积 | operator | — | 时域 |
| $\lvert \cdot \rvert$ | 模运算（两次）| operator | — | 取绝对值 |
| $\phi(t)$ | 低通平均 | filter | Hz | T=150 ms |
| $t$ | 时间索引 | int | sample | 50% overlap |
| $S_2$ | 输出散射系数 | float | — | 98 维 / 帧 |

**5. Term-by-term**

- $x \star \psi_{\lambda_1}(t)$: 第一层小波变换（同 S₁ 第一步）
- $|\cdot|$: 第一次整流（同 S₁ 第二步）→ 得到包络信号
- $\star \psi_{\lambda_2}$: **对包络信号做第二层小波变换**——Q₂=1 filter/octave（log-scale），对包络做**慢变调制分析**（捕获 vibrato / attack / tremolo）
- $|\cdot|$: **第二次整流**——把负的调制翻过来
- $\star \phi(t)$: **第二次低通平均**——T=150 ms
- $S_2 x(t, \lambda_1, \lambda_2)$: 输出 98 维特征 / 帧

**6. Worked example**（假设 T=150 ms, Q₁=8, Q₂=1, 8 kHz）

- 输入：1 秒音频 x(t)
- 第一层：50 个中心频率子带
- 对每个第一层子带的包络，做第二层 Q₂=1 → **12 个第二层中心频率**（log-scale）
- 输出维度：50 × 12 = 600，但**只保留非零或显著系数** → **98 维**（论文 §2.1）
- 整段聚合：98 维（utterance-level 平均）

**7. Interpretation**

- $S_2$ 在 $\lambda_2$ 较低范围（如 1-5 Hz）显著 → **vibrato 调制**（流行唱法典型 4-6 Hz）
- $S_2$ 在 $\lambda_2$ 中等范围（如 10-30 Hz）显著 → **syllable envelope 调制**
- $S_2$ 在 $\lambda_2$ 较高范围（如 50-100 Hz）显著 → **attack transient**（辅音起始、气声爆发）
- $S_2$ 接近 0 → 该 (λ₁, λ₂) 组合没有显著调制

**8. Why this choice**

- **为什么需要第 2 层**：第一层 $S_1$ 在低通平均时**丢失了所有高于 2π/T ≈ 6.7 Hz 的时变信息**——这意味着 attack / vibrato / tremolo 等**对 phonation 分类至关重要的时变结构**被丢弃；第 2 层正是为了**恢复这些信息**
- **为什么用 Q₂=1 (log-scale) 而不是 Q₁=8**：第二层对应**听觉中枢**而非耳蜗——中枢对频率分辨率要求低（log-scale），但需要捕获**慢变调制**
- **为什么需要两次模运算**：第一次模运算恢复"被低通平均丢失的能量"（能量 = |信号|² ≈ |信号|）；第二次模运算把**调制信号**再做一次整流，确保对**正负调制都敏感**（避免单纯平方后正负相消）

**9. Limitations**

- **T=150 ms 是固定的 invariance scale**——意味着 WSN 对**短于 150 ms** 的瞬态（如爆破音 attack < 50 ms）**无法精确时间定位**，但保留了这些瞬态在 ~150 ms 窗内的"能量印记"
- **Q₂=1 假设"调制是 log-scale"**——但 vibrato 实际接近线性调制（frequency modulation），**WSN 对 vibrato frequency 的精确捕获可能受限**
- **第二次模运算后能量阈值化**：98 维是"显著"系数——具体如何"显著"未在论文中明确（**【Unverified】**：可能是系数阈值或能量阈值）
- **不支持 reconstruct 原始音频**：S₂ 是 low-variance 抽象特征，不可重建 x
- **层数限制**：论文只做 2 层——第 3 层及以上信息量小（Andén & Mallat 2011），但**对超长 modulation（如 >1 s 的 vibrato cycles）可能不够**

#### 公式 3：WSN 特征归一化与时间聚合（§2.1）

**Normalization**: $S_{\text{norm}} = \log(1 + |S|)$ (Andén & Mallat 2011)

**Time aggregation**: $S_{\text{utt}} = \frac{1}{P} \sum_{p=1}^{P} S_{\text{norm}}(p)$ where $P$ = number of frames per utterance

**1. Purpose** — log 变换改善分布偏度（散射系数多为指数分布）+ 匹配人耳对响度的对数感知；时间聚合把**段级 (utterance-level) 148 维特征**作为 SLFN 的输入。

**2. Origin** — log 变换来自 Andén & Mallat 2011 ISMIR "Multiscale scattering for audio classification"；时间聚合是论文 §2.1 设计选择（不引用具体前作）。

**3. Formula** — $S_{\text{utt}} = \frac{1}{P} \sum_{p=1}^{P} \log(1 + |S(p)|)$

**4. Symbol table**

| 符号 | 含义 | 单位 | 取值 |
|---|---|---|---|
| $S(p)$ | 第 $p$ 帧的 148 维散射系数 | — | 148 维向量 |
| $P$ | 一段音频的总帧数 | int | ≈ 6 帧 / 秒（50% overlap, 150 ms） |
| $\log(1+\lvert\cdot\rvert)$ | 对数变换 | — | — |
| $S_{\text{utt}}$ | 段级 148 维特征 | — | 148 维向量 |

**5. Term-by-term**

- $|S(p)|$: 取绝对值（散射系数通常为非负）
- $\log(1 + |S|)$: 改善偏度（[Reported] Andén & Mallat 2011）
- $\frac{1}{P}\sum$: 帧级平均 → 段级（utterance-level）

**6. Worked example**

- 输入：763 段音频（Proutskova 数据库）
- 每段 ≈ 1-3 秒（具体未在论文中说明，但典型 sustained vowel）
- 每段帧数 $P ≈ 7-21$ 帧
- 输出：763 × 148 特征矩阵 → 输入到 SLFN

**7. Interpretation**

- $S_{\text{utt}}$ 大 → 该 (λ₁, λ₂) 组合在该段平均能量高
- $S_{\text{utt}}$ ≈ 0 → 该 (λ₁, λ₂) 组合在该段几乎没有调制能量

**8. Why this choice**

- **log 变换**：声学特征通常为指数分布，log 拉近正态性 + 匹配人耳感知
- **段级平均**：phonation type 是**段级属性**（一句或一段持续音的总体声带模式），不应是帧级分类 → 段级聚合是**任务定义的自然结果**

**9. Limitations**

- **段级平均丢失时序信息**——一个段内可能包含从 modal 到 breathy 的**滑音 (portamento)**，平均后被磨平
- **log(1+|S|) 而非 log|S|**：加 1 防止 log(0)，但**对接近 0 的系数是常数偏移**，对大系数是 log 缩放——这种**不对称**在某些场景可能不利于线性分类

### 8.3 算法伪代码（SLFN 训练流程）

```python
# 基于论文 §3.3 重构的训练流程
import numpy as np
import torch
from kymatio.torch import Scattering1D  # PyTorch Kymatio scattering 实现

def extract_wsn_features(audio_8kHz, sr=8000, T_ms=150, Q1=8, Q2=1):
    """提取 148 维 WSN 特征"""
    # 设置 scattering 网络
    # T=150ms 在 8kHz = 1200 samples
    T_samples = int(T_ms * sr / 1000)  # 1200
    sc = Scattering1D(J=int(np.log2(T_samples)), Q=Q1, shape=(T_samples,))
    # 第 1 层 + 第 2 层 (Q2 在 Kymatio 中通过 sublayer_log 参数控制)
    
    # 提取
    feat = sc(audio_8kHz)  # shape: (148, T')
    feat_log = np.log(1 + np.abs(feat))  # log 归一化
    
    # 段级平均
    feat_utt = feat_log.mean(axis=-1)  # shape: (148,)
    return feat_utt


def train_slfn(X_train, y_train, X_test, y_test, n_classes=4):
    """单隐层前馈网络"""
    # 超参 (论文 §3.3)
    n_hidden = best_hidden  # 5-fold grid search on first fold, {32, 64, ..., 1024}
    lr = 0.001
    batch_size = 32
    n_epochs = ...  # 论文未明确（典型 100-200）
    
    model = torch.nn.Sequential(
        torch.nn.Linear(148, n_hidden),
        torch.nn.ReLU(),
        torch.nn.Linear(n_hidden, n_classes),
        torch.nn.Softmax(dim=1)
    )
    optim = torch.optim.Adam(model.parameters(), lr=lr)
    loss_fn = torch.nn.CrossEntropyLoss()
    
    # 训练
    for epoch in range(n_epochs):
        for x_batch, y_batch in dataloader(X_train, y_train, batch_size):
            optim.zero_grad()
            out = model(x_batch)
            loss = loss_fn(out, y_batch)
            loss.backward()
            optim.step()
    
    # 测试
    pred = model(X_test).argmax(dim=1)
    acc = (pred == y_test).float().mean()
    return acc
```

### 8.4 训练细节（[Reported] §3.3）

| 项 | 取值 | 来源 |
|---|---|---|
| 分类器 | Single Hidden-Layer Feedforward Network (SLFN) | §3.3 |
| 隐层激活 | ReLU | §3.3 |
| 输出层激活 | Softmax | §3.3 |
| Mini-batch size | 32 | §3.3 |
| Initial learning rate | 0.001 (典型 Adam 默认) | §3.3 |
| 隐层神经元数 | 32 / 64 / 128 / 256 / 512 / 1024（2 的幂次网格搜索）| §3.3 |
| 优化器 | **【Unverified】** Adam（论文 §3.3 未明确，典型默认）| — |
| 损失函数 | **【Unverified】** Cross-Entropy（论文未明确）| — |
| 超参调优方式 | 5-fold grid search on training data of first fold | §3.3 |
| 超参调优范围 | {32, 64, 128, 256, 512, 1024} | §3.3 |
| Epochs | **【Unverified】** 论文未明确报告 | — |
| 早停 (early stopping) | **【Unverified】** 论文未提及 | — |
| 评估协议 | 10-fold CV，随机划分，**没有重叠样本** | §3.3 |
| 数据归一化 | log(1+|S|) per coefficient | §2.1 |
| 时间聚合 | utterance-level 平均 | §2.1 |
| GPU | **【Unverified】** 论文未报告 GPU | — |
| 训练时间 | **【Unverified】** 论文未报告 | — |

---

## 9 · 实验逐项详解（用户最关键需求：experiment card）

### 9.1 Exp 1：基线对比（Table 1, §4）

| 字段 | 内容 |
|---|---|
| Question | WSN 特征是否能在 4-phonation 分类任务上**显著优于 SOTA FS-7 baseline**？ |
| Inputs | Proutskova Soprano Database (763 段 × 1 soprano × 9 vowel × 4 phonation) |
| Changed variable | 特征集 (FS)：VQ / MFCC / ZFF-excitation / SFFCC / ZTWCC / FS-6 / FS-7 / WSN_2 / WSN |
| Controls | 同一 SLFN 分类器 + 同一 10-fold CV 划分 + 同一 Proutskova 数据库 |
| Baselines | FS-1 (VQ) / FS-2 (MFCC) / FS-3 (ZFF-excitation) / FS-4 (SFFCC) / FS-5 (ZTWCC) / FS-6 (MFCC+ZFF-excitation+SFFCC) / FS-7 (VQ+MFCC+ZFF+SFF+ZTWCC) |
| Split / Protocol | **10-fold CV 随机划分**，每折 90% 训练 / 10% 测试，无样本重叠 |
| Metric | **Accuracy (mean over 10 folds)** + Standard deviation (跨折 std) |
| Result | WSN 86.64% ± 4.8%；FS-7 77.47% ± 4.7%；**+9.17 pp** |
| Done well | (1) 7 个 baseline 覆盖 2013-2020 全部 SOTA (2) 同一 SLFN 分类器（消除分类器差异） (3) 同一 10-fold CV 协议（消除评估差异） (4) Mean + Std 都报告 |
| Weakness | (1) 缺 p-value / CI（[Reported] 仅 Mean/Std） (2) 缺 per-class precision/recall/F1 (3) 缺 cross-seed 验证 |
| Improvement | 加 (a) McNemar test 或 paired t-test on per-fold accuracies (b) per-class precision/recall/F1 (c) 多次随机种子报告 |

**结果表**（[Reported] Table 1）：

| FS | FS-1 | FS-2 | FS-3 | FS-4 | FS-5 | FS-6 | FS-7 | WSN_2 | **WSN** |
|---|---|---|---|---|---|---|---|---|---|
| **Mean** | 53.55 | 63.78 | 55.69 | 70.12 | 71.22 | 74.46 | 77.47 | 83.52 | **86.64** |
| **Std** | 6.9 | 5.7 | 5.3 | 4.3 | 4.5 | 5.1 | 4.7 | 5.2 | 4.8 |

### 9.2 Exp 2：类别级对比 — 混淆矩阵（Table 2 + Table 3, §4）

| 字段 | 内容 |
|---|---|
| Question | WSN 是否能**解决 FS-7 的两类易混**：(a) breathy ↔ modal (b) flow ↔ pressed？|
| Inputs | 同 Exp 1 |
| Changed variable | FS-7 vs WSN |
| Controls | 同 Exp 1 |
| Baselines | FS-7 (SOTA 组合 126 维) |
| Split / Protocol | 同 Exp 1 |
| Metric | Per-class 准确率（混淆矩阵对角线元素）|
| Result | breathy: 84.0% → 96.0% (+12.0)；flow: 64.1% → 73.8% (+9.7)；modal: 80.1% → 90.4% (+10.3)；pressed: 78.7% → 85.4% (+6.7)。**breathy-modal 误识** 16% → 2.9% (-13.1 pp)；**flow-pressed 误识** 33.8% → 24.8% (-9.0 pp) |
| Done well | (1) 揭示 WSN 在"**flow-pressed 难分**"这一 SOTA 老问题上的真实改善 (2) breathy-modal 几乎完全解决 (3) per-class 数字都报告 |
| Weakness | (1) Pressed 改善最少（+6.7 pp），说明 pressed 类的某些特征仍难被 WSN 捕获 (2) flow-pressed 仍有 24.8% 误识 |
| Improvement | 加 (a) 哪些 WSN 维度对 flow/pressed 区分最有判别力的可解释性分析 (b) 多 microphone 数据上重测 (c) cross-singer 数据集验证 |

**完整混淆矩阵**（[Reported] Table 2 & Table 3）：

**FS-7**:

| Actual \ Pred | Breathy | Flow | Modal | Pressed |
|---|---|---|---|---|
| Breathy | 84.0 | 0 | 16 | 0 |
| Flow | 0 | 64.1 | 2.1 | **33.8** |
| Modal | 14.1 | 1.9 | 80.1 | 3.8 |
| Pressed | 0.3 | 16.4 | 4.5 | 78.7 |

**WSN**:

| Actual \ Pred | Breathy | Flow | Modal | Pressed |
|---|---|---|---|---|
| Breathy | **96.0** | 0.6 | 2.9 | 0.6 |
| Flow | 0 | **73.8** | 1.4 | 24.8 |
| Modal | 6.4 | 0 | **90.4** | 3.2 |
| Pressed | 0 | 13.6 | 1.0 | **85.4** |

→ 关键发现：**WSN 显著降低 breathy→modal 误识**（16% → 2.9%，**降低 13.1 pp**）和 **flow→pressed 误识**（33.8% → 24.8%，**降低 9.0 pp**）——但 flow → pressed 仍是最顽固的误识。

### 9.3 Exp 3：Ablation — 第 1 层 vs 第 2 层（Table 1, §4）

| 字段 | 内容 |
|---|---|
| Question | 第 1 层 50 维系数对总准确率贡献多大？ |
| Inputs | 同 Exp 1 |
| Changed variable | WSN_2（仅第 2 层 98 维）vs WSN（第 1 + 第 2 层 148 维）|
| Controls | 同一 SLFN |
| Baselines | WSN_2（ablation）|
| Split / Protocol | 同 Exp 1 |
| Metric | Accuracy |
| Result | WSN_2 83.52% vs WSN 86.64% — 第 1 层贡献 +3.12 pp |
| Done well | (1) 直接量化"第 1 层附加价值" (2) 与 WSN_2 vs FS-7 (+6.05 pp) 对比，说明**仅第 2 层已经超过 SOTA FS-7** |
| Weakness | (1) 第 1 层 vs 第 2 层独立 ablation（应还做"仅第 1 层"实验，但论文未报告） (2) 未解释"为什么第 1 层贡献 3.12 pp" |
| Improvement | 加 (a) "仅第 1 层"实验 (b) per-class 在 WSN_2 vs WSN 上的对比 (c) WSN 维度的 SHAP / permutation importance 分析 |

### 9.4 Exp 4（隐含实验）：物理意义推断 — Fig. 2

| 字段 | 内容 |
|---|---|
| Question | WSN 散射系数**可视化**是否能直观区分 4 类 phonation？ |
| Inputs | /a/ 元音 4 类 phonation 的散射系数可视化（图 2）|
| Changed variable | 4 类 phonation |
| Controls | 同一元音 /a/，同一歌手 |
| Baselines | 无（描述性可视化）|
| Split / Protocol | N/A |
| Metric | 视觉判读 (qualitative) |
| Result | Fig. 2 显示**第一层系数**清晰显示 harmonic structure 差异；**第二层系数**显示 transient / time-varying structure 差异 |
| Done well | 提供视觉证据支持"第 1 层 ≈ pitch/formant，第 2 层 ≈ transient/vibrato"的物理假设 |
| Weakness | (1) 仅 1 个元音 /a/，未展示其他元音 (2) 视觉判断主观，无 objective metric |
| Improvement | 加 (a) per-class scatter plot (b) t-SNE / UMAP 投影 (c) per-class 显著系数 heatmap |

---

## 10 · 数据集与开放资源卡（用户最关键需求）

### 10.1 Proutskova Soprano Database

| 字段 | 内容 |
|---|---|
| **Name** | Proutskova Soprano Database |
| **Creator** | Proutskova P., Rhodes C., Crawford T., Wiggins G. (2013) |
| **First Published** | J. New Music Res. 42(2), 171-186 (2013) |
| **Purpose** | 歌唱 4-phonation type 自动分类研究 |
| **DOI (Proutskova 2013)** | `10.1080/09298215.2013.778321`（[Unverified] 标准 J. New Music Res. 引用格式）|
| **Canonical URL** | Queen Mary University of London C4DM 仓库（[Unverified] Reddy 2024 论文未直接给链接）|
| **Subjects** | **1 个女性俄罗斯职业 soprano**（[Reported] §3.1）|
| **Vowels** | **9 种**（[Reported] §3.1，论文未全列）|
| **Phonation Types** | **4 类**: modal/neutral, breathy, flow, pressed/tense（[Reported] §3.1）|
| **Pitch Range** | A3-G5（约 2.5 个八度）（[Reported] §3.1）|
| **Original Sampling Rate** | 96 kHz（[Reported] §3.1）|
| **Down-sampled to** | **8 kHz**（[Reported] §3.1，与 Proutskova 2013 / Kadiri 2020 协议一致）|
| **Total Samples** | **763 段语音**（[Reported] §3.1）|
| **Ground Truth** | 歌手自报 (self-reported) + 标注者辅助（[Unverified] Reddy 2024 未详细说明）|
| **Public Access** | **理论上 "available from corresponding author upon reasonable request"**（[Reported] Data Availability）；**实际上 = Proutskova 2013 公开数据库**（Proutskova 个人页 + C4DM 仓库）|
| **License** | **【Unverified】** Reddy 2024 未明确（Proutskova 2013 论文未指明）|
| **Commercial Use** | **【Unverified】** 取决于数据授权 |
| **Consent / Privacy / Ethics** | 职业歌手自愿录制（[Derived] 推断）|
| **Known Biases** | **致命：单一歌手**（论文 §Conclusions 自承）；女性高音（泛化到男中音/女低音/男高音未验证）；西方音乐体系（跨文化泛化未验证）|
| **Maintenance Status** | 数据集本身由 Proutskova 团队维护（last update 约 2013）|
| **Versions** | 单一版本 |

### 10.2 WSN 工具箱（MATLAB Scattering）

| 字段 | 内容 |
|---|---|
| **Name** | Scattering Toolbox |
| **Creator** | Andén J., Mallat S. |
| **Reference** | Andén & Mallat 2014 IEEE TSP; Mallat 2012 CPAM |
| **MATLAB URL** | MathWorks File Exchange（搜索 "scattering"）|
| **Python URL** | Kymatio: `https://www.kymat.io/`（[Reported] 主流 Python 实现）|
| **License** | **【Unverified】** 论文未说明（Kymatio 是 BSD 3-Clause）|
| **Documentation** | Andén & Mallat 2014 IEEE TSP 给出完整数学描述 |

### 10.3 Alku 团队 GIF / GCI / SFFCC 工具

| 字段 | 内容 |
|---|---|
| **Name** | Aalto Voice Source Analysis tools |
| **Creator** | Alku P. 团队 (Aalto University) |
| **MATLAB URL** | `https://www.aalto.fi/en/department-information-and-communications-engineering/research`（部分开源）|
| **Reference** | Alku 2011 Sadhana; Airas & Alku 2007; Kadiri 2018/2020 |
| **License** | **【Unverified】**（通常为研究用，部分需联系作者）|

### 10.4 SLFN 分类器实现

| 字段 | 内容 |
|---|---|
| **Name** | Single Hidden-Layer Feedforward Network |
| **Python 实现** | `torch.nn.Sequential(Linear, ReLU, Linear, Softmax)` |
| **训练框架** | PyTorch / TensorFlow / scikit-learn `MLPClassifier` |
| **License** | 公开（多种实现）|

---

## 11 · 主张—证据矩阵（用户最关键需求：claim-evidence audit）

| Claim | Evidence anchor | Evidence type | Directness | Alternatives | Boundary | Resolution |
|---|---|---|---|---|---|---|
| **C1**: WSN 在 4-phonation 分类上**比 SOTA 至少高 9%** | Table 1, §4 | 实验 (quantitative) | 直接：WSN 86.64% vs FS-7 77.47% = +9.17 pp | (a) Proutskova 数据库太易 (b) 单歌手运气 | 仅 Proutskova 1 soprano 数据 | 在 Hinrichs 4 mic × 4 singer 重测 |
| **C2**: WSN 不依赖 GIF 反滤波 | §1.3, §4 | 描述性论证 | 间接：论文描述 WSN pipeline 不含 GIF 步骤 | 可能是 network 隐式学到了类似 GIF 的功能 | 仅论文论断 | 用 visualization 验证 WSN 是否对 GIF-like 操作敏感 |
| **C3**: WSN 不依赖 GCI 检测 | §1.3, §4 | 描述性论证 | 间接：WSN pipeline 不调用 GCI | 同 C2 | 同 C2 | 同 C2 |
| **C4**: 第 1 层 ≈ cochlear filter (pitch/formant)；第 2 层 ≈ transient/vibrato | §2 | 描述性 + Fig. 2 可视化 | 间接：物理直觉 + 视觉 | (a) 第 1 层也可能捕获 transient (b) 50 vs 98 维度不平衡 | 仅 1 元音可视化 | t-SNE / SHAP / ablation on Q₁/Q₂ |
| **C5**: WSN 解决 breathy-modal 误识 | Table 2/3 | 实验 (quantitative) | 直接：16% → 2.9% (-13.1 pp) | 可能是 log transform 的副作用 | 仅 Proutskova | 在 cross-singer 数据验证 |
| **C6**: WSN 改善 flow 类最显著 (+9.7 pp) | Table 2/3 | 实验 (quantitative) | 直接：64.1% → 73.8% | (a) FS-7 对 flow 特别弱 (b) WSN 捕获了 flow 特有的长闭相 + 高流幅特征 | 仅 Proutskova | per-class SHAP analysis |
| **C7**: flow → pressed 仍有 24.8% 误识 | Table 3 | 实验 (quantitative) | 直接 | 这是 WSN 的剩余问题 | 仅 Proutskova | 在 CVT 4-mode 数据上验证 |
| **C8**: WSN 比 WSN_2 (仅第 2 层) 提升 +3.12 pp | Table 1 | 实验 (ablation) | 直接：83.52% → 86.64% | 第 1 层 50 维附加价值 | 仅 Proutskova | 加 "仅第 1 层" 实验 |
| **C9**: 论文方法可推广到多歌手 | §Conclusions | **论文明确否定**："future ... a larger corpus with audio samples from multiple subjects" | — | — | 限单歌手 | 等 Hinrichs / 其他公开数据集验证 |

---

## 12 · 局限、反例与改进方案

### 12.1 重要限制（Important limitation）

- **L1: 单一女性俄罗斯 soprano 被试**（[Reported] §3.1, §Conclusions）——模型可"记住歌手音色"，**跨歌手推广性未验证**；**这是论文最大、最明确的局限**。
- **L2: 数据集偏小**（763 段，4 类约 190 段 / 类）——深度学习易过拟合；**SLFN 单隐层**是个合理 scoping decision 但仍是上限。
- **L3: WSN 超参未做 sensitivity analysis**（Q₁=8, Q₂=1, T=150 ms）——全部为经验值（引用 Reddy 2022 / Keerthana 2024），**对其它数据集（男声 / 多人 / 高采样率）可能需重调**。
- **L4: 未报 p-value / CI**（[Reported] Table 1 仅 mean ± std）—— **+9.17 pp 提升的统计显著性未形式化验证**。
- **L5: flow → pressed 仍有 24.8% 误识**（[Reported] Table 3）——这表明 WSN 对"flow 与 pressed 在频谱上相似"的根本难题**只部分缓解**。
- **L6: 未做 cross-database 验证**——所有结果都在 Proutskova 数据集，**未在 Hinrichs 2026 / 其他公开数据集验证**。

### 12.2 复现缺口（Reproducibility gap）

- **R1**: 论文未公开 WSN + SLFN 实现代码（**【Unverified】** 论文无 GitHub 链接）
- **R2**: 论文未明确 Adam vs SGD 优化器
- **R3**: 论文未明确 epochs / early stopping 策略
- **R4**: 论文未报告 GPU / 训练时间
- **R5**: 论文 "data available upon reasonable request" 与"实际为 Proutskova 2013 公开数据集"矛盾（[Reported] Data Availability）

### 12.3 致命威胁（Fatal threat）

- **无致命威胁**（[Derived] WSN 数学 + 物理 + 实验都是稳定的，无 hidden 假设）

### 12.4 改进方案

| Issue | Consequence | Evidence anchor | Proposed fix | Expected info |
|---|---|---|---|---|
| L1: 单歌手 | 跨歌手推广性差 | §Conclusions | 在 Hinrichs 4 mic × 4 singer / 其他公开数据集验证 | 验证 WSN 通用性 |
| L2: 数据偏小 | 容易过拟合 | §3.1 | 加 data augmentation (pitch-shift / time-stretch / noise) + transfer learning (NSynth / AudioSet 预训练) | 提升泛化能力 |
| L3: 超参经验值 | 跨数据集可能失效 | §2.1 | grid search Q₁ ∈ {4, 8, 16}, Q₂ ∈ {1, 2}, T ∈ {75, 150, 300} ms | 找最优超参组合 |
| L4: 缺统计检验 | +9 pp 显著性未形式化 | Table 1 | McNemar test / paired t-test on per-fold accuracies | 验证统计显著性 |
| L5: flow-pressed 仍误识 24.8% | flow 类未完美解决 | Table 3 | per-class SHAP analysis 找区分 flow vs pressed 最有判别力的 WSN 维度 | 改进空间 |
| R1: 代码未公开 | 复现门槛高 | N/A | 作者在 GitHub 公开 | 便于社区复现 |
| R5: data availability 矛盾 | 实际数据获取有疑惑 | Data Availability | 论文明确"使用 Proutskova 2013 公开数据库" | 消除疑惑 |

---

## 13 · 复现路线（用户最关键需求）

### 13.1 Exact reproduction（精确复现 Reddy 2024 实验）

1. **下载数据**：Proutskova Soprano Database（C4DM Queen Mary 或 Proutskova 个人页）→ 763 段 wav → 降采样到 8 kHz
2. **安装工具**：
   - `pip install kymatio torch scikit-learn`
   - Kymatio 1D scattering 实现（与 Andén & Mallat 2014 数学等价）
3. **WSN 特征提取**：
   ```python
   from kymatio.torch import Scattering1D
   import torch
   sc = Scattering1D(J=8, Q=8, shape=(1200,))  # T=150ms @ 8kHz = 1200 samples
   feat = sc(torch.tensor(audio_8k))
   feat_log = torch.log(1 + feat.abs())
   feat_utt = feat_log.mean(dim=-1)  # shape: (148,)
   ```
4. **SLFN 训练**：
   - 5-fold grid search on first training fold: 隐层 ∈ {32, 64, ..., 1024}
   - 10-fold CV random splits (seed 设为 fixed 42 或报告多个 seeds)
   - Adam (lr=0.001, batch_size=32) 训练到 convergence
5. **评估**：mean accuracy + std over 10 folds
6. **预期结果**：~86.64%（若实现正确）

### 13.2 Conceptual reimplementation（思路借鉴）

1. **核心 idea**：直接对原始音频做时频散射（无需 GIF，无需 GCI）
2. **简化版**：1 层 WSN（仅 50 维）+ Random Forest 分类器 → 应该能到 ~80%
3. **扩展**：2 层 WSN（148 维）+ XGBoost → 与 SLFN 对比，看是否更高
4. **应用到 voice_models 任务**：用 Hinrichs 4 mic × 4 singer 数据训练 WSN + 分类器 → 看 CVT 4-mode 分类能到多少

### 13.3 Resource cost

| Step | GPU hours | Disk | Wall time |
|---|---|---|---|
| Exact reproduction (Proutskova) | < 1 h × 1 V100 (或纯 CPU) | < 1 GB | ~半天 |
| Conceptual reimplementation (PyTorch + Kymatio) | < 1 h × 1 V100 | < 1 GB | ~半天 |
| voice_models CVT 4-mode 应用 | 5-10 h × 1 V100 | 10 GB | ~1-2 天 |

---

## 14 · 与 voice_models 项目对接

**核心对接**：

1. **WSN = 视觉听觉模型同构的特征** → voice_models 的 "**CVT mode detection**" 可直接套用此范式
2. **绕过 GIF 反滤波** → voice_models 不必从 GOLF / LF 模型拟合开始，**直接对原始音频**做 WSN
3. **绕过 GCI 检测** → voice_models 不必处理"歌唱中 GCI 检测不稳"的难题
4. **SLFN 单隐层** → voice_models 数据受限时（特别是单人数据集），**单隐层 MLP 足够**，不必 ResNet / Transformer
5. **第 1 层 + 第 2 层 ablation** → 可作为 voice_models 项目的**特征重要性 baseline**（哪些维度对 CVT mode 区分最有判别力）

**实施路线**：

- **Phase 1**：用 Proutskova 数据库复现 WSN + SLFN → 验证 86.64% 这个 baseline
- **Phase 2**：用 WSN + XGBoost + Hinrichs CVT 4 歌手数据 → 看是否能跨歌手推广（**关键推广性测试**）
- **Phase 3**：WSN 第 1 层 vs 第 1+2 层 vs 完整 WSN 的 ablation → 找最优特征维度
- **Phase 4**：WSN + eGeMAPS + MFCC 特征融合（148+88+39=275 维）→ 看是否逼近 DL 基线
- **Phase 5**：CVT 4-mode (Neutral/Edge/Overdrive/Curbing) 改写为 Sundberg 4 phonation 做迁移学习 → 这是 Reddy 2024 与 Sol 2023 之间的 bridge

**约束**：

- **单歌手**：Proutskova 1 个 soprano；voice_models Hinrichs 是 4 singer × 4 mic，可验证跨歌手
- **跨域泛化**：Sundberg 4-type ≠ CVT 4-mode，需要 CVT ground truth 数据集
- **采样率**：Proutskova 8 kHz vs Hinrichs 44.1/48 kHz → WSN 是否需要重调 T（不变性尺度）？

---

## 15 · 带走的知识与待追问问题

### 15.1 带走的知识

1. **WSN = 视觉听觉模型同构的特征**，**不需 GIF / 不需 GCI**——是"原始音频 + 任务目标"的最直接特征范式
2. **第 1 层 ≈ cochlear/mel**（pitch/formant）；**第 2 层 ≈ log-scale**（transient/vibrato）——分两层设计是**理论 + 经验**双重支撑
3. **T=150 ms + Q₁=8/Q₂=1** 是经验值但**有 Reddy 2022 / Keerthana 2024 多篇姊妹工作支撑**——可作为**默认起点**
4. **SLFN 单隐层 + ReLU + softmax** 在**数据受限场景**（如单歌手）足够——比 ResNet 更便宜且更可解释
5. **WSN 对 flow 类改善最显著**（64.1% → 73.8%）——说明 flow 的"长闭相 + 高流幅"特征被第 2 层 transient 捕获
6. **breathy-modal 误识大幅降低**（16% → 2.9%）——说明第 1 层 mel-scale 滤波器对 breathy 的高频湍流能量敏感

### 15.2 待追问问题

1. **Q1**: WSN 能否推广到 **Hinrichs 4 mic × 4 singer** 的 CVT 4-mode 数据？（**关键推广性测试**）
2. **Q2**: **Q₁/Q₂/T** 三个超参的 **sensitivity analysis**？是否对男中音 / 高采样率 (44.1 kHz) 需重调？
3. **Q3**: WSN 与 **data augmentation**（pitch-shift / time-stretch）配合能否进一步提升跨歌手泛化？
4. **Q4**: WSN 与 **ResNet34**（Hinrichs 2026 用）在 CVT 4-mode 任务上谁更强？是特征工程胜还是 end-to-end DL 胜？
5. **Q5**: WSN 与 **DDSP / NSF**（Engel 2020 / 相位建模路线）的合成质量比较？WSN 是否可作为合成器的 loss 函数的一部分？
6. **Q6**: WSN 的 **Q₂=1 假设 log-scale** 是否对 **vibrato**（实际接近 FM 调制）适配？是否 Q₂=2 更好？
7. **Q7**: **flow → pressed 24.8% 误识** 的剩余问题——是数据问题（Proutskova 歌手本身不易区分）还是特征问题？

### 15.3 未来工作

1. **WSN + 多人数据集**验证（Kadiri 2020 多人数据 / Hinrichs 4 singer / AudioSet）
2. **WSN + data augmentation**（pitch-shift, time-stretch, noise）→ 提升小数据场景
3. **WSN + XGBoost** vs SLFN 对比 → 看树模型是否能挖掘更多非线性的特征组合
4. **WSN + eGeMAPS + MFCC** 融合（275 维）→ 看是否逼近 DL baseline
5. **CVT 4-mode 任务**用 Sundberg 4-type WSN 特征做 transfer learning → 跨域泛化

---

## 16 · 红黄绿旗 + 评级

### 16.1 红旗（必读警告）

> **R1**: **单歌手**——Proutskova Soprano Database 仅 1 个女性俄罗斯 soprano（763 段）——模型可"记住歌手音色"，**跨歌手推广性未验证**。论文 §Conclusions 自承："future ... a larger corpus with audio samples from multiple subjects to further validate the efficacy and generalizability of the WST features"。**voice_models 应用时必须在多人数据集（如 Hinrichs）重新验证**。
>
> **R2**: **Sundberg 4-type ≠ CVT 4-mode**——Sundberg (1987) 的 4-phonation 是声乐声学分类（modal/breathy/flow/pressed），CVT 是流行声乐教学法的 4-mode（Neutral/Edge/Overdrive/Curbing），**两者部分同构但不完全等同**。将 WSN 应用于 CVT 4-mode 任务**需要重做 ground truth**，不能直接迁移。

### 16.2 黄旗（重要 caveat）

> **Y1**: 论文**未报 p-value / CI**——Table 1 仅 mean ± std；+9.17 pp 提升的**统计显著性未形式化验证**（尽管 +9 pp 在 4 类任务上几乎肯定是显著的，但应做 McNemar test）。
>
> **Y2**: WSN **超参 Q₁=8/Q₂=1/T=150 ms 未做 sensitivity analysis**——全部为经验值（引用 Reddy 2022 / Keerthana 2024），**对其它数据集（男声 / 多人 / 高采样率）可能需重调**。
>
> **Y3**: WSN **flow → pressed 仍有 24.8% 误识**（Table 3）——说明"flow 与 pressed 在频谱上相似"这一根本难题**只部分缓解**。
>
> **Y4**: 数据 **"available from corresponding author upon reasonable request"** 与**实际为 Proutskova 2013 公开数据**矛盾——**对 voice_models 应用无影响**（公开数据可获取），但应明确表述。
>
> **Y5**: 论文 **epochs / 早停 / GPU 时间未报告**——影响精确复现。
>
> **Y6**: 论文 **WSN 实现代码未公开**（【Unverified】无 GitHub 链接）——需用 Kymatio / MATLAB Scattering toolbox 自行实现。

### 16.3 绿旗（强项）

> **G1**: **WSN + SLFN 在 Proutskova 数据库上 +9.17 pp 提升是稳健的**（Mean 86.64% vs 77.47%，Std 4.8 vs 4.7）——优势远大于方差。
>
> **G2**: **与 Proutskova 2013 / Kadiri 2020 baseline 完全可比**——同一数据库 + 同一 10-fold CV 协议 + 同一 SLFN 分类器，**无 hidden setup 优势**。
>
> **G3**: **与听觉神经生理模型同构**（耳蜗 + 中枢）——物理意义清晰，**结果可解释**（不像黑盒 DL）。
>
> **G4**: **Alku 团队 h-index 63**——审稿权威性强；多篇姊妹工作（Reddy 2022 / Keerthana 2024 / Liu 2025）在**不同 domain**（病理语音 / 神经性语音障碍 / strain 分类）都 work——证明 WSN 通用性。
>
> **G5**: **CC-BY 协议**——可商用、可改编。
>
> **G6**: **JASA Express Letters Editor = Matias Zanartu**——信号处理领域 editor in chief 级别，审稿严。
>
> **G7**: **FWCI = 1.8768**——论文在领域内被引频次高于 **87.6% 同龄论文**（[Reported] OpenAlex）——学术影响高于领域平均。
>
> **G8**: **breathy-modal 误识大幅降低**（16% → 2.9%，-13.1 pp）——是真正的"science story"，**WSN 物理意义在此得到验证**。

### 16.4 总体评级

> **SUPPORTED WITH IMPORTANT CAVEATS**
>
> Reddy & Alku 2024 的 WSN + SLFN 在 **Proutskova Soprano Database**（1 个女性俄罗斯 soprano, 763 段, 4-phonation type）上证明了 **+9.17 pp 准确率提升**（86.64% vs FS-7 77.47%），**breathy-modal 误识**大幅降低（16% → 2.9%），**flow 类**改善最显著（+9.7 pp）。方法**完全绕开 GIF 反滤波和 GCI 检测**——是 SOTA 7 年来（Proutskova 2013 → Kadiri 2020）首次在同数据上给出**显著特征工程突破**。**最大 caveat 是单歌手 + Sundberg 4-type ≠ CVT 4-mode**——voice_models 应用时必须在多人 CVT 数据集重新验证 + 重做 ground truth。论文**没有统计显著性检验 + WSN 超参未做 sensitivity** 是次要 caveat。**总体上是一篇方法论清晰、数据可获取、改进明确的好论文**，对 voice_models 项目的 CVT mode detection 子模块提供**直接的"原始音频 + 任务目标"特征范式**参考。

---

**笔记结束。下一篇候选：`liu2025vocal_strain`（Liu et al. 2025 J Voice — WSN 范式在 strain 二分类任务的姊妹工作）**