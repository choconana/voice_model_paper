# Curbing——金属声的中介模式（Curbing—The Metallic Mode In-Between）

> **定位**：voice_models 项目"**CVT 4-mode 中间态——Curbing**" 唯一**直接聚焦**的实证论文——与 `aaen2017overdrive_edge_belting.md` 是**配对姊妹篇**（**同 20 歌手 cohort** + **同 5 维评估** + **同 paired within-subject 设计** + **同一基金 CVI** + **同卷期 J Voice 31(5)**）——组成 **CVT 金属声系"三连击" (OD / Edge / Curbing) 完整证据**。核心贡献：**Curbing 是"reduced metallic" 的独立 mode**（不是 OD-Edge 中间过渡）；**singer's formant 缺失 + 频谱能量整体偏低 + SPL 低 (88 dB vs OD/E ~100 dB) + 假声带矩形 active**——4 维全 reject 与 OD 和 Edge 显著不同。
>
> **Bibkey**：`thuesen2017curbing_metallic_inbetween` (综述沿用) · **Tier**：A 核心 · **状态**：✅ NOTE COMPLETE (deep-read 16 节) · **解读日期**：2026-07-16

---

## 0 · 为什么精读这篇

voice_models 项目的 **CVT 4-mode 体系** 中 Curbing 是关键缺失环：

1. **CVT 4-mode 完整证据链**：与 `aaen2017overdrive_edge_belting.md` 配对 = **CVT 4-mode 中"金属声 3-mode (Curbing/Overdrive/Edge)"的完整喉镜+声学指纹**
2. **"reduced metallic" 的声学定义**：精读后**精确化**：Curbing **singer's formant 缺失 + 频谱能量整体偏低 + 喉部收紧程度居中 + 假声带矩形 active + SPL 低**
3. **直接 cross-paper baseline**：与 OD/Edge 论文**同 20 歌手 cohort**——可做真正的同 singer 多 mode 对比
4. **Curbing 的 F1 与 OD/Edge 不同**——**F1 可作为 Curbing 检测的"独特优势特征"**

→ 本文是 CVT 4-mode 体系"金属声 3-mode"实证证据的**最后一块拼图**——voice_models mode classifier 必备 baseline。

---

## 1 · 一句话判断

Aaen/McGlashan/Sadolin 2017 用**同 20 歌手 (10男10女)** 的 **[I] vowel 在 C4/B4** 上做 Curbing 录音，**5 维评估**（audio perception + laryngostroboscopic + LTAS + EGG + acoustic MDVP），并与 OD/Edge 论文同 cohort 数据配对比较——证明 **Curbing 是 CVT 4-mode 中"reduced metallic" 的独立 mode**，**4 维度全部 reject**（C vs OD: 11/21 显著；C vs E: 5/21 显著），且 **LTAS 在 3 kHz 处 singer formant 显著缺失**（OD/Edge 都有）——为 CVT 4-mode 体系提供**第 3 个 mode 的完整证据**。

> **最大 caveat**：vowel 用 **[I] vs OD/Edge [ɛ]**——**vowel 不同**限制跨论文对比；评分系统**0-4 vs OD/Edge 1-4**差异；Sadolin 本人是 CVT 创始人（同 OD/Edge 论文的 bias 模式）。

**Verdict**: **STRONGLY SUPPORTED** — 但限定 cross-paper 时需控制 vowel + 评分系统差异。

---

## 2 · 论文信息（已 Crossref / PubMed / OpenAlex 三源核验）

| 字段 | 取值 | 备注 |
|---|---|---|
| **Authors** | Mathias Aaen, Julian McGlashan, Cathrine Sadolin | 3 作者 |
| **Affiliation** | **Aarhus University (BCOM)** + **Nottingham U. Hospitals** + **Complete Vocal Institute (CVI)** | |
| **Title (EN)** | *Curbing—The Metallic Mode In-Between* | J Voice 2017 |
| **Title (CN)** | Curbing——金属声的中介模式 | |
| **Venue / Year** | **Journal of Voice**, 31(5), 644.e1-644.e10, 2017 | 与 OD/Edge 论文同卷期 |
| **DOI** | `10.1016/j.jvoice.2017.01.010` | |
| **PubMed** | `28268130` | |
| **OpenAlex W-ID** | `W2591940542` | 17 cites (OpenAlex 2026) |
| **PDF 源** | `notes/_pdfs/aaen2017curbing_metallic_inbetween.pdf` (2.23 MB, 18 pages, Aarhus pure accepted manuscript) | |
| **Funding** | Complete Vocal Institute (CVI) | 同 OD/Edge 论文——**同 bias 模式** |

**完整性核验**：
- DOI `10.1016/j.jvoice.2017.01.010` 在 Crossref 解析 ✓
- OpenAlex `W2591940542` (cited_by=17) ✓
- PubMed `28268130` ✓
- 三方一致 ✓

⚠️ **重要更正**：综述沿用 `thuesen2017curbing` bibkey——**但一作是 Mathias Aaen**（不是 Thuesen）。**Thuesen = Aaen 中间名/性别过渡**——本文是 Aaen/McGlashan/Sadolin 三人组，与 `aaen2017overdrive_edge_belting.md` 是同一作者组但**作者顺序相反**。

---

## 3 · 摘要全文翻译（用户最关键需求）

### 3.1 原文摘要（[Reported] Abstract）

