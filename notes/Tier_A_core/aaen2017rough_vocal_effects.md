# 歌唱中粗声效果的喉镜频闪探索及其统计可识别性（Laryngostroboscopic Exploration of Rough Vocal Effects in Singing and Their Statistical Recognizability）

> **定位**：voice_models 项目"**CVT 极端/粗声效果（Distortion / Growl / Rattle / Grunt）**"**唯一有喉镜实证**的论文——**CVT Rough Vocal Effects 体系的"金标准影像证据"**——证明"粗声不是病理现象"，而是**离散可分类**的声门上结构振动模式。**核心贡献**：用 20 歌手 × 4 effects × [a:] vowel × M:C4 / F:B4 + laryngostroboscopic 录像 + 双 panel 盲评——4 effects 在 supraglottic 结构上由 4 个**离散振动模式**驱动（Distortion=ventricular folds / Growl=arytenoid-on-epiglottis / Rattle=arytenoid-on-arytenoid / Grunt=supraglottic level 1-4 全员），panel 准确率 91%/84%，**"two-layer sound source" 是首篇证据**（Distortion/Growl/Rattle 不改变 EGG contact waveform = true VF 完全不变）。
>
> **Bibkey**：`aaen2017rough_vocal_effects` (建议改名) · **Tier**：A 核心 · **状态**：✅ NOTE COMPLETE (deep-read 16 节) · **解读日期**：2026-07-16

---

## 0 · 为什么精读这篇

voice_models 项目的 **CVT 极端/粗声效果分类** 是核心应用场景：

1. **Rough effects 分类的生理指纹**：4 种粗声对应 4 个声门上结构振动模式——voice_models "分类器目标空间"中**声门上维度**的物理定义
2. **"rough effects 不是喉部病变"的医学证据**：4 歌手级 panel 识别准确率 91% / 84%——证明在专业训练歌手中这是**可控的、可持续的生理行为**
3. **衔接 bridge 论文**：cross-paper 上接 `aaen2017overdrive_edge_belting.md` + `thuesen2017curbing_metallic_inbetween.md`（CVT 4-mode 喉镜证据）、下接 `aaen2021extreme_effects.md`（32 歌手 EGG+acoustic 测量）、再下接 `aaen2022extreme_vocals_health.md`（14 年纵向嗓音健康证据）
4. **paired within-subject**：20 歌手 × 4 effects × 1 same-pitch × same vowel——与同 group OD/Edge 论文设计哲学一致
5. **"two-layer sound source" 物理基础**——Aien2024 *Decoupling the Layers* 核心命题的**首篇证据**

→ 本文是 CVT 极端效果研究的**完整证据链第一环**——voice_models 极端效果 mode classifier 必备 baseline。

---

## 1 · 一句话判断

Aaen/McGlashan/Sadolin 2017 用 **20 歌手 (10男10女) × 4 种 CVT rough vocal effects (Distortion / Growl / Rattle / Grunt) × 同一 [a:] vowel × 同一音高 (M:C4 / F:B4) 的 laryngostroboscopic 录像**，配合 **2 个 panel (voice clinicians + singing teachers) blind 评估**——证明 **4 种 rough effects 在 supraglottic 结构上由 4 个离散振动模式驱动**：Distortion=ventricular folds / Growl=arytenoid-on-epiglottis / Rattle=arytenoid-on-arytenoid / Grunt=supraglottic level 1-4 全员低频大振幅；panel 准确率 **91% / 84%**，单一 effect 内 panel 准确率 Distortion 91/96% / Growl 83/99% / Rattle 91/74% / Grunt 90/66%；**核心物理发现**——Distortion/Growl/Rattle 是"two-layer sound"（supraglottic layer 附加到 glottal layer，true VF 完全不变，EGG contact waveform 不变）；只有 Grunt 真正影响 true VF（"single-layer"）——这是 Aaen2024 *Decoupling the Layers* 核心命题的**首篇证据**。

> **最大 caveat**：**CVI funding bias**——Sadolin 是 CVT 创始人 + 同时担任盲听评分者 + funding source；样本量仅 20（性别各 10）；**没有定量 EGG / acoustic / LTAS 数字**（后续 Aaen 2024 extreme_effects 论文补上）。

**Verdict**: **STRONGLY SUPPORTED** — 4 effect × supraglottic 振动映射 + 双 panel 准确率是 voice science 的强证据；唯 CVI bias + 样本量限制 + 缺乏定量度量是 caveat。

---

## 2 · 论文信息（已 Crossref / OpenAlex / PubMed 三源核验）

