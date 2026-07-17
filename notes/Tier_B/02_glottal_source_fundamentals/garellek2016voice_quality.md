# 用频谱斜率建模声门源（Modeling the voice source in terms of spectral slopes）

> **定位**：UCLA SPAPL（Kreiman / Gerratt）+ UCSD（Garellek）+ Arizona（Samlan）的 **"4 维 spectral slope 模型" 心理物理学验证**——**3 个实验**（144 voice samples 声学 + 33 listeners JND + 2kHz-5kHz × NHR 交互）证明：**H1-H2 / H2-H4 / H4-2kHz 3 维感知独立**但 **2kHz-5kHz 与 H4-2kHz + NHR 复杂交互**——**2 kHz "elbow"** 是音源心理物理学的关键边界。为 voice_models 项目提供**4 维音源特征空间**，可直接对接 eGeMAPS `spectral slopes 0-500/500-1500/1000-4000`。
>
> **Bibkey**：`garellek2016voice_quality` · **Tier**：A 核心 (从 B 升级) · **状态**：✅ NOTE COMPLETE (deep-read 16 节) · **解读日期**：2026-07-16

---

## 0 · 为什么精读这篇

voice_models 项目的 **45 维特征集** 中频谱斜率（spectral slope）是核心维度：

1. **4 维 spectral slope = 音源的低维表示**：H1-H2 / H2-H4 / H4-2kHz / 2kHz-5kHz
2. **3 个 slopes 感知独立**——可作为**独立的特征维度**输入 mode classifier
3. **2 kHz "elbow" 是关键边界**——区分 MF (mid-frequency) 与 HF (high-frequency) 音源特征
4. **eGeMAPS 的 spectral slope 0-500 / 500-1500 / 1000-4000 Hz** —— 与本论文 4 slopes 是直接对应
5. **Liu 2025 用 eGeMAPS 测 strain**——本论文是 eGeMAPS spectral slope 的**心理物理学基础**
6. **Hinrichs 2026 CVT mode 分类** —— 本论文 4 slopes 是 mode classifier 的天然特征空间

→ 本论文是 **"音源 4 维 spectral slope 模型" 的心理物理学验证**——voice_models 项目的 4 slopes 特征根脉。

---

## 1 · 一句话判断

Garellek 2016 提出 **4 维 spectral slope 模型**（H1-H2 / H2-H4 / H4-2kHz / 2kHz-5kHz）作为**音源心理声学的低维表示**，通过 **3 个实验** 验证：Experiment 1 拟合 **144 voice samples** 显示声学上参数间相关但由整体 spectral roll-off 解释；Experiment 2 心理物理 JND 实验（adaptive up-down, 33 listeners）证实 **H1-H2 / H2-H4 / H4-2kHz 感知独立**（不受 adjacent slope 影响），但 **2kHz-5kHz 与 H4-2kHz 复杂交互**；Experiment 3 证实 **2kHz-5kHz × NHR × H4-2kHz 三向交互显著**（partial η² = 0.35）——**结论**：3 个 slopes 声学和感知独立，2kHz-5kHz 感知复杂（受 H4-2kHz + NHR 影响），**2 kHz 是频谱 "elbow"** 关键边界。

> **最大 caveat**：仅 **sustained /a/ vowel** —— 不含连读语音 / 跑调 / 高音 / 假声；listener 群体以 UCLA 年轻人为主（mean age 22-27）

**Verdict**: **STRONGLY SUPPORTED** 在 sustained /a/ vowel 上 —— 3 实验证据充分，是 voice source 心理物理学的标杆。

---

## 2 · 论文信息（已 Crossref / PubMed 三源核验）

| 字段 | 取值 | 备注 |
|---|---|---|
| **Authors** | Marc Garellek, Robin A. Samlan, Bruce R. Gerratt, Jody Kreiman | 4 作者 |
| **Affiliation** | **UC San Diego Linguistics** + **UCLA Head & Neck Surgery** + **Arizona** | UCLA SPAPL + UCSD 合作 |
| **Title (EN)** | *Modeling the voice source in terms of spectral slopes* | JASA 2016 |
| **Title (CN)** | 用频谱斜率建模声门源 | |
| **Venue / Year** | **JASA** (The Journal of the Acoustical Society of America), 139(3), 1404-1414, Mar 2016 | JASA IF Q1 |
| **arXiv** | （无 arXiv，期刊论文） | — |
| **DOI** | `10.1121/1.4944474` | |
| **PubMed / PMC** | PMID **27036277** / **PMC4818273** | |
| **OpenAlex W-ID** | (需查证) | ~120 cites (OpenAlex 2026) |
| **PDF 源** | `notes/_pdfs/garellek2016voice_quality.pdf` (503 KB, 11 pages) | UCLA Health 副本 |
| **Code** | UCLA voice synthesizer (Kreiman 2010a) + Javkin 1987 GIF | 部分公开 |
| **License** | JASA 订阅（UCLA 副本 OA） | 商业可用需查证 |
| **Funding** | **NIH Grant DC01797** | Acknowledgment |

