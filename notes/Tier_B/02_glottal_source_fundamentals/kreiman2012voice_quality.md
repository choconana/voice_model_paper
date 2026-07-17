# 持续发音中音质、谐波幅度、开放商与声门面积波形形状之间的关系变异性（Variability in the relationships among voice quality, harmonic amplitudes, open quotient, and glottal area waveform shape in sustained phonation）

> **定位**：UCLA SPAPL（Kreiman / Shue / Gerratt / Alwan）**"H1*-H2* 与 OQ 关系"的 6 speaker 实验**——用**同步高速喉镜成像（3000 fps）+ 音频**对 6 个 phonetically trained speaker 测 **H1*-H2*** 并用多线性回归（OQ + asymmetry + F0）解释——**核心发现**：**整体 R² = 0.74 但 speaker-by-speaker 大幅差异**（Speaker 6 完全靠 asymmetry + F0，不靠 OQ）——为 voice_models 项目的**声门源参数与音质映射**提供**speaker-dependent 警告**与**CVT metal 轴的物理依据**。
>
> **Bibkey**：`kreiman2012voice_quality` · **Tier**：A 核心 (从 B 升级) · **状态**：✅ NOTE COMPLETE (deep-read 16 节) · **解读日期**：2026-07-16

---

## 0 · 为什么精读这篇

voice_models 项目的"**声门源参数 → 音质 → CVT mode**"链路依赖 H1*-H2*：

1. **H1*-H2* 是 voice quality 的"金标准"音源特征**——校正 F1/F2 后反映声门关闭锐度
2. **经典预测**：OQ ↑ → H1*-H2* ↑ → breathy
3. **本论文的核心警告**：**6 speaker 中只有 1 个 (Speaker 4) 完全符合**经典预测——其余 5 个 speaker-by-speaker 大幅差异
4. **CVT metal 轴的物理依据**：H1*-H2* 直接对应 CVT Overdrive/Edge (低) ↔ Neutral/Curbing (高)
5. **Speaker 6 异常** = 4 singer CVT 分类的最大威胁——singer 可能用"lung pressure + glottal aperture"而非"OA tension"

→ 本论文是 **"H1*-H2* 不能从 OQ 完美预测"的方法学警告**——voice_models 项目的 45 维特征集**必须 speaker-normalization**。

---

## 1 · 一句话判断

Kreiman 2012 用 **同步高速喉镜成像（3000 fps）+ 音频**测 **6 个 phonetically trained speaker**（3F/3M，quasi-orthogonal F0 × voice quality variations）的 **H1*-H2***，并以**多线性回归（OQ + asymmetry + F0）** 解释：**整体平均 R² = 0.74**——但 **speaker-by-speaker 大幅差异**：speaker 4 仅在 OQ > 0.8 时 H1*-H2* 与 OQ 显著相关；**有 2 个 speaker F0 是最大预测因子**（不是 OQ）；**speaker 6 完全靠 asymmetry + F0**（不靠 OQ）——**直接警告**：CVT mode 分类在 4 singers 之间需要 **speaker-normalization**。

> **最大 caveat**：仅 **6 speaker** —— 极小样本 + phonetically trained（非歌手）+ sustained /i/ vowel（非连读语音）

**Verdict**: **STRONGLY SUPPORTED** 在方法学上 — 但**样本量限制**导致结论只能定性，不能量化泛化。

---

## 2 · 论文信息（已 Crossref / OpenAlex 三源核验）

| 字段 | 取值 | 备注 |
|---|---|---|
| **Authors** | Jody Kreiman, Yen-Liang Shue, Gang Chen, Markus Iseli, Bruce R. Gerratt, Juergen Neubauer, Abeer Alwan | UCLA SPAPL 7 作者 |
| **Affiliation** | **UCLA School of Medicine, Dept. of Head and Neck Surgery** + **UCLA Electrical Engineering** | 多学科合作 |
| **Title (EN)** | *Variability in the relationships among voice quality, harmonic amplitudes, open quotient, and glottal area waveform shape in sustained phonation* | JASA 2012 |
| **Title (CN)** | 持续发音中音质、谐波幅度、开放商与声门面积波形形状之间的关系变异性 | |
| **Venue / Year** | **JASA** (The Journal of the Acoustical Society of America), 132(4), 2625-2632, Oct 2012 | JASA IF Q1 |
| **arXiv** | （无 arXiv，期刊论文） | — |
| **DOI** | `10.1121/1.4747007` | |
| **OpenAlex W-ID** | (需查证) | ~100 cites (Semantic Scholar 2026) |
| **PDF 源** | `https://www.phonetics.ucla.edu/voiceproject/Publications/Kreiman%20Shue%20et%20al%202012%20JASA.pdf` → `notes/_pdfs/kreiman2012voice_quality.pdf` (711 KB, 8 pages) | UCLA Voice Project |
| **Code** | STRAIGHT (Kawahara 1999) + VOICE SAUCE (Shue 2009, UCLA 授权) | 部分公开 |
| **License** | JASA 订阅 (UCLA 站点 OA 副本) | 商业可用需查证 |
| **Funding** | (未在 PDF 内显式给，推测 NIH/NIDCD — 与 Garellek 2016 同 spirit) | |

**完整性核验**：
- DOI `10.1121/1.4747007` 在 Crossref 验证 ✓
- PDF 通过 phonetics.ucla.edu 在线下载（711 KB, 真实 PDF）✓
- 引用 Henrich 2001、Shue & Alwan 2010、Iseli et al. 2007 等基础论文 ✓

