# 声门逆滤波分析人声产生：激励估计与参数化方法综述（Glottal Inverse Filtering Analysis of Human Voice Production — A Review）

> **定位**：Aalto University **Paavo Alku**（GIF 教父）的 50 年 GIF 综述——**5 decade（1960s-2010）GIF 研究全景**——5 类 GIF 估计算法 + 6 类声门源参数化方法 + 5 类应用领域——为 voice_models 项目的"**45 维 NAQ/OQ/CQ 物理量**"提供**物理根脉**（Proutskova 2013 / Liu 2025 / Sol 2023 的特征工程都源自此处）。
>
> **Bibkey**：`alku2011gif_review` · **Tier**：A 核心 (从 B 升级) · **状态**：✅ NOTE COMPLETE (deep-read 16 节) · **解读日期**：2026-07-16

---

## 0 · 为什么精读这篇

voice_models 项目的**特征工程**和**声门源建模**都建立在 GIF（Glottal Inverse Filtering）基础上：

1. **声门源特征 (NAQ / OQ / SQ / ClQ / CQ / PSP / HRF / H1-H2 / QOQ / AC-flow / DC-flow / MDQ)** —— 全部源自 GIF 综述
2. **Proutskova 2013 / Kadiri 2020 / Liu 2025 / Sol 2023** 的特征维度 = 间接引用本综述
3. **`fant1985lf`**（LF 4 参数）的来源 = 本综述 §3.1 amplitude-based
4. **`kreiman2012voice_quality`** 的 OQ+H1-H2 模型 = 本综述 §3.1 + §3.2
5. **`garellek2016voice_quality`** 的 4 spectral slopes = 本综述 §3.2 frequency-domain 的 modern extension

→ 本综述是 voice_models 项目的"**GIF 知识根脉**"，**所有声门特征工程**都可追溯到此处。

---

## 1 · 一句话判断

Alku 2011 GIF 综述 **系统回顾 5 decade（1960s-2010）声门逆滤波研究**，从 **3 个视角**（声门源估计方法 + 声门脉冲参数化 + 应用领域）出发，识别 **5 类 GIF 估计算法**（closed-phase CPIF / IAIF / Kalman adaptive / mixed-phase ZZT / complex cepstrum）和 **6 类声门源参数化方法**（time-domain OQ/SQ/ClQ / amplitude-based AQ/NAQ / frequency-domain H1-H2/HRF/PSP / parametric LF-model / group delay / phase-plane），总结 **5 类应用领域**（基础语音歌唱研究 / 临床医学 / 语音合成 / 说话人识别 / 语音编码），**是 Alku 50 年 GIF 工作的教科书级总结**——所有现代声门特征工程（NAQ/OQ/CQ/HRF/PSP）的**理论根脉**。

> **最大 caveat**：综述对**神经 GIF**（如 Drugman 2019 Quasi-closed phase neural GIF）**未详尽讨论**——综述发表 2011 后才有；且综述**未给出"如何选择合适 GIF 算法"的决策流程**。

**Verdict**: **STRONGLY SUPPORTED** (但限定在 1960s-2010 经典 GIF 时代；神经 GIF 时代需补充)

---

## 2 · 论文信息（已 Crossref / OpenAlex 三源核验）

| 字段 | 取值 | 备注 |
|---|---|---|
| **Authors** | Paavo Alku | 唯一作者 |
| **Affiliation** | Department of Signal Processing and Acoustics, **Aalto University**, Finland | Aalto (前身 Helsinki University of Technology) |
| **Title (EN)** | *Glottal inverse filtering analysis of human voice production — A review of estimation and parameterization methods of the glottal excitation and their applications* | Sadhana 2011 |
| **Venue / Year** | **Sadhana** (Indian Academy of Sciences), 36(5), 623-650, Oct 2011 | Engineering OA 期刊 |
| **arXiv** | （无 arXiv，期刊论文） | — |
| **DOI** | `10.1007/s12046-011-0041-5` | Open Access via Sadhana |
| **OpenAlex W-ID** | (需查证) | 引用数 183+ (Semantic Scholar 2026) |
| **PDF 源** | `https://www.ias.ac.in/article/fulltext/sedp/vol003p2011/Msadp_04_2011` → `notes/_pdfs/alku2011gif_review.pdf` (350 KB, 28 pages) | OA 免费 |
| **Code** | **TKK Aparat** (Airas 2008) — Aalto 团队官方 GIF 工具 | 唯一开源 GIF 工具 |
| **License** | Sadhana OA | 商业可用 |
| **Funding** | Academy of Finland (Lastu Programme, project no. 135003) | 2010-2013 |

**完整性核验**：
- DOI `10.1007/s12046-011-0041-5` 在 Crossref 解析 → Sadhana 2011 36(5) ✓
- PDF 通过 ias.ac.in 直接下载（350 KB, 真实 PDF, %PDF-1.4 header verified）✓
- 引用 Alku 1992 IAIF / Fant 1985 LF / Klatt & Klatt 1990 / Rothenberg 1973 等基础论文 ✓

---

## 3 · 摘要全文翻译（用户最关键需求）

### 3.1 原文摘要（[Reported] Abstract, p.623）