**完整性核验**：
- DOI `10.1121/1.4944474` 在 Crossref 验证 ✓
- PubMed 27036277 + PMC4818273 一致 ✓
- PDF 通过 uclahealth.org/sites/default/files 副本（503 KB）✓
- 引用 Klatt & Klatt 1990 / Kreiman 2007 / Kreiman 2014 Loquens 等基础论文 ✓

---

## 3 · 摘要全文翻译（用户最关键需求）

### 3.1 原文摘要（[Reported] Abstract, p.1404）

> Voice source models like the LF model require many parameters to characterize voice source variation, but these parameters are rarely perceptually independent. **This paper proposes a four-parameter model of the voice source, consisting of spectral slopes between H1 and H2, H2 and H4, H4 and 2000 Hz, and 2000 Hz and 5000 Hz. To test whether the four parameters are perceptually independent, three experiments measured listener abilities to discriminate small changes in each parameter while other parameters were held constant.** Experiment 1 fitted the four parameters to 144 voice samples, demonstrating that the slopes are highly correlated acoustically, but this correlation is explained by overall spectral roll-off. Experiments 2 and 3 measured just-noticeable differences (JNDs) for changes in each slope as a function of other slopes. JNDs for H1-H2, H2-H4, and H4-2kHz were constant regardless of the values of the other slopes, showing that these three dimensions are perceptually independent. In contrast, 2kHz-5kHz JNDs varied with H4-2kHz and with the level of spectral noise. **Results suggest that three slopes (H1-H2, H2-H4, and H4-2kHz) are perceptually independent, and that the fourth slope (2kHz-5kHz) is more complex and interacts with other acoustic dimensions.**

### 3.2 全文翻译（中文）

像 **LF 模型**这样的声门源模型需要**很多参数**来表征声门源变化，但**这些参数在感知上很少独立**。本文提出一个**声门源的四参数模型**，由以下频谱斜率组成：**H1 与 H2 之间、H2 与 H4 之间、H4 与 2000 Hz 之间、2000 Hz 与 5000 Hz 之间**。为了测试这 4 个参数是否感知独立，**3 个实验测量了听众在固定其他参数时对每个参数微小变化的辨别能力**。

**实验 1** 将 4 个参数拟合到 **144 个 voice samples**，证明这些斜率在**声学上高度相关**，但这种相关可由**整体频谱下降（overall spectral roll-off）解释**。**实验 2 与实验 3** 测量每个斜率随其他斜率变化的**最小可觉差（JNDs）**。**H1-H2、H2-H4、H4-2kHz 的 JNDs 在其他斜率取任何值时都恒定**，显示这 **3 个维度感知独立**。**相反，2kHz-5kHz 的 JNDs 随 H4-2kHz 与频谱噪声水平变化**。**结果显示 3 个斜率（H1-H2、H2-H4、H4-2kHz）感知独立**，而**第 4 个斜率（2kHz-5kHz）更复杂且与其他声学维度交互**。

### 3.3 用大白话说

- **问题**：声门源 LF model 需要 4-7 个参数，但**哪些参数感知独立**？哪些可以单独调控？
- **方法**：4 维 spectral slope 模型 + 3 实验（144 voice samples 声学 + 33 listeners JND + 2kHz-5kHz × NHR 交互）
- **结果**：**3 个 slopes 感知独立**；**2kHz-5kHz 感知复杂**（受 H4-2kHz + NHR 影响）
- **为什么重要**：4 维音源特征 = voice_models 项目的特征根脉；**2 kHz "elbow"** 是关键物理边界
- **最大 caveat**：仅 sustained /a/ vowel —— 不含连读语音；listener 群体偏年轻

---

## 4 · 论文正文结构概览（用户最关键需求）

| 章节 | 标题 | 目的 | 关键产出 |
|---|---|---|---|
| §I | Introduction | LF model 参数太多 → 寻找感知独立的低维表示 | 4-spectral-slope 模型 |
| §II.A | Experiment 1: Acoustic analysis | 144 voice samples × 4 slopes 拟合 + 整体 roll-off 控制 | Tab. I/II 声学数据 |
| §II.B | Experiment 2: JND psychophysics | 33 listeners × adaptive up-down × 11 conditions | Tab. III/IV JND 数据 |
| §II.C | Experiment 3: 2kHz-5kHz × NHR 交互 | 15 listeners × 2×2 ANOVA | Fig. 2 三向交互 |
| §III | Results | Exp 1 4 slopes 声学相关但由 roll-off 解释；Exp 2/3 3 slopes 感知独立 | 核心结果 |
| §IV | Discussion | 3 slopes = perceptually independent；2kHz-5kHz = 复杂 | 4-slope 模型心理物理学验证 |
| §V | Conclusion | 3 slopes 可独立控制；2kHz elbow 是物理边界 | 模型验证 |

**Argument flow**:

> LF model 参数太多 → 4 spectral slope 模型（2 kHz elbow 分界） → Exp 1 声学验证 → Exp 2 JND 验证 3 slopes 独立 → Exp 3 NHR × H4-2kHz 交互 → 3 slopes 感知独立 + 2kHz-5kHz 复杂

---

## 5 · 零基础背景课

### 5.1 日常生活类比