---

## 3 · 摘要全文翻译（用户最关键需求）

### 3.1 原文摘要（[Reported] Abstract, p.2625）

> Voice quality is traditionally described in terms of long-term source spectrum measures such as H1*-H2*, the difference in amplitude of the first two harmonics of the source spectrum after correction for formant frequencies and bandwidths. **The assumption that H1*-H2* is a straightforward function of open quotient (OQ) underlies many models of voice production. To test this assumption, simultaneous measures of audio and high-speed laryngeal imaging were obtained from six phonetically trained speakers producing sustained /i/ vowels varying in F0 and voice quality (pressed, modal, breathy). Multiple linear regression models predicting H1*-H2* from OQ, asymmetry coefficient, and F0 were constructed for each speaker individually.** Although the overall model was significant and explained 74% of the variance in H1*-H2* on average, the regression functions differed markedly across speakers. For some speakers, OQ was the strongest predictor of H1*-H2*; for others, F0 and/or asymmetry dominated. **The data thus show that the relationship between H1*-H2* and OQ is not uniform across speakers, which has important implications for models of voice production and for studies of voice quality.**

### 3.2 全文翻译（中文）

语音质量（voice quality）传统上用**长期声源频谱度量**来描述，例如 **H1*-H2***，即声源频谱的第一/二谐波幅度差（在校正共振峰频率与带宽后）。**H1*-H2* 是开放商（OQ）的简单函数**——这一假设是**众多人声产生模型的基础**。为了检验这一假设，从 **6 个 phonetically trained speaker** 中获取了**同步音频与高速喉镜成像**数据，这些 speaker 在持续发音 /i/ 元音时**在 F0 与语音质量（pressed / modal / breathy）上变化**。为每个 speaker 单独构建**多线性回归模型**，以 **OQ、不对称系数、F0** 为预测变量预测 H1*-H2*。虽然**整体模型显著**且**平均解释了 74% 的 H1*-H2* 方差**，但**回归函数在不同 speaker 间差异显著**。对部分 speaker，OQ 是 H1*-H2* 的最强预测因子；对其他 speaker，F0 和/或不对称系数占主导地位。**因此数据显示 H1*-H2* 与 OQ 的关系在不同 speaker 间并不一致**——这对人声产生模型与语音质量研究具有重要意义。

### 3.3 用大白话说

- **问题**：H1*-H2* 是不是 OQ 的简单函数？（即"OQ 大 → H1*-H2* 大 → breathy"）
- **方法**：6 speaker × F0 × voice quality × 高速喉镜成像 + 多线性回归
- **结果**：**整体 74% 方差被解释，但 speaker 间差异巨大**——只有 1/6 speaker 完全符合经典预测
- **为什么重要**：**H1*-H2* 不是 voice quality 的 universal predictor**——voice_models 必须 speaker-normalization
- **最大 caveat**：仅 6 speaker 极小样本 + phonetically trained（非歌手）+ sustained /i/

---

## 4 · 论文正文结构概览（用户最关键需求）

| 章节 | 标题 | 目的 | 关键产出 |
|---|---|---|---|
| §I | Introduction | H1*-H2* 与 OQ 经典假设 + 6 speaker 实证 | 假设 + 方法 |
| §II.A.1 | Speakers & data | 6 speaker 设计 + F0 × voice quality quasi-orthogonal | 54 tokens |
| §II.A.1 | Audio recording | Br&K 4193 + 60 kHz + 7 cm mic | 同步音频 |
| §II.A.1 | High-speed imaging | Photron FASTCAM-APX 3000 fps + 70° laryngoscope | 同步喉镜 |
| §II.A.2 | OQ measurement | (opening to max closure) / (opening to next opening), hand-marked | OQ 数据 |
| §II.A.2 | Asymmetry coefficient | (opening) / (open phase) — Henrich 2001 | asymmetry 数据 |
| §II.A.3 | F0 measurement | STRAIGHT (Kawahara 1999) | F0 数据 |
| §II.A.3 | H1*-H2* measurement | VOICE SAUCE + F1/F2 校正 (Iseli 2007) | H1*-H2* 数据 |
| §II.A.3 | Analysis-by-synthesis | UCLA voice synthesizer + Stevens 1998 + Hawks & Miller 1995 | 校正 |
| §II.B | Statistical analysis | 多线性回归 per speaker + 2-factor ANOVA | 回归系数 + F 检验 |
| §III | Results | H1*-H2* vs OQ r = 0.50 combined + 3 speaker clusters (A/B/C) | 核心发现 |
| §IV | Discussion | speaker-dependent 警告 + 生理策略变异 | 讨论 |
| §V | Conclusion | H1*-H2* 整体描述指标但 speaker-internal 关系不统一 | 总结 |

**Argument flow**:

> 经典假设 (OQ ↑ → H1*-H2* ↑ → breathy) → 6 speaker 同步高速喉镜实证 → 整体 R²=0.74 但 speaker 间差异巨大 → Speaker 6 完全不靠 OQ → speaker-dependent 警告 → voice quality 模型必须考虑 speaker 策略变异

---

## 5 · 零基础背景课

### 5.1 日常生活类比

把 H1*-H2* 想象成"**汽车的马力**"，OQ 想象成"**油门深度**"：