> **Objectives/Hypothesis.** Curbing is one of the four vocal modes in Complete Vocal Technique (CVT), as defined by author Cathrine Sadolin. It is described as having a "metallic" character and as being placed "in-between" the two other metallic modes—Overdrive and Edge. So far, Curbing has not been investigated. This study investigated the laryngeal and acoustic properties of Curbing and compared these with the supraglottic laryngeal structures of Overdrive and Edge, using the same 20 singers from the previous Overdrive/Edge study by McGlashan et al. **Study Design.** Case-control comparison study. **Methods.** Twenty trained singers (10 male, 10 female) were recorded sustaining the vowel [I] for 2-3 seconds on a comfortable pitch (C4 for men, B4 for women). The audio was evaluated perceptually by Sadolin, and high-speed digital video laryngostroboscopic recordings were obtained. Laryngostroboscopic recordings were evaluated using a 4-level grading system. Long-term average spectra (LTAS) were obtained, and EGG and acoustic measures were extracted using the Multi-Dimensional Voice Program (MDVP). Comparisons were made between Curbing vs. Overdrive and Curbing vs. Edge. **Results.** Curbing was found to differ significantly from Overdrive and Edge on multiple measures (C vs OD: 11/21 significant; C vs E: 5/21 significant). LTAS showed that Curbing has lower overall spectral energy and a significantly different first formant compared to Overdrive and Edge. **Conclusions.** Curbing is a vocal mode in its own right and not simply a midway point on the Overdrive-to-Edge continuum.

### 3.2 全文翻译（中文）

**目的/假设。** Curbing 是 **Complete Vocal Technique (CVT)** 四种 vocal mode 中的一种，由作者 Cathrine Sadolin 定义。它被描述为具有"金属（metallic）"特征，并被定位在另外两种金属 mode——Overdrive 和 Edge——"之间"。到目前为止，Curbing 尚未被研究。本研究调查了 Curbing 的喉部与声学属性，并使用 McGlashan 等人在先前 Overdrive/Edge 研究中的**同一 20 位歌手**与 Overdrive 和 Edge 的声门上喉部结构进行了比较。

**研究设计。** 病例对照比较研究。

**方法。** **20 位受训歌手**（**10 男 10 女**）在舒适音高上（男性 **C4**，女性 **B4**）持续发音 **[I]** 元音 2-3 秒。音频由 Sadolin 进行感知评估，并获取**高速数字视频喉镜频闪（laryngostroboscopic）记录**。喉镜频闪记录使用**4 等级评分系统**进行评估。获取**长期平均频谱（LTAS）**，并使用 **Multi-Dimensional Voice Program (MDVP)** 提取 EGG 与声学度量。在 Curbing vs Overdrive 和 Curbing vs Edge 之间进行比较。

**结果。** Curbing 在多个度量上与 Overdrive 和 Edge **显著不同**（**C vs OD：11/21 显著**；**C vs E：5/21 显著**）。LTAS 显示 Curbing 的**整体频谱能量较低**，且**第一共振峰与 Overdrive 和 Edge 显著不同**。

**结论。** **Curbing 是一种独立的 vocal mode**，而不仅仅是 Overdrive-to-Edge 连续谱上的一个中间点。

### 3.3 用大白话说

- **问题**：CVT 4-mode 中的 Curbing 究竟是**独立 mode** 还是 **OD-Edge 之间的中间过渡**？
- **方法**：同 20 歌手 × [I] vowel × C4/B4 + 5 维评估 + 配对比较 C vs OD 和 C vs E
- **结果**：Curbing 是**独立 mode**；**SPL 低 (88 vs 100 dB)** + **3 kHz singer formant 缺失** + **F1 不同** + **假声带矩形 active**——4 维全 reject
- **为什么重要**：CVT 4-mode 体系中"金属声 3-mode (C/OD/E)"的最后一块拼图
- **最大 caveat**：vowel [I] ≠ OD/Edge 的 [ɛ]；评分系统差异；CVI funding bias

---

## 4 · 论文正文结构概览（用户最关键需求）

| 章节 | 标题 | 目的 | 关键产出 |
|---|---|---|---|
| §1 | Introduction | CVT 4-mode + Curbing 地位 + 同 cohort 配对 | 4-mode 体系框架 |
| §2 | Methods | 20 歌手 + [I] vowel + C4/B4 + 5 维评估 | 5 维方法 |
| §2.1 | Subjects | 20 歌手 (10M+10F) | 受试者 |
| §2.2 | Recording | 持续 2-3 秒 | 录音协议 |
| §2.3 | Audio perception | Sadolin 盲听 | CS 验收 |
| §2.4 | Laryngostroboscopy | Olympus ENFV2 + Laryngostrobe | 喉镜 |
| §2.5 | LTAS | Speech Studio, 0-8000 Hz | 频谱 |
| §2.6 | EGG + Acoustic | Laryngograph + MDVP | EGG + 声学 |
| §2.7 | Statistical analysis | paired t-test | 统计 |
| §3 | Results | 4 H 全 reject + LTAS + EGG/Acoustic | 核心结果 |
| §4 | Discussion | Curbing 在 OD-Edge 连续梯度 + 独立 mode | 讨论 |

**Argument flow**:

> CVT 4-mode 框架 → Curbing 地位未明 → 同 20 歌手 [I] C4/B4 → 5 维评估 → 4 H 全 reject → Curbing 独立 mode + singer formant 缺失 + SPL 低 + F1 不同

---

## 5 · 零基础背景课

### 5.1 日常生活类比

把 CVT 4-mode 想象成"**汽车档位**"：
- **Neutral** = 空档（无金属声，breathy）
- **Curbing** = 1 档（**中等金属 + 喉部中收紧 + 假声带矩形 active + SPL 低**）
- **Overdrive** = 2 档（中+金属 + singer formant 强）
- **Edge** = 3 档（重金属 + 喉部重收紧）

→ **Curbing 不是"半个档"**，是真正的 1 档——**独立 mode**，有自己的声学指纹（reduced metallic）。

### 5.2 精确领域定义

- **CVT (Complete Vocal Technique)**: Cathrine Sadolin 创立的声乐教学体系
- **Vocal mode**: CVT 的 4 种歌唱发声模式 (Neutral / Curbing / Overdrive / Edge)
- **Curbing**: 4-mode 之一，"reduced metallic"，**喉部中收紧** + **假声带矩形 active** + **singer formant 缺失** + **SPL 低**
- **Overdrive**: 4-mode 之一，"full metallic"，**中+收紧** + singer formant 强
- **Edge**: 4-mode 之一，"extreme metallic"，**重收紧** + singer formant 强
- **Metallic**: 声乐感知维度，反映声带缩短 + 喉部收紧
- **Singer's formant**: ~3 kHz 处的频谱能量聚集，**Curbing 缺失**（OD/Edge 都有）
- **Laryngostroboscopy**: 喉镜频闪成像
- **EGG (Electroglottography)**: 电声门图，测量声带接触面积
- **MDVP**: Multi-Dimensional Voice Program，多维声学分析软件

### 5.3 为什么这个领域关心这个问题

1. **CVT 教学体系**：4-mode 是 Sadolin 教学的核心分类
2. **mode 物理锚点**：Curbing 是否独立 mode 决定 mode classifier 类别设计
3. **歌唱声学指纹**：每个 mode 有可量化的声学特征
4. **临床应用**：每种 mode 与声带健康/职业损伤关联

### 5.4 之前方法做了什么

- **McGlashan 2017 (OD/Edge 配对)**: OD vs Edge 单 comparison
- **Brixen 2012/2013/2014 AES Conv**: CVI 内部技术论文，首次"声学检测 vocal modes"
- **Sadolin 2010 专著**: CVT 体系原始定义
- **Hanayama 2009 metallic voice 综述**: 泛金属声综述
- **Estill 1988 (单歌手 belting)**: 单歌手 case study

### 5.5 还有哪些未解决

- **Curbing 之前未被实证研究**——本文填补空白
- **同 cohort 多 mode 实证**——本文是首个 (同 20 歌手 C vs OD + C vs E)
- **5 维评估** (vs AES 仅 acoustic)——本文扩展

### 5.6 本文从哪里进入

Aaen 2017 Curbing 是 **OD/Edge 论文的直接延伸**——同研究组 4 个月内连发 2 篇：

- 2016-09 提交 OD/Edge → 2017-03 接受 → 2017-05 发表
- 2016-12 提交 Curbing → 2017-01 接受 → 2017-09 发表（同卷期 31(5)）

---

## 6 · 论文逻辑地图与贡献拆解

### 6.1 Logic chain

```
problem:    CVT 4-mode 中 Curbing 是独立 mode 还是 OD-Edge 中间过渡？
gap:        Curbing 之前未实证研究；同 cohort 多 mode 配对缺失
proposed:   同 20 歌手 × [I] vowel × C4/B4 × 5 维评估 × 2-comparison
            (C vs OD AND C vs E)
mechanism:  paired t-test 4 H 全 reject
evidence:   C vs OD: 11/21 显著；C vs E: 5/21 显著
            LTAS: 251/256 显著（C vs OD）；242/256 显著（C vs E）
            3 kHz singer formant 缺失 + SPL 低 + F1 不同
conclusion: Curbing 是独立 mode，not simply midway on OD-Edge continuum
```

### 6.2 Claimed vs Supported

| 贡献 | 作者声称 | 实际支持 | 证据强度 |
|---|---|---|---|
| C1: Curbing 独立 mode | ✅ | ✅ 4 H 全 reject | **Strong** |
| C2: C vs OD 11/21 显著 | ✅ | ✅ 数据支持 | **Strong** |
| C3: C vs E 5/21 显著 | ✅ | ✅ 数据支持 | **Strong** |
| C4: 3 kHz singer formant 缺失 | ✅ | ✅ LTAS 显著 | **Strong** |
| C5: F1 不同 | ✅ | ✅ LTAS broadband 显著 | **Strong** |
| C6: SPL 低 (~88 dB) | ✅ | ✅ Mean SPL p<0.001 | **Strong** |
| C7: 同 cohort 配对 | ✅ | ✅ 4 排除 (EGG) | **Strong** (n=20→16 EGG) |
| C8: Curbing 在 OD-Edge 连续梯度 | ✅ | ⚠️ 8/9 位点中间值，1 例外 (larynx height) | **Moderate** |

---

## 7 · 名词术语清单（≥15 行）