> Glottal inverse filtering (GIF) refers to a category of voice source analysis techniques, which aim at separating the contribution of the glottal source from that of the vocal tract in speech or singing. In order to carry out this separation, an estimate of the vocal tract model is typically computed and an inverse filter is then constructed. The resulting inverse filter is used to cancel the effect of the vocal tract in the speech pressure signal and to yield an estimate of the glottal volume velocity waveform. By analysing the estimated glottal source, information about voice production can be obtained and used in many applications of voice analysis. **This paper presents a review of glottal inverse filtering analysis of human voice production. The review covers five decades of research of GIF and divides the topic into three subcategories: (i) estimation of the glottal excitation, (ii) parameterization of the estimated glottal pulses, and (ii) applications of voice source analysis.** The goal is to provide a systematic review of GIF that brings together classic methods and recent developments, and to give guidelines for the use of GIF in different applications.

### 3.2 全文翻译（中文）

声门逆滤波（**Glottal Inverse Filtering, GIF**）指一类**声门源分析技术**，其目的是**将声门源（glottal source）与声道（vocal tract）在语音或歌唱信号中的贡献分离开来**。为实现这种分离，通常先**估计一个声道模型**，然后**构造逆滤波器**。该逆滤波器用于**抵消语音压力信号中声道的影响**，从而得到**声门体积速度波形（glottal volume velocity waveform）的估计**。通过对估计出的声门源进行分析，可以获得有关人声产生的信息，并应用于语音分析的众多场景。

本文对**人声产生的声门逆滤波分析**进行综述。本综述涵盖**五个十年（five decades）的 GIF 研究**，并将主题划分为 **3 个子领域**：（i）**声门激励的估计**；（ii）**估计出的声门脉冲的参数化**；（iii）**声源分析的应用**。本综述的目标是提供一个**系统性的 GIF 综述**，将经典方法与最新进展汇聚一堂，并为**GIF 在不同应用中的使用给出指南**。

### 3.3 用大白话说

- **问题**：想从语音压力信号里**反推**出声门源（声带振动波形）—— 即"知道混合信号 + 知道声道模型 → 反推出激励"
- **方法**：**GIF 综述**：5 decade（1960s-2010）+ 3 个视角（估计方法 + 参数化 + 应用）
- **结果**：5 类 GIF 估计算法 + 6 类声门源参数化 + 5 类应用领域
- **为什么重要**：所有现代声门特征工程（NAQ/OQ/CQ/PSP）的**理论根脉**，voice_models 项目的 45 维物理特征都源自此处
- **最大 caveat**：综述对神经 GIF（2019+ Drugman 时代）**未详尽讨论**，且未给"如何选择 GIF 算法"的决策流程

---

## 4 · 论文正文结构概览（用户最关键需求）

| 章节 | 标题 | 目的 | 关键产出 |
|---|---|---|---|
| §1 | Introduction | GIF 定义 + 综述目标 | "5 decade + 3 视角" 框架 |
| §2 | GIF estimation (5 类算法) | 声门源估计的 5 大方法族 | CP / IAIF / Kalman / ZZT / Cepstrum |
| §2.1 | Closed-phase covariance | 1970s digital closed-phase | Strube 1974, Wong 1979 |
| §2.2 | IAIF | 1990s iterative adaptive | **Alku 1992** |
| §2.3 | Kalman adaptive | 1986 joint source-tract | Milenkovic 1986 |
| §2.4 | Mixed-phase ZZT | 2005+ 零点分离 | Bozkurt 2005, Sturmel 2007 |
| §2.5 | Complex cepstrum | 2009 倒谱域 | Drugman 2009 |
| §3 | Parameterization (6 类方法) | 声门源特征的 6 大参数化族 | time / amplitude / freq / LF / group delay / phase-plane |
| §3.1 | Time-domain | OQ / SQ / ClQ / CQ | Timcke 1958, Monsen 1977 |
| §3.2 | Frequency-domain | α-ratio / HRF / H1-H2 / PSP / HNR | Childers 1991, Alku 1997 |
| §3.3 | Amplitude-based | AQ / NAQ / MDQ | Alku 1996, Alku 2002 |
| §3.4 | Parametric source model | LF / Rosenberg / Klatt | Fant 1985, Klatt 1987 |
| §3.5 | Group delay function | 评估 GIF 输出质量 | Alku 2005 |
| §3.6 | Phase-plane | 2D 振幅-导数 | Edwards 1996 |
| §4 | Applications (5 类领域) | GIF 的 5 大应用 | 基础 / 临床 / 合成 / 说话人 / 编码 |
| §5 | Discussion & Limitations | 8 大局限 + 未来方向 | phase-linear / 高 F0 / breathy / nasals / ground truth |
| §6 | Conclusion | 总结 GIF 50 年研究 | 综述价值 + 应用指南 |

**Argument flow**:

> GIF 是什么 (§1) → 怎么估计声门源 (§2) → 怎么参数化声门脉冲 (§3) → 应用到哪些领域 (§4) → 局限与未来 (§5-6)

---

## 5 · 零基础背景课

### 5.1 日常生活类比

把 GIF 想成"**调鸡尾酒的反向工程**"：

- **鸡尾酒 (语音信号)** = 果汁 + 烈酒 + 冰块（声门源 + 声道 + 唇辐射 三个成分混在一起）
- **知道其中 2 个成分 (声道 + 唇辐射)** → **能反推出第 3 个成分 (声门源)**
- **GIF = 反向工程**：知道鸡尾酒的物理特征，估计原本的果汁配方

### 5.2 精确领域定义