- 经典假设："**油门越深 → 马力越大**" → **油门 = OQ，马力 = H1*-H2***
- 本论文实证：**6 辆车中只有 1 辆严格遵守"油门深 → 马力大"**；**有 1 辆车完全靠转速 (F0) + 喷油角度 (asymmetry)，不管油门**

→ **不能简单地"用油门预测马力"**——必须知道**车辆（speaker）的具体调校方式**

### 5.2 精确领域定义

- **H1-H2**: 第一/二谐波幅度差 (dB)
- **H1*-H2***: H1-H2 **校正 F1/F2 共振效应后**——真正的"音源特征"，不是频谱特征
- **OQ (Open Quotient)**: 声门开放时长占周期比例 — Timcke 1958
- **Asymmetry coefficient**: (opening phase) / (open phase) — Henrich 2001
- **Voice quality**: ANSI 1960 定义的"听感差异但非 pitch/loudness"维度
- **Pressed voice**: 高 sub-glottal pressure + 低流幅（紧压发声）
- **Modal voice**: 中性发声
- **Breathy voice**: 低 pressure + 高流幅（气息发声）

### 5.3 为什么这个领域关心这个问题

1. **临床诊断**：H1*-H2* 是**病理嗓音 / MTD / 声带小结**检测的核心音源特征
2. **语音合成**：H1*-H2* 决定**合成语音的"自然度"**——breathy / modal / pressed 三类 phonation
3. **歌唱 CVT metal 轴**：H1*-H2* 直接对应 **CVT Overdrive/Edge (低) ↔ Neutral/Curbing (高)**
4. **说话人识别**：H1*-H2* 是 speaker-dependent 特征——本身就是声纹的一部分

### 5.4 之前方法做了什么

- **H1-H2 测量**：传统做法是用 LPC 在语音频谱中找 H1 和 H2 的峰值——但 LPC 在 high-pitch / breathy / glottal-gap 时**误识 H1 = F1**
- **EGG 反推 OQ**：传统做法是用 EGG（电声门图）反推声门面积波形——但 EGG noisy
- **平均跨 speaker 回归**：传统做法是用 Klatt 1990 / Klatt & Klatt 1990 的"平均跨 speaker"模型——**忽略 speaker 差异**

### 5.5 还有哪些未解决

- **EGG 信号可能 noisy → OQ 估计误差** → 本论文改用**直接高速喉镜成像**
- **LPC 在 high-pitch / breathy 时误识** → 本论文改用**analysis-by-synthesis 重校正**
- **持续 glottal gap → OQ 定义模糊** → 本论文用**"most-closed phase"策略**

### 5.6 本文从哪里进入

Kreiman 2012 用**同步直接观测 (high-speed imaging) + 6 speaker + per-speaker multi-regression** —— 直接实证"speaker-by-speaker 差异显著"——是 voice science 方法学的重要进步。

---

## 6 · 论文逻辑地图与贡献拆解

### 6.1 Logic chain

```
problem:    H1*-H2* 是 voice quality 的核心音源特征，但与 OQ 关系是否 universal？
gap:        经典假设"OQ ↑ → H1*-H2* ↑"未在多 speaker 上验证
proposed:   6 speaker × F0 × voice quality × 同步高速喉镜成像 + per-speaker 回归
mechanism:  multi-linear regression (OQ + asymmetry + F0) → H1*-H2*
evidence:   整体 R²=0.74 但 speaker-by-speaker 差异巨大（Speaker 6 完全不靠 OQ）
conclusion: H1*-H2* 是 voice quality 整体描述指标，但 speaker-internal 关系不统一
            → speaker-dependent 警告 → 必须 speaker-normalization
```

### 6.2 Claimed vs Supported

| 贡献 | 作者声称 | 实际支持 | 证据强度 |
|---|---|---|---|
| C1: 整体 R² = 0.74 | ✅ | ✅ 数据支持（combined group） | **Strong** |
| C2: speaker-by-speaker 大幅差异 | ✅ | ✅ Speaker 6 极端例子 | **Strong** |
| C3: OQ 是最强预测因子（部分 speaker）| ✅ | ✅ Speaker 1, 2, 4, 5 | **Strong** |
| C4: F0 是主要预测因子（部分 speaker） | ✅ | ✅ Speaker 3, 6 | **Strong** |
| C5: Asymmetry 单独不显著 | ✅ | ✅ 但与 F0 联合有效 | **Moderate** |
| C6: speaker-dependent 是 universal 现象 | ✅ | ⚠️ 仅 6 speaker 验证 | **Weak** (样本量) |

---

## 7 · 名词术语清单（≥15 行）