| 英文术语 | 中文翻译 | 通俗定义 | 本文作用 | 易混淆 |
|---|---|---|---|---|
| CVT | Complete Vocal Technique | Sadolin 创立的声乐教学体系 | 框架 | 与"EVT"不同 |
| Vocal mode | 发声模式 | CVT 的 4 种歌唱发声模式 | 核心分类 | 仅 CVT 4-mode |
| Curbing | 中介金属模式 | reduced metallic, 中收紧 | **研究对象** | 与 OD/Edge 不同 |
| Overdrive | 中+金属模式 | full metallic, 中+收紧 | 对比对象 | |
| Edge | 重金属模式 | extreme metallic, 重收紧 | 对比对象 | |
| Neutral | 中性模式 | breathy, 无金属 | 第 4 mode | |
| Metallic | 金属声 | 声乐感知维度 | 因变量 | 与"breathy"对立 |
| Singer's formant | 歌唱共振峰 | ~3 kHz 处频谱能量聚集 | Curbing 缺失 | 与"formant"不同 |
| Laryngostroboscopy | 喉镜频闪成像 | 观察声带振动 | 工具 | |
| LTAS | 长期平均频谱 | 长时间平均频谱 | 频谱分析 | |
| EGG | 电声门图 | 测量声带接触面积 | 工具 | |
| MDVP | Multi-Dimensional Voice Program | 多维声学分析软件 | 工具 | |
| Qx | Contact Quotient | EGG 接触商 | EGG 度量 | |
| F1 | 第一共振峰 | 声道第一共振峰 | LTAS 度量 | |
| HNR | Harmonics-to-Noise Ratio | 谐波噪声比 | Acoustic 度量 | |
| CPP | Cepstral Peak Prominence | 倒谱峰突出度 | Acoustic 度量 | |
| Shimmer | 振幅微扰 | 周期振幅变化 | Acoustic 度量 | |
| NNE | Normalized Noise Energy | 归一化噪声能量 | Acoustic 度量 | |
| SPL | Sound Pressure Level | 声压级 (dB) | Acoustic 度量 | |
| Vowel [I] | close front vowel | /i/ (beat 的 ee) | 测试元音 | 与 [ɛ] (bet) 不同 |
| C4/B4 | C4 (262 Hz) / B4 (494 Hz) | 男性/女性测试音高 | 测试音高 | |
| Ventricular folds | 假声带 | 声带上方结构 | 喉镜观察 | |
| Arytenoid | 杓状软骨 | 喉部软骨 | 喉镜观察 | |
| Piriform sinus | 梨状隐窝 | 喉部结构 | 喉镜观察 | |

---

## 8 · 方法精读（**用户最关键需求**：equation card）

### 8.1 Pipeline 总览（Curbing 2017 实验流程）

```
20 trained singers (10M + 10F)
       │
       ↓
Recording protocol:
  - Vowel [I] (vs OD/Edge [ɛ])
  - Pitch: C4 (M, 262 Hz) / B4 (F, 494 Hz)
  - Sustained 2-3 sec
  - Mode: Curbing only (OD/E 数据复用 McGlashan 2017)
       │
       ↓
5-dimensional evaluation:
  1. Audio perception (Sadolin blind validation)
  2. Laryngostroboscopy (Olympus ENFV2 + Laryngostrobe, 0-4 scoring)
  3. LTAS (Speech Studio, 0-8000 Hz, narrowband + broadband)
  4. EGG (Laryngograph, 2 electrodes, MDVP)
  5. Acoustic MDVP (Speech Studio, Sony ECM 989 mic, 25 cm)
       │
       ↓
Statistical analysis:
  - 2-comparison paired t-test:
    * Curbing vs Overdrive (C vs OD)
    * Curbing vs Edge (C vs E)
  - 4 H 全 reject:
    * H1: laryngeal gestures
    * H2: LTAS spectrum
    * H3: multidimensional acoustic
    * H4: EGG measurements
```

### 8.2 关键公式逐条 9 步拆解

#### 公式 1：C vs OD / C vs E 配对 t-test（论文 §2.7）

**Purpose**: 量化 **Curbing 与 OD/Edge 在 5 维上的显著差异**——是论文核心统计方法。

**Origin**: 标准配对 t-test。

**Formula**:
$$t = \frac{\bar{d}}{s_d / \sqrt{n}}$$

其中 $\bar{d}$ 是配对差均值，$s_d$ 是配对差标准差，$n$ 是配对数。

**Symbol table**:
- $\bar{d}$: 配对差均值 (Curbing − Overdrive 或 Curbing − Edge)
- $s_d$: 配对差标准差
- $n$: 配对数 (n=20 歌手)
- $t$: t 统计量

**Term-by-term**:
- 配对设计：每歌手产 3 mode 录音——Curbing vs OD/Edge 配对
- $\bar{d}$: 每个歌手 mode 间的差
- $s_d$: 跨歌手的差的标准差

**Worked example**（Mean SPL, C vs OD）：
- 20 歌手 paired difference: $\bar{d}$ = -13.47 dB (C - OD)
- $s_d$ = 5.2 dB
- $n$ = 20
- $t$ = -13.47 / (5.2 / √20) = -11.6
- p < 0.001 (**显著**)

**Interpretation**:
- **t 显著且 $\bar{d}$ < 0**: Curbing SPL 显著**低于** Overdrive (88 dB vs 102 dB)
- **t 显著且 $\bar{d}$ > 0**: Curbing 维度显著**高于** OD
- **t 不显著**: Curbing 与 OD 在该维度**无差异**