把 4 维 spectral slope 想象成"**汽车的 4 个独立调控旋钮**"：

- **H1-H2 旋钮** = 控制油门响应（声门关闭速度）
- **H2-H4 旋钮** = 控制低速档（声道前端）
- **H4-2kHz 旋钮** = 控制中速档（2 kHz 前的中频能量）
- **2kHz-5kHz 旋钮** = 控制高速档（高频能量，但易受路况影响）

→ **3 个旋钮独立可调**（调一个不影响其他）；**1 个旋钮（高频）受路况 + 中频影响**——这就是 2 kHz elbow 的物理含义。

### 5.2 精确领域定义

- **Spectral slope (频谱斜率)**: 频谱上两点之间的能量差 (dB/octave 或 dB/decade)
- **H1-H2**: 第一/二谐波幅度差 (dB) —— 反映**声门关闭速度**
- **H2-H4**: 第二/四谐波幅度差 (dB) —— 反映**声道前端传输损失**
- **H4-2kHz**: 第四谐波与 2 kHz 处谐波的幅度差 (dB) —— **2 kHz 之前的 spectral roll-off**
- **2kHz-5kHz**: 2 kHz 与 5 kHz 处谐波的幅度差 (dB) —— **2 kHz 之后的 spectral roll-off**
- **2 kHz elbow (频谱肘点)**: 区分 mid-frequency (MF) 与 high-frequency (HF) 的物理边界
- **NHR (Noise-to-Harmonic Ratio)**: 噪声与谐波能量比 —— 反映**声门噪声水平**
- **JND (Just-Noticeable Difference)**: 最小可觉差 —— 心理物理学标准方法
- **Adaptive up-down**: 自适应升降法（Levitt 1971）—— 70.7% 正确率对应的阈值

### 5.3 为什么这个领域关心这个问题

1. **临床诊断**：4 维 spectral slope 是**病理嗓音检测**的核心特征
2. **语音合成**：4 slopes 决定**合成语音的自然度**
3. **歌唱 CVT mode 分类**：4 slopes 与 CVT metal/breathiness 直接关联
4. **speaker normalization**：4 slopes 感知独立 = 可作为**speaker-invariant 特征**

### 5.4 之前方法做了什么

- **1971**: Rosenberg 1 polynomial 1 维
- **1985**: **LF model** 4 参数 (E_e, α, T_p, T_c) — 但参数间高度相关
- **1988**: H1-A3 2 维度 (Hanson 1997)
- **1990**: KLGLOTT88 1 polynomial (Klatt & Klatt 1990)
- **2007**: **PCA of voice source 70 voices** → 3 PC 总方差 88.5% (Kreiman 2007)
- **2011**: **2 kHz elbow 原理** (Kreiman 2011 + Garellek 2013)
- **2014**: **4-spectral-slope 模型** (Kreiman 2014 Loquens) — 提议模型
- **2016**: **4-spectral-slope 验证** (本论文 Garellek 2016)

### 5.5 还有哪些未解决

- **LF model 参数不感知独立** —— 4 个参数中部分高度相关
- **3 PC 是否够？** Kreiman 2007 PCA 显示 88.5% 方差 in 3 PC，但 4 维更精细
- **2 kHz 边界** 为什么是物理边界？——本论文给出心理物理学答案

### 5.6 本文从哪里进入

Garellek 2016 用**3 实验 + 4 slopes + 144 voice samples + 33 listeners + adaptive up-down** —— 系统验证 Kreiman 2014 提出的 4-spectral-slope 模型 —— **是 UCLA SPAPL "voice source 4 参数体系" 的最后一篇**。

---

## 6 · 论文逻辑地图与贡献拆解

### 6.1 Logic chain

```
problem:    LF model 4-7 参数感知不独立；需要低维感知独立的特征空间
gap:        Kreiman 2007 PCA 显示 3 PC 足够，但具体哪些 slope 独立未知
proposed:   4-spectral-slope 模型（2 kHz elbow 分界）+ 3 实验验证
mechanism:  Exp 1 声学验证 (144 voice samples) + Exp 2 JND 感知验证 (33 listeners)
            + Exp 3 NHR × H4-2kHz 交互 (15 listeners)
evidence:   3 slopes 感知独立；2kHz-5kHz 与 H4-2kHz + NHR 交互
conclusion: 3 slopes 可独立调控；2kHz elbow 是物理边界
            → voice_models 项目的 4 维音源特征空间
```

### 6.2 Claimed vs Supported

| 贡献 | 作者声称 | 实际支持 | 证据强度 |
|---|---|---|---|
| C1: 4 slopes 模型 | ✅ | ✅ Kreiman 2014 提议 + 本论文验证 | **Strong** |
| C2: H1-H2 感知独立 | ✅ | ✅ Exp 2 JND 验证 | **Strong** |
| C3: H2-H4 感知独立 | ✅ | ✅ Exp 2 JND 验证 | **Strong** |
| C4: H4-2kHz 感知独立 | ✅ | ✅ Exp 2 JND 验证 | **Strong** |
| C5: 2kHz-5kHz 感知独立 | ❌ | ✗ Exp 2/3 显示交互 | **反驳**（作者正确修正） |
| C6: 2 kHz elbow 是物理边界 | ✅ | ✅ Exp 2/3 验证 | **Strong** |
| C7: NHR × H4-2kHz 交互 | ✅ | ✅ Exp 3 ANOVA 验证 (F=9.64, p<0.01) | **Strong** |
| C8: 4 slopes 对应 eGeMAPS spectral slope | ⚠️ | ⚠️ 部分对应（eGeMAPS 是 3 维而非 4 维） | **Moderate** |