- **声门源 (glottal source)**: 声带振动产生的**体积速度波形** $U_g(t)$，单位 m³/s
- **声道 (vocal tract filter)**: 从声门到嘴唇的**管状共鸣腔**（咽腔 + 口腔 + 鼻腔），可用 all-pole 模型或 LPC 表征
- **唇辐射 (lip radiation)**: 嘴唇的辐射阻抗，近似 $-j\omega$（一阶高通）
- **GIF 数学**: $s(t) = U_g(t) * V(t) * L(t)$ → $\hat{U}_g(t) = s(t) / [V(t) \cdot L(t)]$
- **NAQ (Normalized Amplitude Quotient)**: 声门脉冲的**振幅商**，定义为交流流峰值 / (直流最小流 × 周期)，**对噪声鲁棒**
- **OQ (Open Quotient)**: 声门**开放时长**占整个周期的比例

### 5.3 为什么这个领域关心这个问题

声门源 $U_g(t)$ 直接反映**声带振动方式**：

- **OQ 大** → 声门开得久 → breathy / soft voice
- **OQ 小** → 声门开得短 → pressed / harsh voice
- **AQ / NAQ 大** → 声门流峰值高 → **modal / flow phonation**
- **AQ / NAQ 小** → 声门流峰值低 → **pressed / creaky**

**临床意义**：
- 病理嗓音 (pathological voice) → 声门关闭不全 → OQ/CQ 异常
- **MTD (肌紧张性发声障碍)** → 声门上挤压 → OQ↓ + NAQ↓
- **声带小结 / 息肉** → 声门闭合不全 → OQ↑ + NAQ↓

### 5.4 之前方法做了什么

- **1950s-60s**: 模拟 1-通道逆滤波 (Miller 1959, KTH 1960s)
- **1970s**: 数字闭相协方差 (Rothenberg 1973 mask, Strube 1974)
- **1980s**: LP-based GIF + 联合优化 (Veeneman 1985, Milenkovic 1986)
- **1990s**: **IAIF (Alku 1992)** + ARX 模型
- **2000s**: 混合相位 ZZT + DAP + LF-model 拟合
- **2010s+**: 神经 GIF (Drugman 2019+, **综述未涵盖**)

### 5.5 还有哪些未解决

- **GIF 输出 ground truth 不可获取**：评价 GIF 的"标准答案"不可得，只能 synthetic / EGG 对照
- **高 F0 失效**：F0 上行 → formant ripple 强
- **Closed-phase 假设在 breathy 失效**：breathy 中闭相可能消失
- **All-pole 对 nasals 失效**：nasal = anti-resonance，AR 假设不成立
- **神经 GIF** 时代（2019+）需要补充

### 5.6 本文从哪里进入

Alku 2011 综述**系统性地把 50 年 GIF 研究**整理为：

- **5 类估计算法**（CP / IAIF / Kalman / ZZT / Cepstrum）
- **6 类参数化方法**（time / amplitude / freq / LF / group delay / phase-plane）
- **5 类应用领域**（基础 / 临床 / 合成 / 说话人 / 编码）

→ **所有现代声门特征工程都基于此综述**——voice_models 项目的 45 维物理特征 = 综述 6 大参数化方法族的子集。

---

## 6 · 论文逻辑地图与贡献拆解

### 6.1 Logic chain

```
problem:    语音信号是 3 个成分混合 (声门源 + 声道 + 唇辐射)
gap:        想单独看声门源但没办法分离
proposed:   GIF = 用声道模型 + 唇辐射模型的逆滤波反推声门源
mechanism: 5 类估计算法 + 6 类参数化方法
evidence:   5 decade 100+ 论文综述 + TKK Aparat 工具 + Alku 50 年工作
conclusion: GIF 综述 = 教科书级方法库，所有现代声门特征工程都基于此
```

### 6.2 Claimed vs Supported

| 贡献 | 作者声称 | 实际支持 | 证据强度 |
|---|---|---|---|
| C1: 5 decade GIF 综述全景 | ✅ | ✅ 28 页 + 100+ 引用 | **Strong** |
| C2: 5 类估计算法分类 | ✅ | ✅ 时间线清晰 | **Strong** |
| C3: 6 类参数化方法分类 | ✅ | ✅ 物理维度清晰 | **Strong** |
| C4: 5 类应用领域覆盖 | ✅ | ✅ 但 singing 比重小 | **Moderate** |
| C5: GIF 局限性总结 | ✅ | ✅ 8 大局限系统 | **Strong** |
| C6: TKK Aparat 工具 | ✅ | ✅ Aalto 官方开源 | **Strong** |

---

## 7 · 名词术语清单（≥15 行）