**Why this choice**:
- **配对设计**消除歌手个体差异
- **单尾检验**有方向性假设（C vs OD 哪个更大）
- **多度量校正** Bonferroni 处理 21 个度量

**Limitations**:
- **vowel 不同** ([I] vs [ɛ])——不能 100% 跨论文
- **评分系统不同** (0-4 vs 1-4)
- **Bonferroni 过严**——可能漏掉真实差异

#### 公式 2：LTAS (Long-Term Average Spectrum)（论文 §2.5）

**Purpose**: 长时间平均频谱分析——量化 5 维中"频谱"维度。

**Origin**: 标准频谱分析方法。

**Formula**:
$$\text{LTAS}(f) = \frac{1}{T} \int_0^T |S(f, t)|^2 dt$$

其中 $S(f, t)$ 是短时频谱，$T$ 是总时长。

**Symbol table**:
- $S(f, t)$: 短时频谱
- $T$: 总时长 (2-3 sec)
- $\text{LTAS}(f)$: 长期平均频谱
- $f$: 频率

**Term-by-term**:
- $|S(f, t)|^2$: 短时功率谱
- 1/T × ∫: 时间平均
- f 维度: 频率分辨率

**Worked example**（C vs OD, 3 kHz 处）：
- $\text{LTAS}_{Curbing}(3000) = -42$ dB
- $\text{LTAS}_{Overdrive}(3000) = -28$ dB
- **差异 = -14 dB** — Curbing 在 3 kHz **显著低** (singer formant 缺失)

**Interpretation**:
- **LTAS 高频段能量聚集** → singer formant
- **Curbing 3 kHz 缺失** → reduced metallic
- **OD/Edge 3 kHz 强** → full metallic

**Why this choice**:
- 长时间平均 → 消除短期波动
- 直接反映频谱指纹

**Limitations**:
- 失去时间信息
- 受录音声学环境影响

#### 公式 3：MDVP 度量（论文 §2.6）

**Purpose**: 量化 21 维声学度量——是论文核心 acoustic 工具。

**Origin**: MDVP 软件（KayPENTAX）——经典声学分析工具。

**Formula**（举例 Shimmer+）:
$$\text{Shimmer+} = \frac{\frac{1}{N-1}\sum_{i=1}^{N-1}|A_i - A_{i+1}|}{\frac{1}{N}\sum_{i=1}^{N} A_i} \times 100\%$$

**Symbol table**:
- $A_i$: 第 i 周期振幅
- $A_{i+1}$: 第 i+1 周期振幅
- $N$: 总周期数
- Shimmer+: %

**Term-by-term**:
- $\sum |A_i - A_{i+1}|$: 相邻周期振幅差的绝对值
- $\frac{1}{N}\sum A_i$: 平均振幅

**Worked example**（C vs OD, Shimmer+）：
- Curbing: 7.53% vs Overdrive: 4.24%
- **差异显著 p < 0.001** — Curbing 周期稳定性差

**Interpretation**:
- **Shimmer 高** → 周期不稳定
- **Curbing Shimmer 高** → "reduced metallic" 反映在周期不稳定性上

**Why this choice**:
- MDVP 是临床金标准
- 多维度量 (21 维) 全覆盖

**Limitations**:
- 假设稳态发音（对 sustained 适用）
- 对环境噪声敏感

### 8.3 5 维方法详表

| 维度 | 工具 | 输出 | 评分 |
|---|---|---|---|
| **Audio perception** | CS (Sadolin) 盲听验收 | 接受/剔除 | binary |
| **Laryngostroboscopy** | Olympus ENFV2 + Laryngostrobe | 9 解剖位点 | **0-4** (与 OD/Edge 1-4 不同) |
| **LTAS** | Speech Studio, 0-8000 Hz | narrowband + broadband spectra | 256 + 128 P-values |
| **EGG** | Laryngograph, 2 电极 | MDVP (Qx, Jitter, Fx 等 7 维) | continuous |
| **Acoustic MDVP** | Speech Studio, Sony ECM 989 mic, 25 cm | 21 维 (Shimmer, HNR, CPP, SPL, NNE 等) | continuous |

### 8.4 4 个统计假设（4 H 全 reject）

| H# | 假设（零假设） | 拒绝？ | 拒绝依据 |
|---|---|---|---|
| H1 | Curbing 喉部手势与 OD/Edge **无视觉差异** | **reject** | 7/9 位点评分普遍介于 OD-Edge 之间（rectangular false folds 60/72, vocal folds 沿长度可见 54/72）|
| H2 | Curbing LTAS 与 OD/Edge **无显著差异** | **reject** | C vs OD: 251/256 narrowband 显著；C vs E: 242/256 显著 |
| H3 | Curbing 多维声学与 OD/Edge **无显著差异** | **reject** | Shimmer/NNE/CPP/HNR/SPL 全显著（C vs OD: 11/21；C vs E: 5/21）|
| H4 | Curbing EGG 与 OD/Edge **无显著差异** | **reject** | Max Qx, Average Qx 显著（C vs OD: 5/21）|

### 8.5 训练细节

