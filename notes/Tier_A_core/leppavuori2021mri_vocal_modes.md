# Leppävuori, Lammentausta, Peuna, Bode, Jokelainen, Ojala & Nieminen (2021) — *Characterizing Vocal Tract Dimensions in the Vocal Modes Using MRI*

> Bibkey: `leppavuori2021mri_vocal_modes`  
> Type: Tier-A core  ·  Status: ✅ NOTE COMPLETE  ·  Last updated: 2026-07-09

---

## 0. Meta-info & Source

| Field | Value |
|---|---|
| **Authors** | Mari Leppävuori¹², Eveliina Lammentausta³⁴⁵, Arttu Peuna³⁴, Michaela K. Bode⁴, Jari Jokelainen⁴, Juha Ojala¹⁶, Miika T. Nieminen³⁴⁵ |
| **Affiliations** | ¹ University of Oulu, ² Oulu Univ. Hospital, ³ Oulu Univ. Hospital Med. Research Center, ⁴ Oulu Univ. Hospital, ⁵ Univ. of Oulu Res. Unit of Med. Imaging/Physics/Technology, ⁶ Univ. of the Arts Helsinki |
| **Title** | *Characterizing Vocal Tract Dimensions in the Vocal Modes Using Magnetic Resonance Imaging* |
| **Journal** | Journal of Voice, Vol. 35(5), pp. 804.e27–804.e42 |
| **Online first** | 2020-02-21 |
| **Print issue** | **2021-09** |
| **DOI** | `10.1016/j.jvoice.2020.01.015` |
| **PDF source** | `https://singandscream.fr/wp-content/uploads/2025/02/Leppavuori_JVoice_2020.pdf` (5 段 poly hose 录音协议） |
| **CC license** | Elsevier 付费墙，镜像为研究使用 |
| **Key Words** | Vocal tract · Vocal folds · Vocal modes · Complete Vocal Technique · Magnetic resonance imaging |

> ⚠ 这是**唯一一项用 MRI 给 CVT 4 mode 提供物理几何 ground-truth 的研究**——其他研究都是喉镜观察（McGlashan 2017, Aaen 2017）或声学代理（Hinrichs 2026, Sol 2023）。

---

## 1. Core Contribution (TL;DR)

> **首次用 MRI 把 CVT 4 mode 在矢状面（sagittal）的声道几何量化**。4 位 CVT 认证歌手在 Siemens Skyra 3T MRI 中以 B♭4（女）/ F4（男）持续 14 秒唱 4 mode × 2 vowel = 8 样本/人 = 32 个 sagittal projection。**15 个解剖距离 + 9 个辅助线**作测量。结果：**10/15 测量在 mode 间显著差异**；**Edge** 是 mode 中最特殊的——最短声道 + 最高喉位 + 最大 A-P 狭窄；**Neutral** 是反向 megaphone shape（最窄嘴 + 最窄舌腭距）。

**对 voice_models 的价值**：
- 提供**物理几何 ground-truth**（声道长度、喉高度、声带长度）→ 这些是 Hinrichs / Sol / voice2mode 都无法从音频单独反推的"硬变量"
- 跨 4 人 32 projection 表明：**CVT 模式间几何差异稳定存在**，适合做监督信号
- 给 "声音颜色 = 声道几何" 提供了**直接可视化证据**（Aaen 2021 的"声染色"理论得到 MRI 验证）

---

## 2. Background — 为什么 MRI 是关键

### 2.1 之前的方法局限

- **喉镜（laryngostroboscopy）**：只能看声门附近，对**声带全长**和**喉前庭以上**部分可视性差
- **声学分析（Hinrichs, Sol）**：只能反推"声门 source + 声道 filter" 的**净效果**，无法拆分几何 vs 动力学
- **CT**：辐射伤声带 → 不适合反复实验

### 2.2 MRI 的优势

- 无辐射（适合反复实验）
- 矢状面 1.4 mm 各向同性分辨率（足以分辨关键解剖标志）
- 已用于：唱法²⁰, timbre²⁵, register¹⁹,⁴⁶⁻⁴⁹, voice quality⁵⁰, vowel⁵¹, pitch⁴⁹, resonance⁵², loudness²⁶⁴⁹

### 2.3 本研究焦点

4 mode 间声道几何差异 + 跨歌手的共性/差异。

---

## 3. Methods

### 3.1 被试

- 4 位非古典 CVT 认证教师/歌手（F1, F2, M1, M2）
- 年龄 33–51，CVT 教学经验 7–10 年
- M2 有喉部解剖不对称（声带前-后向偏移）→ 个例处理

### 3.2 录音协议

- **音高**：B♭4（女，466 Hz）/ F4（男，349 Hz）—— "voice 上半区，可使用所有 mode"
- **元音**：
  - Neutral: N1=[i:], N2=[u:]
  - Curbing: C1=[ʌ:](hungry), C2=[ɛ:](stay), C2(男)=[o:], C2(女)=[ɔ:](woman), C2(男)=[ɪ:](sit)
  - Overdrive: O1=[ɛ:], O2=[ɔ:]
  - Edge: E1=[ɛ:], E2=[æ:]
- **持续 14 秒**，扫描 13 秒
- 顺序由歌手自选（确保舒适）

### 3.3 MRI 设备

- **Siemens Skyra 3T**
- 24 通道头颈线圈 + 18 通道体表线圈
- **3D VIBE CAIPIRINHA** 序列：TR 4.21 ms, TE 2.58 ms, FOV 450×337 mm, 矩阵 320×216, **各向同性 1.4 mm 分辨率**

### 3.4 录音管道（poly hose）

- 5 m 长、15 mm 内径塑料管
- 一端置于头部线圈旁 3 cm 嘴部
- 另一端经墙 → Behringer ECM8000 + Tascam US-122 → 笔电（Audacity）
- 44.1 kHz / 32-bit / .WAV
- **关键限制**：**塑料管衰减高频 ≈10 dB/oct** → Edge 等高频强 mode 识别率受影响

### 3.5 听觉评估（确保 mode 准确性）

- 三层评估：
  1. 歌手本体感觉反馈（**主要准则**）
  2. MRI 室内 1 位 CVT 教师实时监听
  3. 控制室 3 位 CVT 教师经管道监听
- 共识后才接受样本
- 二次回放评估（7 位 CVT 教师，**不受 MRI 噪声影响**）→ **平均识别率 82%**（Neutral 98%, **Edge 61%**, M2 89%, M1 75%）—— Edge 受管道高频衰减影响最大

### 3.6 图像分割

- 从 3D 体数据手工生成 3 mm 厚矢状面投影
- 10 个解剖标志（dots）+ 5 条轮廓线（lines）→ 中心线
- 一位资深神经放射学家盲审解剖准确性
- MATLAB in-house app 提取 24 个距离/角度测量

### 3.7 15 个声道测量（13 用于分析）

| 缩写 | 全名 | 物理含义 |
|---|---|---|
| LO | Lip opening | 上下唇垂直距离 |
| JO | Jaw opening | 硬腭前缘到下颌骨最低点 |
| HPT | Highest point of tongue | 舌与腭最短距离 |
| OPW | Oropharyngeal width | 舌背到脊柱黏膜的背-腹距离 |
| HPW1 | Hypopharyngeal width 1 | 会厌到脊柱黏膜（会厌处） |
| **HPW2** | **Hypopharyngeal width 2** | **会厌到脊柱黏膜（杓状软骨顶上方）** |
| ELT | Epilaryngeal tube | 会厌到杓周围软组织最短距 |
| **VFL** | **Vocal fold length** | 前连合到声带后端距离 |
| **VTL** | **Vocal tract length** | 5 个测量线中点连线总长 |
| **LH** | **Larynx height** | C2 齿状轴到 A/B 辅助线交点 |
| JP | Jaw protrusion | 下颌到 JP 垂直交点距离 |
| TFF | Tongue from front | 硬腭前缘到 HPT 交点 |
| LT | Laryngeal tilt | B/C 辅助线间角度 |
| HT | Head tilt | D/A 辅助线间角度 |
| UE | Uvula elevation | 软腭到辅助线 D 距离 |

**ELT 和 LT 因 1.4 mm 分辨率不足而剔除**（CV% > 20）。

### 3.8 统计

- **SAS PROC MIXED**（重复测量 + 复合对称协方差）
- P < 0.01 显著；P < 0.05 几乎显著
- 13 个变量；mode 类别不考虑 vowel（intermodal）；mode 内部分 vowel 比较（intramodal）
- Repeatability: CV% < 10 优, 10–20 中, > 20 差

---

## 4. Results

### 4.1 Intermodal（mode 间）— 10/15 测量有显著差异

| 测量 | Neutral | Curbing | Overdrive | **Edge** |
|---|---|---|---|---|
| **LO (lip open)** | **最小** | 中-大 | 中-大 | **最大** |
| **JO (jaw open)** | **最小** | 中 | 中 | **最大** |
| **HPT (舌-腭距)** | **最小** | 中 | 中 | 中（E < O） |
| **HPW1 (会厌-脊柱)** | **最大** | 中 | 中-小 | **最小** |
| **HPW2 (杓上狭窄)** | 小 | 中 | 中 | **最小** |
| **VFL (声带长)** | 中-长 | **最长** | 中 | **最短** |
| **VTL (声道长)** | 长 | 中 | 中 | **最短** |
| **LH (喉高)** | 低 | 中 | 低-中 | **最高** |
| **HT (头后倾)** | **最小** | 中 | 中 | **最大** |

**关键模式**：
1. **Edge 在 5 项（HPW2, VFL↓, VTL↓, LH↑, HT↑）与其他 mode 区分最明显**
2. **Neutral 在 4 项（LO↓, JO↓, HPT↓, HPW1↑）与其他 mode 区分最明显** → 反向 megaphone shape（嘴小 + 舌-腭近 + 咽部宽）
3. **Curbing & Overdrive** 介于 Edge 和 Neutral 之间，部分维度有差异
4. **Curbing 的 VFL 最长** → 与 Aaen 2018 的"laryngeal tilt"理论一致（甲状软骨后倾 → 声带拉长 → 听感密度降低）

### 4.2 Overdrive vs Edge 同元音 [ɛ:] 比较

所有 4 人都显示：
- Edge **HPW2 更小**（喉上更窄）
- Edge **HPT 更小**（舌更接近腭）
- Edge **LH 更高**（喉位更高）
- Edge **HT 更大**（头更后倾）

→ Edge 与 Overdrive 即使同元音，也是**两种独立的声道配置**。

### 4.3 Intramodal（mode 内）— vowel 影响

8 项测量（LO, JO, OPW, TFF, VTL, LH, HPW1, HPW2）在 vowel 间差异：
- Neutral: [u:] 比 [i:] 嘴小 + 舌更后
- Overdrive: [ɔ:] 比 [ɛ:] 声道长 + 嘴大 + HPW2 宽
- Edge: [æ:] 比 [ɛ:] HPW1 小 + LH 高 + 嘴大
- → 同一 mode 内不同 vowel **不能忽视**

### 4.4 Interindividual（个体差异）

- **VTL, LH, VFL** 跨 4 人有明确顺序：F1 < F2 < M2 < M1
- **LH 在 Edge 一致降低**（除 M1 不明显）
- **VFL 跨 mode 的变化模式**：F1 从 Neutral 到 Edge 渐进降低，其他人在 **Curbing 最高**

---

## 5. Discussion — 关键洞察

### 5.1 Edge 的"特别性" 与之前研究的张力

本文结果与 McGlashan 2017（Overdrive vs Edge）和 Aaen 2017（Curbing）的喉镜结果**部分一致、部分矛盾**：
- ✅ 一致：Edge 喉位最高、上喉最窄
- ❌ 矛盾：本文中 Curbing, Overdrive, Neutral 在 LH 上无显著顺序 → 与 Aaen 2017 "Overdrive 喉位最低" 矛盾

→ 解释：**LH 在 loud sound production 内可变**（LH↑ = 软，LH↓ = 响），可能反映 vowel 差异。

### 5.2 "反 megaphone" vs "megaphone" shape

| Mode | Shape | 嘴开度 | 喉狭窄 |
|---|---|---|---|
| Neutral | **inverted megaphone**（反向号角） | 最小 | 最小 |
| Edge | **megaphone**（号角） | 最大 | 最大 |

→ 经典歌唱教学（"inverted megaphone"）= Neutral；belting（"megaphone"）= Edge/Overdrive。

### 5.3 中性 mode 的 vowel 自由度

> "nonmetallic Neutral differs from the metallic vocal modes in not being dependent on vowels"

→ Neutral 可以用所有 vowel；Curbing/OD/Edge 限制特定 vowel。**这对 voice_models 标签一致性是关键**：Neutral 应该含 [i:], [u:], [a:], [ɔ:] 等多种 vowel（参考 Hinrichs 数据集的多 vowel 设计）。

### 5.4 VFL（声带长度）的发现

- Edge **VFL 最短**
- Curbing **VFL 最长**（与 Aaen 2018 laryngeal tilt → 声带拉长一致）
- Neutral, Overdrive 居中

→ 与"reduced density = longer VFL" 的 CVT 教学一致（Curbing = reduced density）。

### 5.5 Head tilt（HT）的意外发现

虽然不属声道几何，但 HT 与 LH 强相关：
- Edge HT 最大（头后倾）
- Neutral HT 最小（头正）
→ 暗示 **HT 可能是 LH 调节的副产物**（或歌唱姿势训练的一部分）—— 值得后续研究。

---

## 6. Reproducibility & Limitations

### 6.1 优势

- **4 人 × 8 样本 = 32 MRI 投影**（每 mode 2 个 vowel）
- **15 个解剖测量**（其中 13 个 CV% < 20 可用）
- **多层次听觉验证**：7 位 CVT 教师独立盲评（82% 平均识别率）
- **完整元音覆盖**：4 mode × 2-5 vowel
- **解剖学盲审**（神经放射学家）
- **MATLAB in-house 工具可复现**

### 6.2 局限

| 限制 | 影响 |
|---|---|
| **N=4 样本极少** | 作者自承 "exploratory, no population-level conclusions" |
| **单音高 + 单元音** | 不能外推到 pitch range |
| **塑料管录音衰减高频** | Edge 识别率仅 61%（依赖歌手本体感觉） |
| **分辨率 1.4 mm** | ELT, LT 被剔除（关键测量） |
| **不能直接观测声带动力学**（CT/MRI 限制） | VFL 静态测量，无振动信息 |
| **M2 解剖不对称** | 需个案调整（不影响主要结论） |
| **CVT 教师评估依赖训练体系** | 评估者偏倚（特别是"主观感知 → 物理测量"的对应） |

### 6.3 Open Issues

1. **大样本量**：4 人 → 至少 20+ 人才能做 group-level 分析
2. **跨 pitch**：不同音高下 LH/VTL/VFL 如何变化？
3. **声门动力学**：需要 high-speed videoendoscopy 补 MRI 的不足
4. **跨 mode 训练体系**：CVT 评估偏倚 vs 其他体系（EVT, Speech Level Singing）如何比较？
5. **大 vowel set**：每个 mode 内 5+ vowel 的声道几何差异

---

## 7. Experimental Deconstruction (P1–P6)

### P1 — 论文是否作了 baseline 比较？
✗ 没有对照组（非歌手）；但提供了**跨 4 mode 互为对照**。

### P2 — 数据集是否公开？
✗ 闭源（MRI 数据 + 协议 + 听觉评估）。但**作者提供 audio recordings 作为补充材料**——可联系 Oulu 申请。

### P3 — 是否有代码 / pipeline？
⚠ 部分：MATLAB in-house app 描述了分割 + 测量流程，但未公开代码。**逻辑可复现**，但精度依赖手工分割。

### P4 — 关键 insight 是不是过度声称？
✓ 大体保守。明确说"exploratory"，承认 N=4 限制。Edge 的"特殊地位"被多种证据支持（intermodal + intramodal + interindividual 三层一致）。

### P5 — 与你 voice_models 的连接点？
- **物理几何 ground-truth**：VTL, LH, VFL, LO, JO, HPW1/2 是 Hinrichs / Sol **任何声学模型都无法直接学到的维度**——这些可作为**多任务学习的目标**或**外部约束**
- **Edge vs Overdrive 物理可分**：HPW2 + LH 两项 → 在 audio 上能否学到对应表示？
- **Curbing 的 VFL 最长**：与 Aaen 2018 tilt 理论一致 → 你的模型若能预测 VFL 等价于预测"density 参数"
- **Neutral 不依赖 vowel**：标签一致性原则——若训练集中 Neutral 样本 vowel 多样化，模型可能学到 mode-agnostic 表示

### P6 — 如果重做实验，会怎么改？
1. **N=20+ 跨多性别/年龄/风格**
2. **多音高扫描**（B♭4 → F5 半音步进）
3. **每个 mode 5+ vowel**（不只 2 个）
4. **同步 high-speed videoendoscopy** → 把 MRI 静态几何与声门动力学关联
5. **更小分辨率 MRI（0.8 mm）** → 救回 ELT, LT 测量
6. **改进录音管道** → 解决 Edge 高频衰减问题
7. **加声学特征**（MFCC, LTAS, α-ratios, HNR, CPP）→ 建立**几何 ↔ 声学**映射模型

---

## 8. Glossary (3-tier)

### Tier-1 — 核心术语

| 术语 | 定义 |
|---|---|
| **Vocal tract** | 声道（声门到嘴唇的所有共鸣腔） |
| **Vocal fold length (VFL)** | 声带长度（前连合到后端距离） |
| **Vocal tract length (VTL)** | 声道总长度（5 段测量线中点连线） |
| **Larynx height (LH)** | 喉高度（C2 齿状轴到喉入口平面） |
| **Sagittal plane** | 矢状面（人体正中纵切面） |
| **MRI** | 磁共振成像（Magnetic Resonance Imaging） |
| **Megaphone shape** | 号角状声道：嘴大 + 咽窄（Edge/Overdrive/belting） |
| **Inverted megaphone** | 反号角状声道：嘴小 + 咽宽（Neutral/古典/head voice） |
| **Hypopharynx** | 喉咽（下咽部，声门入口附近） |
| **Oropharynx** | 口咽（中咽部，舌根到软腭） |

### Tier-2 — 方法术语

| 术语 | 定义 |
|---|---|
| **VIBE CAIPIRINHA** | MRI 3D 快速梯度回波序列（CAIPIRINHA = 并行成像加速） |
| **TR / TE** | 重复时间 / 回波时间（MRI 序列参数） |
| **Isotropic resolution** | 各向同性分辨率（1.4 mm 三个方向均成立） |
| **FOV** | 视野（Field of View） |
| **CV%** | 变异系数百分比（Coefficient of Variation），重复性指标 |
| **SAS PROC MIXED** | 混合效应模型统计过程 |
| **Compound symmetry** | 复合对称协方差结构（重复测量假设） |

### Tier-3 — 解剖 / 生理

| 术语 | 定义 |
|---|---|
| **Epiglottis** | 会厌（盖住气管入口） |
| **Arytenoid cartilages** | 杓状软骨（声带后端附着点） |
| **Anterior commissure** | 前连合（两侧声带前端的交点） |
| **Hard palate** | 硬腭 |
| **Uvula** | 悬雍垂（小舌头） |
| **Dens axis (C2)** | 第二颈椎齿状突（解剖标志） |
| **Piriform sinus / fossa** | 梨状窝（喉两侧凹陷） |
| **Cricothyroid** | 环甲肌（拉长声带 → 升音高） |
| **Thyroarytenoid** | 甲杓肌（声带主体肌肉） |
| **Vocalis muscle** | 甲杓肌内侧部（声带本体增厚） |

---

## 9. Pending Tasks & Cross-Links

### 9.1 直接相关 (Tier-A 内部)

- **`aaen2021deconstructing_timbre.md`** — 本文 MRI 几何 = Aaen 5 维音色框架中 "size of larynx & vocal tract" 的物理基础；HPW1/2 = "metal" 的物理对应；LH = "coloring" 的物理对应
- **`aaen2017overdrive_edge_belting.md`** — Overdrive "低喉位" vs 本研究 "Overdrive LH 中等" → 修订 Aaen 论文关于 LH 的描述
- **`aaen2017curbing_metallic_inbetween.md`** — Curbing VFL 最长 → 与 laryngeal tilt 理论一致
- **`hinrichs2026cvt_dataset.md`** — Hinrichs 的 SSL + XGBoost 路线是否学到了本文的几何 ground-truth？→ **可加 multi-task head 预测 VTL/LH/VFL**
- **`sol2023cvt_xgboost.md`** — Sol 的 LTAS-MFCCs 特征应该与 VTL/LH/VFL 强相关
- **`aaen2019laryngeal_tilt.md`** — "Reduced density = 甲状软骨后倾 → VFL 加长" 在 MRI 上验证（Curbing VFL 最长）；已精读 (J Voice 2019, N=3 exploratory)；与本研究互证：tilt 是 density 物理机制，MRI 是 tilt 几何层验证

### 9.2 间接相关 (跨方法)

- **`proutskova2013phonation_detection.md`** — Sundberg 4 mode 标签 vs CVT 4 mode 标签对照；Sundberg 体系不强调声道几何
- **`voice2mode2026.md`** — SSL embedding 是否隐式学到了 VTL/LH 的声学代理？

### 9.3 给 voice_models 的具体动作

1. **几何 → 声学映射**：在 Sol/Hinrichs XGBoost 基础上加 multi-task regression heads（VTL, LH, VFL, HPW1/2, LO, JO）—— 训练数据用 Leppavuori 4 人 32 样本 → **few-shot learning**
2. **Cross-domain validation**：把 Leppavuori 测得的"VFL = Curbing 最长"作为先验知识，加入 Sol 的 Curbing 标签特征工程
3. **数据增强**：基于本文 vowel-specific 调整规律，为 Hinrichs 数据集生成 vowel-balanced 训练子集
4. **MRI 复刻设计**：参考本文 1.4 mm VIBE CAIPIRINHA 协议，未来可能用此测量 voice_models 用户基线

---

## 10. Quick Reference Card

> **3 行总结**：① CVT 4 mode 在 MRI 矢状面**显著可分**（10/15 测量显著）；② **Edge 最特殊**（最短声道 + 最高喉位 + 最大 A-P 狭窄），**Neutral 最朴素**（反向号角）；③ **Curbing 声带最长** → 验证 reduced density = 声带拉长理论。

> **对你的 voice_models**：① 提供**不可从音频直接学到的物理 ground-truth**（VTL/LH/VFL/HPW1/2）→ multi-task learning 目标；② Edge 与其他 mode 的物理差异**远超**其他 mode 之间 → Edge 检测应是模型的"硬骨头"；③ Neutral 不依赖 vowel → 训练时需 vowel-balanced。

> **Open**：N=4 样本极少（作者自承 exploratory）；MRI 静态无动力学；高频录音衰减影响 Edge 识别；ELT/LT 因分辨率不足被剔除。