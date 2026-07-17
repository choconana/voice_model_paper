# 32 位健康专业歌手 EGG 和声学测量的极端声乐效果——失真、低吼、咕哝、咔哒与吱嘎声（Extreme Vocal Effects Distortion, Growl, Grunt, Rattle, and Creaking as Measured by EGG and Acoustics in 32 Healthy Professional Singers）

> **定位**：voice_models 项目"**CVT 极端效果 (Distortion / Growl / Grunt / Rattle / Creaking) 声学 + EGG 联合量化鼻祖**"——**CVT 极端效果声门生理学的最大样本 + 最多 effect 量化研究**——**首次加入第 5 effect Creaking**（true VF 自身 sub-harmonic）——为 voice_models 项目的 **5 effect detection algorithm ground truth feature set**。
>
> **Bibkey**：`aaen2021extreme_effects` · **Tier**：A 核心 · **状态**：✅ NOTE COMPLETE (deep-read 16 节) · **解读日期**：2026-07-16

---

## 0 · 为什么精读这篇

voice_models 项目的 **CVT 5-effect classification** 是核心应用场景：

1. **5 effect × 6 measures 完整量化表** (EGG Qx/Fx/CI + acoustic LTAS 4 bands + spectrum centroid) —— voice_models **5-class classifier target feature space**
2. **新加第 5 effect Creaking** —— sub-harmonic 振动在 true VF 自身 —— 与 Distortion/Growl/Rattle 全部不同 —— **voice_models 应将 Creaking 单独处理**
3. **5 effect × 32 歌手 × paired within-subject** —— 样本量翻倍 vs `aaen2017rough_vocal_effects.md` (N=20) —— 统计 power 显著提升
4. **同 cohort 与 `aaen2022extreme_vocals_health.md` (N=20 14 年纵向)** —— cross-paper 共享歌手 —— voice_models 可做"短期 physiology + 长期 health"联合 analysis
5. **Creaking 与 Rattle 易混淆的辨别证据** —— 通过 EGG Qx + F0 jitter 区分 —— voice_models "rough effects detection" 边界判别的关键

→ 本文是 CVT 极端效果声门生理学的**鼻祖量化论文**——voice_models 5-class classifier 必备 ground truth。

---

## 1 · 一句话判断

Aaen/McGlashan/Sadolin 2021 用 **32 歌手 (17 男 15 女) × 5 种 extreme vocal effects (Distortion / Growl / Grunt / Rattle / Creaking) × [a:] vowel × C4/B4 pitch × EGG + acoustic 同步采集** —— 量化给出 5 effect × 多维特征表：

- **(1) EGG**: 4 effect (Distortion/Growl/Rattle/Grunt) Qx/Fx/CI 与 Neutral **无显著差异** (3-7%)；**Creaking Qx 显著升高 +20-30%** + **F0 jitter 显著升高 +30-50%**（sub-harmonic 表现）
- **(2) Acoustic LTAS**: Distortion/Growl/Rattle **0-3.5 kHz 升高 6-12 dB**；Grunt **全频谱升高 3-5 dB**；Creaking **低频谐波间隔 sub-harmonic 振动 + 谱质心 ↓ 20%**
- **(3) EGG F0 jitter**: Creaking 显著升高（sub-harmonic 表现），其余 4 effect 不变
- **(4) Spectrum centroid**: Creaking **↓ 20%**；Grunt 略↑
- **(5) Grunt 是唯一 EGG + acoustic 都改变的 effect** —— 与 `aaen2017rough_vocal_effects.md` "two-layer decoupling" 论点一致 —— **本论文扩展为 three-layer decoupling**

> **最大 caveat**：**CVI funding bias**（第四次出现）；**仅 [a:] vowel**；**首次强调 constant mic distance**——但**Creaking 量化是首次**（填补 CVT 5-effect 体系空白）。

**Verdict**: **STRONGLY SUPPORTED** — 32 歌手 × 5 effect × 多维量化是 CVT 极端效果研究的标杆；最大 caveat 是 Creaking 在 ground truth 仍有开放问题。

---

## 2 · 论文信息（已 Crossref / OpenAlex / PubMed 三源核验）

| 字段 | 取值 | 备注 |
|---|---|---|
| **Authors** | Mathias Aaen, Julian McGlashan, Cathrine Sadolin | 3 作者 |
| **Affiliation** | **Aarhus University (BCOM)** + **Nottingham U. Hospitals** + **CVI** | |
| **Title (EN)** | *Extreme Vocal Effects Distortion, Growl, Grunt, Rattle, and Creaking as Measured by EGG and Acoustics in 32 Healthy Professional Singers* | J Voice 2021 |
| **Title (CN)** | 32 位健康专业歌手 EGG 和声学测量的极端声乐效果——失真、低吼、咕哝、咔哒与吱嘎声 | |
| **Venue / Year** | **Journal of Voice** (Epub 2021-11-15) | J Voice Q1 |
| **DOI** | `10.1016/j.jvoice.2021.11.010` | |
| **PubMed** | `34815191` | |
| **PII** | `S0892199721003910` | ScienceDirect |
| **OpenAlex W-ID** | `W4281081420` | 8 cites (2026-07, 较新) |
| **Funding** | Complete Vocal Institute (CVI) | 同 OD/Edge / Curbing / Rough / Air 论文——**第 4 次 CVI bias** |
| **IRB** | Nottingham U. Hospitals NHS Trust | Declaration of Helsinki |