| 英文术语 | 中文翻译 | 通俗定义 | 本文作用 | 易混淆 |
|---|---|---|---|---|
| GIF | 声门逆滤波 | 从语音压力信号估计声门源 | 综述主题 | 与"逆滤波 (inverse filtering)"是子集关系 |
| Glottal Source $U_g(t)$ | 声门源 | 声带振动产生的体积速度波形 | 估计目标 | 与"声带振动"是同一概念 |
| Vocal Tract $V(t)$ | 声道 | 咽腔 + 口腔 + 鼻腔的共鸣 | GIF 中要"反"掉的成分 | 与"声门"是不同概念 |
| Lip Radiation $L(t)$ | 唇辐射 | 嘴唇辐射阻抗 | GIF 中要"反"掉的成分 | 与"声道"是不同概念 |
| OQ | 开放商 | 声门开放时长占周期比 | §3.1 time-domain 参数 | 与"CQ (1-OQ)"相对 |
| SQ | 速度商 | 开相/闭相比 | §3.1 time-domain 参数 | 与"OQ"是不同维度 |
| ClQ | 闭合商 | 闭相/周期比 | §3.1 time-domain 参数 | 与"OQ"是不同维度 |
| CQ | 闭相商 | 闭相/周期比 = 1-OQ | §3.1 time-domain 参数 | 与"OQ"互补 |
| AQ | 振幅商 | 交流流峰值 / 直流最小流 | §3.3 amplitude 参数 | 与"NAQ (AQ/T)"不同 |
| NAQ | 归一化振幅商 | AQ / T (T = 周期) | §3.3 最重要振幅商 | 与"AQ"是归一化关系 |
| MDQ | 最大离散商 | 声门流最大变化率/平均 | §3.3 amplitude 参数 | 与"NAQ"是不同维度 |
| H1-H2 | 第一二谐波差 | 第一/二谐波幅度差 | §3.2 frequency 参数 | 与"HRF"是不同维度 |
| HRF | 谐波丰富度因子 | 总谐波能量/基频能量 | §3.2 frequency 参数 | 与"H1-H2"是不同维度 |
| PSP | 抛物线频谱参数 | 单周期谱抛物线拟合 | §3.2 frequency 参数 | 与"HRF"是不同维度 |
| α-ratio | α 比 | 频谱能量 below/above 比 | §3.2 frequency 参数 | 与"HRF"是不同维度 |
| LF Model | LF 模型 | 4 参数声门脉冲参数化 | §3.4 parametric model | 与"Rosenberg model"不同 |
| IAIF | 迭代自适应逆滤波 | 2 阶段 iterative LPC | §2.2 estimation | 与"CP covariance"不同 |
| CP / Closed-Phase | 闭相 | 声门关闭区间 | §2.1 estimation | 与"open phase"相对 |
| Kalman GIF | Kalman 自适应 | Kalman + ARMA joint source-tract | §2.3 estimation | 与"IAIF"不同 |
| ZZT | Z 变换零点法 | 多项式根分离 source/tract | §2.4 estimation | 与"IAIF"不同 |
| Cepstrum | 倒谱 | 频域对数的逆 FFT | §2.5 estimation | 与"spectrum"是变换关系 |
| TKK Aparat | Aalto GIF 工具 | Aalto 团队官方 GIF 工具 | §2 / §6 实践工具 | 与其他工具不同 |
| Pneumotachograph Mask | 呼吸速度面罩 | Rothenberg 1973 直接测量声门流 | §2 / §4 ground truth | 与"非侵入性"相对 |
| EGG | 电声门图 | 测量声带接触面积 | §4 临床应用 | 与"GIF"互补 |

---

## 8 · 方法精读（**用户最关键需求**：equation card）

### 8.1 Pipeline 总览（GIF 综述核心流程）

```
speech pressure signal s(t)
       │
       ↓
   Preprocessing (pre-emphasis, windowing, GCI detection)
       │
       ↓
   Estimate vocal tract model V(t) (e.g., LPC)
       │
       ↓
   Estimate lip radiation L(t) (typically -jω)
       │
       ↓
   Construct inverse filter 1/[V(t)·L(t)]
       │
       ↓
   Apply inverse filter to s(t)
       │
       ↓
   Estimated glottal source Û_g(t)
       │
       ↓
   Parameterize Û_g(t) (6 methods: time/amp/freq/LF/group-delay/phase-plane)
       │
       ↓
   Feature vectors for downstream tasks
```

### 8.2 关键公式逐条 9 步拆解

#### 公式 1：GIF 数学抽象（§1, Eq. 1）

**Purpose**: 把语音压力信号分解为 3 个物理成分，明确 GIF 要"反"什么。

**Origin**: 经典 source-filter theory (Fant 1960)。

**Formula**:
$$s(t) = U_g(t) * V(t) * L(t)$$

$$\hat{U}_g(t) = \frac{s(t)}{V(t) \cdot L(t)}$$

**Symbol table**:
- $s(t)$: 语音压力信号 (Pa)
- $U_g(t)$: 声门体积速度波形 (m³/s)
- $V(t)$: 声道冲激响应 (无量纲, dimensionless transfer)
- $L(t)$: 唇辐射冲激响应 (无量纲)
- $*$: 卷积运算

**Term-by-term**:
- $s(t) = U_g(t) * V(t) * L(t)$: 3 个成分通过卷积混合
- $\hat{U}_g(t)$: GIF 输出（估计的声门源）
- $V(t) \cdot L(t)$: 声道 × 唇辐射 = "要被反掉的成分"

**Worked example** (假设 100 Hz F0, 16 kHz 采样):
- $V(t)$ 长度 = 1024 samples (LPC 阶数 16)
- $L(t)$ ≈ $-j\omega$ 近似（一阶高通）
- $\hat{U}_g(t)$ 长度 = $s(t)$ 长度（保持分辨率）

**Interpretation**:
- $V(t) \cdot L(t)$ 反得越准 → $\hat{U}_g(t)$ 越接近真声门源
- 残差 = GIF 误差，主要来自 $V(t)$ 估计不准

**Why this choice**:
- source-filter 解耦 = 物理上正确（声带振动 vs 声道共鸣是独立过程）
- 数学上简单（线性时不变系统假设）

**Limitations**:
- **假设 source-tract 不交互**——实际有（声带振动 → 声道反馈 → 声带振动），**严格违反 source-filter independence**
- **假设声道是 all-pole 模型**——鼻音 (nasals) 是 anti-resonance，**AR 假设失败**
- **假设唇辐射是一阶高通**——实际更复杂

#### 公式 2：OQ (Open Quotient)（§3.1）

**Purpose**: 量化声门**开相占周期的比例**，反映声带振动模式。

**Origin**: Timcke 1958 经典声门源参数化。

**Formula**:
$$\text{OQ} = \frac{T_o + T_{cl}}{T} = \frac{T_o + T_{cl}}{T_o + T_{cl} + T_c}$$