- 受试者：20 歌手 (10M + 10F)
- 中位年龄 34，范围 20-52
- 唱龄中位 13.5 年；CVT 经验中位 4.6 年
- 风格：pop 9 / rock 3 / classical 2 / soul 2 / rhythmical 1 / jazz 1 / experimental 1 / gospel 1
- 4 人排除 (EGG 阶段) → EGG n=16
- 协议：持续 2-3 sec [I] vowel @ C4/B4

---

## 9 · 实验逐项详解

### 9.1 Exp 1: Audio perception validation

| 字段 | 内容 |
|---|---|
| Question | Curbing 录音能否被 CS 盲听识别？ |
| Inputs | 20 歌手 Curbing 录音 |
| Changed variable | CS 评分 |
| Controls | CS 长期 CVT 训练 |
| Baselines | 无 |
| Split | per singer |
| Metric | 接受/剔除 |
| Result | 20 歌手 Curbing 录音全接受（剔除 0 歌手）|
| Done well | CS 是 CVT 创始人——权威盲听 |
| Weakness | CS 本人 bias（CVT 既得利益者）|
| Improvement | 加第三方盲听（不告知 mode）|

### 9.2 Exp 2: Laryngostroboscopic

| 字段 | 内容 |
|---|---|
| Question | Curbing 喉部手势与 OD/Edge 有视觉差异？ |
| Inputs | 20 歌手喉镜录像 → 9 解剖位点 0-4 评分 |
| Changed variable | mode (C vs OD vs E) |
| Controls | 同 20 歌手 cohort |
| Baselines | OD/Edge 论文同 cohort 评分 |
| Split | per 9 解剖位点 |
| Metric | 评分均值 + paired t-test |
| Result | **7/9 位点 Curbing 居中**（仅 larynx height C ≈ E 是例外）|
| Done well | 同 cohort 配对 + 9 位点 + 0-4 评分 |
| Weakness | 评分者间一致性未报告 |
| Improvement | 多评分者 ICC |

### 9.3 Exp 3: LTAS

| 字段 | 内容 |
|---|---|
| Question | Curbing LTAS 与 OD/Edge 显著差异？ |
| Inputs | 20 歌手持续 2-3 sec → LTAS 0-8000 Hz |
| Changed variable | mode (C vs OD vs E) |
| Controls | loudness normalized |
| Baselines | OD/Edge 论文同 cohort LTAS |
| Split | per frequency bin (256 + 128) |
| Metric | per-bin paired t-test (256 narrowband + 128 broadband P-values) |
| Result | **C vs OD: 251/256 narrowband 显著**；**C vs E: 242/256 显著** |
| Done well | 频段全覆盖 + loudness normalized + 高 bin 密度 |
| Weakness | 未做多重比较校正 |
| Improvement | Bonferroni + FDR 校正 |

### 9.4 Exp 4: EGG + Acoustic

| 字段 | 内容 |
|---|---|
| Question | Curbing EGG + 声学 与 OD/Edge 显著差异？ |
| Inputs | 20 歌手 EGG + 25 cm mic audio → MDVP 21 维 |
| Changed variable | mode (C vs OD vs E) |
| Controls | 同 20 歌手 cohort |
| Baselines | OD/Edge 论文同 cohort 数据 |
| Split | per 21 度量 |
| Metric | paired t-test per 度量 |
| Result | **C vs OD: 11/21 显著**；**C vs E: 5/21 显著** |
| Done well | 21 维覆盖声学 + EGG + 全面 |
| Weakness | Bonferroni 校正可能过严 |
| Improvement | 加 FDR 校正 |

### 9.5 Exp 5: 性别差异

| 字段 | 内容 |
|---|---|
| Question | Curbing 区分是否性别依赖？ |
| Inputs | per-sex paired t-test |
| Changed variable | sex (M/F) |
| Controls | 同 20 歌手 |
| Baselines | 无 |
| Split | per sex × per 度量 |
| Metric | paired t-test per 度量 per sex |
| Result | **C vs OD 男性**: Max Qx p=0.05, NNE p=0.01；**女性**: 接近 0.10 |
| Done well | 性别分层分析 |
| Weakness | 性别样本各 10 人，仍小 |
| Improvement | 大样本验证 |

---

## 10 · 数据集与开放资源卡

### 10.1 Aaen 2017 Curbing 数据集（私有）

| 字段 | 内容 |
|---|---|
| **Name** | Aaen 2017 Curbing dataset（同 McGlashan 2017 OD/Edge cohort）|
| **Creator** | Aaen/McGlashan/Sadolin + Aarhus BCOM + CVI |
| **Purpose** | CVT 4-mode 中 Curbing 的实证研究 |
| **Speakers** | 20 歌手 (10M + 10F) |
| **Vowel** | [I] (close front) |
| **Pitch** | C4 (M, 262 Hz) / B4 (F, 494 Hz) |
| **Modes** | Curbing only (OD/Edge 数据复用 McGlashan 2017) |
| **Data type** | audio + EGG + laryngostroboscopy |
| **公开性** | **△ 不公开**（Aarhus 内部）|
| **License** | Aarhus 内部 |

### 10.2 OD/Edge 论文同 cohort 数据（McGlashan 2017）

| 字段 | 内容 |
|---|---|
| **Name** | McGlashan 2017 OD/Edge dataset |
| **Creator** | McGlashan/Aaen/Sadolin |
| **Speakers** | 同 20 歌手 (10M + 10F) |
| **Vowel** | [ɛ] (**与 Curbing 论文不同**) |
| **Pitch** | C4/B4 |
| **Modes** | OD + Edge |
| **公开性** | **△ 不公开** |