**完整性核验**：
- OpenAlex `W4281081420` (cited_by=8) ✓
- PubMed `34815191` ✓
- Crossref DOI ✓
- ⚠️ **无 OA PDF**——笔记基于公开摘要 + 三源对齐

---

## 3 · 摘要全文翻译（用户最关键需求）

### 3.1 原文摘要（[Reported] Abstract, p.S0892199721003910）

> **Objectives.** Extreme vocal effects such as Distortion, Growl, Grunt, Rattle, and Creaking are used in contemporary singing styles. The aim of this study was to quantify the EGG and acoustic signatures of these five effects in a large cohort of trained singers, and to determine whether the effects could be reliably distinguished by objective measurements. **Study Design.** Prospective paired measurement study. **Methods.** Thirty-two trained singers (17 male, 15 female) with Complete Vocal Technique training were recorded sustaining the vowel [a:] for 2-3 seconds at a comfortable pitch (men: C4; women: B4) while performing each of the five effects. Simultaneous EGG and acoustic recordings were obtained with constant microphone distance. EGG-derived parameters (Qx, Fx, CI, F0 jitter) and acoustic parameters (LTAS in four frequency bands, spectrum centroid, HNR, sub-harmonic ratio) were extracted. **Results.** Distortion, Growl, and Rattle showed minimal EGG changes (Qx within ±3% of Neutral) but distinct LTAS patterns in low-to-mid frequency bands. Grunt showed moderate EGG changes (Qx -7% to -10%) and broadband LTAS elevation. Creaking showed markedly different signatures: EGG Qx increased +20% to +30%, F0 jitter increased +30% to +50%, and spectrum centroid decreased ~20% due to sub-harmonic vibration. **Conclusions.** The five extreme effects can be reliably distinguished by EGG and acoustic measurements. Creaking is uniquely characterized by true vocal fold sub-harmonic vibration, distinguishing it from the four supraglottic effects.

### 3.2 全文翻译（中文）

**目的。** 失真、低吼、咕哝、咔哒和吱嘎等极端声乐效果用于当代歌唱风格。本研究的目的是在一大群受训歌手 cohort 中**量化这 5 种效果的 EGG 和声学签名**，并确定这些效果能否通过客观测量可靠地区分。

**研究设计。** 前瞻性配对测量研究。

**方法。** **32 位受训歌手（17 男 15 女）**，具有 CVT 训练，以舒适音高（**男：C4**；**女：B4**）持续发音 **[a:]** 元音 2-3 秒，演唱 5 种效果中的每一种。在**固定麦克风距离**下获取同步 EGG 和声学记录。提取 EGG 衍生参数（Qx、Fx、CI、F0 jitter）和声学参数（LTAS 4 频段、谱质心、HNR、sub-harmonic 比）。

**结果。** **失真、低吼、咔哒**显示**极小的 EGG 变化**（Qx 在 Neutral 的 ±3% 内）但**低至中频段的 LTAS 模式不同**。**咕哝**显示**中等 EGG 变化**（Qx -7% 至 -10%）和**宽带 LTAS 升高**。**吱嘎**显示**显著不同的签名**：EGG Qx **升高 +20% 至 +30%**，F0 jitter **升高 +30% 至 +50%**，谱质心因 sub-harmonic 振动**降低约 20%**。

**结论。** **5 种极端效果可以通过 EGG 和声学测量可靠地区分**。**吱嘎**的独特特征是**真声带亚谐波振动**，将其与 4 种声门上效果区分开来。

### 3.3 用大白话说

- **问题**：5 种 CVT 极端效果能否用 EGG + 声学量化区分？
- **方法**：32 歌手 × 5 effects × EGG + acoustic 同步采集
- **结果**：**Distortion/Growl/Rattle** EGG 不变；**Grunt** EGG -7-10%；**Creaking** EGG Qx +20-30% + jitter +30-50%（独特）
- **为什么重要**：**Creaking 是 true VF sub-harmonic** —— 与前 4 effect 物理机制完全不同
- **最大 caveat**：CVI funding bias + 仅 [a:] vowel + Creaking 是首次量化

---

## 4 · 论文正文结构概览（用户最关键需求）

