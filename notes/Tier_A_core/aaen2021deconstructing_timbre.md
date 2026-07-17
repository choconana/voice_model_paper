# Aaen, McGlashan, Christoph & Sadolin (2021/2024) — *Deconstructing Timbre into 5 Physiological Parameters*

> Bibkey: `aaen2021deconstructing_timbre`  
> Type: Tier-A core  ·  Status: ✅ NOTE COMPLETE  ·  Last updated: 2026-07-09

---

## 0. Meta-info & Source

| Field | Value |
|---|---|
| **Authors** | Mathias Aaen¹, Julian McGlashan², Noor Christoph³, Cathrine Sadolin⁴ |
| **Affiliations (at submission)** | ¹ Nottingham Univ. Hospitals (UK), ² Amsterdam (NL), ³ Complete Vocal Institute, Copenhagen (DK) |
| **Title** | *Deconstructing Timbre into 5 Physiological Parameters: Vocal Mode, Amount of Metal, Degree of Density, Size of Larynx, and Sound Coloring* |
| **Journal** | Journal of Voice, Vol. 38(3), pp. 798.e21–798.e37 |
| **Online first** | 2021-12-02 (DOI assigned) |
| **Print issue** | **2024-05** (卷 38 第 3 期) — 注意：综述里写的 `aaen2021` 是 online-first 习惯，正式出版年份是 **2024** |
| **DOI** | `10.1016/j.jvoice.2021.11.013` (OpenAlex `W4200150938`) |
| **OpenAlex** | https://openalex.org/W4200150938 |
| **OA status** | **Closed** (Elsevier paywall) |
| **PDF mirrors tried** | ScienceDirect pdfft ✗ HTML, Scribd ✓ (HTML dump), ORCID ✓, pubmed ✓ (abstract only) |
| **Working text source** | Scribd HTML dump（17 页全文）+ Academia.edu abstract + ORCID 元数据 |
| **Key Words** | Timbre · Sound color · Source and filter · Laryngostroboscopy · Complete Vocal Technique · CVT |

> ⚠ **注**：此文是 Aaen 系列的"集大成理论文"（继 Curbing、Overdrive+Edge、Laryngeal Tilt、Air Added 之后），把音色从一个模糊感知词拆成 5 个**生理可观测维度**，给整个 voice_models 工程化 CVT 分类系统提供了**目标空间定义**。

---

## 1. Core Contribution (TL;DR)

> **音色（timbre）不是单一物理维度，而是 5 个生理参数的乘积**：① vocal mode ② amount of metal ③ degree of density ④ sound coloring ⑤ natural size of larynx & vocal tract。本研究用**喉镜 + EGG** 在 21 位 CVT 专业歌手身上，对**31 个喉部姿态**进行 0–4 半步打分，验证：同一 mode 内可通过**互相独立的喉部姿态**变暗/变亮，**而非必须切换 mode**；变暗/变亮能力受限于该 mode 所需的 supraglottic narrowing 程度（Edge < Overdrive < Curbing < Neutral ≈ Falsetto）。

**对 voice_models 的价值**：
- 把"测音色"从 1 维分类变成 **5 维回归/多标签**问题
- 提供 **31 维喉姿态**的生理学 ground-truth（可作为手工特征设计参考）
- 量化"金属度"和"密度"为 [0%, 100%] 连续值（不是 binary） → 适合 regression head

---

## 2. Background — 为什么 timbre 这么难定义

### 2.1 经典音色定义失败

ANSI S1.1-1994 把音色定义为"使两个同音高同音量的声音被判为不同的属性"——这只是排除法定义，把任何非 pitch/loudness 的特征都装进去，成为 **"multidimensional waste-basket"**（McAdams & Bregman 1979）。

### 2.2 教学法 vs 科学的脱节

- **教学法传统**：把音色与"共鸣（vocal tract 调整）"等价 → 忽略了 source（声门振动模式）的作用
- **科学现实**：近年研究 (Erickson 2008/2016, Sadolin) 表明 source 和 filter **必须同时作用**才能解释音色

### 2.3 CVT 的解题思路

CVT 在 30 多年的教学实践中，把 mode 与 sound color **当作独立可调的 2 个参数**——本文首次用科学方法实证这一教学直觉。