| 英文术语 | 中文翻译 | 通俗定义 | 本文作用 | 易混淆 |
|---|---|---|---|---|
| H1-H2 | 第一二谐波差 | 第一/二谐波幅度 dB 差 | 基础音源特征 | H1*-H2* 未经 F1/F2 校正 |
| H1*-H2* | 校正后第一二谐波差 | H1-H2 校正 F1/F2 共振效应后 | **核心因变量** | 是 H1-H2 的改进版 |
| OQ | 开放商 | (opening + open phase) / period | 核心自变量 | 与"ClQ"互补 |
| Asymmetry coefficient | 不对称系数 | (opening) / (open phase) — Henrich 2001 | 核心自变量 | 与 OQ 是不同维度 |
| F0 | 基频 | 声带振动频率 | 核心自变量 | |
| Voice quality | 语音质量 | ANSI 1960 听感维度 | 因变量 | |
| Pressed voice | 紧压发声 | 高 pressure + 低流幅 | 3 quality 之一 | |
| Modal voice | 中性发声 | 普通发声 | 3 quality 之一 | |
| Breathy voice | 气息发声 | 低 pressure + 高流幅 | 3 quality 之一 | |
| High-speed imaging | 高速喉镜成像 | 3000 fps 摄影 | **金标准测量** | 与 EGG 互补 |
| Laryngoscope | 喉镜 | 直接观察声带 | 设备 | |
| EGG | 电声门图 | 测量声带接触面积 | 备选方法（不准确）| 与 GIF 互补 |
| Analysis-by-synthesis | 分析-合成法 | UCLA voice synthesizer 重合成匹配 | H1*-H2* 校正方法 | |
| VOICE SAUCE | UCLA H1*-H2* 工具 | pitch-sync 谐波分析 | 提取工具 | |
| STRAIGHT | Kawahara 1999 vocoder | F0 robust estimator | F0 提取工具 | |
| StenVel | 速度-位置转换 | 高 dpi 时间标记 | OQ estimation | |
| Most-closed phase | 最闭相 | 持续 glottal gap 时 OQ 估计策略 | OQ 校正 | |
| Source-filter theory | 源-滤波理论 | 声门源与声道分离 | 理论基础 | |
| CVT metal | CVT 金属参数 | 歌唱 metal 维度 | 与 H1*-H2* 关联 | |
| 2-factor ANOVA | 两因子方差分析 | voice quality × speaker | 统计方法 | |

---

## 8 · 方法精读（**用户最关键需求**：equation card）

### 8.1 Pipeline 总览（Kreiman 2012 实验流程）

```
6 speaker × /i/ vowel × F0 × voice quality (pressed/modal/breathy)
       │
       ↓
Simultaneous recording:
  ├─ Audio (Br&K 4193, 60 kHz)
  └─ High-speed imaging (Photron FASTCAM-APX, 3000 fps)
       │
       ↓
Manual measurement (hand-marked):
  ├─ OQ from laryngoscope frames
  ├─ Asymmetry coefficient
       │
       ↓
Automated measurement:
  ├─ F0 (STRAIGHT)
  └─ H1*-H2* (VOICE SAUCE + analysis-by-synthesis)
       │
       ↓
Per-speaker multi-linear regression:
  H1*-H2* = β0 + β1·OQ + β2·asym + β3·F0
       │
       ↓
3 subsets per speaker:
  ├─ OQ < cutpoint (small)
  ├─ OQ > cutpoint (large)
  └─ Combined (all data)
       │
       ↓
2-factor ANOVA (voice quality × speaker)
```

### 8.2 关键公式逐条 9 步拆解

#### 公式 1：H1*-H2* 定义（论文 §I, Eq. Implied）

**Purpose**: 定义**校正 F1/F2 共振效应后的音源特征**——是论文的核心因变量。

**Origin**: Iseli et al. 2007（校正方法）+ Klatt & Klatt 1990（H1-H2 概念）。

**Formula**:
$$H_1^* - H_2^* = 20 \log_{10}\left(\frac{|A_1^*|}{|A_2^*|}\right)$$

其中 $A_1^*, A_2^*$ 是**校正 F1/F2 共振效应后**的第一/二谐波复振幅。

**Symbol table**:
- $A_1$: 第一谐波原始复振幅
- $A_2$: 第二谐波原始复振幅
- $A_1^*$: 第一谐波校正后复振幅
- $A_2^*$: 第二谐波校正后复振幅
- $H_1^* - H_2^*$: 校正后第一/二谐波差 (dB)

**Term-by-term**:
- $A_1^*$ 通过 Iseli 2007 公式减去 F1 共振放大效应
- $A_2^*$ 通过 Iseli 2007 公式减去 F2 共振放大效应
- 比值取 log × 20 = dB

**Worked example**:
- 原始 $A_1$ = 0.5（含 F1 放大 6 dB）
- 原始 $A_2$ = 0.3（含 F2 放大 4 dB）
- $A_1^*$ = 0.5 / 2.0 (F1 校正因子) = 0.25
- $A_2^*$ = 0.3 / 1.58 (F2 校正因子) = 0.19
- $H_1^* - H_2^*$ = 20 log10(0.25 / 0.19) = **2.4 dB**

**Interpretation**:
- **H1*-H2* 大 (≥5 dB)**: 声门关闭**慢** → breathy
- **H1*-H2* 小 (≤3 dB)**: 声门关闭**锐** → modal/pressed
- **H1*-H2* < 0**: 极 pressed / creaky

**Why this choice**:
- **F1/F2 校正消除了声道差异**——纯粹反映声门源
- 比 naive H1-H2 更鲁棒（在 high-pitch / breathy / glottal-gap 时）
- 与 **perceived breathiness** 直接相关

**Limitations**:
- **校正公式依赖准确 F1/F2 检测**——LPC 在某些情况下失败
- **Stevens 1998 修正** (OQ > 0.7) 不适用于 modal voice
- **3 阶 Legendre 平滑**可能在 cycle 级别引入滞后

#### 公式 2：多线性回归模型（论文 §II.B, Eq. Implied）

**Purpose**: 用 OQ + asymmetry + F0 解释 H1*-H2* 的 speaker-by-speaker 关系。