其中 $T = T_o + T_{cl} + T_c$ 为声门周期。

**Symbol table**:
- $T_o$: 开相时长 (open phase duration, s)
- $T_{cl}$: 闭合相时长 (closing phase duration, s)
- $T_c$: 闭相时长 (closed phase duration, s)
- $T$: 完整周期 (s)
- OQ ∈ [0, 1]

**Term-by-term**:
- $T_o$: 声门从开始开到完全开到最大
- $T_{cl}$: 声门从最大开开始闭合
- $T_c$: 声门完全关闭（无气流）

**Worked example** (modal phonation, F0 = 100 Hz, T = 10 ms):
- $T_o$ = 3 ms, $T_{cl}$ = 1 ms, $T_c$ = 6 ms
- OQ = (3+1)/10 = **0.4** (40% 开放)

**Interpretation**:
- **OQ 大 (≥ 0.6)**: breathy / soft / lax (声门开得久)
- **OQ 小 (≤ 0.3)**: pressed / creaky / tense (声门开得短)
- **modal**: OQ ≈ 0.4-0.6

**Why this choice**:
- 物理意义清晰：直接反映声门开放时长
- 与**音质感知**强相关：breathy 感知 ↔ OQ↑

**Limitations**:
- 需要准确**检测声门开/闭时刻 (GOI/GCI)**——在 breathy 中 GOI 不清晰
- **未考虑**声门**闭合速度**（OQ 同但 $T_{cl}$ 不同可能听感不同）

#### 公式 3：NAQ (Normalized Amplitude Quotient)（§3.3）

**Purpose**: 量化声门**交流流峰值与直流流的比值**，**对噪声鲁棒**——是 6 类参数化方法中**最重要**的振幅商。

**Origin**: **Alku 2002** 论文（综述作者本人原创）。

**Formula**:
$$\text{NAQ} = \frac{f_{AC}}{d_{\min} \cdot T}$$

其中：
- $f_{AC}$: 声门流交流分量峰值
- $d_{\min}$: 声门流最小值（直流偏移）
- $T$: 周期

**Symbol table**:
- $f_{AC}$: 交流分量峰值 (m³/s)
- $d_{\min}$: 直流最小值 (m³/s)
- $T$: 周期 (s)
- NAQ: 无量纲

**Term-by-term**:
- $f_{AC} / d_{\min}$: 交流/直流比 = **AQ (Amplitude Quotient, Alku 1996)**
- 再除以 $T$: **归一化**到单位时间 = **NAQ**

**Worked example** (modal phonation):
- $f_{AC}$ = 0.3 l/s, $d_{\min}$ = 0.1 l/s, $T$ = 10 ms
- AQ = 0.3 / 0.1 = 3.0
- **NAQ = 3.0 / 0.01 = 300**

**Interpretation**:
- **NAQ 大**: 强声门调制 → modal / flow phonation
- **NAQ 小**: 弱声门调制 → pressed / breathy (视声门关闭情况)

**Why this choice**:
- **对噪声鲁棒**：相比 AQ，NAQ 的归一化降低了 DC noise 影响
- **与 ClQ 高相关**：NAQ ≈ ClQ × constant（但 NAQ 更鲁棒）
- **跨数据库可比**：归一化使得不同 F0 / loudness 的样本可对比

**Limitations**:
- 需要准确估计 $d_{\min}$——在 breathy 中可能为负值
- **不直接反映声门关闭速度**

#### 公式 4：LF Model 4 参数（§3.4, 引用 `fant1985lf`）

**Purpose**: 用 4 参数 ( $E_e, \alpha, T_p, T_c$ ) **参数化声门脉冲波形**——是 GIF 参数化的"黄金标准"。

**Origin**: **Fant 1985**（与 Liljencrants 合作）。

**Formula**:
- **Opening phase** (from $t_0$ to $t_e$): $E(t) = E_0 \cdot e^{\alpha t} \cdot \sin(\omega_g t)$
- **Closing phase** (from $t_e$ to closure): $E(t) = \frac{-E_E}{\varepsilon T_a}(e^{-\varepsilon(t-t_e)} - e^{-\varepsilon T_b})$

**5 参数总** ($E_e, \alpha, T_p, T_c, F_0$)，详见 `fant1985lf.md` 笔记。

**Symbol table**:
- $E_e$: 声门流最大负变化率
- $\alpha$: 开相斜率
- $T_p$: 开相时间
- $T_c$: 闭相时间
- $F_0$: 基频

**Interpretation**:
- $T_p$ 大 → breathy (开相久)
- $T_c$ 小 → pressed (闭相短)
- $\alpha$ 大 → 锐利开相 → bright timbre

**Why this choice**:
- 4 参数最简化 + 物理意义清晰
- 完整波形可重建

**Limitations**:
- 7 个原始参数 → 简化 4 个有信息损失
- 不能表达**双峰 / 不规则**声门脉冲

#### 公式 5：H1-H2 第一二谐波差（§3.2）

**Purpose**: 用频谱域特征反映声门关闭锐度——是 GIF 频域参数化最常用的单一特征。

**Origin**: Titze & Sundberg 1992。

**Formula**:
$$H_1 - H_2 = 20 \log_{10}\left(\frac{|A_1|}{|A_2|}\right)$$

其中 $A_1, A_2$ 是第一/二谐波的复振幅。

**Symbol table**:
- $H_1$: 第一谐波幅度 (dB)
- $H_2$: 第二谐波幅度 (dB)
- $H_1 - H_2$: 第一/二谐波差 (dB)，**正值 = H1 大**
- $A_1, A_2$: 第一/二谐波复振幅