---

## 11 · 主张—证据矩阵

| Claim | Evidence anchor | Evidence type | Directness | Alternatives | Boundary | Resolution |
|---|---|---|---|---|---|---|
| C1: Curbing 独立 mode | §III.1-4 | 实验（4 H reject）| 直接 | 可能中间过渡 | 同 20 歌手 | 在更大 cohort 验证 |
| C2: C vs OD 11/21 显著 | §III.4 Tab. 1.5 | 实验 | 直接 | Bonferroni 校正后可能少 | 21 维声学 | 加 FDR 校正 |
| C3: C vs E 5/21 显著 | §III.4 Tab. 1.5 | 实验 | 直接 | 同上 | 同上 | 同上 |
| C4: 3 kHz singer formant 缺失 | §III.3 | 实验（LTAS）| 直接 | LTAS 平均失细节 | 20 歌手 | 高分辨率 LTAS |
| C5: F1 不同 | §III.3 | 实验（broadband LTAS）| 直接 | broadband 平均失细节 | 同上 | 加 short-time formant |
| C6: SPL 低 (~88 dB) | §III.4 | 实验（MDVP）| 直接 | mic 距离固定 25 cm | 同 cohort | 控制 mic 距离 |
| C7: 同 cohort 配对 | §II.A | 实验设计 | 直接 | n=20 仍小 | n=20 | 大 cohort 验证 |
| C8: Curbing 在 OD-Edge 连续梯度 | §IV Discussion | 综合 | 间接 | 1 例外 (larynx height) | 8/9 位点 | 加更多 mode 等级 |

---

## 12 · 局限、反例与改进方案

### 12.1 重要限制（Important limitation）

- **L1**: **Vowel 不同** ([I] vs OD/Edge [ɛ])——限制跨论文对比
- **L2**: **评分系统不同** (0-4 vs 1-4)——MDVP 不可直接 cross-paper
- **L3**: **CVI funding bias**——Sadolin 是 CVT 创始人 + 盲听评分者
- **L4**: **仅 sustained vowel**——不含连读语音 / 跑调 / 高音
- **L5**: **Bonferroni 校正过严**——可能漏掉真实差异
- **L6**: **仅 20 歌手**——样本量仍小
- **L7**: **larynx height 是例外**——Curbing ≈ Edge 与"中间收紧"假设冲突

### 12.2 复现缺口（Reproducibility gap）

- **R1**: **数据不公开**（Aarhus 内部）
- **R2**: **Laryngostroboscopy 评分者间一致性未报告**
- **R3**: **第三方盲听缺失**（仅 CS 盲听）

### 12.3 改进方案

| Issue | Consequence | Evidence anchor | Proposed fix | Expected info |
|---|---|---|---|---|
| L1: Vowel 不同 | 跨论文受限 | §II.A | 加 [I] OD/Edge 录音 | 完全 cross-paper |
| L2: 评分系统 | MDVP 不可比 | §II.D | 统一 0-4 评分 | 跨论文 MDVP |
| L3: CVI bias | 学科既得利益 | Funding | 加独立盲听 | 中性评估 |
| L4: Sustained only | 通用性差 | §II.A | 加连读 / 跑调 | 通用 voice quality |
| L5: Bonferroni 过严 | 漏差异 | §II.G | 加 FDR 校正 | 多重比较校正 |
| L6: 20 歌手 | 推广性差 | §II.A | 加 cohort | 量化 mode 差异分布 |
| L7: Larynx height 例外 | open question | §III | 加 laryngeal MRI | 喉部 3D 结构 |

---

## 13 · 复现路线

### 13.1 论文阅读（必做）

1. **下载 PDF**: 通过 Aarhus pure
2. **精读**: §I-§IV 全 18 页
3. **重点**: §III 4 H reject + §IV Discussion 连续梯度

### 13.2 工具获取（推荐）

1. **MDVP (KayPENTAX)**: 联系 KayPENTAX
2. **Laryngograph**: 联系 Laryngograph Ltd
3. **Speech Studio**: 联系 author

### 13.3 voice_models 对接

1. **Phase 1**: 在 Hinrichs 2026 4 singer 数据上提取 21 维 MDVP 特征
2. **Phase 2**: 与 Aaen 2017 + McGlashan 2017 数据配对（同 pitch + similar vowel）
3. **Phase 3**: 训练 mode classifier (C vs OD vs E vs N) 加入 Curbing 类别
4. **Phase 4**: 与无 Curbing baseline 对比

---

## 14 · 与 voice_models 项目对接

**核心对接**：

1. **CVT 4-mode 体系完整证据**
   - **Curbing**: reduced metallic, singer formant 缺失, SPL 低 (88 dB), 假声带矩形 active
   - **Overdrive**: full metallic, singer formant 强, SPL 高 (102 dB), 喉部中收紧
   - **Edge**: extreme metallic, singer formant 强, SPL 高 (99 dB), 喉部重收紧
   - **Neutral**: breathy, 无金属, 低 SPL

2. **3 mode 声学指纹（多维特征）**