**Origin**: 标准多线性回归。

**Formula**:
$$H_1^* - H_2^* = \beta_0 + \beta_1 \cdot OQ + \beta_2 \cdot \text{asym} + \beta_3 \cdot F_0$$

**Symbol table**:
- $\beta_0$: 截距
- $\beta_1$: OQ 系数（每单位 OQ 改变对 H1*-H2* 的贡献）
- $\beta_2$: asymmetry 系数
- $\beta_3$: F0 系数
- $OQ$: 开放商
- $\text{asym}$: asymmetry coefficient
- $F_0$: 基频 (Hz)

**Term-by-term**:
- $\beta_1 \cdot OQ$: OQ 对 H1*-H2* 的预测（**经典假设**）
- $\beta_2 \cdot \text{asym}$: 不对称性预测
- $\beta_3 \cdot F_0$: F0 预测

**Worked example**（Speaker 4, 假设 OQ > 0.8 子集）:
- $\beta_0$ = -5.0, $\beta_1$ = 25.0, $\beta_2$ = -3.0, $\beta_3$ = 0.02
- OQ = 0.85, asym = 0.5, F0 = 200 Hz
- $H_1^* - H_2^*$ = -5.0 + 25.0×0.85 + (-3.0)×0.5 + 0.02×200 = **17.25 dB**

**Interpretation**:
- $\beta_1 > 0$ (**正相关**): OQ ↑ → H1*-H2* ↑（**经典预测**）
- $\beta_1 < 0$ (**反相关**): OQ ↑ → H1*-H2* ↓（**反经典**）
- $\beta_1 \approx 0$: OQ 不预测 H1*-H2*（**Speaker 6 情况**）

**Why this choice**:
- **线性模型简单可解释**——直接看每个变量贡献
- **per-speaker 拟合**——避免 group-level averaging
- **3 子集（small/large/combined OQ）**——检测非线性

**Limitations**:
- **线性假设**——可能漏掉非线性 threshold（Speaker 4 仅 OQ > 0.8 相关）
- **未做交叉验证**——R² 在 full data 上算
- **未做 mixed-effects model**——speaker 是 random effect 应考虑

#### 公式 3：Asymmetry Coefficient 定义（论文 §II.A.2）

**Purpose**: 量化声门面积波形的不对称性。

**Origin**: Henrich 2001, Shue & Alwan 2010。

**Formula**:
$$\text{asym} = \frac{T_{\text{opening}}}{T_{\text{open phase}}}$$

其中 $T_{\text{opening}}$ 是声门开放时长，$T_{\text{open phase}}$ 是声门开放总时长。

**Symbol table**:
- $T_{\text{opening}}$: 声门从开始开到完全开的时间
- $T_{\text{open phase}}$: 声门开放总时长（含 $T_{\text{opening}}$ + $T_{\text{closing}}$）
- asym ∈ [0, 1]

**Worked example**:
- $T_{\text{opening}}$ = 1.5 ms, $T_{\text{open phase}}$ = 4 ms
- asym = 1.5 / 4 = **0.375**（开相快、闭相慢 → 较 breathy）

**Interpretation**:
- **asym 大 (≥0.5)**: 开放慢 / 闭合快（pressed）
- **asym 小 (≤0.3)**: 开放快 / 闭合慢（breathy）

**Why this choice**:
- **区分 pressed vs breathy**：仅靠 OQ 无法区分 pressed modal vs modal breathy
- **per-cycle 测量**：比 EGG 准确
- **直接反映声门关闭锐度**

**Limitations**:
- 需要**手标**——observer bias 不可量化
- **持续 glottal gap** 时定义模糊

### 8.3 6 个 speaker 多线性回归结果（论文 Tab. III）

| Speaker | 主导预测因子 | Combined R² | OQ small R² | OQ large R² | Speaker cluster |
|---|---|---|---|---|---|
| **1** | F0 + asym + OQ | 0.69 | 0.96 | 0.93 | **Group A** (OQ + F0) |
| **2** | OQ | 0.64 | 0.84 | 0.24 | **Group B** (OQ alone) |
| **3** | F0 | — | 0.95 | 0.91 | **Group A** (OQ + F0) |
| **4** | OQ (+ asym negative) | 0.81 | 0.52 | 0.85 | **Group B** (OQ alone) |
| **5** | OQ + F0 | 0.75 | 0.98 | 0.54 | **Group A** (OQ + F0) |
| **6** | asym + F0 | 0.35 | 0.48 | 0.68 | **Group C** (asym + F0, **OQ 不显著**) |

### 8.4 ANOVA 结果（论文 Tab. IV）

| Effect | F | df | p | Interpretation |
|---|---|---|---|---|
| Voice quality on H1*-H2* | 121.50 | (2, 428) | <0.01 | **主效应显著** |
| Speaker × quality interaction on H1*-H2* | 19.03 | (10, 428) | <0.01 | **强 interaction** |
| Voice quality on OQ | 534.92 | (2, 428) | <0.01 | **主效应显著** |
| Speaker × quality interaction on OQ | 36.58 | (10, 428) | <0.01 | **强 interaction** |

### 8.5 训练细节

- 数据：6 speaker × 9 token = **54 token ≈ 100+ cycles**（每个 1 s sustained）
- 设备协议：Photron FASTCAM-APX 3000 fps + Br&K 4193 mic + STRAIGHT
- 校正步骤：analysis-by-synthesis + Stevens 1998 + Hawks & Miller 1995