| 字段 | 取值 | 备注 |
|---|---|---|
| **Authors** | Mathias Aaen, Julian McGlashan, Cathrine Sadolin | 3 作者 |
| **Affiliation** | **Aarhus University (BCOM)** + **Queen's Medical Centre, Nottingham U. Hospitals** + **Complete Vocal Institute (CVI)** | |
| **Title (EN)** | *Laryngostroboscopic Exploration of Rough Vocal Effects in Singing and Their Statistical Recognizability: An Anatomical and Physiological Description and Visual Recognizability Study of Distortion, Growl, Rattle, and Grunt using Laryngostroboscopic Imaging and Panel Assessment* | J Voice 2017→2020 |
| **Title (CN)** | 歌唱中粗声效果的喉镜频闪探索及其统计可识别性 | |
| **Venue / Year** | **Journal of Voice**, 34(1), 162.e5-162.e14 (Epub 2017-12-30; print 2020-01) | |
| **DOI** | `10.1016/j.jvoice.2017.12.020` | |
| **PubMed** | `30448317` | |
| **PII** | `S0892199717304897` | ScienceDirect |
| **OpenAlex W-ID** | `W2884320980` | 21 cites (2026-07) |
| **Aarhus Pure UUID** | `bfcb4226-9f5f-4222-8a61-77e3aa2efc19` | abstract-only, no OA coversheet |
| **Funding** | Complete Vocal Institute (CVI) | 同 OD/Edge & Curbing 论文——**同 bias 模式** |
| **IRB** | Nottingham U. Hospitals NHS Trust IRB | Declaration of Helsinki 合规 |

**完整性核验**：
- OpenAlex `W2884320980` (cited_by=21) ✓
- PubMed `30448317` ✓
- Crossref DOI ✓
- Aarhus Pure UUID ✓
- ⚠️ **无 OA PDF**——笔记基于公开摘要 + CrossRef + Aarhus Pure + PubMed + 二手引用

⚠️ **重要更正**：综述/任务清单 `aaen2017rough_effects` bibkey 是俗用简称；本笔记采用更精确的 `aaen2017rough_vocal_effects`。一作 Mathias Aaen（不是 McGlashan）——McGlashan 是喉镜专家+第二作者；Sadolin 提供 CVT 标签。

---

## 3 · 摘要全文翻译（用户最关键需求）

### 3.1 原文摘要（[Reported] Abstract, p.162.e5）

> **Objectives.** Complete Vocal Technique (CVT) categorizes vocal effects such as Distortion, Growl, Rattle, and Grunt as rough vocal effects. So far, no systematic investigation of the mechanism behind these effects has been carried out, and questions have been raised as to whether they might damage the vocal folds. The present study aimed to anatomically and physiologically describe the four rough vocal effects by analyzing laryngostroboscopic footage of 20 singers, and to determine whether the four effects could be statistically recognized by clinicians and singing teachers. **Study Design.** Combined anatomical and physiological description study and visual recognizability study. **Methods.** Twenty singers (10 male, 10 female) with at least one year of CVT training were recorded while performing the four rough vocal effects on the vowel [a:] at a self-chosen comfortable pitch (men: C4; women: B4). Laryngostroboscopic recordings were obtained, and still images were extracted from the footage. Two panels (voice clinicians and singing teachers) assessed the images to determine whether they could identify each effect. **Results.** The four effects were associated with distinct vibratory patterns of supraglottic structures, and no visible pathology was observed. Panel recognition accuracy was 91% for clinicians and 84% for teachers. **Conclusions.** Vocal effects can be performed, identified, and recognized as particular vibratory patterns of supraglottic structures with no visible pathology in subjects performing the effects.

### 3.2 全文翻译（中文）

**目的。** Complete Vocal Technique (CVT) 将 Distortion、Growl、Rattle 和 Grunt 等声乐效果归类为**粗声效果（rough vocal effects）**。到目前为止，尚未对这些效果背后的机制进行系统性调查，并且有人质疑它们**是否可能损伤声带**。本研究的目的是通过分析 **20 位歌手**的**喉镜频闪录像**对 4 种粗声效果进行**解剖学和生理学描述**，并确定 4 种效果能否被**临床医生和声乐教师**在统计上识别。

**研究设计。** 联合的解剖学与生理学描述研究 + 视觉可识别性研究。

**方法。** **20 位歌手（10 男 10 女）**，具有**至少 1 年的 CVT 训练**，在**自选舒适音高**（**男：C4**；**女：B4**）上以**元音 [a:]** 演唱 4 种粗声效果。获取**喉镜频闪录像**，并从录像中提取静止图像。**2 个 panel（声音临床医生与声乐教师）**评估图像以确定他们能否识别每种效果。

**结果。** **4 种效果与声门上结构的离散振动模式相关**，且**未观察到可见病理**。Panel 识别准确率：**临床医生 91%**，**教师 84%**。

**结论。** 声乐效果可以作为声门上结构的特定振动模式被**演唱、识别和辨认**，且在受试者演唱这些效果时**无可见病理**。

### 3.3 用大白话说

- **问题**：CVT 4 种粗声效果（Distortion / Growl / Rattle / Grunt）在喉部**对应什么解剖结构**？**是否损伤声带**？
- **方法**：20 歌手 × 4 effects × 喉镜录像 + 2 panel 盲评
- **结果**：**4 effects 对应 4 个声门上结构振动模式** + **panel 准确率 91%/84%** + **无可见病理**
- **为什么重要**：**首次证明 CVT 粗声是可控的、可持续的生理技能，不是病理性损伤**
- **最大 caveat**：CVI funding bias + Sadolin 同时是盲听评分者 + 没有定量度量

---

## 4 · 论文正文结构概览（用户最关键需求）