---

## 3. Methods — 31 维喉姿态评分表

### 3.1 被试

- 21 位 CVT 专业歌手（最终 17 人：9 女 8 男），中位年龄 45 (28–64)，CVT 训练经验 14.8 年
- 国籍：丹麦 17 / 挪威 1 / 荷兰 1 / 瑞士 1 / 冰岛 1
- 风格：classical 3 / pop 7 / rock 5 / gospel 2 / country 1 / Bulgarian folk 1 / jazz 1 / musical theatre 1
- VHI 平均 6.1（健康）

### 3.2 实验任务

每位歌手在 **C4（男）/B4（女）** 持续 10–15 秒一个**开中元音 /ɛ/**（Overdrive, Edge, Neutral）或**闭中元音 /ʊ/**（Curbing），在每个 mode 内从 mid color → light → dark 三个 color 走一遍。**不变 pitch、不变 loudness**。

### 3.3 数据采集

- **Part 1（用于本文分析）**：Olympus ENF-VH 软管鼻内镜 + Laryngograph EGG + DPA 4007 全向麦克风（25 cm 距离）
- **Part 2**：仅录音 + EGG（声学验证用）

### 3.4 31 维喉姿态表（Level 1–4）

作者把喉部分成 6 个 level（沿用 McGlashan 2017 的图 1），本文只评估 **level 1–4**（声带、室带、杓/楔/会厌/杓会厌襞、梨状窝/后咽壁/喉咽整体）。每个 gesture 0–4 半步打分（共 8 级），例：

| Level | Gesture # | 内容 | 0 | 4 |
|---|---|---|---|---|
| 1 | LG1 | Vocal Processes 旋转 | 向外旋转最大 | 向内旋转最大 |
| 2 | LG6 | 室带内移 (medialisation) | 完全退缩，暴露 TA | 室带完全覆盖声带 |
| 2 | LG8 | 室带活动形态 | 完全伸展 | 矩形闭合无 gap |
| 3 | LG12 | 杓-会厌前-后向狭窄 | 杓后拉、petiole 前倾、大开 | 完全无间隙 |
| 3 | LG14 | 喉入口形状 | 大三角形 | 小三角形 |
| 4 | LG20 | 梨状窝狭窄 | 大开 | 无可见间隙 |
| 4 | LG21 | 喉高度 | 最低 | 最高 |
| 4 | LG22 | 甲状软骨 tilt | 后倾最大 | 前倾最大 |
| 4 | LG25 | 甲舌膜间隙 | 最大 | 完全闭合 |
| 4 | LG28 | 会厌谷开合 | 全开 | 全闭 |
| 4 | LG31 | 茎咽/腭咽肌 U/V 间距 | 大开口 U/V | 完全闭合 |

（完整 31 项见原文 Table 1）

### 3.5 评分流程

- 两位作者（JM + MA）独立盲评 stroboscopy 静帧
- 强制共识 (forced consensus) → 联合最终分
- EGG 波形一致性 (LG1–5) 作为**模式保真度客观校验**
- 评估者间信度：男 r=0.70, 女 r=0.93（P=0.00）

### 3.6 统计

- SPSS MANOVA（mode × sound color）
- post-hoc Bonferroni
- partial eta squared（p.e.s.）作 effect size：小 <0.01, 中 0.01–0.06, 大 >0.14
- 在男女内部分别分析（控制音高差）

---

## 4. Results — 关键发现（按 gender 分别报告）

### 4.1 三种"模式"出现

#### 模式 ①：金属-非金属分组（Progressive Supraglottic Narrowing）

对男女样本，在 level 2 & level 3（声门/上喉结构）上均出现 **Falsetto ≈ Neutral < Curbing < Overdrive < Edge** 的递进狭窄序列（EM means 递增）。

涉及 gestures：LG7, LG8, LG11, LG12 (男也含 LG20) → 都是**金属度代理变量**。

#### 模式 ②："Flatliner"（纯音色变量，与 mode 无关）

LG21（喉高度）、LG19（后咽壁 V 形）、LG24（腭咽肌外侧壁隆起）在**所有 mode 上几乎不变**，但**三个 color 条件差异显著**：

- 男 LG21 p.e.s.=0.83（**最高 effect size 之一**）：dark <1, mid=2, light >3
- 女 LG21 p.e.s.=0.49：dark <2, mid >2（除 Neutral）, light >3

→ **喉高度 = sound coloring 的核心代理**（dark=降喉, light=升喉）。

#### 模式 ③：性别差异（male hypopharynx, female larynx）

- 男：color 调整集中在 **level 4（喉咽）**
- 女：color 调整**同时**动用 level 2（声门） + level 3（上喉） + level 4 → 尤其**室带内移 + 喉高度**

### 4.2 各 Mode 内"color 自由度"

| Mode | 男 color 自由度 | 女 color 自由度 |
|---|---|---|
| Neutral | 大 | 大 |
| Falsetto | 大 | 大 |
| Curbing | 大 | 中（尤其受限于室带） |
| Overdrive | 中 | 中-小 |
| **Edge** | **最小**（supraglottic 已极度狭窄） | **最小** |

**关键洞察**："越金属 → 越不可染色"。Edge 因为 supraglottic 已极度狭窄，dark/light 调整余地几乎消失。

### 4.3 古典唱法 vs 流行/摇滚

- 古典歌手（仅 3 人样本不足以统计）能**比非古典更降喉**（更暗 color）
- 女性古典歌手：仅能在 **Neutral & Falsetto** 呈现古典音色；金属 mode 不能暗到满足西歌要求
- 男性古典歌手：能在金属 mode 上做出"operatic 声音"

---

## 5. Results (cont.) — Timbre 的 5 参数化分解

基于上述结果，作者正式提出 **timbre = f(mode, metal, density, coloring, larynx size)**：

| 参数 | 取值 | 物理起源 | 历史文献 |
|---|---|---|---|
| ① **Vocal mode** | Neutral / Curbing / Overdrive / Edge | 声带振动模式 + 整体喉设置 | Aaen 2017, 2018, 2019 |
| ② **Amount of metal** | 0%–100% 连续 | 上喉 supraglottic 渐进狭窄 | Aaen 2017, McGlashan 2017 |
| ③ **Degree of density** | 0%–100% 连续 | 甲状软骨 tilt 程度 → 同音高声带长度 | Aaen 2018 (tilt), Aaen 2019 (air added) |
| ④ **Sound coloring** | Darkest ↔ Lightest 连续 | 喉高度、甲舌膜、梨状窝、腭咽肌、会厌谷、室带内移、U/V 间距、上喉漏斗深度 | 本文 + Sundberg 2017 |
| ⑤ **Natural size of larynx & vocal tract** | 解剖学常数（per-singer） | 生理极限 | 本文 |

**关键论断**：这 5 个参数是**相互独立可调**的（至少部分），但调整自由度受 mode 选择制约（mode 越金属，coloring 余地越小）。

---

## 6. Pedagogical Implications（教学启示 — 对 voice_models 间接有用）

- 教师需要听 5 个独立参数而非"一个音色"——这是 CVT 30 年教学实践的科学化
- 同一歌手不同 mode 间音色变化 > 不同歌手同 mode 间音色变化 → **mode 标签是 first-class feature**
- 教学框架已存在（CVI 自 1991 年起），可直接作为 voice_models 的**标签生成协议**

---

## 7. Reproducibility & Limitations

### 7.1 优势

- 17 人多人样本 × 21 人初始（CVT 权威教学法）
- 4 mode × 3 color × 31 gesture 完整设计
- 评估者信度高（女 r=0.93）
- EGG 波形一致性作客观校验（避免纯听感知偏倚）

### 7.2 局限

| 限制 | 影响 |
|---|---|
| **单音高、单元音** | 不能外推到 pitch range / 不同 vowel |
| 只看 larynx（level 1–4） | 忽略 soft palate、舌、唇、鼻腔（level 5–6）——这些 CVT 也归为 "coloring" |
| 未关联声学/EGG 数据（只 level 1） | 本文无法回答"这些喉姿态差对应什么声学特征" |
| 评估者非盲（作者本人） | 部分主观偏倚；外部盲评待补 |
| 古典歌手样本太少（3） | "古典唱法需更宽咽腔"的结论只能定性 |
| 排除 omega-shaped epiglottis 歌手 | 偏倚（人种相关） |

### 7.3 Open Issues

1. **5 参数独立性**：MANOVA 无交互 → 支持独立，但 gesture 集有 overlap（金属和 coloring 共享 LG6/LG8/LG11/LG12）→ 真实独立性是"部分独立"
2. **跨 pitch 泛化**：女性高音下 coloring 自由度下降——是否所有 female pop 在高音区只能唱 Neutral/Falsetto？
3. **与声学的对应**：每个 LG 应映射到哪些声学特征？（HNR、CPP、SPL、α-ratios？）→ **待 EGG/声学 联合分析**

---

## 8. Experimental Deconstruction (P1–P6)

### P1 — 论文是否作了 baseline 比较？
✗ 没有对照组（"非 CVT 歌手"）；本研究是**描述性横切**，不是分类任务。

### P2 — 数据集是否公开？
✗ 闭源（Elsevier + CVI 限制）。但 ORCID 列出作者列表可重建数据集请求通道。

### P3 — 是否有代码 / pipeline？
✗ 无（评分手动）。

### P4 — 关键 insight 是不是过度声称？
✓ 大体保守。5 参数的"独立性"在文中被明确限定为"more or less independent"；gender 差异也被显式承认。

### P5 — 与你 voice_models 的连接点？
- 5 维 timbre 空间 = **多标签回归 / 5 head 输出**的天然结构
- 31 维 LG 评分表 = **手工特征工程的 ground-truth 表**（可对照 Sol/Hinrichs 特征，看哪几条对应）
- "越金属越不可染" = **mode-specific color classification head 必要性**

### P6 — 如果重做实验，会怎么改？
1. 加 EGG/声学同步 → 把 31 个 LG 映射到 α-ratios, HNR, SPL, F1, F2
2. 多音高扫描（C4 → C5 半音步进） → 看 coloring 自由度 vs 音高曲线
3. 引入第三方盲评 + 自动化 CVT 评估（基于 audio）
4. 加入 Sundberg 4-mode 作 cross-anchor（与 Proutskova 2013 直接可比）

---

## 9. Glossary (3-tier)

### Tier-1 — 核心术语（必懂）

| 术语 | 定义 |
|---|---|
| **Timbre** | 音色（声学术语）：使两个同音高同音量声音被判为不同的感知维度 |
| **Vocal mode (CVT)** | Neutral / Curbing / Overdrive / Edge 四类声带振动+喉配置模式 |
| **Sound coloring** | CVT 术语：喉/咽的 filter 调整，与 mode 独立可调；dark ↔ light 连续 |
| **Metal / metallic** | CVT 术语：supraglottic（声门上方结构）渐进狭窄产生的"金属声"，0–100% 连续 |
| **Density** | CVT 术语：甲状软骨 tilt 程度 → 同音高声带长度 → 听感密度，0–100% 连续 |
| **Source** | 声门振动模式（phonation） |
| **Filter** | 声道共鸣（vocal tract resonances） |
| **Supraglottic** | 声门上方：室带、杓状软骨、会厌、杓会厌襞 |

### Tier-2 — 方法术语

| 术语 | 定义 |
|---|---|
| **Laryngostroboscopy** | 喉镜频闪观测：用内镜 + 频闪光源观察声带振动周期 |
| **EGG (Electroglottography)** | 电声门图：颈部电极测量声带接触面积变化 |
| **Nasoendoscopy** | 鼻内镜：经鼻插入柔性内镜观察喉部 |
| **MANOVA** | 多变量方差分析（Multivariate Analysis of Variance） |
| **Partial eta squared (p.e.s.)** | 效应量指标：某因子解释的方差比例，>0.14 = 大效应 |
| **Forced consensus paradigm** | 评估方法：独立评分后强制共识 |
| **Wilks' lambda** | MANOVA 检验统计量，越小 → 组间差异越大 |

### Tier-3 — 解剖 / 生理

| 术语 | 定义 |
|---|---|
| **Thyroid cartilage** | 甲状软骨（喉结） |
| **Arytenoid cartilages** | 杓状软骨（声带后端附着点） |
| **Cuneiform cartilages** | 楔状软骨（杓会厌襞内的小软骨） |
| **Ventricular folds (false folds)** | 室带（假声带），位于声带上方 |
| **Aryepiglottic folds (AEF)** | 杓会厌襞（连接杓状软骨到会厌） |
| **Epiglottis** | 会厌（盖住气管的"盖子"） |
| **Piriform sinuses (fossae)** | 梨状窝（喉两侧的凹陷） |
| **Hypopharynx** | 喉咽（下咽部） |
| **Thyrohyoid membrane** | 甲舌膜（甲状软骨与舌骨间的膜） |
| **Vallecula** | 会厌谷（舌根与会厌之间的凹） |
| **Stylopharyngeus** | 茎突咽肌 |
| **Palatopharyngeus** | 腭咽肌（咽缩肌之一） |
| **Laryngeal ventricle** | 喉室（声带与室带之间的椭圆形腔） |

---

## 10. Pending Tasks & Cross-Links

### 10.1 直接相关 (Tier-A 内部)

- **`aaen2017overdrive_edge_belting.md`** — OD/Edge 的 5 维证据，本文的 mode 分类基础
- **`aaen2017curbing_metallic_inbetween.md`** — Curbing 的 LVAS/EGG 定量，本文的"reduced metallic"起源
- **`aaen2019laryngeal_tilt.md`** — Density 参数的实验证据（甲状软骨 tilt）；已精读 (J Voice 2019, N=3 exploratory, 7 零假设全 reject)；与本文 5 维框架的 **density** 参数直接对应
- **`hinrichs2026cvt_dataset.md`** — **本研究的工程化复刻**：用 SSL embedding 替代 31 维 LG 评分；Hinrichs XGBoost 6 类（Neutral/Curbing/Overdrive/Edge + 2 个大类）受本文 5 维框架直接影响
- **`sol2023cvt_xgboost.md`** — 同样 CVT 标签体系，与本文的 5 维框架共享 mode 标签但未实现 5 维 regression
- **`leppavuori2021mri_vocal_modes.md`** — MRI 给"声道大小"参数提供物理几何证据

### 10.2 间接相关 (跨方法)

- **`proutskova2013phonation_detection.md`** — Sundberg 4-mode vs CVT 4-mode 标签对照
- **`voice2mode2026.md`** — SSL 早期层 ≈ 本文的"source + filter"代理，但未拆 5 维

### 10.3 给 voice_models 的具体动作

1. **模式标签映射**：把 Sol/Hinrichs 的 CVT 4-mode 标签 + Hinrichs 大类（Vocal-in-General vs. Head/EVT/Nasal/Creak/etc.）对照本文 5 维框架
2. **5 维回归 head 试验**：在现有 XGBoost classifier 旁加 5 个 regression head（metal, density, coloring-light, coloring-dark, larynx-size proxy）
3. **跨音高扫描**：用 Hinrichs 的 `Vocalscale_C6` 协议数据，复现本文"P1: 不同音高下 coloring 自由度"研究
4. **声学–姿态映射**：用 proutskova2013 的 6 维 glottal features + Sol 的 LTAS-MFCCs，去拟合本文 31 维 LG 中可被声学代理的几个（尤其是 LG21=larynx height → F1/F2, LG12=A-P narrowing → HNR）

---

## 11. Quick Reference Card

> **3 行总结**：① 音色 = f(mode, metal, density, coloring, larynx-size) 5 维独立可调；② 同一 mode 内可用声门/咽部姿态变暗/变亮，**不必须切 mode**；③ "越金属的 mode，coloring 自由度越小"——Edge 几乎不可染色。

> **对你的 voice_models**：5 维音色框架 = 多标签回归 / 5 head 的目标空间；31 维 LG 表 = 手工特征工程的 ground-truth；与 Hinrichs/Sol 的 CVT 4-mode 分类任务**正交**，可作第二阶段拓展（"测音色而非测 mode"）。

> **Open**：本文未给声学映射；31 个 LG 中哪些能被音频估计？—— 这是 Hinrichs / Sol / voice2mode 的潜在 follow-up 工作。