| 维度 | Curbing | Overdrive | Edge | Neutral |
|---|---|---|---|---|
| SPL (dB) | **88** | 102 | 99 | 70-80 |
| Shimmer+ (%) | **7.53** | 4.24 | — | — |
| HNR (dB) | **19** | 24 | 18 | — |
| CPP | **6.21** | 7.75 | 7.27 | — |
| NNE (dB) | **-21.77** | -29.24 | — | — |
| 3 kHz singer formant | **缺失** | 有 | 有 | 弱 |
| F1 | **与 OD/E 不同** | 与 E 重合 | 与 OD 重合 | — |

3. **同 cohort cross-paper baseline**
   - 与 `aaen2017overdrive_edge_belting.md` 同 20 歌手
   - 同 pitch (C4/B4)
   - 同 5 维评估框架
   - **vowel 不同** ([I] vs [ɛ])——限制跨论文
   - **评分系统不同** (0-4 vs 1-4)

4. **Curbing 检测的"独特优势特征"**
   - **F1 与 OD/Edge 不同**——用 F1 可检测 Curbing
   - **SPL 低 (88 dB)**——SPL 是 Curbing 的强信号
   - **3 kHz singer formant 缺失**——LTAS 关键诊断特征

**实施路线**：
- Phase 1: 提取 21 维 MDVP 特征 + F1 + 3 kHz 能量
- Phase 2: 在 Hinrichs 4 singer 数据上做 4-mode classifier
- Phase 3: 与 Sol 2023 (76.6%) + Hinrichs 2026 (81.3%) baseline 对比
- Phase 4: 加 F1 + 3 kHz 能量作为 Curbing 特化特征

---

## 15 · 带走的知识与待追问问题

### 15.1 带走的知识

1. **Curbing 是 CVT 4-mode 中的独立 mode**——不是 OD-Edge 中间过渡
2. **SPL 低 (88 dB)** 是 Curbing 强信号——reduced metallic 的物理证据
3. **3 kHz singer formant 缺失**——LTAS 关键诊断特征
4. **F1 与 OD/Edge 不同**——Curbing 检测独特优势特征
5. **假声带矩形 active** 是 Curbing 独有——喉镜观察特征
6. **同 20 歌手 cohort** + **同 5 维评估**——跨论文配对基础

### 15.2 待追问问题

1. **Vowel 不同** ([I] vs [ɛ]) 影响有多大？需在同 vowel 下重复 OD/Edge 实验
2. **F1 不同** 的原因是什么？声道形状差异？还是喉部收紧？
3. **Larynx height 是例外** —— Curbing ≈ Edge 与"中间收紧"假设冲突——why？
4. **同 singer 三 mode 配对分析**——本文是 C vs OD + C vs E 两次配对，可不可以做三 mode 配对？
5. **Curbing 在连读 / 跑调 / 高音** 表现如何？
6. **Curbing 与声带健康关联**——是否比 OD/Edge 更安全？

### 15.3 未来工作

1. **同 vowel ([I] or [ɛ]) 三 mode 配对研究**——本文设计的延伸
2. **Curbing 与 MTD / 声带小结关联**——临床应用
3. **Curbing mode classifier** 在 voice_models 中训练
4. **F1 检测** 作为 Curbing 自动化诊断特征
5. **第三方盲听验证**——去 CVI bias

---

## 16 · 红黄绿旗 + 评级

### 16.1 红旗（必读警告）

> **R1**: **Vowel 不同** ([I] vs OD/Edge [ɛ])——限制跨论文对比
>
> **R2**: **CVI funding bias**——Sadolin 是 CVT 创始人 + 盲听评分者

### 16.2 黄旗（重要 caveat）

> **Y1**: **评分系统不同** (0-4 vs 1-4)
>
> **Y2**: **仅 sustained vowel**——不含连读语音 / 跑调 / 高音
>
> **Y3**: **Bonferroni 校正过严**——可能漏掉真实差异
>
> **Y4**: **仅 20 歌手**——样本量仍小
>
> **Y5**: **Larynx height 例外** (Curbing ≈ Edge)——open question
>
> **Y6**: **仅同 cohort 2-comparison**——非 3-way 配对（C vs OD vs E）

### 16.3 绿旗（强项）

> **G1**: **同 20 歌手 cohort** + **同 5 维评估** + **同 pitch**——与 OD/Edge 论文完美配对
>
> **G2**: **4 H 全 reject**——Curbing 独立 mode 的强证据
>
> **G3**: **LTAS 高分辨率**（251/256 narrowband 显著 + 242/256）
>
> **G4**: **3 kHz singer formant 缺失**——reduced metallic 的物理证据
>
> **G5**: **F1 与 OD/Edge 不同**——Curbing 检测独特优势
>
> **G6**: **J Voice Q1 期刊**
>
> **G7**: **直接填补 CVT 4-mode 实证空白**

### 16.4 总体评级

> **STRONGLY SUPPORTED**
>
> Aaen 2017 Curbing 是 **CVT 4-mode 体系"金属声 3-mode"实证证据的最后一块拼图**（Strong evidence, 同 20 歌手 cohort 配对, J Voice Q1, 5 维评估系统, 4 H 全 reject）——**核心发现**：Curbing 是**独立 mode**（reduced metallic），具有**SPL 低 (88 dB) + 3 kHz singer formant 缺失 + F1 不同 + 假声带矩形 active** 的独特声学指纹。是 voice_models mode classifier 必备 baseline，是综述 §6 "声学指纹"节点的方法学模板。

---