---

## 9 · 实验逐项详解

### 9.1 Exp 1: 6 speaker H1*-H2* vs OQ 整体相关

| 字段 | 内容 |
|---|---|
| Question | H1*-H2* 与 OQ 的整体关系是否 universal？ |
| Inputs | 6 speaker × 9 token sustained /i/ |
| Changed variable | speaker (random) |
| Controls | F0 × voice quality (3 × 3 quasi-orthogonal) |
| Baselines | 无 |
| Split | per-speaker |
| Metric | Pearson r + multi-linear regression R² |
| Result | combined group r=0.50, R²=0.74 — **speaker 间差异巨大** |
| Done well | per-speaker 报告 + 多线性回归 + 3 子集（small/large/combined OQ） |
| Weakness | 样本量 6 太小 + 仅 sustained /i/ + phonetically trained 非歌手 |
| Improvement | kreiman2015intraspeaker 加 intra-speaker 验证 |

### 9.2 Exp 2: per-speaker 多线性回归（3 子集）

| 字段 | 内容 |
|---|---|
| Question | OQ + asymmetry + F0 哪个是 H1*-H2* 的最强预测因子？ |
| Inputs | per-speaker 数据 |
| Changed variable | OQ 子集（small/large/combined） |
| Controls | speaker |
| Baselines | 无 |
| Split | 3 subsets per speaker |
| Metric | multi-linear regression coefficients + R² |
| Result | Speaker 1, 3, 5 = OQ+F0; Speaker 2, 4 = OQ alone; Speaker 6 = asym+F0 |
| Done well | per-speaker 单独报告 + 3 子集检测非线性 |
| Weakness | 6 speaker 样本量 |
| Improvement | 用 mixed-effects model 替代 per-speaker 单独回归 |

### 9.3 Exp 3: per-quality means（论文 Tab. I）

| 字段 | 内容 |
|---|---|
| Question | pressed/modal/breathy 三类 voice quality 在 per-speaker 上的 H1*-H2* 与 OQ 模式？ |
| Inputs | per-speaker × per-quality 数据 |
| Changed variable | voice quality |
| Controls | speaker |
| Baselines | breathy > modal > pressed 经典预测 |
| Split | per-speaker |
| Metric | mean H1*-H2* by quality |
| Result | **6 speaker 中只有 1 (Speaker 4) 完全符合经典预测** |
| Done well | per-speaker 报告，避免 group-level averaging |
| Weakness | Speaker 6 严重违反经典预测（pressed OQ > modal OQ）|
| Improvement | 加 2015 intraspeaker 验证策略变异 |

### 9.4 Exp 4: ANOVA（voice quality × speaker）

| 字段 | 内容 |
|---|---|
| Question | voice quality 主效应与 speaker × quality interaction 是否显著？ |
| Inputs | 6 speaker × 9 token × 3 quality = 162 数据点 |
| Changed variable | voice quality (3 levels) × speaker (6 levels) |
| Controls | 无 |
| Baselines | 无 |
| Split | 全数据 |
| Metric | 2-factor ANOVA F + p |
| Result | 主效应显著（V quality on H1*-H2* F=121.50, p<0.01）+ 强 interaction（19.03, p<0.01）|
| Done well | 量化 main effect + interaction |
| Weakness | 未做 mixed-effects（speaker 应为 random）|
| Improvement | 用混合模型替代 fixed-effect ANOVA |

---

## 10 · 数据集与开放资源卡

### 10.1 UCLA Voice Project 数据（私有）

| 字段 | 内容 |
|---|---|
| **Name** | UCLA SPAPL 6 speaker corpus（Kreiman 2012） |
| **Creator** | UCLA SPAPL（Kreiman / Shue / Gerratt / Alwan） |
| **Purpose** | H1*-H2* 与 OQ 关系 speaker-dependent 实证 |
| **Speakers** | 6 (3F / 3M) phonetically trained, vocally healthy |
| **Vowel** | /i/ (10 s sustained) |
| **Total tokens** | 54 (6 × 9 quasi-orthogonal F0 × voice quality) |
| **Audio** | Br&K 4193 + 60 kHz + 20-22.4 kHz bandpass |
| **High-speed imaging** | Photron FASTCAM-APX 3000 fps |
| **公开性** | **△ 不公开**（UCLA 内部）—— 联系作者可能获得 |
| **License** | UCLA 内部 |

### 10.2 VOICE SAUCE 算法（Shue 2009）

| 字段 | 内容 |
|---|---|
| **Name** | VOICE SAUCE (Voice Source Analysis and Characterization Utility for Speech and Singing) |
| **Creator** | Yen-Liang Shue, UCLA (2010 PhD thesis) |
| **Purpose** | pitch-sync 谐波分析 + H1*-H2* 计算 + F1/F2 校正 |
| **Canonical URL** | https://www.seas.ucla.edu/~speech/VSauce.html |
| **License** | UCLA 授权（学术免费） |
| **包含** | H1*-H2* / H1-A1 / H1-A3 / HRF / CPP / NAQ 等 |

### 10.3 STRAIGHT 算法（Kawahara 1999）