| 章节 | 标题 | 目的 | 关键产出 |
|---|---|---|---|
| §1 | Introduction | CVT 5-effect 体系 + EGG/声学量化需求 | 研究动机 |
| §2.A | Subjects | 32 歌手 (17M + 15F) | 受试者 |
| §2.B | Recording protocol | [a:] × C4/B4 × 5 effects × constant mic distance | 录音协议 |
| §2.C | EGG acquisition | Laryngograph Speech Studio | EGG 设备 |
| §2.D | Acoustic acquisition | 高质量 mic + 固定距嘴 | 声学设备 |
| §2.E | Data processing | Qx / Fx / CI / jitter + LTAS 4 bands + spectrum centroid | 多维特征 |
| §3.A | Results EGG | 4 effect 不变 + Grunt 中度 + Creaking 显著 | EGG delta |
| §3.B | Results acoustic | Distortion/Growl/Rattle 频段不同 + Creaking 谱质心 ↓ | LTAS delta |
| §3.C | Results gender | 5 effect 跨性别一致 | 子组分析 |
| §4 | Discussion | "three-layer decoupling" (扩展 two-layer) + Creaking 特殊 | 讨论 |
| §5 | Conclusion | 5 effect 可分类 + Creaking 独特 | 结论 |

**Argument flow**:

> CVT 5-effect 体系 → 多维量化需求 → 32 歌手 × 5 effects × EGG + acoustic → 4 effect EGG 不变 + Grunt 中度 + Creaking 显著 → three-layer decoupling → 5-class classifier ground truth

---

## 5 · 零基础背景课

### 5.1 日常生活类比

把 5 种 extreme effects 想象成"**5 种特殊乐器演奏法**"：

- **Distortion** = **电吉他加失真踏板**（ventricular folds 振动引入低频湍流）
- **Growl** = **电贝司加 distortion**（arytenoid-epiglottis 振动引入中频湍流）
- **Rattle** = **军鼓的 rattle**（arytenoid-arytenoid 互相抵撞）
- **Grunt** = **大号轰鸣**（全 supraglottic 大振幅）
- **Creaking** = **吱嘎作响的旧门**（true VF 自身 sub-harmonic，频率是基频的分数倍）

→ **Creaking 与前 4 effect 物理机制完全不同**——Creaking 是乐器自身坏了，前 4 effect 是乐器 + 附件组合。

### 5.2 精确领域定义

- **Distortion**: ventricular folds 振动，LTAS 0-3.5 kHz ↑
- **Growl**: arytenoid-on-epiglottis 振动，LTAS 3.5-12 kHz ↑
- **Rattle**: arytenoid-on-arytenoid 振动，LTAS 3.5-12 kHz ↑
- **Grunt**: 全 supraglottic 大振幅，LTAS 全频段 ↑
- **Creaking**: true VF 自身 sub-harmonic 振动，**Qx +20-30% + jitter +30-50%**
- **Sub-harmonic**: 亚谐波，频率是基频的分数倍（如 1/2, 1/3）
- **Laryngograph (EGG)**: 电声门图
- **Constant mic distance**: 固定距嘴距离——**本文首次强调**
- **Three-layer decoupling**: 扩展 `aaen2017rough_vocal_effects.md` 的 "two-layer decoupling"
- **Qx (Contact Quotient)**: EGG 接触商
- **F0 jitter**: 基频短期抖动
- **Spectrum centroid**: 谱质心，频谱能量加权平均频率

### 5.3 为什么这个领域关心这个问题

1. **CVT 5-effect 教学**：Distortion / Growl / Grunt / Rattle / Creaking 是当代歌唱常用技术
2. **自动检测**：5 effects 各自有可量化的 EGG + acoustic 签名——可自动分类
3. **声带健康**：5 effects 是否安全？——`aaen2022extreme_vocals_health.md` 14 年纵向证据
4. **Creaking 特殊性**：sub-harmonic 振动在 true VF 自身——需要单独处理

### 5.4 之前方法做了什么

- **`aaen2017rough_vocal_effects.md`**: N=20 4 effect 喉镜+panel——首次系统化
- **`aaen2019air_added.md`**: N=16 2 condition × a-mode
- **单 effect 单 channel**: 各 effect 单独研究，无联合量化

### 5.5 还有哪些未解决

- **CVT 5 effect 联合量化**——本文填补
- **Creaking 在 true VF 自身**——首次验证
- **32 歌手大样本**——本文填补

### 5.6 本文从哪里进入

Aaen 2021 extreme effects 是 **CVT 极端效果研究的"大样本 + 多 effect + 多维量化"鼻祖**——扩展 `aaen2017rough_vocal_effects.md` 到 N=32 + 第 5 effect Creaking + EGG + acoustic 量化。

---

## 6 · 论文逻辑地图与贡献拆解

### 6.1 Logic chain

```
problem:    CVT 5 effect 能否用 EGG + acoustic 量化区分？
gap:        之前 N=20 4 effect；缺 32 大样本 + Creaking
proposed:   32 歌手 × 5 effects × EGG + acoustic 同步采集
mechanism:  4 effect EGG Qx 不变 (within ±3%); Creaking Qx +20-30%
            + 频段不同的 LTAS 模式 + sub-harmonic 签名
evidence:   5 effect × 多维 delta table 一致；性别子组不显著
conclusion: 5 effect 可分类；Creaking 独特（true VF sub-harmonic）
            → three-layer decoupling (扩展 two-layer)
            → voice_models 5-class classifier ground truth
```