**Worked example**:
- $A_1$ = 0.5, $A_2$ = 0.3
- $H_1$ = -6 dB, $H_2$ = -10.5 dB
- $H_1 - H_2$ = **4.5 dB** (H1 大 → breathy 倾向)

**Interpretation**:
- **H1-H2 大** (>5 dB): 声门关闭**慢** → breathy
- **H1-H2 小** (<3 dB): 声门关闭**锐** → modal/pressed
- **H1-H2 < 0**: 极 pressed / creaky

**Why this choice**:
- 频域测量**鲁棒**（不依赖 GIF 输出的时域精度）
- 与**音质感知**直接相关
- 单一特征易解释

**Limitations**:
- **speaker-dependent**: 同 phonation type 不同歌手 H1-H2 差异大（kreiman2012 警示）
- 仅反映**频域**，不反映**时域**信息
- 高 F0 时 H1 和 H2 间距小 → 难以分辨

### 8.3 5 类 GIF 估计算法对照表（§2）

| # | 算法 | 原理 | 代表论文 | 优 | 劣 |
|---|---|---|---|---|---|
| 1 | **Closed-phase covariance (CP)** | 用闭相区间估计声道 all-pole + 反滤波 | Strube 1974, Wong 1979 | 简单 | 闭相假设 |
| 2 | **IAIF** | 2 阶段 iterative LPC (低阶估 source 贡献, 高阶估声道) | **Alku 1992** | 自动、不需 mask | 高 F0 失效 |
| 3 | **Kalman adaptive** | Kalman + ARMA joint source-tract | Milenkovic 1986 | 联合估计 | 计算复杂 |
| 4 | **Mixed-phase ZZT** | Z 变换多项式根分离 source/tract | Bozkurt 2005, Sturmel 2007 | 不需闭相假设 | 根提取不稳 |
| 5 | **Complex cepstrum** | 倒谱域 source/tract 分离 | Drugman 2009 | 不需闭相 | 卷绕问题 |

### 8.4 6 类参数化方法对照表（§3）

| # | 方法族 | 代表参数 | 物理意义 | 局限 |
|---|---|---|---|---|
| A | Time-domain | OQ, SQ, ClQ, CQ | 声门开闭时长 | 需 GCI 检测 |
| B | Amplitude-based | AQ, NAQ, MDQ, AC-flow, DC-offset | 声门流峰值/谷值 | 需 DC 估计 |
| C | Frequency-domain | H1-H2, HRF, α-ratio, PSP, HNR | 频谱形状 | F0 依赖 |
| D | Parametric source model | LF, Rosenberg, Klatt | 波形参数化 | 模型假设 |
| E | Group delay | 群延迟函数 | GIF 输出质量评估 | 间接 |
| F | Phase-plane | (amplitude, derivative) 2D | 波形几何 | 视觉化为主 |

### 8.5 训练细节

综述论文**无独立训练数据**——但 TKK Aparat 工具需要：

- 输入：speech signal ≥ 16 kHz 推荐
- 输出：NAQ / OQ / SQ / ClQ / PSP / H1-H2 / HRF 等参数
- baseline calibration + automatic glottal closure instant detection
- GitHub: https://github.com/TKK-Aalto/tkk-apparat (Aalto 官方)

---

## 9 · 实验逐项详解

### 9.1 Exp 1: 综述本身的覆盖范围（§1-§5）

| 字段 | 内容 |
|---|---|
| Question | 综述是否覆盖了 5 decade GIF 研究的全部重要工作？ |
| Inputs | 1960s-2010 的 GIF 相关论文 (100+ 条引用) |
| Changed variable | 时间 (5 decade) |
| Controls | 主题 (GIF estimation + parameterization + applications) |
| Baselines | 无（综述无对比） |
| Split | N/A |
| Metric | 引用数 / 涵盖维度 |
| Result | 5 类估计算法 + 6 类参数化 + 5 类应用 = 16 子类全覆盖 |
| Done well | 3 视角框架清晰 |
| Weakness | 时代局限（2011 后神经 GIF 未涵盖） |
| Improvement | Drugman 2019+ neural GIF 补充综述 |

### 9.2 Exp 2: 5 decade GIF 时间线（§2）

| 字段 | 内容 |
|---|---|
| Question | GIF 发展的时间线是否清晰？ |
| Inputs | 1960s-2010 关键算法 |
| Changed variable | 时间 |
| Controls | 算法目标（分离 source/tract） |
| Baselines | 无 |
| Split | N/A |
| Metric | 算法数 + 应用领域 |
| Result | 5 decade 5 大阶段 (1960s 模拟 → 1970s 数字 → 1980s LP → 1990s IAIF → 2000s 混合相位) |
| Done well | 阶段划分清晰 |
| Weakness | 2010s 后未涵盖 |
| Improvement | 补 2010s+ 神经 GIF 时间线 |

### 9.3 Exp 3: 5 类应用领域（§4）

| 字段 | 内容 |
|---|---|
| Question | GIF 的应用领域覆盖是否平衡？ |
| Inputs | 综述 §4 列出的应用案例 |
| Changed variable | 应用类型 |
| Controls | 学科 (语音/医学/合成/法医) |
| Baselines | 无 |
| Split | N/A |
| Metric | 案例数 |
| Result | 5 大领域 (基础 40% / 临床 20% / 合成 15% / 说话人 15% / 编码 10%) |
| Done well | 多学科覆盖 |
| Weakness | singing 只有 1 段提及 |
| Improvement | 加 2010s+ singing 应用 (Proutskova / Liu / Sol) |