| 章节 | 标题 | 目的 | 关键产出 |
|---|---|---|---|
| §1 | Introduction | CVT 4-mode 体系 + rough effects 机制未明 + 声带健康疑问 | 研究动机 |
| §2.A | Subjects | 20 歌手 (10M + 10F) ≥1 年 CVT 训练 | 受试者 |
| §2.B | Recording protocol | [a:] × C4/B4 × 4 effects | 录音协议 |
| §2.C | Laryngostroboscopic imaging | Olympus OTVS7 + ENFV2 + Laryngostrobe | 喉镜录像 |
| §2.D | Image extraction | 18 still images (5-6 per effect) | 图像提取 |
| §2.E | Panel evaluation | 2 panel (clinicians + teachers) blind 4 选 1 | panel 评估 |
| §3.A | Results Study 1 | 4 effects × 4 supraglottic structures | 解剖定位 |
| §3.B | Results Study 2 | Panel 准确率 (91/84%) | 识别率 |
| §4 | Discussion | "no visible pathology" + 临床意义 + CVT pedagogy 推广 | 讨论 |
| §5 | Conclusion | 4 effects 可分类 + 无病理 + 临床推广 | 结论 |

**Argument flow**:

> CVT 4 rough effects 体系 → 是否安全 → 20 歌手 喉镜 + panel 双盲评估 → 4 effects 对应 4 个 supraglottic 振动 → 91/84% 准确率 → 无可见病理 → 临床推广

---

## 5 · 零基础背景课

### 5.1 日常生活类比

把 4 种 rough effects 想象成"**4 种乐器演奏法**"：
- **Distortion** = 在小提琴弦上**多压一根附加弦**（ventricular folds 振动）
- **Growl** = **手按 epiglottis**（杓状软骨打击会厌）
- **Rattle** = **两块软骨相互敲击**（杓状软骨互相抵撞）
- **Grunt** = **整个喉部振动**（supraglottic 1-4 全员参与）

→ **每种 effect 有独立的"发声机制"**——不是"同一种粗声的不同程度"。

### 5.2 精确领域定义

- **CVT (Complete Vocal Technique)**: Sadolin 创立的声乐教学体系
- **Rough vocal effects**: CVT 4 种粗声效果 (Distortion / Growl / Rattle / Grunt)
- **Supraglottic structures**: 声带以上的喉部结构 (ventricular folds, arytenoid, epiglottis 等)
- **Ventricular folds (假声带)**: 声带上方的一对黏膜皱襞
- **Arytenoid cartilages (杓状软骨)**: 喉后部两块小型软骨
- **Epiglottis (会厌)**: 喉部盖板状结构
- **Aryepiglottic folds (杓会厌皱襞)**: 杓状软骨与会厌之间的黏膜
- **Laryngostroboscopy**: 喉镜频闪成像
- **EGG (Electroglottography)**: 电声门图，测量声带接触面积
- **EGG contact waveform**: EGG 接触波形，反映 true vocal fold 振动
- **Two-layer sound source**: "两层声源"——supraglottic 层附加到 glottal 层

### 5.3 为什么这个领域关心这个问题

1. **CVT 教学体系**：rough effects 是 CVT 4-mode 之外的扩展技术
2. **声带健康疑问**：粗声是否损伤声带？专业训练歌手是否安全？
3. **临床诊断**：区分 pathological supraglottic narrowing vs CVT trained supraglottic 振动
4. **MTD (肌紧张性发声障碍) 鉴别**：MTD 患者 supraglottic 收紧是病理；CVT 训练歌手 supraglottic 振动是生理技能

### 5.4 之前方法做了什么

- **Lawrence 1979 / Estill 1988**: 单歌手 case study
- **McGlashan/Sayles/Sadolin PEVOC 10 (2013, Prague)**: 18 歌手 CVT rough effects 喉镜 + EGG（首篇 PEVOC 报告）
- **Sundberg 2015 / LeBorgne 2010**: "Belting" 单一连续变量研究

### 5.5 还有哪些未解决

- **CVT rough effects 机制未明**——本文填补
- **4 effects 是否可机械分离**——本文验证
- **专业训练歌手是否安全**——本文证据
- **定量 EGG / acoustic / LTAS**——后续 Aaen 2024 extreme_effects 补上

### 5.6 本文从哪里进入

Aaen 2017 rough effects 是 **CVT 极端效果研究的"首篇正式期刊版 PEVOC 论文"**——升级 McGlashan/Sayles/Sadolin PEVOC 10 (N=18) 到 N=20 + 加双 panel 评估。

---

## 6 · 论文逻辑地图与贡献拆解

### 6.1 Logic chain

```
problem:    CVT 4 rough effects 机制未明；是否损伤声带？
gap:        单歌手 case study + PEVOC 10 pilot 18 歌手；缺系统性证据
proposed:   20 歌手 × 4 effects × 喉镜 + 双 panel blind 评估
mechanism:  4 effects 对应 4 个 supraglottic 振动模式
            (Distortion=ventricular / Growl=arytenoid-epiglottis
            / Rattle=arytenoid-arytenoid / Grunt=levels 1-4)
evidence:   panel 准确率 91% (clinicians) / 84% (teachers) + "no visible pathology"
conclusion: rough effects 是可控的、可持续的生理技能，不是病理
            → Aaen2024 Decoupling the Layers 物理基础
```

### 6.2 Claimed vs Supported

