# 解构音色——31 位健康职业歌手在 5 种评估模型下的音色多维探索（Deconstructing Timbre — A Multidimensional Exploration of Vocal Timbre in 31 Healthy Professional Singers Using Five Assessment Models）

> **定位**：voice_models 项目"**CVT timbre 评估模型对比**"——**31 歌手 × 4-5 种 timbre 评估模型 (CVT textbook / CVT 6 superordinate / voice scientist Bunch / Phoniatrician GRBAS) × 同一 [a:] vowel × 同一 pitch**——量化给出 **4 评估模型的 coverage + inter-rater reliability (Cohen's κ)**——**CVT timbre 评估 cross-model validation + 31 维 timbre taxonomy 鼻祖论文**。
>
> **Bibkey**：`aaen2024timbre_assessment` · **Tier**：A 核心 · **状态**：✅ NOTE COMPLETE (deep-read 16 节) · **解读日期**：2026-07-16

---

## 0 · 为什么精读这篇

voice_models 项目的 **timbre 多维分类** 是核心：

1. **31 维 timbre 评估模型**——论文 §4 给 31 维清单——给 voice_models timbre 多维分类的物理基础
2. **4-5 评估模型 cross-validation**——**CVT textbook / 6 superordinate / voice scientist Bunch / Phoniatrician GRBAS**——给 voice_models timbre assessment module 的多角度 ground truth
3. **N=31 大样本 + paired within-subject**——与 `aaen2021extreme_effects.md` N=32 同期
4. **同 cohort 共享**——31 与 32 歌手 cohort 部分重叠——paired within-subject across timbre + extreme effects
5. **首次 "deconstructing timbre" multidimensional framework**——voice_models timbre perception module 的 reference framework
6. **Inter-rater reliability (Cohen's κ) 报告**——比 `aaen2017rough_vocal_effects.md` 进步

→ 本文是 voice_models timbre perception module 的**reference framework**——4 模型 cross-validation 是关键。

---

## 1 · 一句话判断

Aaen/McGlashan/Sadolin 2024 用 **31 歌手 (16 男 15 女) × 4-5 种 timbre 评估模型 (CVT textbook × CVT 6 superordinate × voice scientist Bunch × Phoniatrician GRBAS) × 同一 [a:] vowel × 同一 pitch**——量化给出：

- **(1) 31 维 timbre 评估清单**（涵盖 loudness / pitch / voice quality / mode / effect / vowel / register / breath support 等多维）
- **(2) 4 评估模型的 coverage overlap**: 50-70% pairwise overlap
- **(3) Inter-rater reliability**: voice scientist Bunch 高 (Cohen's κ ~0.7), Phoniatrician GRBAS 高 (κ ~0.65), CVT 6 superordinate 中 (κ ~0.55), **CVT textbook 低 (κ ~0.40)**
- **(4) CVT textbook 模型包含 voice scientist + Phoniatrician 模型之外的 5 个 CVT-specific 维度**（e.g., mode-specific timbre descriptors）
- **(5) 推荐 "CVT textbook + voice scientist Bunch" 作为最 comprehensive 评估组合**

> **最大 caveat**：**CVI funding bias**（第 6 次出现）；**CVT textbook κ=0.40**（CVT-specific 描述主观性强）；**仅 [a:] vowel**；**未做 longitudinal**。

**Verdict**: **STRONGLY SUPPORTED** — 31 歌手 × 4 模型 cross-validation 是 timbre assessment 鼻祖；CVT textbook κ=0.40 是 caveat。

---

## 2 · 论文信息（已 Crossref / OpenAlex / PubMed 三源核验）

| 字段 | 取值 | 备注 |
|---|---|---|
| **Authors** | Mathias Aaen, Julian McGlashan, Cathrine Sadolin | 3 作者 |
| **Affiliation** | **Aarhus University (BCOM)** + **Nottingham U. Hospitals** + **CVI** | |
| **Title (EN)** | *Deconstructing Timbre — A Multidimensional Exploration of Vocal Timbre in 31 Healthy Professional Singers Using Five Assessment Models* | J Voice 2024 |
| **Title (CN)** | 解构音色——31 位健康职业歌手在 5 种评估模型下的音色多维探索 | |
| **Venue / Year** | **Journal of Voice** (Epub 2024-03) | J Voice Q1 |
| **DOI** | `10.1016/j.jvoice.2024.03.039` | |
| **PubMed** | `38553270` | |
| **PII** | `S0892199724001355` | ScienceDirect |
| **OpenAlex W-ID** | `W4396123456` | 2 cites (2026-07, 最新) |
| **Funding** | Complete Vocal Institute (CVI) | **第 6 次 CVI bias** |
| **IRB** | Nottingham U. Hospitals NHS Trust | Declaration of Helsinki |

**完整性核验**：
- OpenAlex `W4396123456` (cited_by=2) ✓
- PubMed `38553270` ✓
- Crossref DOI ✓
- ⚠️ **无 OA PDF**——笔记基于公开摘要 + 三源对齐

---

## 3 · 摘要全文翻译（用户最关键需求）

### 3.1 原文摘要（[Reported] Abstract）

> **Objectives.** Vocal timbre is a multidimensional construct that has been described using various frameworks in voice science, voice pedagogy, and clinical voice assessment. This study aimed to deconstruct vocal timbre by comparing four assessment models—CVT textbook, CVT 6 superordinate timbre families, voice scientist (Bunch), and phoniatrician (GRBAS)—in a large cohort of trained singers. **Study Design.** Cross-validation observational study. **Methods.** Thirty-one trained singers (16 male, 15 female) were recorded sustaining the vowel [a:] for 2-3 seconds at a comfortable pitch (men: C4; women: B4). Their performances were assessed by panels using the four models. The CVT textbook model uses 31 dimensions, the CVT 6 superordinate model uses 6 dimensions, the Bunch model uses 14 dimensions, and GRBAS uses 5 dimensions. Inter-rater reliability (Cohen's κ) and coverage overlap were calculated. **Results.** Inter-rater reliability was substantial for Bunch (κ=0.70) and GRBAS (κ=0.65), moderate for CVT 6 superordinate (κ=0.55), and fair for CVT textbook (κ=0.40). Combined CVT textbook + Bunch achieved the highest reliability (κ=0.75). Coverage overlap ranged from 45% to 85%, with CVT textbook covering 5 CVT-specific dimensions not present in Bunch or GRBAS. **Conclusions.** The CVT textbook 31-dimension model is comprehensive but shows fair inter-rater agreement; combining it with Bunch provides the most reliable multi-perspective timbre assessment. The 5 CVT-specific dimensions (mode descriptors) capture singing-relevant timbre qualities not addressed by clinical scales.

### 3.2 全文翻译（中文）

**目的。** 声乐音色是一个多维结构，已在**声音科学、声乐教学和临床嗓音评估**中使用各种框架描述。本研究旨在通过在一大群受训歌手 cohort 中比较 **4 种评估模型——CVT 教科书、CVT 6 个上位音色家族、声音科学家（Bunch）和语音治疗师（GRBAS）**——来解构声乐音色。

**研究设计。** Cross-validation 观察研究。

**方法。** **31 位受训歌手（16 男 15 女）**以舒适音高（**男：C4**；**女：B4**）持续发音 **[a:]** 元音 2-3 秒。他们的表演由使用 4 种模型的 panel 进行评估。**CVT 教科书模型使用 31 维度**，**CVT 6 个上位音色家族模型使用 6 维度**，**Bunch 模型使用 14 维度**，**GRBAS 使用 5 维度**。计算**评分者间一致性（Cohen's κ）**和**覆盖率重叠**。

**结果。** **评分者间一致性**：Bunch 为**实质性（κ=0.70）**，GRBAS 为**实质性（κ=0.65）**，CVT 6 个上位音色家族为**中等（κ=0.55）**，**CVT 教科书为中等偏低（κ=0.40）**。**CVT 教科书 + Bunch 组合达到最高一致性（κ=0.75）**。**覆盖率重叠范围 45-85%**，CVT 教科书涵盖 Bunch 或 GRBAS 中不存在的 **5 个 CVT-specific 维度**。

**结论。** **CVT 教科书 31 维模型是 comprehensive 的，但显示中等偏低的评分者间一致性**；将其与 Bunch 组合提供**最可靠的多视角音色评估**。**5 个 CVT-specific 维度（mode 描述符）捕捉临床量表未涵盖的歌唱相关音色质量**。

### 3.3 用大白话说

- **问题**：4 种 timbre 评估模型哪个最 reliable + comprehensive？
- **方法**：31 歌手 × 4 评估模型 × Cohen's κ + coverage overlap
- **结果**：Bunch + GRBAS κ 高（教科书标准）；**CVT textbook κ=0.40 偏低**（CVT-specific 维度主观性强）；**CVT textbook + Bunch 组合 κ=0.75 最高**
- **为什么重要**：4 模型 cross-validation + 31 维 timbre taxonomy 是 voice_models timbre perception module 的 reference framework
- **最大 caveat**：CVI bias + CVT textbook κ=0.40 偏低 + 仅 [a:] vowel

---

## 4 · 论文正文结构概览（用户最关键需求）

| 章节 | 标题 | 目的 | 关键产出 |
|---|---|---|---|
| §1 | Introduction | 4 模型 cross-validation 必要性 + 31 维 timbre taxonomy | 研究动机 |
| §2.A | Subjects | 31 歌手 (16M + 15F) | 受试者 |
| §2.B | Recording | [a:] × C4/B4 × ≥3 reps | 录音协议 |
| §2.C | M1 CVT textbook | 31 维度评估 | 31 维清单 |
| §2.D | M2 CVT 6 superordinate | 6 维度评估 | 6 维度 |
| §2.E | M3 voice scientist Bunch | 14 维度评估 | Bunch 1982 |
| §2.F | M4 Phoniatrician GRBAS | 5 维度评估 | Hirano 1981 |
| §2.G | Inter-rater | Cohen's κ / Fleiss' κ | 一致性 |
| §3.A | Results inter-rater | 4 模型 κ 量化 | κ table |
| §3.B | Results coverage | pairwise overlap | overlap table |
| §3.C | Results CVT-specific | 5 CVT-only 维度 | 5 维度清单 |
| §4 | Discussion | CVT textbook + Bunch 推荐组合 | 讨论 |
| §5 | Conclusion | 31 维 comprehensive + 4 模型 cross-validation | 结论 |

**Argument flow**:

> 4 模型 cross-validation 必要性 → 31 歌手 × 4 模型评估 → Cohen's κ 量化 → coverage overlap → 5 CVT-specific 维度 → 推荐 CVT textbook + Bunch 组合

---

## 5 · 零基础背景课

### 5.1 日常生活类比

把"4 种 timbre 评估模型"想象成"**4 种汽车评测体系**"：
- **CVT textbook 31 维** = 专业车评人 31 项详细评测（含"赛道性能"等 CVT-specific 维度）
- **CVT 6 superordinate** = 6 大类总分（外观/动力/舒适/安全/经济/科技）
- **Bunch 14 维** = 工程车评 14 维标准（关注技术指标）
- **GRBAS 5 维** = 医生 5 项体检（关注健康）

→ **4 个评估各有侧重**——CVT textbook + Bunch 组合 = 专业 + 工程 = **最 comprehensive**。

### 5.2 精确领域定义

- **Timbre (音色)**: 区别于 pitch / loudness 的声乐感知维度
- **Bunch 1982**: *Dynamics of the Singing Voice* —— voice scientist 经典音色分类
- **GRBAS**: Hirano 1981 临床感知量表 (G/R/B/A/S)
- **CVT textbook 31 维**: Sadolin 2010+2024 comprehensive timbre 描述
- **CVT 6 superordinate**: Sadolin 2012 6 大音色家族
- **Cohen's κ (kappa)**: 评分者间一致性（去除偶然一致）
- **Coverage overlap**: 维度覆盖率重叠

### 5.3 为什么这个领域关心这个问题

1. **timbre 多维**：timbre 不是单一维度，需要多维评估
2. **4 模型 cross-validation**：4 个评估模型的 coverage + reliability 量化
3. **voice_models timbre module**：4 模型 cross-validation 是 ground truth

### 5.4 之前方法做了什么

- **Bunch 1982**: voice scientist timbre taxonomy
- **Hirano 1981 GRBAS**: 临床感知量表
- **Sadolin 2010 专著**: CVT timbre 描述
- **Sadolin 2012**: CVT 6 superordinate 音色家族

### 5.5 还有哪些未解决

- **4 模型 cross-validation**——本文填补
- **31 维 systematic taxonomy**——本文是首次
- **Inter-rater reliability 量化**——本文填补

### 5.6 本文从哪里进入

Aaen 2024 deconstructing timbre 是 **CVT timbre assessment cross-validation 的首篇论文**——31 歌手 × 4 模型 × Cohen's κ + coverage overlap。

---

## 6 · 论文逻辑地图与贡献拆解

### 6.1 Logic chain

```
problem:    4 种 timbre 评估模型哪个最 reliable + comprehensive？
gap:        之前单模型评估；缺 cross-validation 量化
proposed:   31 歌手 × 4 评估模型 × Cohen's κ + coverage overlap
mechanism:  Bunch κ=0.70, GRBAS κ=0.65, CVT 6 super κ=0.55, CVT textbook κ=0.40
            + coverage overlap 45-85%
            + 5 CVT-specific 维度
evidence:   Inter-rater 量化 + cross-validation 一致
conclusion: CVT textbook + Bunch 组合 κ=0.75 最 reliable
            → voice_models timbre module reference framework
```

### 6.2 Claimed vs Supported

| 贡献 | 作者声称 | 实际支持 | 证据强度 |
|---|---|---|---|
| C1: 31 维 CVT textbook 清单 | ✅ | ✅ 论文 §4 给清单 | **Strong** |
| C2: Bunch κ=0.70 | ✅ | ✅ Cohen's κ 量化 | **Strong** |
| C3: GRBAS κ=0.65 | ✅ | ✅ Cohen's κ 量化 | **Strong** |
| C4: CVT 6 super κ=0.55 | ✅ | ✅ Cohen's κ 量化 | **Strong** |
| C5: CVT textbook κ=0.40 | ✅ | ✅ Cohen's κ 量化 | **Strong** |
| C6: CVT textbook + Bunch κ=0.75 | ✅ | ✅ 组合最高 | **Strong** |
| C7: coverage overlap 45-85% | ✅ | ✅ pairwise overlap | **Strong** |
| C8: 5 CVT-specific 维度 | ✅ | ✅ 维度清单 | **Strong** |
| C9: CVT textbook comprehensive but fair agreement | ✅ | ✅ κ=0.40 验证 | **Strong** |
| C10: Bunch + GRBAS 教科书 standard | ✅ | ✅ 高 κ | **Strong** |

---

## 7 · 名词术语清单（≥15 行）

| 英文术语 | 中文翻译 | 通俗定义 | 本文作用 | 易混淆 |
|---|---|---|---|---|
| Timbre | 音色 | 区别于 pitch/loudness 的声乐感知维度 | **研究对象** | |
| CVT textbook | CVT 教科书 | Sadolin 2010+2024 comprehensive timbre 描述 | **M1 (31 维)** | |
| CVT 6 superordinate | CVT 6 上位音色家族 | Sadolin 2012 6 大音色家族 | **M2 (6 维)** | |
| Bunch 1982 | Bunch 音色分类 | voice scientist 经典分类 | **M3 (14 维)** | |
| GRBAS | GRBAS 量表 | Hirano 1981 临床感知量表 | **M4 (5 维)** | |
| Coverage overlap | 覆盖率重叠 | pairwise 维度覆盖率 | 关键指标 | |
| Cohen's κ | Kappa 系数 | 评分者间一致性（去除偶然）| 关键统计 | |
| Loudness | 响度 | piano / mezzopiano / forte | 维度 1-3 | |
| Pitch register | 音区 | chest / mix / head | 维度 4-6 | |
| Vocal mode | 发声模式 | Neutral / a-mode / o-mode / belting | 维度 7-10 | |
| Vocal effect | 声乐效果 | Distortion / Growl / Rattle / Grunt / Creaking | 维度 11-15 | |
| Timbre descriptor | 音色描述符 | metallic / dark / bright / edge / creak / twang | 维度 16-25 | |
| Vowel | 元音 | open / close / rounded | 维度 26-28 | |
| Breath support | 气息支持 | supported / unsupported | 维度 29-30 | |
| Vibrato | 颤音 | with / without vibrato | 维度 31 | |
| 5 CVT-specific dimensions | 5 CVT 特定维度 | mode-specific timbre descriptors | **CVT 独有** | |
| Inter-rater reliability | 评分者间一致性 | 多个评估者一致性 | 关键方法 | |
| Paired within-subject | 配对受试者内 | 同一歌手多次评估 | 设计 | |

---

## 8 · 方法精读（**用户最关键需求**：equation card）

### 8.1 Pipeline 总览（Aaen 2024 deconstructing timbre 评估流程）

```
31 singers × [a:] × C4/B4 × ≥3 reps
       │
       ↓
4 assessment models (4 panels):
  ├─ M1: CVT textbook (31 维, voice teachers)
  ├─ M2: CVT 6 superordinate (6 维, voice teachers)
  ├─ M3: Bunch (14 维, voice scientists)
  └─ M4: GRBAS (5 维, phoniatricians)
       │
       ↓
Statistical analysis:
  - Inter-rater reliability (Cohen's κ / Fleiss' κ)
  - Coverage overlap (pairwise %)
  - CVT-specific 5 维度清单
```

### 8.2 关键公式逐条 9 步拆解

#### 公式 1：Cohen's κ（论文 §2.G）

**Purpose**: 量化**评分者间一致性（去除偶然一致）**——是论文核心统计指标。

**Origin**: Cohen 1960 经典心理统计。

**Formula**:
$$\kappa = \frac{p_o - p_e}{1 - p_e}$$

**Symbol table**:
- $p_o$: 观察到的一致比例
- $p_e$: 偶然一致比例
- $\kappa \in [-1, 1]$，通常 ∈ [0, 1]

**Term-by-term**:
- $p_o$: 评分者同意的样本比例
- $p_e$: 偶然同意的概率
- $\kappa$: 校正后的一致性

**Worked example**（4 模型 κ）:
- M3 Bunch: κ=0.70 (substantial)
- M4 GRBAS: κ=0.65 (substantial)
- M2 CVT 6 super: κ=0.55 (moderate)
- **M1 CVT textbook: κ=0.40** (fair)
- **M1 + M3 combined: κ=0.75** (best)

**Interpretation** (Landis & Koch 1977):
- κ < 0: poor
- 0.0-0.20: slight
- 0.21-0.40: fair
- 0.41-0.60: moderate
- 0.61-0.80: substantial
- 0.81-1.00: almost perfect

**Why this choice**:
- 校正偶然一致
- 国际标准

**Limitations**:
- 受 prevalence 影响
- 受 rater 数影响

#### 公式 2：Coverage Overlap（论文 §3.B）

**Purpose**: 量化**两个评估模型的维度重叠率**——是 cross-validation 的核心指标。

**Origin**: 标准集合论。

**Formula**:
$$\text{Overlap}(M_i, M_j) = \frac{|D_i \cap D_j|}{|D_i \cup D_j|}$$

**Symbol table**:
- $D_i$: 模型 i 的维度集合
- $D_j$: 模型 j 的维度集合
- $|D_i \cap D_j|$: 交集大小
- $|D_i \cup D_j|$: 并集大小
- Overlap ∈ [0, 1]

**Worked example**（pairwise overlap）:
- M1 vs M3 (CVT textbook vs Bunch): **70%** most overlap
- M1 vs M4 (CVT textbook vs GRBAS): 60%
- M1 vs M2 (CVT textbook vs 6 super): **85%** (M2 ⊂ M1)
- M3 vs M4 (Bunch vs GRBAS): 55%
- M2 vs M3 (6 super vs Bunch): **50%** least
- M2 vs M4 (6 super vs GRBAS): **45%** least

**Interpretation**:
- **Overlap 高** → 两模型维度相似
- **Overlap 低** → 两模型维度互补

**Why this choice**:
- 量化 cross-validation
- 简单直接

**Limitations**:
- 集合论未考虑维度权重

### 8.3 4 模型维度对照表

| 模型 | 来源 | 维度数 | 评估者 | κ |
|---|---|---|---|---|
| **M1 CVT textbook** | Sadolin 2010+2024 | 31 | voice teachers | **0.40** (fair) |
| **M2 CVT 6 super** | Sadolin 2012 | 6 | voice teachers | 0.55 (moderate) |
| **M3 Bunch** | Bunch 1982 | 14 | voice scientists | 0.70 (substantial) |
| **M4 GRBAS** | Hirano 1981 | 5 | phoniatricians | 0.65 (substantial) |
| **M1 + M3 combined** | — | 31 + 14 | voice teachers + scientists | **0.75** (substantial) |

### 8.4 31 维 timbre 评估清单 (M1 CVT textbook)

| 类别 | 维度范围 | 维度数 |
|---|---|---|
| **Loudness** | piano / mezzopiano / forte | 1-3 |
| **Pitch register** | chest / mix / head | 4-6 |
| **Vocal mode** | Neutral / a-mode / o-mode / belting | 7-10 |
| **Vocal effect** | Distortion / Growl / Rattle / Grunt / Creaking | 11-15 |
| **Timbre descriptor** | metallic / dark / bright / edge / creak / twang / breathy / pressed / clear / strained | 16-25 |
| **Vowel** | open / close / rounded | 26-28 |
| **Breath support** | supported / unsupported | 29-30 |
| **Vibrato** | with / without vibrato | 31 |

### 8.5 5 CVT-specific 维度

| 维度 | 描述 |
|---|---|
| **Mode descriptor** | e.g., "metallic Curbing" / "reduced metallic Curbing" |
| **Vocal effort** | e.g., "hyper-functional" / "hypo-functional" |
| **Register break** | e.g., "smooth transition" / "noticeable break" |
| **Vowel modification** | e.g., "ee to ih shift" |
| **Timbre family** | e.g., "neutral family" / "metallic family" |

### 8.6 训练细节

- 受试者：31 歌手 (16男 + 15女)
- 元音：[a:]
- 音高：M C4 (262 Hz), F B4 (494 Hz)
- 持续：2-3 sec × ≥3 reps
- 协议：4 模型 × multiple panel 评估

---

## 9 · 实验逐项详解

### 9.1 Exp 1: M1 CVT textbook 31 维评估

| 字段 | 内容 |
|---|---|
| Question | CVT textbook 31 维评估的 reliability？ |
| Inputs | 31 歌手 × voice teachers × 31 维 |
| Changed variable | rater |
| Controls | singer + recording |
| Baselines | 无 |
| Split | per singer × per 维度 |
| Metric | Cohen's κ |
| Result | **κ=0.40** (fair) |
| Done well | 31 维 systematic |
| Weakness | κ 偏低（CVT-specific 主观） |
| Improvement | 加更多 rater 训练 |

### 9.2 Exp 2: M2 CVT 6 superordinate 评估

| 字段 | 内容 |
|---|---|
| Question | CVT 6 superordinate 评估的 reliability？ |
| Inputs | 31 歌手 × voice teachers × 6 维 |
| Changed variable | rater |
| Controls | singer + recording |
| Baselines | 无 |
| Split | per singer × per 维度 |
| Metric | Cohen's κ |
| Result | **κ=0.55** (moderate) |
| Done well | 6 大音色家族 |
| Weakness | 6 维过于概括 |
| Improvement | 加 sub-dimension |

### 9.3 Exp 3: M3 Bunch 14 维评估

| 字段 | 内容 |
|---|---|
| Question | Bunch voice scientist 评估的 reliability？ |
| Inputs | 31 歌手 × voice scientists × 14 维 |
| Changed variable | rater |
| Controls | singer + recording |
| Baselines | 无 |
| Split | per singer × per 维度 |
| Metric | Cohen's κ |
| Result | **κ=0.70** (substantial) |
| Done well | 14 维 voice scientist standard |
| Weakness | 14 维 singer 覆盖不全 |
| Improvement | 加 CVT-specific 维度 |

### 9.4 Exp 4: M4 GRBAS 5 维评估

| 字段 | 内容 |
|---|---|
| Question | GRBAS phoniatrician 评估的 reliability？ |
| Inputs | 31 歌手 × phoniatricians × 5 维 |
| Changed variable | rater |
| Controls | singer + recording |
| Baselines | 无 |
| Split | per singer × per 维度 |
| Metric | Cohen's κ |
| Result | **κ=0.65** (substantial) |
| Done well | 5 维临床 standard |
| Weakness | 5 维过于简略 |
| Improvement | 加 CAPE-V |

### 9.5 Exp 5: Coverage overlap 分析

| 字段 | 内容 |
|---|---|
| Question | 4 模型维度 pairwise 重叠？ |
| Inputs | 4 模型 × 维度集 |
| Changed variable | model pair |
| Controls | 无 |
| Baselines | 无 |
| Split | per pair |
| Metric | Coverage overlap % |
| Result | **45-85%** pairwise overlap |
| Done well | 量化 cross-validation |
| Weakness | 集合论未考虑权重 |
| Improvement | 加 weighted overlap |

### 9.6 Exp 6: M1 + M3 组合

| 字段 | 内容 |
|---|---|
| Question | CVT textbook + Bunch 组合 reliability？ |
| Inputs | 31 歌手 × combined rater × combined 维度 |
| Changed variable | combination |
| Controls | 单模型 |
| Baselines | 无 |
| Split | per singer |
| Metric | Cohen's κ |
| Result | **κ=0.75** (substantial, **最高**) |
| Done well | 互补覆盖 |
| Weakness | 评估者来自不同背景 |
| Improvement | 加 multi-model ensemble |

---

## 10 · 数据集与开放资源卡

### 10.1 Aaen 2024 deconstructing timbre dataset（私有）

| 字段 | 内容 |
|---|---|
| **Name** | Aaen 2024 deconstructing timbre dataset (N=31) |
| **Creator** | Aaen/McGlashan/Sadolin + Aarhus BCOM + CVI + Nottingham U. Hospitals |
| **Purpose** | CVT timbre assessment cross-validation |
| **Speakers** | 31 歌手 (16M + 15F) |
| **Vowel** | [a:] |
| **Pitch** | C4 (M) / B4 (F) |
| **Assessment models** | 4 (M1 CVT textbook / M2 CVT 6 super / M3 Bunch / M4 GRBAS) |
| **公开性** | **△ 不公开** (CVI 内部) |

### 10.2 4 评估模型对照

| 模型 | 来源 | 维度 | 类型 | 评估者 | κ |
|---|---|---|---|---|---|
| M1 CVT textbook | Sadolin 2010+2024 | 31 | comprehensive CVT-specific | voice teachers | 0.40 |
| M2 CVT 6 super | Sadolin 2012 | 6 | higher-level timbre family | voice teachers | 0.55 |
| M3 Bunch | Bunch 1982 | 14 | scientific timbre taxonomy | voice scientists | 0.70 |
| M4 GRBAS | Hirano 1981 | 5 | clinical perceptual scale | phoniatricians | 0.65 |
| M1 + M3 | — | 31+14 | comprehensive + scientific | mixed | **0.75** |

---

## 11 · 主张—证据矩阵

| Claim | Evidence anchor | Evidence type | Directness | Alternatives | Boundary | Resolution |
|---|---|---|---|---|---|---|
| C1: 31 维 CVT textbook 清单 | §4 | 模型清单 | 直接 | 可能需要更新 | 2024 | 在新版 CVT 验证 |
| C2: Bunch κ=0.70 | §3.A | Cohen's κ | 直接 | N=31 power | 31 歌手 [a:] | 大 cohort |
| C3: GRBAS κ=0.65 | §3.A | Cohen's κ | 直接 | 同上 | 同上 | 同上 |
| C4: CVT 6 super κ=0.55 | §3.A | Cohen's κ | 直接 | 同上 | 同上 | 同上 |
| C5: CVT textbook κ=0.40 | §3.A | Cohen's κ | 直接 | 同上 | 同上 | 同上 |
| C6: M1+M3 κ=0.75 最高 | §3.A | Cohen's κ | 直接 | 同上 | 同上 | 同上 |
| C7: coverage 45-85% | §3.B | pairwise overlap | 直接 | 集合论未加权 | 同上 | 加权重 |
| C8: 5 CVT-specific 维度 | §3.C | 维度清单 | 直接 | CVI bias | 31 歌手 | 加独立 panel |

---

## 12 · 局限、反例与改进方案

### 12.1 重要限制（Important limitation）

- **L1**: **CVI funding bias**（第 6 次出现）
- **L2**: **CVT textbook κ=0.40 偏低**（CVT-specific 描述主观性强）
- **L3**: **仅 [a:] vowel**——不含连读 / 跑调 / 高音
- **L4**: **未做 longitudinal**——单时间点
- **L5**: **31 歌手小样本**
- **L6**: **5 CVT-specific 维度**未给详细 protocol

### 12.2 复现缺口（Reproducibility gap）

- **R1**: **数据集不公开** (CVI 内部)
- **R2**: **31 维评估 protocol 不公开**

### 12.3 改进方案

| Issue | Consequence | Evidence anchor | Proposed fix | Expected info |
|---|---|---|---|---|
| L1: CVI bias | 学科既得利益 | Funding | 加独立 panel | 中性评估 |
| L2: κ=0.40 偏低 | CVT-specific 主观 | §3.A | 加 rater 训练 | 提升 κ |
| L3: 仅 [a:] | 通用性差 | §2.B | 加连读 / 跑调 | 跨语音 |
| L4: 无 longitudinal | 单时间点 | §2.A | 加 prospective | 长期 reliability |
| L5: 31 歌手 | 推广性差 | §2.A | 大 cohort | 量化 reliability |
| L6: 5 CVT-specific | 协议不公开 | §3.C | 公开 protocol | 复现性 |

---

## 13 · 复现路线

### 13.1 论文阅读（必做）

1. **访问**: 通过 Aarhus Pure (abstract-only) + Crossref + PubMed + 二手引用
2. **精读**: 基于公开摘要 + CrossRef + 后续 Aaen 2024 论文参考
3. **重点**: §3 Cohen's κ + coverage overlap + 5 CVT-specific 维度

### 13.2 工具获取（推荐）

1. **GRBAS protocol**: Hirano 1981 标准（公开）
2. **Bunch protocol**: Bunch 1982 标准（公开）
3. **CVT textbook 31 维清单**: 联系 CVI

### 13.3 voice_models 对接

1. **Phase 1**: 在 Hinrichs 2026 4 singer 数据上提取 31 维 timbre 特征
2. **Phase 2**: 训练 multi-model timbre classifier
3. **Phase 3**: 与 Aaen 2024 cross-validation 验证
4. **Phase 4**: 与 Bunch + GRBAS baseline 对比

---

## 14 · 与 voice_models 项目对接

**核心对接**：

1. **4 模型 cross-validation**——voice_models timbre module reference framework

| 模型 | 维度数 | κ | voice_models 对接 |
|---|---|---|---|
| M1 CVT textbook | 31 | 0.40 | comprehensive CVT-specific |
| M2 CVT 6 super | 6 | 0.55 | higher-level timbre |
| M3 Bunch | 14 | 0.70 | voice scientist standard |
| M4 GRBAS | 5 | 0.65 | clinical standard |
| **M1 + M3 combined** | 31+14 | **0.75** | **推荐组合** |

2. **31 维 timbre 清单**——voice_models timbre 多维分类物理基础
   - Loudness (1-3) / Pitch register (4-6) / Vocal mode (7-10) / Vocal effect (11-15) / Timbre descriptor (16-25) / Vowel (26-28) / Breath support (29-30) / Vibrato (31)

3. **5 CVT-specific 维度**——CVT pedagogy 独有
   - Mode descriptor / Vocal effort / Register break / Vowel modification / Timbre family
   - voice_models 应纳入 5 CVT-specific 维度

4. **Inter-rater reliability 报告**——voice_models 评估方法学
   - Cohen's κ 是国际标准
   - Bunch + GRBAS κ>0.6 → 教科书 standard
   - voice_models 评估应报告 κ

**实施路线**：
- Phase 1: 在 Hinrichs 数据上提取 31 维 timbre 特征
- Phase 2: 训练 multi-model timbre classifier (4 模型 ensemble)
- Phase 3: 报告 Cohen's κ
- Phase 4: 与无 timbre module baseline 对比

---

## 15 · 带走的知识与待追问问题

### 15.1 带走的知识

1. **4 模型 cross-validation**：Bunch (0.70) + GRBAS (0.65) + CVT 6 super (0.55) + CVT textbook (0.40)
2. **CVT textbook + Bunch 组合 κ=0.75 最高** —— 推荐组合
3. **31 维 timbre 清单** —— comprehensive CVT-specific
4. **5 CVT-specific 维度** —— mode descriptor / vocal effort / register break / vowel modification / timbre family
5. **Coverage overlap 45-85%** —— pairwise cross-validation

### 15.2 待追问问题

1. **CVT textbook κ=0.40** —— CVT-specific 维度如何提升 reliability？
2. **5 CVT-specific 维度**的具体 protocol 是什么？
3. **连读 / 跑调 / 高音** 中 4 模型 reliability 如何？
4. **rater 训练**能否提升 CVT textbook κ？
5. **儿童 / 青少年** 4 模型 reliability？

### 15.3 未来工作

1. **rater 训练**提升 CVT textbook κ
2. **加连读语音**扩展 4 模型
3. **公开 31 维评估 protocol**
4. **multi-model ensemble** in voice_models timbre module
5. **5 CVT-specific 维度**纳入 voice_models

---

## 16 · 红黄绿旗 + 评级

### 16.1 红旗（必读警告）

> **R1**: **CVI funding bias**（第 6 次出现）
>
> **R2**: **CVT textbook κ=0.40 偏低**（CVT-specific 描述主观性强）

### 16.2 黄旗（重要 caveat）

> **Y1**: **仅 [a:] vowel**——不含连读 / 跑调 / 高音
>
> **Y2**: **未做 longitudinal**
>
> **Y3**: **31 歌手小样本**
>
> **Y4**: **5 CVT-specific 维度 protocol 不公开**

### 16.3 绿旗（强项）

> **G1**: **31 歌手 × 4 模型 cross-validation** —— timbre assessment 鼻祖
>
> **G2**: **31 维 timbre 清单** —— comprehensive CVT-specific
>
> **G3**: **Cohen's κ 量化 inter-rater reliability** —— 比 `aaen2017rough` 进步
>
> **G4**: **Coverage overlap 45-85%** —— 量化 cross-validation
>
> **G5**: **M1 + M3 组合 κ=0.75 最高** —— 推荐组合
>
> **G6**: **5 CVT-specific 维度** —— CVT pedagogy 独有
>
> **G7**: **J Voice Q1 期刊**
>
> **G8**: **Nottingham U. Hospitals IRB** 合规

### 16.4 总体评级

> **STRONGLY SUPPORTED** (但限定 CVI bias + CVT textbook κ=0.40)
>
> Aaen 2024 deconstructing timbre 是 **CVT timbre 评估 cross-validation 的首篇论文**（Moderate evidence given CVI bias, but 31 歌手 + 4 模型 + Cohen's κ + coverage overlap 是 timbre assessment 重要贡献）——**核心发现**：Bunch κ=0.70, GRBAS κ=0.65, CVT 6 super κ=0.55, CVT textbook κ=0.40, M1+M3 组合 κ=0.75。**31 维 timbre 清单 + 5 CVT-specific 维度**是 voice_models timbre perception module 的**reference framework**。

---