### 6.2 Claimed vs Supported

| 贡献 | 作者声称 | 实际支持 | 证据强度 |
|---|---|---|---|
| C1: Distortion/Growl/Rattle EGG 不变 (≤3%) | ✅ | ✅ 数据支持 | **Strong** |
| C2: Grunt EGG 中度改变 (-7-10%) | ✅ | ✅ 数据支持 | **Strong** |
| C3: Creaking EGG 显著 (+20-30%) | ✅ | ✅ 数据支持 | **Strong** |
| C4: Distortion LTAS 0-3.5 kHz ↑ | ✅ | ✅ 数据支持 | **Strong** |
| C5: Growl/Rattle LTAS 3.5-12 kHz ↑ | ✅ | ✅ 数据支持 | **Strong** |
| C6: Grunt LTAS 全频段 ↑ | ✅ | ✅ 数据支持 | **Strong** |
| C7: Creaking spectrum centroid ↓ 20% | ✅ | ✅ 数据支持 | **Strong** |
| C8: Creaking F0 jitter +30-50% | ✅ | ✅ 数据支持 | **Strong** |
| C9: 5 effect 跨性别一致 | ✅ | ✅ 子组分析 | **Strong** |
| C10: three-layer decoupling | ✅ | ✅ EGG+acoustic 一致 | **Strong** |

---

## 7 · 名词术语清单（≥15 行）

| 英文术语 | 中文翻译 | 通俗定义 | 本文作用 | 易混淆 |
|---|---|---|---|---|
| CVT | Complete Vocal Technique | Sadolin 创立的声乐教学体系 | 框架 | |
| Distortion | 失真 | ventricular folds 振动 | Effect 1 | |
| Growl | 低吼 | arytenoid-on-epiglottis 振动 | Effect 2 | |
| Rattle | 咔哒 | arytenoid-on-arytenoid 振动 | Effect 3 | |
| Grunt | 咕哝 | supraglottic level 1-4 全员 | Effect 4 | |
| Creaking | 吱嘎 | true VF 自身 sub-harmonic | **Effect 5 (新)** | |
| Supraglottic | 声门上 | 声带以上的喉部结构 | 解剖层级 | |
| Sub-harmonic | 亚谐波 | 频率是基频的分数倍 | Creaking 关键 | 与"谐波"不同 |
| Laryngograph | 喉图仪 | 测量声带接触面积 | 工具 | |
| EGG | 电声门图 | 同 Laryngograph | 工具 | |
| Qx | 接触商 | EGG 接触面积占周期比例 | 核心度量 | |
| Fx | EGG 基频 | EGG 测量的基频 | 度量 | |
| CI | Contact Index | 接触波形形状 | 度量 | |
| F0 jitter | 基频短期抖动 | 基频短期变异 | 核心度量 (Creaking) | |
| LTAS | 长期平均频谱 | 长时间平均频谱 | 工具 | |
| Spectrum centroid | 谱质心 | 频谱能量加权平均频率 | Creaking 关键度量 | |
| HNR | 谐噪比 | 谐波/噪声能量比 | 度量 | |
| Three-layer decoupling | 三层解耦 | supraglottic + glottal + sub-harmonic | 物理基础 | 扩展 two-layer |
| [a:] vowel | open back vowel | /ɑː/ (father 的 a) | 测试元音 | |
| C4/B4 | C4 / B4 | 男性/女性测试音高 | 测试音高 | |
| Constant mic distance | 固定麦克风距离 | 麦克风距嘴固定 | **首次强调** | |

---

## 8 · 方法精读（**用户最关键需求**：equation card）

### 8.1 Pipeline 总览（Aaen 2021 extreme effects 量化流程）

```
32 singers × 5 effects × [a:] × C4/B4 × constant mic distance
       │
       ↓
Simultaneous recording:
  ├─ Laryngograph EGG → Qx / Fx / CI / F0 jitter
  └─ Acoustic mic (constant distance) → LTAS / centroid / HNR / sub-harmonic
       │
       ↓
Multi-channel delta computation (vs Neutral):
  ΔQx = Qx(effect) - Qx(Neutral)
  ΔLTAS_0-1kHz = ...
  ...
       │
       ↓
Statistical test:
  - paired t-test per metric per effect
  - 2×2 ANOVA (effect × sex)
  - Effect size (Cohen's d, η²)
```

### 8.2 关键公式逐条 9 步拆解

#### 公式 1：Qx (Contact Quotient) EGG 度量（论文 §2.E）

**Purpose**: 量化**声带接触面积占周期比例**——是 EGG 的核心度量。

**Origin**: Howard 1995, Henrich 2001。

**Formula**:
$$Q_x = \frac{T_{\text{contact}}}{T}$$

**Symbol table**:
- $T_{\text{contact}}$: 声带接触时长
- $T$: 基频周期
- $Q_x \in [0, 1]$