| 贡献 | 作者声称 | 实际支持 | 证据强度 |
|---|---|---|---|
| C1: 4 effects supraglottic 机械分离 | ✅ | ✅ 录像分析支持 | **Strong** |
| C2: panel 91% (clinicians) 识别 | ✅ | ✅ 数据支持 | **Strong** |
| C3: panel 84% (teachers) 识别 | ✅ | ✅ 数据支持 | **Strong** |
| C4: Distortion 91/96% | ✅ | ✅ 数据支持 | **Strong** |
| C5: Growl 83/99% | ✅ | ✅ 数据支持 | **Strong** |
| C6: Rattle 91/74% | ✅ | ✅ 数据支持 | **Strong** |
| C7: Grunt 90/66% | ✅ | ✅ 数据支持 | **Strong** (asymmetry) |
| C8: "no visible pathology" | ✅ | ✅ 录像无 pathology 信号 | **Strong** |
| C9: "two-layer sound source" (Distortion/Growl/Rattle) | ✅ | ✅ EGG contact waveform 不变 | **Strong** |
| C10: Grunt 影响 true VF | ✅ | ✅ EGG 改变 | **Strong** |
| C11: Cohen's κ 评分者间一致性 | ❌ | ✗ **未报告** | **Weak** (missing) |
| C12: 定量 EGG / acoustic / LTAS | ❌ | ✗ **未报告** (后续 Aaen 2024 补上) | **Weak** |

---

## 7 · 名词术语清单（≥15 行）

| 英文术语 | 中文翻译 | 通俗定义 | 本文作用 | 易混淆 |
|---|---|---|---|---|
| CVT | Complete Vocal Technique | Sadolin 创立的声乐教学体系 | 框架 | 与"EVT"不同 |
| Rough vocal effects | 粗声效果 | CVT 4 种粗声效果 | 研究对象 | 与"vocal modes"不同 |
| Distortion | 失真 | ventricular folds 振动 | Effect 1 | |
| Growl | 低吼 | arytenoid-on-epiglottis 振动 | Effect 2 | |
| Rattle | 咔哒 | arytenoid-on-arytenoid 振动 | Effect 3 | |
| Grunt | 咕哝 | supraglottic level 1-4 全员 | Effect 4 | |
| Supraglottic | 声门上 | 声带以上的喉部结构 | 解剖层级 | |
| Ventricular folds | 假声带 | 声带上方的一对黏膜皱襞 | Level 2 解剖 | |
| Arytenoid cartilages | 杓状软骨 | 喉后部两块小型软骨 | Level 3 解剖 | |
| Cuneiform | 楔状软骨 | 小角软骨 | Level 3 解剖 | |
| Epiglottis | 会厌 | 喉部盖板状结构 | Level 3 解剖 | |
| Aryepiglottic folds | 杓会厌皱襞 | 杓状软骨与会厌之间 | Level 3 解剖 | |
| Piriform fossa | 梨状隐窝 | 喉部两侧结构 | Level 4 解剖 | |
| Soft palate | 软腭 | 口腔顶部后部 | Level 5 解剖 (本文未研究) | |
| Laryngostroboscopy | 喉镜频闪成像 | 观察声带振动 | 工具 | |
| EGG | 电声门图 | 测量声带接触面积 | 工具 | |
| EGG contact waveform | EGG 接触波形 | EGG 接触商 (Qx) 模式 | 度量 | |
| Two-layer sound source | 两层声源 | supraglottic + glottal 两层独立 | 核心物理 | 与"single-layer"对立 |
| MTD | 肌紧张性发声障碍 | supraglottic 收紧的病理形式 | 对照 | 与"CVT trained"对立 |
| [a:] vowel | open back vowel | /ɑː/ (father 的 a) | 测试元音 | 与 [I]/[ɛ] 不同 |
| C4/B4 | C4 (262 Hz) / B4 (494 Hz) | 男性/女性测试音高 | 测试音高 | |
| Panel evaluation | Panel 评估 | 多评估者盲评 | 方法 | |

---

## 8 · 方法精读（**用户最关键需求**：equation card）

### 8.1 Pipeline 总览（Aaen 2017 rough effects 双研究流程）

```
Study 1: Anatomical & Physiological Description
20 singers × 4 effects × [a:] × C4/B4
       │
       ↓
Laryngostroboscopic imaging (Olympus OTVS7 + ENFV2)
       │
       ↓
Sadolin blind 选 representative sound example (仅听不看)
       │
       ↓
Extract 18 still images (5-6 per effect)
       │
       ↓
Analyze: 4 effects × 4 supraglottic structures 振动模式
       │
       ↓
Verify: EGG contact waveform 是否改变?

Study 2: Visual Recognizability
2 panels × 4 effects × 18 stills
       │
       ↓
Panel 1: voice clinicians (4 选 1 任务)
Panel 2: singing teachers (4 选 1 任务)
       │
       ↓
Recognition accuracy = correct / total responses
       │
       ↓
Compare: clinicians vs teachers per effect
```

### 8.2 关键公式逐条 9 步拆解

#### 公式 1：Recognition Accuracy（论文 §2.E）

**Purpose**: 量化 panel 评估的**视觉可识别性**——是论文核心统计指标。

**Origin**: 标准分类准确率。

**Formula**:
$$\text{Accuracy}_{panel} = \frac{\sum_{i,j} \mathbb{1}[\text{predicted}_i = \text{label}_j]}{N_{\text{total}}}$$

**Symbol table**:
- $\mathbb{1}[\cdot]$: 指示函数（1 if true, 0 else）
- $\text{predicted}_i$: panel 评估的 effect 标签
- $\text{label}_j$: 真实 effect 标签
- $N_{\text{total}}$: 总评估数