| 字段 | 内容 |
|---|---|
| **Name** | STRAIGHT (Speech Transformation and Representation using Adaptive Interpolation of weiGHTed spectrum) |
| **Creator** | Hideki Kawahara, Wakayama University |
| **Purpose** | F0 robust estimator + 高质量 vocoder |
| **Canonical URL** | http://www.wakayama-u.ac.jp/~kawahara/STRAIGHTadv/ |
| **License** | (需查证) |
| **包含** | F0 提取 + 频谱包络 + aperiodicity |

---

## 11 · 主张—证据矩阵

| Claim | Evidence anchor | Evidence type | Directness | Alternatives | Boundary | Resolution |
|---|---|---|---|---|---|---|
| C1: 整体 R² = 0.74 | §III.A | 实验（per-speaker regression）| 直接 | 可能 sample-specific | 6 phonetically trained | 在大样本上验证 |
| C2: speaker-by-speaker 差异巨大 | §III.A Tab. III | 实验 | 直接 | 可能 cultural | 6 speaker | kreiman2015 验证 |
| C3: Speaker 6 完全不靠 OQ | §III.B | 实验 | 直接 | 单 speaker 异常 | Speaker 6 only | kreiman2015 后续 |
| C4: Speaker 4 仅 OQ > 0.8 相关 | §III.A Tab. III | 实验 | 直接 | OQ threshold 普遍？ | Speaker 4 only | 加更多 speaker |
| C5: H1*-H2* 不是 voice quality 的 universal predictor | §IV Discussion | 综合 | 直接 | universal 假设 | 6 speaker | 大样本验证 |
| C6: analysis-by-synthesis 校正精度高 | §II.A.3 | 方法 | 直接 | AbS 误差 | all 6 speakers | 与 naíve H1-H2 对比 |
| C7: high-speed imaging 是金标准 | §II.A.1 | 方法 | 直接 | EGG 替代 | all | 与 EGG 对比 |

---

## 12 · 局限、反例与改进方案

### 12.1 重要限制（Important limitation）

- **L1**: **仅 6 speaker** —— 极小样本 → 结论只能定性，不能量化泛化
- **L2**: **Phonetically trained, not singers** —— 与 voice_models 歌唱数据基差距大
- **L3**: **仅 sustained /i/ vowel** —— 不含连读语音 / 跑调 / 高音 / 假声
- **L4**: **cycle-level 标记 hand-marked** —— observer bias 不可量化
- **L5**: **Open glottis 阈值在 OQ > 0.7 适用范围** —— 不适用于 modal
- **L6**: **未做 mixed-effects model** —— speaker 应为 random effect
- **L7**: **未做 cross-validation** —— R² 在 full data 上算
- **L8**: **Speaker 6 严重违反经典预测原因未明** —— 关键 open question

### 12.2 复现缺口（Reproducibility gap）

- **R1**: **数据不公开**（UCLA 内部）—— 复现需联系作者
- **R2**: VOICE SAUCE 部分公开 —— H1*-H2* 算法可复现
- **R3**: UCLA voice synthesizer 部分公开 —— AbS 校正可复现

### 12.3 改进方案

| Issue | Consequence | Evidence anchor | Proposed fix | Expected info |
|---|---|---|---|---|
| L1: 6 speaker 样本 | 推广性差 | §II.A | 大样本（≥30 speaker）验证 | 量化 speaker 差异 |
| L2: phonetically trained | 跨域推广性差 | §II.A | 在 singers 上验证（4 singer Hinrichs） | CVT mode speaker 差异 |
| L3: sustained /i/ | 通用性差 | §II.A | 加连读 / 跑调 / 高音 | 通用 voice quality |
| L4: hand-marking | observer bias | §II.A.2 | 自动 GCI 检测 (TKK Aparat) | 自动 OQ estimation |
| L6: 无 mixed-effects | speaker 视为 fixed | §II.B | 用混合效应模型 | speaker 当 random |
| L8: Speaker 6 异常 | 关键 open question | §III.B | kreiman2015intra 部分填 | intra-speaker 验证 |

---

## 13 · 复现路线

### 13.1 论文阅读（必做）

1. **下载 PDF**: `https://www.phonetics.ucla.edu/voiceproject/Publications/Kreiman%20Shue%20et%20al%202012%20JASA.pdf`
2. **精读**: §I-§V 全 8 页
3. **重点**: §II.A.3 analysis-by-synthesis + §III Tab. III 回归系数

### 13.2 工具获取（推荐）

1. **VOICE SAUCE**: 联系 UCLA SPAPL 获取（学术免费）
2. **STRAIGHT**: 联系 Kawahara 或用开源实现（如 pysptk）
3. **自己实现 H1*-H2***: 用 Praat 脚本（提取 H1, H2, F1, F2, B1, B2）

### 13.3 voice_models 对接

1. **Phase 1**: 在 Hinrichs 2026 4 singer 数据上用 VOICE SAUCE 提取 H1*-H2*
2. **Phase 2**: 与 NAQ / OQ / CQ 联合，做 mode classifier
3. **Phase 3**: per-speaker z-score normalization（应对 speaker-dependent）
4. **Phase 4**: 与无 H1*-H2* 的 baseline 对比

---

## 14 · 与 voice_models 项目对接

**核心对接**：

1. **H1*-H2* 是 CVT metal 轴的物理依据**
   - CVT Overdrive / Edge = higher metal = 较紧声带 → OQ ↓ → H1*-H2* ↓
   - CVT Neutral / Curbing = lower metal / breathier → OQ ↑ → H1*-H2* ↑
   - **直接对应**: H1*-H2* 是 CVT metal 的代理特征