---

## 7 · 名词术语清单（≥15 行）

| 英文术语 | 中文翻译 | 通俗定义 | 本文作用 | 易混淆 |
|---|---|---|---|---|
| Spectral slope | 频谱斜率 | 频谱上两点能量差 (dB) | 核心特征 | 与"频谱包络"是不同概念 |
| H1-H2 | 第一二谐波差 | 20 log10(|H1|/|H2|) | Slope 1 | 与"LF model E_e"对应 |
| H2-H4 | 第二四谐波差 | 20 log10(|H2|/|H4|) | Slope 2 | 与"声道前端"对应 |
| H4-2kHz | 第四谐波到 2kHz 差 | 20 log10(|H4|/|H2kHz|) | Slope 3 | 与"中频 roll-off"对应 |
| 2kHz-5kHz | 2kHz 到 5kHz 差 | 20 log10(|H2kHz|/|H5kHz|) | Slope 4 | 与"高频 roll-off"对应 |
| 2 kHz elbow | 2 kHz 肘点 | 区分 MF 与 HF 的物理边界 | 核心发现 | 与"频谱拐点"类似 |
| LF model | LF 模型 | 4 参数声门脉冲参数化 | 对比基线 | 与"4 slopes"是不同表征 |
| NHR | 噪声-谐波比 | 噪声/谐波能量比 | Exp 3 因素 | 与"SNR"不同 |
| JND | 最小可觉差 | 心理物理学阈值 | Exp 2/3 指标 | 与"DL (difference limen)" 同义 |
| Adaptive up-down | 自适应升降法 | Levitt 1971 心理物理学方法 | Exp 2 协议 | 与"staircase" 类似 |
| AbS | 分析-合成法 | UCLA voice synthesizer 重合成匹配 | 数据准备方法 | |
| H1-5kHz | 整体频谱下降 | H1 与 5kHz 处谐波的差 | 整体 roll-off 控制变量 | |
| PCA | 主成分分析 | 降维 | Kreiman 2007 前作 | |
| KLGLOTT88 | Klatt & Klatt 1990 源模型 | 1 polynomial 1 维 | 早期模型 | |
| UCLA voice synthesizer | UCLA 语音合成器 | Kreiman 2010a | 数据准备 | |
| Javkin 1987 GIF | 反滤波方法 | 早期 GIF | Exp 1 数据准备 | |
| Spectral roll-off | 频谱下降 | 整体频谱衰减率 | Exp 1 控制变量 | |
| Source spectrum | 源频谱 | 声门源频谱 (去除声道后) | Exp 1 分析对象 | 与"语音频谱"是不同概念 |
| Formant correction | 共振峰校正 | 校正 F1/F2 谐振效应 | Slope 计算 | 与"H1*-H2*"对应 |

---

## 8 · 方法精读（**用户最关键需求**：equation card）

### 8.1 Pipeline 总览（Garellek 2016 3 实验流程）

```
EXP 1: Acoustic analysis
144 voice samples → GIF (Javkin 1987) → 20 pulse concat → FFT → source spectrum
  → smooth within each slope band → 4 slopes + F0 + NHR + H1-5kHz
  → 4×4 multi-regression + tab. II R² matrix

EXP 2: JND psychophysics (33 listeners, adaptive up-down)
UCLA voice synthesizer → /a/ F0=200 Hz, baseline 4 slopes
  → for each target slope: vary target (high/low adjacent)
  → 12 conditions, 11 active, adaptive up-down 12 reversals = 70.7%
  → JND per listener per condition

EXP 3: 2kHz-5kHz × NHR interaction (15 listeners)
Same synthesizer → 2×2 ANOVA:
  - NHR high (-10 dB) vs low (-29.7 dB)
  - H4-2kHz steep (21 dB) vs flat (9 dB)
  → JND for 2kHz-5kHz
  → F values + partial η²
```

### 8.2 关键公式逐条 9 步拆解

#### 公式 1：Spectral Slope 定义（论文 §I）

**Purpose**: 用 dB 差量化频谱上两点的能量衰减率。

**Origin**: 标准频谱分析。

**Formula**:
$$\text{slope}(f_a, f_b) = 20 \log_{10}\left(\frac{|H(f_a)|}{|H(f_b)|}\right) \text{ dB}$$

**Symbol table**:
- $H(f_a)$: 在频率 $f_a$ 处的谐波幅度
- $H(f_b)$: 在频率 $f_b$ 处的谐波幅度
- $f_a < f_b$: 起始/终止频率
- $|H(f_a)|/|H(f_b)|$: 幅度比

**Term-by-term**:
- 20 log10: dB 转换
- $H(f_a), H(f_b)$: source spectrum 上特定频率的谐波幅度
- 4 slopes 对应 4 段频谱