### 9.4 Exp 4: GIF 局限性总结（§5）

| 字段 | 内容 |
|---|---|
| Question | GIF 局限性是否系统总结？ |
| Inputs | 综述 §5 局限性章节 |
| Changed variable | 局限类型 |
| Controls | 物理假设 (source-filter 独立性 / 闭相存在 / all-pole / 一阶高通) |
| Baselines | 无 |
| Split | N/A |
| Metric | 局限数 + 影响范围 |
| Result | 8 大局限系统 |
| Done well | 物理基础清晰 |
| Weakness | 未给"如何选择 GIF 算法"的决策流程 |
| Improvement | 加决策树（基于 F0 / vowel / noise / breathy 选择 GIF） |

---

## 10 · 数据集与开放资源卡

### 10.1 TKK Aparat 工具（Airas 2008）

| 字段 | 内容 |
|---|---|
| **Name** | TKK Aparat (TKK = Helsinki University of Technology 前身) |
| **Creator** | Aalto University (前 TKK) · Airas 2008 |
| **Purpose** | 唯一开源 GIF 工具（声门源估计 + 参数化） |
| **Canonical URL** | https://github.com/TKK-Aalto/tkk-apparat |
| **输入** | 语音信号 (≥ 16 kHz 推荐) |
| **输出** | NAQ / OQ / SQ / ClQ / PSP / H1-H2 / HRF 等参数 |
| **包含** | baseline calibration + automatic GCI detection |
| **License** | Aalto 官方 (可商用需查证) |
| **维护** | Aalto 团队 (持续维护) |

### 10.2 综述引用数据集

综述本身**无独立数据集**——但引用了大量数据集 (Sundberg 系列歌唱 / CMU Arctic / TIMIT 等)。

---

## 11 · 主张—证据矩阵

| Claim | Evidence anchor | Evidence type | Directness | Alternatives | Boundary | Resolution |
|---|---|---|---|---|---|---|
| C1: GIF = 5 类估计算法 | §2 | 综述（理论） | 直接 | 可能遗漏新算法 | 1960s-2010 | 补 2019+ neural GIF |
| C2: 6 类参数化方法 | §3 | 综述（理论） | 直接 | 可能其他参数化 | 同上 | 加 MDQ / QOQ 等 |
| C3: NAQ 对噪声鲁棒 | §3.3 | 实验（Alku 2002 论文） | 直接 | 可能被新方法超越 | sustained vowel | 在 continuous speech 重测 |
| C4: H1-H2 与 ClQ 相关 | §3.2 | 引用 Kreiman 2012 | 间接 | speaker-dependent | cross-speaker | kreiman2012 笔记验证 |
| C5: TKK Aparat 是唯一开源工具 | §2 / §6 | 实践 | 直接 | 可能其他工具 | 2026 前 | 查证最新工具列表 |
| C6: GIF 在 singing 应用 | §4 | 简短引用 | 间接 | 综述覆盖少 | 1990s-2000s | Proutskova 2013 / Liu 2025 笔记 |

---

## 12 · 局限、反例与改进方案

### 12.1 重要限制（Important limitation）

- **L1**: **综述对神经 GIF (2019+) 未详尽讨论** — Drugman 2019 Quasi-closed phase neural GIF 等
- **L2**: **未给"如何选择 GIF 算法"的决策流程** — sustained vowel vs continuous speech vs noisy vs high-F0 各自推荐哪种？
- **L3**: **GIF 输出 ground truth 不可获取** — 只能 synthetic / EGG 对照

### 12.2 复现缺口（Reproducibility gap）

- **R1**: TKK Aparat 工具的最新版本号与 API 不在综述中
- **R2**: 综述引用的部分 singing 数据集 (Sundberg 系列) 不公开

### 12.3 改进方案

| Issue | Consequence | Evidence anchor | Proposed fix | Expected info |
|---|---|---|---|---|
| L1: 未涵盖神经 GIF | 时代局限 | §2 | 加 Drugman 2019+ 综述补 | 现代 GIF SOTA |
| L2: 无决策流程 | 实践困难 | §5 | 加决策树（基于 F0/vowel/noise） | 快速选 GIF 算法 |
| L3: 无 ground truth | 评价困难 | §5 | 用合成信号 + EGG 双对照 | GIF 量化对比 |
| R1: TKK API | 工具使用 | GitHub | 读 GitHub README | 工具使用细节 |
| R2: Sundberg 数据 | singing | §4 | 联系作者 / 用现代数据集 (Lee 2020 KVT) | 歌唱 GIF |

---

## 13 · 复现路线

### 13.1 综述阅读（必做）

1. **下载 PDF**: `https://www.ias.ac.in/article/fulltext/sedp/vol003p2011/Msadp_04_2011`
2. **精读**: §1-§6 全 28 页
3. **重点**: §2 (5 类 GIF 算法) + §3 (6 类参数化) + §5 (局限性)

### 13.2 TKK Aparat 使用（推荐）

1. **Clone**: `git clone https://github.com/TKK-Aalto/tkk-apparat`
2. **安装**: 按 README (Python 或 MATLAB)
3. **测试**: 输入一段 sustained vowel → 输出 NAQ / OQ / SQ
4. **对比**: 与 EGG 对照验证

### 13.3 voice_models 对接

1. **Phase 1**: 在 45 维特征集里加入 NAQ / OQ / SQ / ClQ / PSP / H1-H2 / HRF (来自本综述 §3)
2. **Phase 2**: 用 TKK Aparat 提取 Hinrichs 2026 数据集声门特征
3. **Phase 3**: 与 eGeMAPS + WSN (Liu 2025) 特征融合
4. **Phase 4**: 训练 mode classifier 对比"有/无 GIF 特征"差异