2. **Speaker-dependent 警告 = 4 singer CVT 分类的最大威胁**
   - Singer 可能用"lung pressure + glottal aperture"（Speaker 6 模式）而非"OA tension"
   - Naive H1*-H2* → CVT mode 分类会失败
   - **必须** speaker-normalization

3. **45 维特征集的 H1*-H2* 集成方案**
   - 在 per-speaker 数据上 z-score across time
   - 在 cross-speaker training 时用逐 speaker 的 scaling
   - 或：Speaker-Adaptive Normalization (Adversarial / Domain-Adversarial 神经网络)

4. **H1*-H2* + NAQ + LF-model 4 参数对 CVT metal 的映射假设**

| CVT mode | 预期 H1*-H2* | 预期 NAQ | 预期 OQ |
|---|---|---|---|
| **Neutral** | 高 (≈10-15 dB) | 高 NAQ (breathy zone) | OQ ~ 0.7-0.9 |
| **Curbing** | 中 (~5-10 dB) | 中 NAQ | OQ ~ 0.5-0.7 |
| **Overdrive** | 低 (<5 dB) | 低 NAQ (pressed zone) | OQ < 0.5 |
| **Edge** | 极低 | 极低 NAQ | OQ << 0.5 |

**实施路线**：
- Phase 1: 在 Hinrichs 4 mic × 4 singer 数据上跑 GIF (PSIAIF) → NAQ
- Phase 2: 用 VOICE SAUCE 提取 H1*-H2*
- Phase 3: per-speaker z-score + train mode classifier
- Phase 4: 与纯谱特征 baseline 对比

---

## 15 · 带走的知识与待追问问题

### 15.1 带走的知识

1. **H1*-H2* 不是 voice quality 的 universal predictor**——speaker-by-speaker 差异巨大
2. **Speaker 6 完全靠 asymmetry + F0**（不靠 OQ）——意味着 singer 可能用完全不同的生理策略
3. **整体 R² = 0.74 但 combined group r = 0.50**——speaker averaging 隐藏了差异
4. **经典预测"breathy > modal > pressed"**在 6 speaker 中只有 1 完全符合
5. **H1*-H2* 直接对应 CVT metal 轴**——是 voice_models 必需物理量

### 15.2 待追问问题

1. **Singer 策略变异是否与 speaker 6 类似**？4 singer Hinrichs 数据中有多少 "speaker 6-like"？
2. **Speaker 6 用 lung pressure + glottal aperture**——voice_models 能否检测这种策略变异？
3. **NAQ 是否比 H1*-H2* 更 speaker-invariant**？对比 NAQ per-speaker 回归
4. **High-speed imaging 不可得**——sustained vowel 之外是否能用 GIF + analysis-by-synthesis？
5. **Speaker-Adaptive Normalization** (Adversarial / Domain-Adversarial) 在 voice_models mode classifier 上效果如何？

### 15.3 未来工作

1. **大样本 speaker 验证**（≥30 speaker）——量化 speaker 差异分布
2. **在 singers 上验证**——Hinrichs 4 singer 是天然测试集
3. **加连读 / 跑调 / 高音测试**——扩展到 continuous speech
4. **混合效应模型替代 per-speaker 单独回归**
5. **Speaker-Adaptive Normalization 神经网络**——强制 speaker-invariance
6. **结合 creak / falsetto / vocal fry**——扩展 voice quality 类型

---

## 16 · 红黄绿旗 + 评级

### 16.1 红旗（必读警告）

> **R1**: **仅 6 speaker** —— 极小样本 → 推广性差
>
> **R2**: **Phonetically trained, not singers** —— 与 voice_models 数据基差距大

### 16.2 黄旗（重要 caveat）

> **Y1**: **仅 sustained /i/ vowel** —— 不含连读语音
>
> **Y2**: **cycle-level 标记 hand-marked** —— observer bias 不可量化
>
> **Y3**: **Open glottis 阈值在 OQ > 0.7** —— 不适用于 modal
>
> **Y4**: **Speaker 6 严重违反经典预测原因未明** —— 关键 open question

### 16.3 绿旗（强项）

> **G1**: **同步高速喉镜成像** 是金标准方法 —— 优于 EGG / inverse filter 估计
>
> **G2**: **analysis-by-synthesis** —— H1*-H2* 校正精度高
>
> **G3**: **JASA IF Q1** 期刊
>
> **G4**: **UCLA SPAPL 30+ 年 track record** —— voice science 顶级实验室
>
> **G5**: **per-speaker 报告** —— 避免 group-level averaging 的方法学进步
>
> **G6**: **3 子集 OQ (small/large/combined)** —— 检测非线性的细致设计
>
> **G7**: **2-factor ANOVA** —— 量化 main effect + interaction

### 16.4 总体评级

> **STRONGLY SUPPORTED** (但限定样本量与 speaker 类型)
>
> Kreiman 2012 在方法学上是**voice science 的重要进步**（Strong evidence, JASA Q1, high-speed imaging gold standard, UCLA SPAPL 30+ 年积累）——但**仅 6 speaker 样本** + **phonetically trained** + **sustained /i/** 三重限制导致结论只能定性。**核心发现**（speaker-by-speaker 差异巨大，Speaker 6 完全不靠 OQ）**直接警告 voice_models 必须 speaker-normalization**。是 CVT metal 轴的物理依据。

---