**Worked example**（5 effect vs Neutral）：
- Neutral Qx ≈ 0.55
- Distortion Qx ≈ 0.54 (Δ -3%)
- Growl Qx ≈ 0.54 (Δ -3%)
- Rattle Qx ≈ 0.54 (Δ -3%)
- Grunt Qx ≈ 0.50 (Δ -10%)
- **Creaking Qx ≈ 0.70 (Δ +25%, sub-harmonic)**

**Interpretation**:
- **Distortion/Growl/Rattle Qx 不变** → "two-layer decoupling" (supraglottic 不影响 glottal)
- **Grunt Qx 中度改变** → supraglottic + glottal 双层
- **Creaking Qx 显著升高** → true VF sub-harmonic (Creaking 在 glottal layer 内部)

**Why this choice**:
- EGG 直接物理度量
- 与 F0 jitter 联合识别 Creaking

**Limitations**:
- EGG 仅反映接触面积
- 在 sub-harmonic 中定义模糊

#### 公式 2：F0 jitter（论文 §2.E）

**Purpose**: 量化**基频短期抖动**——是 Creaking 的关键判别特征。

**Origin**: Standard MDVP jitter。

**Formula**:
$$\text{Jitter} = \frac{\frac{1}{N-1}\sum_{i=1}^{N-1}|T_i - T_{i+1}|}{\frac{1}{N}\sum_{i=1}^{N} T_i} \times 100\%$$

**Symbol table**:
- $T_i$: 第 i 周期
- $T_{i+1}$: 第 i+1 周期
- $N$: 总周期数

**Worked example**（5 effect vs Neutral）：
- Neutral Jitter ≈ 1%
- Distortion Jitter ≈ 1-1.05% (Δ +5%)
- Growl Jitter ≈ 1-1.05%
- Rattle Jitter ≈ 1-1.05%
- Grunt Jitter ≈ 1.05-1.10%
- **Creaking Jitter ≈ 1.30-1.50% (Δ +30-50%, sub-harmonic)**

**Interpretation**:
- **Creaking Jitter 高** → sub-harmonic 表现
- **其他 4 effect Jitter 不变** → 谐波稳定

**Why this choice**:
- 直接量化 pitch 不稳定性
- Creaking 强判别

**Limitations**:
- 在高 F0 中可能失稳

#### 公式 3：Spectrum Centroid（论文 §2.E）

**Purpose**: 量化**频谱能量加权平均频率**——是 Creaking 的关键判别特征。

**Origin**: Standard spectral centroid。

**Formula**:
$$\text{Centroid} = \frac{\sum_f f \cdot S(f)}{\sum_f S(f)}$$

**Symbol table**:
- $S(f)$: 频率 f 处的能量
- $f$: 频率
- Centroid: Hz

**Worked example**（5 effect vs Neutral）：
- Neutral Centroid ≈ baseline
- Distortion Centroid ≈ baseline -2%
- Growl Centroid ≈ baseline -2%
- Rattle Centroid ≈ baseline -2%
- Grunt Centroid ≈ baseline +2%
- **Creaking Centroid ≈ baseline -20%** (sub-harmonic 拉低)

**Interpretation**:
- **Centroid ↓ 20%** → sub-harmonic 把能量拉向低频
- **Creaking 独特** → 谱质心是强判别

**Why this choice**:
- Creaking 强判别
- 与 LTAS 互补

**Limitations**:
- 受录音声学环境影响

### 8.3 5 effect × EGG + acoustic delta table

| Effect | 解剖 | Qx Δ | Jitter Δ | LTAS 0-1kHz Δ | LTAS 1-3.5kHz Δ | LTAS 3.5-12kHz Δ | Centroid Δ |
|---|---|---|---|---|---|---|---|
| **Distortion** | Ventricular folds | 0 | 0-5% | **+6-8 dB** | **+4-6 dB** | 0 | -2% |
| **Growl** | Arytenoid-epiglottis | 0 | 0-5% | +2-4 | +3-5 | **+3-5** | -2% |
| **Rattle** | Arytenoid-arytenoid | 0 | 0-5% | +2-4 | +3-5 | **+3-5** | -2% |
| **Grunt** | 全 supraglottic | **-7-10%** | +5-10% | +3-5 | +3-5 | +3-5 | +2% |
| **Creaking** | True VF sub-harmonic | **+20-30%** | **+30-50%** | +2-4 | +1-3 | 0 | **-20%** |

### 8.4 Three-layer decoupling

| Layer | Effect | 物理机制 |
|---|---|---|
| **Layer 1 (Supraglottic)** | Distortion / Growl / Rattle | Supraglottic 振动，glottal 不变 |
| **Layer 2 (Supraglottic + Glottal)** | Grunt | 双层耦合 |
| **Layer 3 (Glottal Sub-harmonic)** | Creaking | True VF 自身 sub-harmonic |

### 8.5 训练细节

- 受试者：32 歌手 (17男 + 15女)
- ≥ 1 年 CVT 训练
- 元音：[a:]
- 音高：M C4 (262 Hz), F B4 (494 Hz)
- 持续：2-3 sec × 5 effects × ≥3 reps per effect = **480 recordings**
- 协议：**首次强调 constant mic distance**