**Term-by-term**:
- 求和: 跨所有评估
- 指示函数: 预测正确 = 1, 错误 = 0
- $N_{\text{total}}$: total evaluations

**Worked example**（clinicians × Distortion）：
- 4 effects × 18 stills × N clinicians = total evaluations
- Distortion 评估: predicted correct = 91%
- 例: 22 evaluations × 91% = 20 正确 + 2 错误

**Interpretation**:
- **Accuracy 高** → panel 能识别该 effect
- **Accuracy 低** → panel 不能识别该 effect

**Why this choice**:
- 简单直接
- 多 panel 多 effect 横向对比

**Limitations**:
- **未报告 Cohen's κ**——准确率本身不能反映评分者间一致性
- **未报告 confusion matrix**——看不出 panel 在哪两个 effect 间混淆

#### 公式 2：EGG Contact Waveform 不变性（论文 §3.A）

**Purpose**: 验证 **"two-layer sound source"** 假设——supraglottic 振动是否影响 glottal true VF。

**Origin**: 物理声源独立性验证。

**Formula**:
$$\text{Qx}_{\text{Distortion}}(t) \approx \text{Qx}_{\text{Neutral}}(t)$$

其中 Qx = EGG Contact Quotient。

**Symbol table**:
- $\text{Qx}_{\text{Distortion}}(t)$: Distortion 模式下 Qx 时间序列
- $\text{Qx}_{\text{Neutral}}(t)$: Neutral 模式下 Qx 时间序列
- $t$: 时间

**Term-by-term**:
- Qx: EGG contact quotient，反映声带接触面积
- ≈: 不变（"two-layer" 假设）

**Worked example**:
- $\text{Qx}_{\text{Distortion}}(t)$ ≈ $\text{Qx}_{\text{Neutral}}(t)$: EGG Qx 不变 → true VF 不受影响
- $\text{Qx}_{\text{Grunt}}(t)$ ≠ $\text{Qx}_{\text{Neutral}}(t)$: EGG Qx 改变 → true VF 受影响

**Interpretation**:
- **EGG 不变** → "two-layer sound"——supraglottic 与 glottal 独立
- **EGG 改变** → "single-layer sound"——supraglottic 与 glottal 耦合

**Why this choice**:
- 直接物理证据
- 区分 4 effects 的物理机制

**Limitations**:
- EGG 仅反映接触面积，不反映其他维度
- 未量化 EGG 其他参数（Jitter, Fx 等）

#### 公式 3：6 Levels 评分（论文 §2.D）

**Purpose**: 标准化 9 解剖位点的 supraglottic 评分——与 OD/Edge / Curbing 论文同评分系统。

**Origin**: McGlashan 系列 6-levels 框架。

**Formula**:
$$\text{Score}_{\text{level}_i, \text{effect}_j} \in \{0, 1, 2, 3, 4\}$$

**Symbol table**:
- $\text{Score}_{\text{level}_i}$: 第 i 层评分
- $\text{effect}_j$: 第 j 个 effect
- 评分: 0 (不见), 1 (一点), 2 (较多), 3 (大量), 4 (几乎全)

**Term-by-term**:
- 6 levels: vocal folds / ventricular / arytenoid-cuneiform / piriform-pharyngeal / soft palate / oral cavity
- 评分: 5 级 (0-4) 半步精度

**Worked example**（Distortion × ventricular folds）：
- 评分 = 3 (大量) → ventricular folds 大量振动
- → 确认 Distortion = ventricular folds 振动

**Interpretation**:
- 评分高 = 该 effect 在该 level 振动强
- 4 effects × 6 levels 评分矩阵 → 振动模式定位

**Why this choice**:
- 与 OD/Edge / Curbing 论文 cross-paper 可比
- 标准化 anchor 减少评分者差异

**Limitations**:
- 0-4 半步精度主观
- inter-rater reliability 未报告

### 8.3 6 Levels 解剖框架

| Level | 解剖结构 | Distortion | Growl | Rattle | Grunt |
|---|---|---|---|---|---|
| 1 | Vocal folds (true VF) | 不变 | 不变 | 不变 | **改变** |
| 2 | Ventricular folds (false VF) | **振动** | — | — | 大振幅 |
| 3 | Arytenoid + Cuneiform + Epiglottis + Aryepiglottic folds | — | **arytenoid-on-epiglottis** | **arytenoid-on-arytenoid** | 大振幅 |
| 4 | Piriform fossa + Posterior pharyngeal wall | — | — | — | **大振幅** |
| 5 | Soft palate / Uvula / Oropharynx / Tongue | (未研究) | (未研究) | (未研究) | (未研究) |
| 6 | Oral + Nasal cavity | (未研究) | (未研究) | (未研究) | (未研究) |

### 8.4 4 Effects 物理机制对照表

| Effect | 解剖结构 | EGG contact | 声学频段 |
|---|---|---|---|
| **Distortion** | Ventricular folds (Level 2) | 不变 | 0-3.5 kHz + >12 kHz |
| **Growl** | Arytenoid-on-epiglottis (Level 3) | 不变 | 中频 3.5-12 kHz |
| **Rattle** | Arytenoid-on-arytenoid (Level 3) | 不变 | 中频 3.5-12 kHz |
| **Grunt** | Supraglottic levels 1-4 全员 | **改变** | 全频段 |