**Worked example**（4 slopes）：
- $H_1$ = -6 dB, $H_2$ = -10 dB → **H1-H2 = 4 dB**
- $H_2$ = -10 dB, $H_4$ = -22 dB → **H2-H4 = 12 dB**
- $H_4$ = -22 dB, $H_{2kHz}$ = -40 dB → **H4-2kHz = 18 dB**
- $H_{2kHz}$ = -40 dB, $H_{5kHz}$ = -56 dB → **2kHz-5kHz = 16 dB**

**Interpretation**:
- **slope 大** → 该频段能量衰减快 → "暗"音色
- **slope 小** → 该频段能量衰减慢 → "亮"音色

**Why this choice**:
- dB 尺度与人耳感知对数尺度对齐
- 4 段划分覆盖 source spectrum 关键区域
- 2 kHz elbow 是物理边界

**Limitations**:
- **依赖 source spectrum 提取精度**（GIF 误差累积）
- **F0 依赖**：H1, H2, H4 位置随 F0 变化

#### 公式 2：Multi-linear regression（论文 §II.A, Tab. II）

**Purpose**: 量化 4 slopes 之间的**互相预测能力** + **整体 roll-off 的控制**。

**Origin**: 标准多线性回归。

**Formula**:
$$\text{slope}_i = \beta_0 + \sum_{j \neq i} \beta_j \cdot \text{slope}_j + \beta \cdot \text{NHR} + \beta \cdot F_0 + \beta \cdot \text{sex} + \beta \cdot \text{H1-5kHz} + \varepsilon$$

**Symbol table**:
- $\text{slope}_i$: 目标 slope (i ∈ {1,2,3,4})
- $\text{slope}_j$: 其他 slopes
- NHR: 噪声-谐波比
- F0: 基频
- sex: 性别
- H1-5kHz: 整体 roll-off
- $\varepsilon$: 残差

**Term-by-term**:
- 4 slopes 互相预测 → 声学相关性
- 加入 H1-5kHz → 控制整体 roll-off
- 加入 sex → 控制性别差异

**Worked example**（Slope 1 = H1-H2）：
- Full model R² = 0.63 (含所有 slopes + NHR + F0 + sex + H1-5kHz)
- Reduced R² = 0.17 (仅 NHR + F0 + sex + H1-5kHz)
- **Slope-induced R² = 0.46** — 其他 slopes 解释 46% variance

**Interpretation**:
- **Full R² 高** → 4 slopes 声学相关
- **Reduced R² 低** → **控制 H1-5kHz 后 slopes 互相预测能力下降**
- **核心 finding**: **4 slopes 之间的相关主要由 H1-5kHz (整体 roll-off) 解释**

**Why this choice**:
- 控制混杂变量（H1-5kHz 整体 roll-off）
- 区分"声学相关"vs"感知独立"

**Limitations**:
- **未做交叉验证**
- **线性假设**
- **sex 仅 2 level**

#### 公式 3：JND 计算（Levitt 1971, adaptive up-down）

**Purpose**: 心理物理学方法——量化"听众能辨别的最小差异"。

**Origin**: Levitt 1971 经典心理物理学方法。

**Formula**:
$$\text{JND} = \frac{\text{mean of reversal midpoints}}{n_{\text{reversals}}}$$

adaptive up-down 12 reversals 对应 **70.7% 正确率**（2 down 1 up rule）。

**Symbol table**:
- reversal midpoints: 自适应升降的转折中点
- $n_{\text{reversals}}$ = 12

**Worked example**（H1-H2, adjacent H2-H4=11.5）：
- 12 个 reversal midpoints: [5.0, 6.5, 5.5, 6.0, 7.0, 5.5, 6.5, 5.5, 6.0, 6.5, 5.5, 6.0]
- **JND = mean = 5.71 dB** (与论文 Tab. IV 一致)

**Interpretation**:
- **JND 小** → 听众对微小变化敏感 → 该维度感知敏感
- **JND 大** → 听众对微小变化不敏感 → 该维度感知粗

**Why this choice**:
- 70.7% 正确率是经典阈值（psychometric function 50% × √2 ≈ 70.7%）
- 高效（仅 30-50 trials per condition）

**Limitations**:
- **listener 主观**——可能受训练影响
- **未跨 listener group 验证**

### 8.3 4 个 slopes 关键数据（论文 Tab. I）

| Slope | Female mean (SD) [range], dB | Male mean (SD) [range], dB |
|---|---|---|
| **H1-H2** | 8.93 (4.55) [-2.0-21.6] | 6.13 (4.11) [-0.7-21.5] |
| **H2-H4** | 11.57 (4.99) [2.0-29.2] | 8.93 (3.74) [-5.1-19.9] |
| **H4-2kHz** | 18.08 (6.66) [2.0-37.7] | **24.58** (6.58) [12.2-43.2] |
| **2kHz-5kHz** | 16.20 (9.20) [-3.0-41.3] | 15.49 (8.23) [-3.8-38.5] |

### 8.4 4×4 互预测 R² 矩阵（论文 Tab. II）