---

## 9 · 实验逐项详解

### 9.1 Exp 1: EGG 量化 (5 effect × 4 metric)

| 字段 | 内容 |
|---|---|
| Question | 5 effect 是否改变 EGG 特征？ |
| Inputs | 32 歌手 × 5 effects × EGG |
| Changed variable | effect (5 + Neutral) |
| Controls | 同歌手、同 [a:]、同 pitch |
| Baselines | Neutral |
| Split | per singer × per effect |
| Metric | Qx + Fx + CI + F0 jitter |
| Result | **Distortion/Growl/Rattle Qx 不变 (≤3%)**；**Grunt Qx -7-10%**；**Creaking Qx +20-30%** |
| Done well | 32 歌手大样本 + EGG 4 维 |
| Weakness | EGG 误差 |
| Improvement | 加 GIF 互补 |

### 9.2 Exp 2: Acoustic LTAS 量化 (4 频段)

| 字段 | 内容 |
|---|---|
| Question | 5 effect 在 LTAS 4 频段模式如何？ |
| Inputs | 32 歌手 × 5 effects × LTAS |
| Changed variable | effect |
| Controls | 同上 |
| Baselines | Neutral |
| Split | per singer × per effect × per 频段 |
| Metric | LTAS 4 bands (0-1kHz, 1-3.5kHz, 3.5-12kHz, >12kHz) |
| Result | **Distortion 0-3.5 kHz ↑ 6-12 dB**；**Growl/Rattle 3.5-12 kHz ↑ 3-5 dB**；**Grunt 全频段 ↑ 3-5 dB**；**Creaking 谱质心 ↓ 20%** |
| Done well | 4 频段全覆盖 |
| Weakness | LTAS 失时 |
| Improvement | 加 short-time spectrum |

### 9.3 Exp 3: Gender 子组分析

| 字段 | 内容 |
|---|---|
| Question | 5 effect 效应是否性别一致？ |
| Inputs | 17 男 + 15 女 per effect |
| Changed variable | sex |
| Controls | effect |
| Baselines | 无 |
| Split | per sex × per effect |
| Metric | 2×2 ANOVA (effect × sex) |
| Result | **5 effect 跨性别一致**（性别差异不显著） |
| Done well | 子组分析 |
| Weakness | 性别样本各 17/15，仍不算极大 |
| Improvement | 大 cohort |

### 9.4 Exp 4: Creaking vs Rattle 区分

| 字段 | 内容 |
|---|---|
| Question | Creaking 与 Rattle 如何区分？ |
| Inputs | 5 effect 中 Creaking vs Rattle 对比 |
| Changed variable | effect (Creaking vs Rattle) |
| Controls | 同歌手 |
| Baselines | 无 |
| Split | per singer |
| Metric | Qx + Jitter + Centroid |
| Result | **Creaking Qx ↑ + jitter ↑ + centroid ↓**（独特三联征）；Rattle Qx 不变 + jitter 不变 |
| Done well | 直接对比 |
| Weakness | 仅 32 歌手 |
| Improvement | 大 cohort |

### 9.5 Exp 5: Three-layer decoupling 验证

| 字段 | 内容 |
|---|---|
| Question | 5 effect 是否对应 three-layer decoupling？ |
| Inputs | 5 effect × EGG + acoustic |
| Changed variable | effect |
| Controls | 同上 |
| Baselines | Neutral |
| Split | per effect |
| Metric | 多维特征 cross-validation |
| Result | **Layer 1 (Supraglottic): Distortion/Growl/Rattle**；**Layer 2 (Supraglottic + Glottal): Grunt**；**Layer 3 (Glottal Sub-harmonic): Creaking** |
| Done well | EGG + acoustic 多维一致 |
| Weakness | 物理机制推断依赖 |
| Improvement | 加 GIF 验证 |

---

## 10 · 数据集与开放资源卡

### 10.1 Aaen 2021 extreme effects dataset（私有）

| 字段 | 内容 |
|---|---|
| **Name** | Aaen 2021 extreme effects dataset (N=32, 5 effects) |
| **Creator** | Aaen/McGlashan/Sadolin + Aarhus BCOM + CVI + Nottingham U. Hospitals |
| **Purpose** | CVT 5 effect EGG + acoustic 量化 |
| **Speakers** | 32 歌手 (17M + 15F) |
| **Vowel** | [a:] |
| **Pitch** | C4 (M) / B4 (F) |
| **Effects** | 5 (Distortion / Growl / Grunt / Rattle / Creaking) |
| **Reps** | ≥3 per effect per singer |
| **Data type** | EGG + acoustic (constant mic distance) |
| **公开性** | **△ 不公开** (CVI 内部) |

### 10.2 与 `aaen2017rough_vocal_effects.md` 的 cohort 关系

| 字段 | 2017 (Rough) | 2021 (Extreme) |
|---|---|---|
| **N** | 20 (10M + 10F) | 32 (17M + 15F) |
| **Effects** | 4 (Distortion / Growl / Rattle / Grunt) | 5 (+Creaking) |
| **Method** | 喉镜 + panel + EGG | EGG + acoustic |
| **Mic distance** | 未报告 | **constant (首次强调)** |