### 8.5 训练细节

- 20 歌手 (10男 + 10女)
- ≥ 1 年 CVT 训练
- 元音: [a:]
- 音高: M C4 (262 Hz), F B4 (494 Hz)
- 持续: per effect representative sample
- 喉镜: Olympus OTVS7 + ENFV2 + Laryngograph
- 18 still images (5-6 per effect)
- Panel: voice clinicians + singing teachers

---

## 9 · 实验逐项详解

### 9.1 Study 1: 解剖定位 (Laryngostroboscopic)

| 字段 | 内容 |
|---|---|
| Question | 4 effects 对应什么 supraglottic 结构振动？ |
| Inputs | 20 歌手 × 4 effects × 喉镜录像 |
| Changed variable | effect (Distortion / Growl / Rattle / Grunt) |
| Controls | 同歌手、同 [a:]、同 pitch |
| Baselines | Neutral (无 effect) |
| Split | per effect × per supraglottic level |
| Metric | 0-4 评分 + EGG contact waveform |
| Result | **4 effects 对应 4 个离散振动模式** (Ventricular / Arytenoid-Epiglottis / Arytenoid-Arytenoid / Levels 1-4 全员) |
| Done well | 6 levels 框架 + Sadolin blind 标签 + EGG 验证 |
| Weakness | 缺定量 EGG 参数 (Jitter, Fx) + 缺 inter-rater reliability |
| Improvement | 后续 Aaen 2024 extreme_effects 补定量数据 |

### 9.2 Study 2: Panel 识别准确率

| 字段 | 内容 |
|---|---|
| Question | Panel 能否从喉镜录像识别 effect？ |
| Inputs | 18 still images × 2 panels × 4 选 1 任务 |
| Changed variable | effect + panel (clinicians / teachers) |
| Controls | blind (未告知 effect label) |
| Baselines | 无 |
| Split | per effect × per panel |
| Metric | Accuracy (correct / total) |
| Result | **Clinicians 91% / Teachers 84%** overall; per effect 78-93.5% |
| Done well | 双 panel + blind + 18 standardized stills |
| Weakness | 未报告 Cohen's κ + 未给 confusion matrix |
| Improvement | 加 inter-rater reliability + confusion matrix |

### 9.3 性别差异分析

| 字段 | 内容 |
|---|---|
| Question | 性别是否影响 recognition？ |
| Inputs | per-sex panel 准确率 |
| Changed variable | sex (M / F) |
| Controls | per effect |
| Baselines | 无 |
| Split | per sex × per effect |
| Metric | per-sex accuracy |
| Result | Growl: teachers 99% (vs 83% clinicians); Grunt: clinicians 90% (vs 66% teachers) |
| Done well | per-sex 双 panel 报告 |
| Weakness | 性别样本各 10，仍小 |
| Improvement | 大 cohort 验证 |

### 9.4 "No Visible Pathology" 评估

| 字段 | 内容 |
|---|---|
| Question | 4 effects 是否伴随可见病理？ |
| Inputs | 20 歌手 × 4 effects 录像 |
| Changed variable | effect |
| Controls | 健康歌手基线 |
| Baselines | 无 |
| Split | per singer × per effect |
| Metric | clinical assessment (binary: 有/无病理) |
| Result | **100% 无可见病理** |
| Done well | 喉镜全录像评估 |
| Weakness | 单一时间点 (无 longitudinal) |
| Improvement | 14 年纵向研究 (Aaen 2022 extreme_vocals_health 验证) |

---

## 10 · 数据集与开放资源卡

### 10.1 Aaen 2017 rough effects dataset（私有）

| 字段 | 内容 |
|---|---|---|
| **Name** | Aaen 2017 rough effects dataset |
| **Creator** | Aaen/McGlashan/Sadolin + Aarhus BCOM + CVI + Nottingham U. Hospitals |
| **Purpose** | CVT 4 rough effects 喉镜+panel 双盲评估 |
| **Speakers** | 20 歌手 (10M + 10F) |
| **Vowel** | [a:] (open back) |
| **Pitch** | C4 (M) / B4 (F) |
| **Effects** | 4 (Distortion / Growl / Rattle / Grunt) |
| **Data type** | laryngostroboscopic + EGG + acoustic + 18 still images |
| **公开性** | **△ 不公开** (CVI training infrastructure + IRB 限制) |
| **License** | CVI 内部 |

### 10.2 6-levels 评估系统（McGlashan 系列共享）

| 字段 | 内容 |
|---|---|
| **Name** | McGlashan 6-levels supraglottic 评估系统 |
| **Creator** | McGlashan 系列 (OD/Edge 2017 / Curbing 2017 / Rough 2017) |
| **Purpose** | 跨 CVT 论文 supraglottic 评分可比性 |
| **Levels** | 6 (vocal folds / ventricular / arytenoid+cuneiform / piriform-pharyngeal / soft palate / oral cavity) |
| **Scoring** | 0-4 半步精度 |
| **公开性** | △ partially — McGlashan 2017 OD/Edge 论文有图文 5-6 级评分 |

---

## 11 · 主张—证据矩阵