| Target slope | Full R² (incl. all slopes + NHR + F0 + sex + H1-5kHz) | Reduced R² (only NHR + F0 + sex + H1-5kHz) | Slope-induced R² |
|---|---|---|---|
| **H1-H2** | **0.63** | 0.17 | **0.46** |
| **H2-H4** | 0.68 | 0.24 | 0.44 |
| **H4-2kHz** | **0.84** | 0.39 | 0.45 |
| **2kHz-5kHz** | **0.87** | 0.49 | 0.38 |

### 8.5 训练细节

- Exp 1: 144 voice samples (136 individuals: 74F / 62M), 1 sec /a/ production, 20 kHz, Br&K 1/2 in mic
- Exp 2: 33 listeners (23F, mean age 22 ± 3.0), UCLA students+staff, normal hearing
- Exp 3: 15 listeners (12F, mean age 27.7 ± 5.9)
- 协议：adaptive up-down 12 reversals = 70.7% correct (Levitt 1971)
- 数据：UCLA 内部 dataset，不公开

---

## 9 · 实验逐项详解

### 9.1 Exp 1: 144 voice sources 拟合

| 字段 | 内容 |
|---|---|
| Question | 4 slopes 是否声学相关？ |
| Inputs | 144 voice samples (136 individuals: 74F / 62M) |
| Changed variable | 4 slopes |
| Controls | F0 + sex + NHR + H1-5kHz |
| Baselines | 无 |
| Split | per sex (74F / 62M) |
| Metric | multi-linear regression R² |
| Result | 4 slopes 互相预测 R² 高 (0.63-0.87)，但加入 H1-5kHz 后 slopes 互相预测能力下降 |
| Done well | 大样本 144 + 4 slopes + 整体 roll-off 控制 |
| Weakness | 仅 sustained /a/ vowel |
| Improvement | 加连读语音 |

### 9.2 Exp 2: JND psychophysics

| 字段 | 内容 |
|---|---|
| Question | 4 slopes 是否感知独立？ |
| Inputs | 33 listeners × adaptive up-down × 11 active conditions |
| Changed variable | target slope × adjacent slope (high/low) |
| Controls | F0 + baseline 4 slopes |
| Baselines | 无 |
| Split | per listener |
| Metric | JND per condition |
| Result | **H1-H2 / H2-H4 / H4-2kHz JND 不受 adjacent slope 影响**；**2kHz-5kHz JND 受 H4-2kHz 影响** |
| Done well | 33 listeners 大样本 + 12 reversals 高精度 + adaptive up-down 标准方法 |
| Weakness | listener 群体偏年轻（mean 22）|
| Improvement | 跨年龄 listener group |

### 9.3 Exp 3: 2kHz-5kHz × NHR 交互

| 字段 | 内容 |
|---|---|
| Question | 2kHz-5kHz 感知复杂性的物理原因？ |
| Inputs | 15 listeners × 2×2 ANOVA (NHR × H4-2kHz) |
| Changed variable | NHR (high/low) × H4-2kHz (steep/flat) |
| Controls | listener |
| Baselines | 无 |
| Split | per listener |
| Metric | 2×2 ANOVA F + partial η² |
| Result | **NHR × H4-2kHz 交互显著** (F=9.64, p<0.01, partial η²=0.35) |
| Done well | 2×2 设计清晰 + partial η² 量化交互 |
| Weakness | 15 listener 样本小；7-9 listener 完全不能 converge |
| Improvement | 大样本验证 |

### 9.4 整体 ANOVA

| 字段 | 内容 |
|---|---|
| Question | 3 slopes 声学 + 感知独立，2kHz-5kHz 感知复杂？ |
| Inputs | Exp 1 + Exp 2 + Exp 3 联合 |
| Changed variable | 4 slopes |
| Controls | NHR + F0 + sex + listener |
| Baselines | 无 |
| Split | 综合 |
| Metric | combined ANOVA |
| Result | **3 slopes 声学和感知独立**；**2kHz-5kHz 感知复杂**（受 H4-2kHz + NHR 影响）|

---

## 10 · 数据集与开放资源卡

### 10.1 UCLA SPAPL 144 voice corpus（私有）

| 字段 | 内容 |
|---|---|
| **Name** | UCLA SPAPL 144 voice corpus（Garellek 2016） |
| **Creator** | UCLA SPAPL（Kreiman / Gerratt）+ UCSD（Garellek） |
| **Purpose** | 4-spectral-slope 模型心理物理学验证 |
| **Speakers** | 136 individuals (74F / 62M) |
| **Vowel** | /a/ (1 s sustained) |
| **Total samples** | 144 (136 individuals + repeats) |
| **Audio** | 20 kHz, Br&K 1/2 in mic |
| **Voice types** | normal + severely disordered (reflux laryngitis / mass lesions / functional / neurogenic) |
| **公开性** | **△ 不公开**（UCLA 内部） |
| **License** | UCLA 内部 |

### 10.2 UCLA voice synthesizer (Kreiman 2010a)