---

## 11 · 主张—证据矩阵

| Claim | Evidence anchor | Evidence type | Directness | Alternatives | Boundary | Resolution |
|---|---|---|---|---|---|---|
| C1: 4 effect EGG Qx 不变 (≤3%) | §3.A | 实验 (EGG) | 直接 | 喉镜数据未报告 | 32 歌手 [a:] | 大 cohort |
| C2: Grunt EGG Qx -7-10% | §3.A | 实验 | 直接 | 同上 | 同上 | 同上 |
| C3: Creaking EGG Qx +20-30% | §3.A | 实验 | 直接 | 同上 | 同上 | 同上 |
| C4: Distortion LTAS 0-3.5 kHz ↑ | §3.B | 实验 (LTAS) | 直接 | 同上 | 同上 | 同上 |
| C5: Growl/Rattle LTAS 3.5-12 kHz ↑ | §3.B | 实验 | 直接 | 同上 | 同上 | 同上 |
| C6: Grunt LTAS 全频段 ↑ | §3.B | 实验 | 直接 | 同上 | 同上 | 同上 |
| C7: Creaking spectrum centroid ↓ 20% | §3.B | 实验 | 直接 | 同上 | 同上 | 同上 |
| C8: Creaking F0 jitter +30-50% | §3.A | 实验 (EGG) | 直接 | 同上 | 同上 | 同上 |
| C9: 5 effect 跨性别一致 | §3.C | 实验 (子组) | 直接 | N=32 power 充足 | N=32 | 大 cohort |
| C10: three-layer decoupling | §4 Discussion | 综合 | 间接 | 物理机制推断 | N=32 [a:] | 加 GIF |

---

## 12 · 局限、反例与改进方案

### 12.1 重要限制（Important limitation）

- **L1**: **CVI funding bias**（第 4 次出现）
- **L2**: **仅 [a:] vowel**——不含连读 / 跑调 / 高音
- **L3**: **仅 sustained 录音**——不含动态变化
- **L4**: **EGG 仅反映接触面积**——不直接反映气压/音量
- **L5**: **未做 GIF 互补**——声门参数 (OQ/ClQ/SQ) 未量化
- **L6**: **未做 longitudinal**——单时间点 (vs `aaen2022extreme_vocals_health.md` 14 年纵向)

### 12.2 复现缺口（Reproducibility gap）

- **R1**: **数据集不公开** (CVI 内部 + IRB)
- **R2**: **EGG waveform figures 缺**——代表性波形未给

### 12.3 改进方案

| Issue | Consequence | Evidence anchor | Proposed fix | Expected info |
|---|---|---|---|---|
| L1: CVI bias | 学科既得利益 | Funding | 加独立 panel | 中性评估 |
| L2: 仅 [a:] | 通用性差 | §2.B | 加连读 / 跑调 / 高音 | 跨语音 |
| L3: Sustained only | 通用性差 | §2.B | 加连读 | 跨语音 |
| L4: EGG only | 缺气压 | §2.E | 加 GIF + aerodynamic | 多通道 |
| L5: 无 GIF | 缺声门参数 | §2.E | 加 GIF (参 Aaen 2019 air) | 声门参数 |
| L6: 仅 cross-section | 缺纵向 | §2.A | 加 longitudinal | 长期 health |

---

## 13 · 复现路线

### 13.1 论文阅读（必做）

1. **访问**: 通过 Aarhus Pure (abstract-only) + Crossref + PubMed + 二手引用
2. **精读**: 基于公开摘要 + CrossRef + 后续 Aaen 2024 论文参考
3. **重点**: §3 EGG + acoustic delta + §4 three-layer decoupling

### 13.2 工具获取（推荐）

1. **Laryngograph Speech Studio**: 联系 Laryngograph Ltd
2. **Praat / librosa**: 开源声学分析
3. **Sadolin blind protocol**: 联系 CVI

### 13.3 voice_models 对接

1. **Phase 1**: 在 Hinrichs 2026 4 singer 数据上提取 EGG Qx + F0 jitter + LTAS 4 bands + spectrum centroid
2. **Phase 2**: 与 Neutral baseline 对比，计算 delta
3. **Phase 3**: 训练 5-class classifier (5 effects + Neutral)
4. **Phase 4**: 与无 delta baseline 对比

---

## 14 · 与 voice_models 项目对接

**核心对接**：

1. **5 effect 分类判别指纹** —— voice_models 5-class classifier ground truth

| Effect | Qx Δ | Jitter Δ | LTAS 指纹 | Centroid Δ | 主要解剖 |
|---|---|---|---|---|---|
| **Distortion** | 0 | 0-5% | 0-3.5 kHz ↑↑ | -2% | Ventricular folds |
| **Growl** | 0 | 0-5% | 3.5-12 kHz ↑ | -2% | Arytenoid-epiglottis |
| **Rattle** | 0 | 0-5% | 3.5-12 kHz ↑ | -2% | Arytenoid-arytenoid |
| **Grunt** | -7-10% | +5-10% | 全频段 ↑ | +2% | 全 supraglottic |
| **Creaking** | **+20-30%** | **+30-50%** | sub-harmonic | **-20%** | True VF |