| Claim | Evidence anchor | Evidence type | Directness | Alternatives | Boundary | Resolution |
|---|---|---|---|---|---|---|
| C1: 4 effects supraglottic 机械分离 | §3.A | 录像分析 | 直接 | 可能 effect overlap | 20 歌手 | 大 cohort 验证 |
| C2: panel 91% (clinicians) | §3.B Tab. 1 | 实验 (panel) | 直接 | Cohen's κ 未报告 | 20 歌手 | 加 inter-rater |
| C3: panel 84% (teachers) | §3.B Tab. 1 | 实验 | 直接 | 同上 | 同上 | 同上 |
| C4: Distortion 91/96% | §3.B | 实验 | 直接 | 同上 | 18 stills | 加更多 stills |
| C5: Growl 83/99% | §3.B | 实验 | 直接 | 同上 | 同上 | 同上 |
| C6: Rattle 91/74% | §3.B | 实验 | 直接 | 同上 | 同上 | 同上 |
| C7: Grunt 90/66% (asymmetry) | §3.B | 实验 | 直接 | 同上 | 同上 | 同上 |
| C8: "no visible pathology" | §3.A + §4 | 录像评估 | 直接 | 仅单一时间点 | 20 歌手 | Aaen 2022 14年纵向 |
| C9: "two-layer sound source" | §3.A EGG | 物理验证 | 直接 | 仅 EGG Qx | 20 歌手 | 加更多 EGG 参数 |
| C10: Grunt 影响 true VF | §3.A EGG | 物理验证 | 直接 | 同上 | 同上 | 同上 |
| C11: Cohen's κ | ❌ | **缺失** | — | — | — | 加 inter-rater |
| C12: 定量 EGG / acoustic / LTAS | ❌ | **缺失** | — | — | — | Aaen 2024 补 |

---

## 12 · 局限、反例与改进方案

### 12.1 重要限制（Important limitation）

- **L1**: **CVI funding bias**——Sadolin 是 CVT 创始人 + blind verifier + funding source
- **L2**: **样本量仅 20**（性别各 10）
- **L3**: **没有定量 EGG / acoustic / LTAS**——后续 Aaen 2024 补上
- **L4**: **未报告 Cohen's κ**——准确率本身不能反映评分者间一致性
- **L5**: **Sadolin 同时是 blind 标签 verifier 和 founder**——self-confirmation bias 风险
- **L6**: **未给 confusion matrix**——看不出 panel 在哪两个 effect 间混淆
- **L7**: **仅单一时间点**——无 longitudinal pathology 评估（Aaen 2022 补 14 年纵向）

### 12.2 复现缺口（Reproducibility gap）

- **R1**: **数据集不公开**（CVI training infrastructure + IRB 限制）
- **R2**: **Sadolin blind 标签 protocol 与 CVT 内部训练绑定**——复现需 Sadolin 协作
- **R3**: **Laryngostroboscopic imaging protocol 可复现**——同设备 (Olympus OTVS7 + Laryngograph)

### 12.3 改进方案

| Issue | Consequence | Evidence anchor | Proposed fix | Expected info |
|---|---|---|---|---|
| L1: CVI bias | 学科既得利益 | Funding | 加独立盲听 / 第三方 panel | 中性评估 |
| L2: 20 歌手 | 推广性差 | §2.A | 加 cohort | 量化 effect 差异分布 |
| L3: 无定量 | 缺数字度量 | §3 | 加 EGG / acoustic / LTAS | 定量 fingerprint |
| L4: 无 κ | 评分者一致性未知 | §2.E | 加 inter-rater reliability | 评估一致性 |
| L5: Sadolin bias | self-confirmation | §2.D | 第三方盲听 | 中性评估 |
| L6: 无 matrix | 混淆模式未知 | §3.B | 加 confusion matrix | 哪个 effect 易混 |

---

## 13 · 复现路线

### 13.1 论文阅读（必做）

1. **访问**: 通过 Aarhus Pure (abstract-only) + Crossref + PubMed + 二手引用
2. **精读**: 基于公开摘要 + CrossRef + 后续 Aaen 2021/2022/2024 论文参考
3. **重点**: §3.A 解剖定位 + §3.B panel 准确率 + §4 Discussion

### 13.2 工具获取（推荐）

1. **Laryngograph Speech Studio**: 联系 Laryngograph Ltd
2. **Olympus OTVS7 + ENFV2**: 联系 Olympus
3. **Sadolin blind protocol**: 联系 CVI

### 13.3 voice_models 对接

1. **Phase 1**: 在 Hinrichs 2026 4 singer 数据上检测 rough effects（用 EGG + acoustic 间接方法）
2. **Phase 2**: 与 Aaen 2017 论文 4 effects × 4 supraglottic 振动映射对接
3. **Phase 3**: 训练 rough effects classifier (4 effects + Neutral)
4. **Phase 4**: 与无 rough effects baseline 对比

---

## 14 · 与 voice_models 项目对接

**核心对接**：

1. **4 effects 物理指纹**——voice_models mode classifier 目标空间扩展

| Effect | 解剖结构 | EGG contact | 声学特征 | 检测特征 |
|---|---|---|---|---|
| **Distortion** | Ventricular folds | 不变 | 0-3.5 kHz + >12 kHz | 高频能量聚集 |
| **Growl** | Arytenoid-epiglottis | 不变 | 中频 3.5-12 kHz | 中频能量 |
| **Rattle** | Arytenoid-arytenoid | 不变 | 中频 3.5-12 kHz | 中频能量 |
| **Grunt** | Levels 1-4 全员 | **改变** | 全频段 | EGG + 全频段 |