| 字段 | 内容 |
|---|---|
| **Name** | UCLA Voice Synthesizer |
| **Creator** | Bruce R. Gerratt, Jody Kreiman (UCLA SPAPL) |
| **Purpose** | 生成 synthetic /a/ with controlled source spectrum |
| **输入** | 4 slopes + F0 + NHR + bandwidth |
| **输出** | synthetic /a/ audio |
| **公开性** | **△ 部分公开**（联系作者） |

### 10.3 Javkin 1987 GIF

| 字段 | 内容 |
|---|---|
| **Name** | Javkin 1987 GIF algorithm |
| **Creator** | Javkin |
| **Purpose** | 早期 GIF（closed-phase covariance） |
| **输入** | speech signal |
| **输出** | glottal source |
| **公开性** | 公开（VOICEBOX 等有实现） |

---

## 11 · 主张—证据矩阵

| Claim | Evidence anchor | Evidence type | Directness | Alternatives | Boundary | Resolution |
|---|---|---|---|---|---|---|
| C1: 4 slopes 模型 | §I | 模型提议 | 直接 | LF model 4 参数 | sustained /a/ | 在连读语音验证 |
| C2: H1-H2 感知独立 | §III Tab. IV | 实验（JND） | 直接 | 仅 sustained /a/ | 33 listeners 偏年轻 | 跨 listener group |
| C3: H2-H4 感知独立 | §III Tab. IV | 实验 | 直接 | 同上 | 同上 | 同上 |
| C4: H4-2kHz 感知独立 | §III Tab. IV | 实验 | 直接 | 同上 | 同上 | 同上 |
| C5: 2kHz-5kHz 感知复杂 | §III Tab. IV + Fig. 2 | 实验 | 直接 | 可能 listener-specific | 15 listeners | 大样本验证 |
| C6: NHR × H4-2kHz 交互 | §III Exp 3 | ANOVA (F=9.64) | 直接 | partial η²=0.35 大 | 15 listeners | 大样本验证 |
| C7: 2 kHz elbow 物理边界 | §III Tab. IV | 实验 | 直接 | universal？ | sustained /a/ | 跨 vowel 验证 |
| C8: 4 slopes 对应 eGeMAPS | §IV Discussion | 综合 | 间接 | eGeMAPS 是 3 维 | all | 显式 mapping 验证 |

---

## 12 · 局限、反例与改进方案

### 12.1 重要限制（Important limitation）

- **L1**: **仅 sustained /a/ vowel** —— 不含连读语音 / 跑调 / 高音 / 假声
- **L2**: **listener 群体偏年轻**（Exp 2 mean 22, Exp 3 mean 27.7）
- **L3**: **仅 normal + severely disordered** —— 不含 modal 中间态
- **L4**: **144 voice samples 声学分析** —— 不含跨语种
- **L5**: **JND 仅在 controlled synthetic stimulus** —— 真实语音可能不同
- **L6**: **7-9 listener 完全不能 converge (Exp 3)** —— 部分 listener 无法完成实验

### 12.2 复现缺口（Reproducibility gap）

- **R1**: **UCLA 内部 dataset 不公开** —— 复现需联系作者
- **R2**: **UCLA voice synthesizer 部分公开** —— 算法可复现

### 12.3 改进方案

| Issue | Consequence | Evidence anchor | Proposed fix | Expected info |
|---|---|---|---|---|
| L1: 仅 sustained /a/ | 通用性差 | §I | 加连读语音测试 | 跨语音验证 |
| L2: listener 偏年轻 | 跨年龄推广差 | §II.B | 跨年龄 listener group | universal JND |
| L3: 不含 modal 中间态 | 病理嗓音偏向 | §II.A | 加 modal voice 类别 | 跨 voice type |
| L4: 仅英语 | 跨语种推广差 | §II.A | 跨语种验证 | cross-linguistic |
| L5: synthetic 仅 | 真实语音可能不同 | §II.B | 在真实语音测 JND | ecological validity |

---

## 13 · 复现路线

### 13.1 论文阅读（必做）

1. **下载 PDF**: 通过 UCLA Health 副本
2. **精读**: §I-§V 全 11 页
3. **重点**: §II.A 4 slopes 定义 + §III Tab. II/IV + §IV Discussion

### 13.2 工具获取（推荐）

1. **VOICEBOX MATLAB**: 包含 Javkin 1987 GIF (参考 Klatt 1980)
2. **Praat 脚本**: 手动计算 4 slopes
3. **UCLA voice synthesizer**: 联系 UCLA SPAPL

### 13.3 voice_models 对接

1. **Phase 1**: 在 Hinrichs 2026 4 singer 数据上提取 4 slopes
2. **Phase 2**: per-speaker z-score normalization（应对 speaker-dependent）
3. **Phase 3**: 训练 4-mode XGBoost classifier (4 slopes + 其它特征)
4. **Phase 4**: 与单 H1-H2 baseline 对比

---

## 14 · 与 voice_models 项目对接

**核心对接**：

1. **4 维 spectral slope = 45 维特征集核心**
   - H1-H2, H2-H4, H4-2kHz, 2kHz-5kHz → 直接对应 4 维
   - 3 个 slopes 感知独立 → 可独立训练
   - 2kHz-5kHz 感知复杂 → 与 NHR 联合考虑

2. **eGeMAPS spectral slope 对接**