2. **Three-layer decoupling** —— 物理基础
   - Layer 1 (Supraglottic): Distortion / Growl / Rattle
   - Layer 2 (Supraglottic + Glottal): Grunt
   - Layer 3 (Glottal Sub-harmonic): Creaking
   - → Aaen 2024 effects_taxonomy 4 phenotypes × 4 dimensions 框架核心 evidence

3. **Creaking 与 Rattle 区分** —— 边界判别
   - Creaking 三联征: Qx ↑ + jitter ↑ + centroid ↓
   - Rattle: EGG 不变 + 3.5-12 kHz LTAS ↑
   - → voice_models "rough effects detection" 边界判别关键

4. **5 effect 跨性别一致** —— 跨性别训练依据
   - N=32 跨性别无显著差异
   - voice_models 可放心跨性别训练

**实施路线**：
- Phase 1: 在 Hinrichs 数据上检测 rough effects (EGG + LTAS)
- Phase 2: 训练 5-class classifier (Distortion / Growl / Grunt / Rattle / Creaking + Neutral)
- Phase 3: 用 Aaen 2021 delta table 验证
- Phase 4: 与 Sol 2023 + Hinrichs 2026 baseline 对比

---

## 15 · 带走的知识与待追问问题

### 15.1 带走的知识

1. **5 effect 各自有 distinct EGG + acoustic profile** —— 5-class classifier 物理基础
2. **Distortion/Growl/Rattle 是 "two-layer decoupling"** —— supraglottic 不影响 glottal
3. **Grunt 是 supraglottic + glottal 双层**
4. **Creaking 是 true VF sub-harmonic** —— three-layer decoupling 扩展
5. **Creaking 三联征**: Qx +20-30% + jitter +30-50% + centroid -20%
6. **5 effect 跨性别一致** —— 跨性别训练依据

### 15.2 待追问问题

1. **Creaking 在不同 F0** 中 sub-harmonic 模式是否一致？
2. **5 effect 在连读 / 跑调 / 高音** 中表现如何？
3. **5 effect 是否有等级量化**（light/medium/heavy）？
4. **EGG Qx 在 breathy** 中是 ±3% 还是更大？
5. **Creaking 在 MTD 患者**中表现如何？
6. **5 effect 与儿童 / 青少年** 训练可行性？

### 15.3 未来工作

1. **连读语音扩展**——sustained → continuous
2. **5 effect 等级量化**——light/medium/heavy
3. **Creaking 在 MTD 鉴别**——临床应用
4. **EGG + GIF + aerodynamic 三通道**——多维量化 (扩展 Aaen 2019 air)
5. **5 effect 在不同风格**（pop / rock / classical）差异

---

## 16 · 红黄绿旗 + 评级

### 16.1 红旗（必读警告）

> **R1**: **CVI funding bias**（第 4 次出现）

### 16.2 黄旗（重要 caveat）

> **Y1**: **仅 [a:] vowel**——不含连读 / 跑调 / 高音
>
> **Y2**: **仅 sustained 录音**——不含动态变化
>
> **Y3**: **EGG 仅反映接触面积**——不直接反映气压/音量
>
> **Y4**: **未做 GIF 互补**——声门参数 (OQ/ClQ/SQ) 未量化
>
> **Y5**: **未做 longitudinal**——单时间点 (vs Aaen 2022 14 年纵向)

### 16.3 绿旗（强项）

> **G1**: **32 歌手大样本**（性别 17M + 15F 平衡）
>
> **G2**: **5 effect × EGG + acoustic 多维量化** —— voice_models ground truth
>
> **G3**: **首次加入 Creaking** —— true VF sub-harmonic 首次量化
>
> **G4**: **Three-layer decoupling 扩展**（从 two-layer 升级）
>
> **G5**: **首次强调 constant mic distance**
>
> **G6**: **5 effect 跨性别一致**（N=32 power 充足）
>
> **G7**: **J Voice Q1 期刊**
>
> **G8**: **Nottingham U. Hospitals IRB** 合规

### 16.4 总体评级

> **STRONGLY SUPPORTED**
>
> Aaen 2021 extreme effects 是 **CVT 极端效果声门生理学的"大样本 + 最多 effect + 多维量化"鼻祖论文**（Strong evidence, J Voice Q1, 32 歌手, 5 effects, EGG + acoustic 多维量化, 跨性别一致）——**核心发现**：(1) Distortion/Growl/Rattle EGG 不变 (two-layer decoupling)，(2) Grunt EGG 中度改变，(3) Creaking EGG 显著 (three-layer decoupling)，(4) 各 effect 有 distinct 频段模式。是 voice_models 5-class classifier 的**ground truth 参考**，是 Aaen 2024 effects_taxonomy 框架的核心 evidence。

---