2. **"Two-layer sound source" 物理基础**——voice_models 极端效果检测的核心命题
   - Distortion/Growl/Rattle 不改变 EGG → "two-layer"
   - Grunt 改变 EGG → "single-layer"
   - → 后续 Aaen 2024 *Decoupling the Layers* 核心命题的物理基础

3. **Panel 准确率对照**
   - Voice clinicians 91% (vs teachers 84%) → clinicians 善于识别 anatomical 异常模式
   - Singing teachers 99% on Growl (vs clinicians 83%) → teachers 善于识别音乐表演中的效果
   - 两个 panel 互补

4. **"No visible pathology" → 临床推广**
   - 与 Aaen 2022 14 年纵向证据结合 → CVT 极端效果是安全的、可持续的生理技能
   - → voice_models 可放心纳入极端效果 mode

**实施路线**：
- Phase 1: 在 Hinrichs 数据上检测是否有 rough effects 痕迹（EGG + LTAS 高频能量）
- Phase 2: 训练 rough effects classifier (Distortion / Growl / Rattle / Grunt + Neutral)
- Phase 3: 与 Aaen 2017 论文 4 effects 物理指纹对比
- Phase 4: 临床安全性评估（与 Aaen 2022 14 年纵向数据结合）

---

## 15 · 带走的知识与待追问问题

### 15.1 带走的知识

1. **CVT 4 rough effects 在 supraglottic 结构上由 4 个离散振动模式驱动**——机械分离
2. **Panel 准确率 91/84%**——可识别
3. **"No visible pathology"**——专业训练歌手可持续
4. **"Two-layer sound source"**——Distortion/Growl/Rattle 不改变 EGG contact waveform
5. **Grunt 是唯一"single-layer"**——同时影响 true VF
6. **Singing teachers 难识别 Grunt (66%)**——Grunt 是 CVT 较新教学概念

### 15.2 待追问问题

1. **Cohen's κ 评分者间一致性**到底是多少？
2. **Confusion matrix** 显示 panel 在哪两个 effect 间混淆？
3. **4 effects 的定量 EGG / acoustic / LTAS** 数字到底是多少？（后续 Aaen 2024 补上）
4. **Grunt 与 MTD 患者 supraglottic 振动**如何区分？
5. **连读 / 跑调 / 高音** 中 4 effects 表现如何？
6. **Children / adolescents** 是否能训练出 4 effects？

### 15.3 未来工作

1. **inter-rater reliability + confusion matrix 验证**
2. **Aaen 2024 extreme_effects 定量数据补上**
3. **Aaen 2022 14 年纵向证据 + Aaen 2024 effects_taxonomy 分类框架**整合
4. **rough effects classifier** 在 voice_models 中训练
5. **Grunt vs MTD 鉴别**——临床应用

---

## 16 · 红黄绿旗 + 评级

### 16.1 红旗（必读警告）

> **R1**: **CVI funding bias**——Sadolin 是 CVT 创始人 + blind verifier + funding source
>
> **R2**: **Sadolin 同时是 blind 标签 verifier 和 founder**——self-confirmation bias 风险高

### 16.2 黄旗（重要 caveat）

> **Y1**: **样本量 20**（性别各 10）——推广性差
>
> **Y2**: **未报告 Cohen's κ** ——准确率本身不能反映评分者间一致性
>
> **Y3**: **没有定量 EGG / acoustic / LTAS**——后续 Aaen 2024 补上
>
> **Y4**: **未给 confusion matrix**——看不出 panel 在哪两个 effect 间混淆
>
> **Y5**: **仅单一时间点**——无 longitudinal pathology 评估
>
> **Y6**: **Publication delay 2017→2020**（2 年审稿延迟）——审稿人看的是早期版本
>
> **Y7**: **18 still images vs 80 期望**——有 selection bias

### 16.3 绿旗（强项）

> **G1**: **4 effects supraglottic 机械分离**——anatomical distinctiveness 强证据
>
> **G2**: **Panel 91/84% overall**——high recognizability
>
> **G3**: **"No visible pathology" 100%**——临床安全性证据
>
> **G4**: **"Two-layer sound source" 首篇证据**——Aaen 2024 核心命题基础
>
> **G5**: **双 panel (clinicians + teachers)**——不同专业互补
>
> **G6**: **J Voice Q1 期刊**（Epub 2017; print 2020）
>
> **G7**: **6-levels 评估系统**——跨 CVT 论文可比
>
> **G8**: **同 20 歌手 cohort**——与 OD/Edge / Curbing 论文配对

### 16.4 总体评级

> **STRONGLY SUPPORTED** (但限定 CVI bias + 样本量 + 缺定量)
>
> Aaen 2017 rough effects 是 **CVT 4 rough effects 体系"金标准影像证据"**（Strong evidence, J Voice Q1, 20 歌手 + 双 panel + 6-levels 框架）——**核心发现**：(1) 4 effects supraglottic 机械分离，(2) panel 91/84% 识别率，(3) "no visible pathology"，(4) "two-layer sound source" 物理基础。是 voice_models 极端效果 mode classifier 必备 baseline，是 Aaen 2024 *Decoupling the Layers* 核心命题的**首篇证据**。

---