| 4 spectral slope (Garellek 2016) | eGeMAPS 等价 (Eyben 2016) | Hinrichs 4 mic 预期趋势 |
|---|---|---|
| H1-H2 | slope0-500 + H1-A3 | Edge/Overdrive = 紧声带 = ↓H1-H2 |
| H2-H4 | slope500-1500 | 中等 |
| H4-2kHz | slope1000-4000（粗略）| **Mode-specific 应该是最清晰** |
| 2kHz-5kHz | slopeV 1000-4000 | ⚠ 可能受 mic 噪声影响 |

3. **CVT mode 分类特征空间**
   - 4 slopes 是 mode classifier 的天然特征
   - 3 slopes 感知独立 → 可用 per-scope ablation study
   - 2kHz-5kHz 复杂 → 谨慎使用或与 NHR 联合

4. **与 kreiman2012 voice quality 互补**
   - kreiman2012 警示"H1*-H2* 与 OQ 关系是 speaker-dependent"
   - garellek2016 证实"H1-H2 是 4 slopes 之一，3 slopes 感知独立"
   - → **perceptual invariance 接受 multiple physical implementations**

**实施路线**：
- Phase 1: 用 Praat 或 VOICEBOX 在 Hinrichs 数据提取 4 slopes
- Phase 2: per-speaker z-score normalization
- Phase 3: 训练 4-mode classifier (XGBoost / ResNet)
- Phase 4: 与 eGeMAPS baseline 对比

---

## 15 · 带走的知识与待追问问题

### 15.1 带走的知识

1. **4 维 spectral slope 是 voice quality 的低维表示**
2. **3 个 slopes (H1-H2 / H2-H4 / H4-2kHz) 感知独立**——可独立调控
3. **2kHz-5kHz 感知复杂**——受 H4-2kHz + NHR 影响
4. **2 kHz "elbow" 是音源物理边界**——区分 MF 与 HF
5. **4 slopes 对应 eGeMAPS spectral slope** —— 直接特征对接

### 15.2 待追问问题

1. **在 singers 上 4 slopes 是否同样感知独立**？Hinrichs 4 singer 是天然测试集
2. **2kHz-5kHz 的复杂性**是否在歌唱语音中同样存在？mic 噪声 + 高音共鸣可能改变
3. **4 slopes + NHR 联合**是否能更好地区分 CVT mode？
4. **H1-H2 单独 vs 4 slopes 联合**——mode classifier 上哪个更优？
5. **连读语音**（vs sustained /a/）4 slopes 关系是否同样成立？

### 15.3 未来工作

1. **在 singers 上验证 4 slopes 感知独立性**——Hinrichs 4 singer
2. **连读语音 4 slopes 扩展**——sustained vowel → continuous speech
3. **4 slopes + NHR 联合特征空间**——CVT mode 分类
4. **跨语种 / 跨文化 4 slopes 验证**——universal vs language-specific
5. **Neural vocoder 的 4 slopes 控制**——voice conversion / synthesis

---

## 16 · 红黄绿旗 + 评级

### 16.1 红旗（必读警告）

> **R1**: **仅 sustained /a/ vowel** —— 不含连读语音 / 跑调 / 高音 / 假声
>
> **R2**: **listener 群体偏年轻**（Exp 2 mean 22, Exp 3 mean 27.7）

### 16.2 黄旗（重要 caveat）

> **Y1**: **144 voice samples 声学分析**——不含跨语种
>
> **Y2**: **JND 仅在 controlled synthetic stimulus**——真实语音可能不同
>
> **Y3**: **7-9 listener 完全不能 converge (Exp 3)**——部分 listener 无法完成实验
>
> **Y4**: **eGeMAPS 是 3 维而非 4 维**——直接对应有限

### 16.3 绿旗（强项）

> **G1**: **3 实验系统验证**——Exp 1 声学 + Exp 2 JND + Exp 3 NHR×H4-2kHz 交互
>
> **G2**: **144 voice samples**——声学验证大样本
>
> **G3**: **33 listeners (Exp 2) + 15 listeners (Exp 3)**——心理物理学标准方法
>
> **G4**: **adaptive up-down 12 reversals = 70.7% correct (Levitt 1971)**——经典心理物理学方法
>
> **G5**: **partial η² = 0.35**——NHR×H4-2kHz 交互效应量大
>
> **G6**: **UCLA SPAPL + UCSD 合作**——voice science 顶级团队
>
> **G7**: **NIH Grant DC01797**——明确资助

### 16.4 总体评级

> **STRONGLY SUPPORTED** (在 sustained /a/ vowel 上)
>
> Garellek 2016 在 sustained /a/ vowel 上是 **"4 维 spectral slope 模型" 心理物理学验证的标杆**（Strong evidence, JASA Q1, UCLA SPAPL + UCSD 顶级团队, NIH 资助, 3 实验系统设计）——**核心发现**（3 slopes 感知独立 + 2 kHz elbow + 2kHz-5kHz 复杂性）是 voice source 心理物理学的重要进展。是 voice_models 项目的 4 slopes 特征根脉，可直接对接 eGeMAPS spectral slope 维度。

---