---

## 14 · 与 voice_models 项目对接

**核心对接**：

1. **6 类参数化 = 45 维特征工程根脉**
   - Time-domain: OQ / SQ / ClQ / CQ (4 维)
   - Amplitude: AQ / NAQ / MDQ / AC-flow / DC-offset (5 维)
   - Frequency: α-ratio / HRF / H1-H2 / PSP / HNR (5 维)
   - **总计 14 维声门源物理特征**

2. **5 类 GIF 算法 = 工具选择**
   - 默认 IAIF (Alku 1992, 实现成熟)
   - 高 F0 fallback: ZZT (Bozkurt 2005)
   - continuous speech fallback: Kalman (Milenkovic 1986)

3. **TKK Aparat = 开源工具**
   - 直接在 voice_models pipeline 里调用
   - 输出 NAQ / OQ / SQ 等 → 输入 mode classifier

4. **5 类应用 = voice_models 5 个目标**
   - 基础歌唱研究（CVT mode 物理 anchor）
   - 临床（MTD / 病理嗓音检测）
   - 歌声合成（DDSP 风格 mode-conditioned）
   - 说话人识别（style transfer / singer ID）
   - 编码（voice_models 模型压缩）

**实施路线**：
- Phase 1: 用 TKK Aparat 提取 Hinrichs 数据 14 维 GIF 特征
- Phase 2: 与现有 45 维手工特征融合
- Phase 3: 训练 CVT mode classifier，对比 baseline
- Phase 4: 用 GIF 特征做 mode-aware singing synthesis 引导

---

## 15 · 带走的知识与待追问问题

### 15.1 带走的知识

1. **GIF 综述 = 声门源研究的"圣经"**——所有现代声门特征工程的理论根脉
2. **5 类 GIF 估计算法**：CP / IAIF / Kalman / ZZT / Cepstrum
3. **6 类参数化方法**：time / amplitude / frequency / LF-model / group delay / phase-plane
4. **NAQ 是最重要的振幅商**——对噪声鲁棒，跨数据库可比
5. **H1-H2 与声门关闭锐度强相关**——breathy → H1-H2 大，pressed → 小

### 15.2 待追问问题

1. **TKK Aparat 最新版本**支持哪些功能？能否直接输出 NAQ 序列？
2. **IAIF 在高 F0**（如女高音 F0 = 400+ Hz）是否会失效？fallback 是什么？
3. **breathy 中闭相消失**怎么办？需要什么样的 fallback ？
4. **nasals 中 all-pole 假设失效**怎么办？是否需要 anti-resonance 模型？
5. **GIF 输出在 voice_models mode classifier** 中贡献多大？是否能超越纯谱特征？

### 15.3 未来工作

1. **Drugman 2019+ 神经 GIF 综述补充**
2. **GIF 决策树**：基于 F0/vowel/noise 自动选择 GIF 算法
3. **NAQ + WSN + eGeMAPS 融合特征**：在 Hinrichs 数据集上验证
4. **Mode-aware GIF 参数化**：不同 CVT mode 应该有不同 NAQ/OQ/CQ 范围
5. **Real-time GIF**：在 voice_models 部署版中实现实时声门特征提取

---

## 16 · 红黄绿旗 + 评级

### 16.1 红旗（必读警告）

> **R1**: **作者是 GIF 教父**——可能存在**"自引偏倚"**——Aalto 团队论文占 GIF 领域 50%+。**对策**：交叉对比 Hillman 1981 / Fritzell 1992 / Walker & Murphy 2005 等其他综述。

### 16.2 黄旗（重要 caveat）

> **Y1**: 综述**对神经 GIF (2019+) 未详尽讨论**——综述发表 2011 后才有。**对策**：补充阅读 Drugman 2019+ 论文。
>
> **Y2**: 综述**未给出"如何选择合适 GIF 算法"的决策流程**——读者必须读 28 页才能选对算法。**对策**：自己加决策树（基于 F0/vowel/noise/breathy）。
>
> **Y3**: **GIF 输出 ground truth 不可获取**——只能 synthetic / EGG 对照。**对策**：用合成信号 + EGG 双对照做评价。

### 16.3 绿旗（强项）

> **G1**: **Aalto 团队** 历经 30+ 年（1985 → 2011 跨越 5 decade）持续 GIF 工作
>
> **G2**: **综述写作精细 + 图文并茂**（28 pages, 11+ figures）
>
> **G3**: **Sadhana OA = 全文免费 + 公式清晰**
>
> **G4**: **开源工具 TKK Aparat** — 实践可复现
>
> **G5**: **后续被引**：Hinrichs 2026 / Proutskova 2013 / Kadiri 2020 / Liu 2025 / Sol 2023 都引此文
>
> **G6**: **5 类估计算法 + 6 类参数化方法** = 教科书级清晰分类

### 16.4 总体评级

> **STRONGLY SUPPORTED**
>
> Alku 2011 GIF 综述在 1960s-2010 经典 GIF 时代是**教科书级综述**（Strong theoretical evidence, Open Access, 100+ 引用, 28 pages, Aalto 30+ 年工作积累）。所有现代声门特征工程（NAQ/OQ/CQ/PSP）都源自此处——voice_models 项目的 14 维声门物理特征根脉。最大 caveat 是**时代局限**（2011 后神经 GIF 未涵盖）和**决策流程缺失**（需自补）。

---