# `hinrichs2026cvt_dataset` · 精读笔记

> **分类**：B 类 · CVT 自动分类 / ML（数据集论文）  
> **Tier**：核心库 Tier A · 必读 Top 10 #1  
> **来源**：Hinrichs, R.; Stephan, S.; Lange, A.; Ostermann, J. (2026). *A Dataset for Automatic Vocal Mode Classification*. Proceedings of the 13th International Conference on Evolutionary and Biologically Inspired Music, Art, Architecture and Design (EvoMUSART 2026), LNCS 16523, Springer.  
> **DOI / 全文**：arXiv:2601.18339v2 (cs.SD, 2026-04-29) · 数据集 Zenodo 14276415 (CC BY-NC 4.0) · OpenAlex `W6968025481`  
> **PDF 副本**：`notes/_pdfs/hinrichs2026cvt_dataset.pdf` (635 KB, 19 pages)  
> **解读日期**：2026-07-07

---

## 1 · 元信息卡（核对用）

| 字段 | 取值 | 备注 |
|---|---|---|
| `bibkey` | `hinrichs2026cvt_dataset` | 与 `cvt_evt_literature.bib` 一致 ✓ |
| 一作 / 单位 | Reemt Hinrichs · Institut für Informationsverarbeitung, Leibniz University Hannover | 二作 Sonja Stephan 是论文共同作者 + s1 的声乐老师 + 标注者之一 |
| 主题分类 | 公开 CVT 4-mode 数据集 + baseline 分类器 | 既是数据集论文，也是 ML baseline 论文 |
| 同行评议状态 | EvoMUSART 已接收（2026-01-10） · LNCS 16523 即将发表 | arXiv v2 (2026-04-29) 是定稿前最后一次提交 |
| 数据下载 | https://zenodo.org/records/14276415 | 单 zip, 1.4 GB, md5 `69b24d708472063b03576aba11d8edfd` |
| 引用规范 | `VocalModeDataset` inproceedings, BibTeX 见 Zenodo 页 | 现阶段页码 `XXX--YYY`，正式版要修 |

**完整性核验**：OpenAlex 工作记录存在（`W6968025481`）、DOI 一致、Zenodo 页面实有数据集；非 AI 幻觉。

> 本笔记是 **N = 195 篇通用精读模板的首篇**。第 7 节《实验解构》的 6 个探针（P1–P6）固定不变，后续 194 篇笔记沿用同一节标题、同一问句、同一样式。

---

## 2 · 一句话核心贡献

> **首个面向 CVT 4-mode 自动分类的公开数据集**：4 位歌手（2M/2F，含 3 位 ≥15 年 CVT 经验的专业训练者）覆盖全音域的 sustained vowel 录音，3752 unique productions × 4 microphone = 13335 samples；附 3 名 CVT 标注者各自独立评分 + 合并 ground truth；附 6 类基线模型（XGBoost / SVM / KNN / RF / ResNet18 / ResNet34），**ResNet18 在 5-fold CV 下 81.3% 平衡准确率（用合并标注）/ ResNet34 用 nominal label 95.3%**。

---

## 3 · 背景与定位

**研究背景**：CVT（Complete Vocal Technique）由 Cathrine Sadolin 建立，把"健康的歌唱"按四类 vocal mode 描述：**Neutral / Curbing / Overdrive / Edge**。每种 mode 由 *hold / twang / metal* 三个正交属性量化定位；mode 边界是连续渐变的"色阶"而不是刚性分类（图 2 / 2.1 节）。技术上 CVI（Complete Vocal Institute）内部曾多次尝试自动分类（[3] `brixen2014onset_features`），但 ① 公开数据集为空 ② 标注一致性 κ 不足，无法支撑 ML 训练。本数据集正是补这两个洞。

**它相对前作做了什么**：
- 与 `wilkins2018vocalset`（VocalSet）：VocalSet 不是按 CVT 术语标注的、不能直接映射到四 mode——本文明确"still missing"。
- 与 `sol2023cvt_xgboost`（CVI XGBoost）：那是 CVI 内部 closed dataset，三种音高/歌手，本数据集补量 + 多 mic + 公开。
- 与 `brixen2012acoustic_detection` 系列（AES 会议）：早期探索无 ML，本文用 deep learning + 跨 mic 评估填补。

**对此领域最关键的命名学讨论**：本文清晰区分了 **nominal label**（歌手被要求唱的模式）vs **annotated label**（听者事后标注的模式）——后者更接近真实分类目标，因为歌手在低音区经常 hold 不住会"漂回 Neutral"，分类器必须按"听感"而不是"意图"判别。这是一个**方法论贡献**，应当被你的项目同步采用。

---

## 4 · 方法与数据细节

### 4.1 录音设置

- **被试**：4 人（2M/2F），代号 s1–s4。s1/s3/s4 ≥ 15 年歌唱经验，s2 是论文一作本人（~5 年 CVT 经验，自评"业余但具 CVT 训练"）。年龄段 37–48。
- **录音设备**（关键设计：跨设备泛化的自然 augmentation）：
  - Behringer B-5（电容，44.1kHz via Focusrite 18i20 + Cubase 9.5）
  - Stage Line ECM-40（电容，44.1kHz）
  - iPhone（44.1kHz 原生）
  - MotorolaOne（原生 16kHz → resampled 44.1kHz，bit depth 16-bit）
- **采集协议**：每个 mode 都从歌手"唱得最稳的最高音"开始唱大三和弦琶音，五个迭代每次降半音，覆盖全音域，无重叠/无空隙。对每个 vowel：
  - Neutral：重复 1 次（vowel 全集）
  - Curbing × 2，Edge × 2（vowel 受限）
  - Overdrive × 3（vowel 受限）
- **样本切分**：Behringer 录音手工切；其他三 mic 用 [20] 的 LNCC（locally normalized cross-correlation）自动切——isolated 检查 100% 一致 + 大量聆听过未发现明显错切。
- **采样统一**：44.1 kHz / 16-bit（数据集 release 状态）。

### 4.2 数据集统计（核心数字）

| | nominal Neutral | nominal Curbing | nominal Overdrive | nominal Edge | **总计** |
|---|---|---|---|---|---|
| unique productions | 1605 | 642 | 664 | 841 | **3752** |
| × 4 mic 样本 | (≈5470) | (≈2210) | (≈2300) | (≈3340) | **≈13335** |

- **音域覆盖**：B1 (s3 最低) 到 C6 (s1 最高, nominal Neutral)；E5 以上样本极少（受歌手音域 + Overdrive 上限男 C5 / 女 D5 限制）
- **样本时长**：约 80% 录音落在 1–2 秒，每个样本几乎是 **single sustained note，无 onset/offset**（端点效应被排除——这对模型有利但牺牲了泛化到真实音乐的能力）

### 4.3 标签系统（重要创新）

每条样本提供**两份 ground truth**：

1. **nominal**（歌手意图）：用于"歌手听自己唱的，能 carry 一个 mode 跨音域"——检验"模式在不同 pitch 上是否声学一致"
2. **annotated**（3 名标注者投票）：3752 unique → 3723 个可决样本；标签合并规则：3 票或 2:1:1 取多数；367 个样本无 majority，用 nominal 当 tie-breaker，只有当 nominal 也至少 2:2 时才能解，最终剩 **29 个 undecidable** 排除。

**标注质量度量**（关键引用）：
- raw agreement nominal ↔ annotated = **86.9%**
- balanced agreement = **82.7%**
- Fleiss' κ = **0.45**（仅基于每位标注者各评一次的子集）
- Intra-rater agreement：0.68 / 0.74 / 0.77（每标注者内）
- Inter-rater：0.61 / 0.63 / 0.65
- 排除最低 K 个半音后 Fleiss' κ 升至 ~**0.54**（K=24 时）

论文 Tab.2（nominal vs annotated 混淆）：

|      | ann-Neutral | ann-Curbing | ann-Overdrive | ann-Edge |
|---|---|---|---|---|
| nom-Neutral | **1580** | 20 | 4 | 1 |
| nom-Curbing | 101 | **471** | 20 | 29 |
| nom-Overdrive | 104 | 22 | **462** | 71 |
| nom-Edge | 13 | 31 | 71 | **723** |

→ 主要混淆：**Curbing 漂回 Neutral（101/621 = 16%）**、**Overdrive 漂回 Neutral（104/659 = 16%）**、**Edge 部分漂到 Overdrive（71/838 = 8.5%）**。这就是为什么 ResNet18 用 annotated 只能拿 81%。

### 4.4 两个 subset 用于消融

- **strong consensus** (1843 unique production)：所有标注者一致，可视为"模式中心"
- **weak consensus** (3355 unique production)：允许 N-1 一致

### 4.5 基线分类器与训练

六类基线：XGBoost（Chen&Guestrin 2016 代码）/ SVM(poly/RBF/linear) / KNN(k=1,3,5,7) / RF(max depth 30) / ResNet18 与 ResNet34（含 ImageNet pretrained + from-scratch 两种）。

**预处理**：loudness normalization → energy normalization（基准论文明确指 Overdrive/Edge 能量天然高于 Neutral/Curbing，必须消掉 energy bias）。

**训练细节**：
- 优化器：SGD，初始 lr = 5e-5，每 3 epoch 若 train loss 未改善 ×0.8
- batch size 128
- 90/10 train-test split，**关键约束**：同一 production 不同 mic 的样本必须落同一 fold（防止 mic-augmentation leak；否则会高估泛化）
- 评估：5-fold CV 的 **balanced accuracy**（按类平均）

---

## 5 · 结果与可对比数字

### 5.1 核心结果表（论文 Tab. 3 复刻）

| Classifier | Annotated [All/Phones] | Nominal [All/Phones] | Strong Consensus [All/Phones] | Weak Consensus [All/Phones] |
|---|---|---|---|---|
| **ResNet18 (Pret.)** | 79.5 / 78.9 | 94.7 / 93.7 | 90.6 / 89.2 | 81.9 / 81.2 |
| **ResNet18** | **81.3** / 80.9 | 95.2 / 94.2 | 89.4 / 86.5 | 82.4 / 81.4 |
| ResNet34 (Pret.) | 80.3 / 79.9 | **95.3** / 94.4 | 90.9 / 89.8 | 81.5 / 80.6 |
| ResNet34 | 80.9 / 80.5 | 94.9 / 93.6 | 87.1 / 85.1 | 79.6 / 78.9 |
| XGBoost | 78.2 / 77.0 | 92.8 / 91.5 | 84.4 / 82.6 | 78.7 / 77.9 |
| Random Forest | 75.7 / 74.1 | 89.9 / 88.7 | 76.7 / 73.2 | 75.3 / 74.4 |
| KNN-1 | 74.8 / 74.6 | 88.2 / 88.0 | 80.0 / 78.9 | 74.6 / 74.4 |
| KNN-5 | 76.1 / 75.8 | 86.2 / 85.2 | 79.2 / 78.8 | 75.7 / 75.1 |
| SVM (RBF) | 69.6 / 67.9 | 78.2 / 75.9 | 80.9 / 77.4 | 70.5 / 68.2 |
| SVM (Poly.) | 53.7 / 53.0 | 64.1 / 63.0 | 47.6 / 47.2 | 52.5 / 51.1 |
| SVM (Lin.) | 50.2 / 48.8 | 57.7 / 56.4 | 47.0 / 45.9 | 48.2 / 47.3 |

**跨"只用手机"评估的鲁棒性**：同一模型在 phones-only 子集上性能仅轻微下降（例如 ResNet18 annotated: 81.3% → 80.9%），证明 mic-augmentation 让模型对设备差异稳健。

### 5.2 混淆矩阵（两个最佳配置）

**ResNet18 + Annotated (Tab. 4a, normalized)**：

|      | pred-N | pred-C | pred-O | pred-E |
|---|---|---|---|---|
| true-N | **0.92** | 0.04 | 0.03 | 0.01 |
| true-C | 0.13 | **0.74** | 0.06 | 0.07 |
| true-O | 0.09 | 0.05 | **0.74** | 0.12 |
| true-E | 0.02 | 0.04 | 0.09 | **0.85** |

→ 中性（Neutral）最容易分（92%）。Curbing & Overdrive 互相 6% 互换、Edge & Overdrive 11–12% 互换——符合声学相似性（Curbing 与 Overdrive 都是金属 mode，Edge 与 Overdrive 都是 full metal 仅 twang 不同）。

**Pret. ResNet34 + Nominal (Tab. 4c, normalized)**：

|      | pred-N | pred-C | pred-O | pred-E |
|---|---|---|---|---|
| true-N | **0.97** | 0.014 | 0.01 | 0.00 |
| true-C | 0.04 | **0.92** | 0.02 | 0.03 |
| true-O | 0.01 | 0.01 | **0.96** | 0.02 |
| true-E | 0.00 | 0.03 | 0.01 | **0.96** |

→ 当 ground truth 用 nominal 时，所有类 ≥ 92%，根本原因是 nominal label 不会被"听感"打折扣，分类器只需"听歌手意图是否被表达了"。

### 5.3 跨 pitch（half-octave bin）的平衡准确率（图 4，附录）

- ResNet18 annotated：除最低音区（< C3 因 Curbing/Overdrive 几乎唱不出），其余 ≈ 70–100%。D#5 以上看似下滑，是某些 fold 数据不足导致（balanced acc 单类无样本时 = 50%）。
- Pret. ResNet34 nominal：跨 pitch 平稳，仅 C5–F5 半八度最低约 70%。

### 5.4 ↔ 你的综述文档差异（要修订）

| 你的综述写 | 原文实际 | 修正建议 |
|---|---|---|
| "ResNet34 **95.3%** bal. acc" | ResNet18 **81.3%** annotated；Pret. ResNet34 **95.3%** nominal | 改为："ResNet18 81.3%（annotated 5-fold）/ Pret. ResNet34 95.3%（nominal 5-fold）" |
| "感知标注 κ ≈ 0.45" | Fleiss' κ = **0.45** ✓ | ✓ 一致 |
| "3752 样本, 4 歌手" | 4 singers, 3752 unique productions, 13335 mic-augmented samples | ✓ 一致，但加括号注"含 augmentation 共 13335" |
| "需能量归一化" | "loudness normalized and subsequently energy normalized" | ✓ 已通过 |
| "4 歌手，CVT 经验 ≥ 5 年" | s1/s3/s4 ≥ 15 年，s2 ~5 年 | 应改成"3 位 ≥ 15 年 + 1 位 ~5 年（论文一作）" |

---

## 6 · 可复现性 + 对你项目的启示

### 6.1 复现 checklist（你拿去建一个 `cvt_analyse/reproduce_hinrichs/` 即可）

- [ ] 下载 `Dataset_AutomaticVocalModeClassification.zip`（1.4 GB）from Zenodo 14276415
- [ ] 解析 annotation CSV（merge + 3 individual + 367 tied + 29 undecidable）
- [ ] **数据切分**：按 production id group 划分（不让同一 production 跨 fold），90/10
- [ ] **baseline 1：XGBoost**（Chen & Guestrin 2016 代码，参数默认）+ 手工特征（MFCC + alpha-ratio 等，对应你的 `01_extract_features.py`）
- [ ] **baseline 2：ResNet18 from-scratch + ImageNet pretrained**：mel-spec 输入，44.1kHz 重采样
- [ ] **预处理**：loudness norm → **energy norm**（必做）；CenterCropPad 到统一帧数；mean/std 标准化
- [ ] **训练**：SGD, lr=5e-5, ReduceLR×0.8/3epoch, batch=128, 5-fold CV
- [ ] **评估**：balanced accuracy；多 label（nominal + annotated + strong + weak consensus）四套对比
- [ ] **报告**：除平均准确率外，画半八度 bin 准确率（揭示低音区痛点）+ confusion matrix（揭示 Curbing↔Overdrive 互换）

### 6.2 录音侧复现清单（设备层，不是算法层）

如果你想做"加一组新 mic"或"改用高端设备"的对照实验，请按下面准备：

- [ ] **选型至少 2 路 + 1 路 mobile**：例如 ① Neumann TLM 102（专业） ② Behringer B-5（对照 Hinrichs） ③ iPhone 14（mobile baseline）；**避免只录一种 mic**
- [ ] **统一采样率到 44.1 kHz / 16-bit**：升采样到 44.1 kHz 是 OK 的（论文 MotorolaOne 升采样验证过）
- [ ] **每条 production 双 mic 同步录**：算法上 LNCC 对齐（[20] Yoo & Han 2009）；HN 论文 isolated 检查验证 100% 一致
- [ ] **录音环境记录**：SNR、距嘴 cm、是否回放演唱；这些 metadata 必须记下来（HN 论文没记 → 这是改进机会）
- [ ] **同时测一个 ground-truth mic**（高保真头戴或声学测量麦）作为另一组评估 baseline → 让你能 tell "phones-only 退化" 的根因

### 6.2 直接可用的"对照位"

1. **公开数据集基线对齐**：你现在 `hinrichs_mixed/` 在做同方向 —— 把这个数据集做成你 §17 决策树里 "4-mode 跨歌手泛化优先" 的可选 baseline；最好跑一遍 ResNet18 + XGBoost，对比你的 ~0.70 cross-singer acc。
2. **跨 mic 鲁棒性范式**：4 mic + 14K+ samples 这个 augmentation 是天然的"设备泛化压力测试"。把 iPhone/MotorolaOne 两份当作"个人手机场景"对照，对你 `data/IPhone/` 的实际部署有参考意义。
3. **共识子集做法**：当 Fleiss' κ 低（你工程报告里那个 κ=0.45 + 你 iPhone 标注问题），用 strong consensus / weak consensus 切片训练可以稳定 boost（本文 annotated 81% → strong consensus 90.6%）。
4. **nominal vs annotated**：你的训练 pipeline 里该有"双 ground truth"接口，分别训练、分别报告。下游用哪个要按场景。
5. **Curbing ↔ Overdrive 互换**：不论你的分类器还是 Hinrichs 的 ResNet18 ≈ 6–8%，说明这两 mode 在 mel-spec 上确实重叠；如果你做 onset-aware / GIF / WSN 特征（对应 §10）应能在这里补。
6. **mic-augmentation leak**：你 GroupKFold by singer 是对的，但如果你后续做"同一歌手不同 mic"实验，要做 production-level splitting，本文 §2.3 footnote 3 明确说了这件事。

### 6.3 你项目可能的"下一步实验"（来自 §4 Discussion / Limitations）

- 加更多歌手（最多 6 → 16）+ 加业余歌手（generalization）
- 用真实曲目片段代替 sustained arpeggio（先做 onset detection → 段分类）
- 收集更多标注者（目标 Fleiss' κ ≥ 0.6）→ 减小 undecidable 比例
- 在 strong consensus 上训练对照
- 引入 onset-aware 特征（论文引了 Brixen 2014 [3] 提示起音很关键）→ 应对 Curbing/Overdrive 互换

---

## 7 · 实验解构 (Design probes, 195 篇通用模板)

**本节回答的不是「这篇做了什么」，而是「为什么这么设计实验」。** 6 个固定探针 P1–P6 在每篇笔记里都会出现。

### P1 · 实验设计思路 (Why this design?)

作者的设计目标是 **"用同一组样本同时支持两种问题"**：

- **问题 A（annotated）**：分类器在听感上能复现标注者多少？→ 真实应用场景
- **问题 B（nominal）**：歌手在唱不同 mode 时留下多少一致声学线索？→ 教学 / 个体一致性

这两个问题只要一份数据集，但需要**两种 ground truth + 两套评估**才能讲清楚。这是个"花一份力气回答两个相关问题"的设计——资源受限条件下的常见做法（文章 §1 Aim and Contribution）。

对照组设置有讲究：作者没有选一个"基准模型+一种 ground truth"就完事，而是报告**4 套 ground truth × 6 类模型 × phones-only 子集**——一个 3D 实验矩阵，让任何读者都能定位"我是哪个评估条件下得到什么"。

> **判断**：这个设计好——明显有"先想清楚我想回答什么问题，再决定跑什么"，不是"先跑几个模型填表再说"。论文 §4 Discussion 里作者自己回到这个事实来解释 81% vs 95% 的大落差，没有回避。

### P2 · 实验过程 (How was it actually executed?)

精确执行链条里有 **5 个反陷阱动作**：

| 陷阱 | 防范动作 | 论文位置 |
|---|---|---|
| 歌手在低音 hold 不住会"漂回 Neutral" | 用 annotated label（不是 nominal），让分类器按"听感"学 | §2.3 + §4 para 1 |
| mic leakage（同一 production 跨 fold） | 按 production id group split，禁止同一 production 跨 train/test | §2.3 footnote 3 |
| Overdrive/Edge 比 Neutral 能量天然高 | loudness + **energy** 双归一化，**显式禁止**能量成为隐式特征 | §2.3 |
| 标注者的注意力疲劳 | 每人重标 ~50 个样本测 intra-rater κ；建议未来用 calibration/rest cycle | §4.1 |
| 数据集过大/数据过少 | 给出 strong consensus (1843) + weak consensus (3355) 两个切片，让"模式中心"与"边界样本"分开训 | §2.3 |

> **判断**：第 1 / 2 / 3 行是 **"实验报告会被拒的常见错误"**——作者全部显式做了处理。这正是"看起来经过深思熟虑"的标志。

#### P2A · 设备选型（为什么是这 4 个 mic？为什么不是单一录音棚？）

**显式动机**（论文 §2.2 自报）：
> "The smartphones' purpose was to provide a **natural augmentation** of the recordings, which can be **crucial to achieve generalization** for machine learning algorithms."

> "The basic setup was meant to **approximate the approach described in [2]** (Brixen et al. 2013 AES)."

**显式分组逻辑**：

| 设备组 | 具体型号 | 作者说明 | 在数据集里的角色 |
|---|---|---|---|
| **高保真电容 × 2** | Behringer B-5 + Stage Line ECM-40 | "high quality with **slightly different frequency responses**" | 给出 2 个互补的 ground-truth 级采样点，避免单一 mic 的频响陷阱 |
| **消费级手机 × 2** | iPhone + MotorolaOne | "capture the audio in a **more realistic scenario**" | 提供真实部署场景的"in-the-wild" 视角 |

**implicit 设计取舍**（论文未明说但可推）：

| 决策 | 为什么这么做（合理推断） |
|---|---|
| **不上专业级 Neumann / DPA / Sennheiser MKH** | ① 与 [2] Brixen 2013 范式对齐（同期 AES 工作同样用法） ② 预算限制 ③ "professional vocal mic 在论文里反而是过度工程化" —— 数据集的可复用性下降 |
| **不用 close-talking 头戴麦** | ① 用户真实唱歌学习时几乎不用头戴麦 ② singer 在家练就是手机距 30–80 cm 拾音 ③ head-mount mic 让"歌手喉部位置"被录音离过近，反而不真实 |
| **电容 + 手机 4 mic 而非单 mic** | ① mic-augmentation = 让模型学到 "mode-invariance" 而非 "mic-biased feature"；② 单一 mic 模型在新 mic 上会雪崩；③ 4 mic 给出 14k+ samples 的天然 augmentation —— 比 SpecAugment 这种算法 augmentation 物理意义更强 |
| **统一到 44.1 kHz / 16-bit** | ① iPhone 原生 44.1 kHz ② MotorolaOne 原生 16 kHz 升采样 ③ CNN 训练统一频谱；代价：升采样信息上界 16 kHz，但 mode 区分关键在 < 8 kHz，**够了** |
| **不录音到演播室声学处理** | ① 真实学唱歌者在自己房间 ② 处理过的干声会丢掉房间自然混响，模型训出来反而不实用 ③ phones-only 子集评估专门应对这个现实 |
| **不录音棚同期录音歌手-标注者对照** | ① 标注者居家自行录音 ② 减少 Hawthorne 效应（被观察时表现不同） ③ 但代价：标注者疲劳不可控 → 见 P2 第 4 行 |
| **不录同期 EGG / 喉镜** | ① Hinrichs 这篇不与 Aaen/McGlashan 共用硬件 ② 不过同期 Leppävuori 2021 已有 MRI 数据 ③ **这是一个明确的研究空缺**：未来 CVT × 声门激励联动还有工作可做 |
| **不做专业 head-mounted room mic 对照** | 走 "既不专业、也不刻意弱化" 的中间路线 —— "realistic scenario" |

> **判断**：作者做了一个**"克制的设计"** —— 用 [2] Brixen 2013 那种「学术录音 + 消费级」混合范式，**而不是「最豪华录音」范式**。这是 **"研究目的 ≠ 工程目的 ≠ 商业产品目的"** 的清醒分层：研究要的是 "音频信号到 mode 的可学习映射"，**不是**"Neumann mic 的高保真效果能否复现"。

#### P2A 反向：作者没做但可以做的（潜在提升空间）

- ❌ 没拉一个单独的"close-talking 高保真对照"组 → 没法知道"远场 vs 近场哪种特征更稳"
- ❌ 没标注 mic 与歌手的距离 → 不能分析距离对 LTAS 高频能量（metal 指标）的衰减
- ❌ 没测 mic clipping / 风噪 / 手机壳谐振差异 → phones-only 子集下降 < 0.5 pp 是个乐观估计
- ❌ 没标记房间噪声 (SNR) → 4 mic 之一（比如 MotorolaOne 最便宜）可能会在某次录音饱和

> **判断**：这 4 个 ❌ 都是 **「作者在 Discussion §4 Limitations 没写出来的潜在弱点」**——只有做"复现并改进"的人会发现。**你如果用这套数据集做后续工作**，在这些点上做补强就是 straight-forward 增量。

### P3 · 实验结果 (The verdict)

**Headline 数字**：
- **annotated: 81.3% balanced acc**（ResNet18, from-scratch）—— 这是给"想做事后听感分类"的读者的答案
- **nominal: 95.3% balanced acc**（Pret. ResNet34）—— 这是给"想验证歌手意图 vs 声学一致性"的读者的答案
- 两者差距 14 pp，直接量化了"标注噪声 vs 真实信号"的边际贡献

**重要不变量**（cross-condition stability）：

- ResNet18/34 vs from-scratch：差异 ≤ 2 pp——说明**数据量已足以盖过预训练收益**
- Annotators intra-rater κ 0.68–0.77，Fleiss' κ 0.45——**公认是 substantial agreement 边界值**，作者没有回避
- phones-only subset 损失 ≤ 0.5 pp——**mic-augmentation 真的生效**

> **判断**：报告里所有"重要数字"都被作者追溯到一个因果假说（如 81 ↔ 95 的差被解释为"标注者不如歌手懂自己"），不是单纯堆数字——好。

### P4 · 对比实验的选型 (Why these comparators, not others?)

作者跑了 **6 类基线**，选型明显有"分层覆盖"逻辑：

| 模型层 | 为什么选 | 它代表什么 baseline family |
|---|---|---|
| XGBoost（Chen&Guestrin 2016 实现） | 与 CVI `sol2023` 同款 — 直接可比 | **手工特征 / GBM**（与论文可比性） |
| Random Forest | 最强树模型兜底 | **Bagging 树**（与 XGB 对照梯度提升） |
| KNN-{1,3,5,7} | 4 个 k 值扫描 | **Instance-based / 无参数**（特征有效性上限） |
| SVM (RBF / Poly / Linear) | 三种核一次性 | **核方法 / 线性**（ResNet 替代可行性上限） |
| ResNet18 (from-scratch + Pret.) | ImageNet 预训练 vs 不预训练对照 | **深度卷积 baseline**（音频端到端） |
| ResNet34 (from-scratch + Pret.) | 与 ResNet18 对照深度影响 | **更深网络的边际** |

**为什么不选/不报这些**（这是"看起来经过思考"的另一面）：

- ❌ 没有 HuBERT/wav2vec2 SSL——因为这是 2024 年后才"自然"出现在音频基线里的东西；本文 2026 EvoMUSART 接收，**作者可能刻意把 SSL 留给 follow-up**，避免与 baseline 论文喧宾夺主。这是一个**克制**而不是"漏"。
- ❌ 没有 onset/spectrogram-based 强手工特征如 GIF / LTAS——但在 Discussion §4 明确指出 [3] 提示起音对 mode 区分关键，**给后续工作留门**。
- ❌ 没有 per-singer leave-one-out（Hinrichs 后续若公开这些 scripts 有可能补）——目前 GroupKFold 切分以 production 为单位，不显式做 LOO。

> **判断**：选型是 **"cheap-to-strong 覆盖 + 直接对照前作"** 两条原则并存，不是随机堆叠。"应该报而没报"的项目作者都把门留好了。

### P5 · 评估指标选型 (Why these metrics?)

**指标 = balanced accuracy across 5-fold CV**，理由作者没显式说但可推：

1. **balanced accuracy 而不是 plain accuracy**：因为 nominal Neutral 占 1605/3752 = **42.8%**，远多于其他 mode。如果报 plain accuracy，模型只要"猜 Neutral"就能拿 43% 上限的 baseline，**会掩盖 Overdrive/Edge 等小类的真实表现**。balanced 才有可比性。
2. **5-fold 而不是 hold-out**：数据集仅 3723 标注样本，单 90/10 split 会有 ±5% 的方差；5-fold 平均更稳定。
3. **phones-only 额外报**（不是替换）：因为 mic 是 augmentation，不是 nuisance——单独报 phones 数据可以问"模型是不是只在电容麦上学到了什么，到手机就废？"——明确不。
4. **报告 strong vs weak consensus**（不是只选其中一个）：因为这两者是 **"模式中心 vs 模式边界"** 的实验切口；如果只用 merged annotation，bias 就被掩埋了。

> **判断**：4 个 ground truth 全部报告——这是 **"用评估矩阵抵抗 cherry-picking"**，是评审最爱的信号。

**还可以更细但作者没做的**（helpful critique）：
- 没有 per-vowel 准确率（论文 §Tab.1 列出了 vowel 受限，但没看 vowel-specific 准确率）
- 没有混淆矩阵 paired t-test / McNemar 测试——数字都是点估计，没给置信区间
- 没有 onset-offset 段切分评估——作者给的样本都"无 onset/offset"，模型也不可能学到起音

### P6 · 为什么"应该被信 / 做得好" (credence) — 哪怕 0 引用

| Credence 轴 | 在本文的证据 |
|---|---|
| **数据诚实** | 数据 download 后，3 位标注者 + 1 个 random repeat 测 intra-rater κ；29 个 undecidable 公开；ExcludedSamples 单独公开供未来"唱错"研究 |
| **方法诚实** | 显式给能量归一化的理由；显式承认 mic leakage 风险；显式报 strong/weak consensus 的样本数下降对结果的稀释 |
| **比较诚实** | 没用 cherry-pick 单一 ground truth；把 ResNet18 (81.3%) 和 Pret. ResNet34 (95.3%) 分别交代清"哪个用什么 ground truth"；不直接比较 `sol2023` 的 68.6% 与自己 81.3%（因为 ground truth 定义不同）|
| **失败诚实** | Discussion §4 自己指出 "lower-pitch 准确率塌方"是真实问题，没有回避；Fleiss' κ=0.45 作者承认为 substantial，但内部分析表明这是"低音模式难标注"而不是"标注协议差" |
| **复用诚实** | 数据 CC BY-NC 4.0；md5 公开；readme 写在 Zenodo；baseline 代码（PyTorch 2.3.0）方法细节全部在论文内可复现 |
| **可证伪** | 数据集公开 + baseline 完全开源 → 任何人可直接复现 81.3% / 95.3%，可证伪 |

> **判断**：当一篇新 paper 0 citation 时（EvoMUSART 当时还没正式出版），credence 唯一来源就是「作者在论文里愿不愿意写 transparent failure」。本文至少 4 处主动写自己的失败（D5+ 数据不足、低音塌方、Fleiss κ 边界、main author = s2 自己），是 **高 credence evidence**。

### 关键反思（你想在自己的论文里用同样思路时的 checklist）

在你自己的 `cvt_analyse/` 写论文时，**按 P1–P6 反向自问 5 问**：

```
[ ] P1：我的实验到底在回答哪 1–2 个具名问题？
[ ] P2：我有没有显式处理 mic leakage / energy bias / label noise 这三类坑？
[ ] P3：我能给出 ≥1 个 headline 数字 + ≥2 个 cross-condition 不变量吗？
[ ] P4：我选的 baseline 是否"覆盖了从弱到强"而又不喧宾夺主？
[ ] P5：我有没有报告 ≥2 个 ground truth 或 ≥2 个评估条件来防止 cherry-picking？
[ ] P6：Discussion 里我敢写自己的 ≥3 处失败吗？
```

> **P6 是区分「认真设计」和「凑数实验」最准的探针**——审稿人信不信一篇没有成熟失败描述的工作，往往取决于作者敢不敢承认。

---

## 8 · 名词 / 术语解释 (Glossary · 195 篇通用模板)

> **三层划分**：
> - **T1** = 本文内部特别定义（仅 Hinrichs 2026 这篇用，论文后续通常沿用）
> - **T2** = CVT / EVT 声乐体系术语（195 篇综述文档里都会遇到，必须早固化）
> - **T3** = 通用音频 / ML / 信号处理术语（工程同学也熟悉，但给出检索友好定义便于 grep）
>
> 每条格式：**主题词**（中文 · English）— 1 行定义 — 1 行「为何重要」钩子。

### T1 · 本文内部定义

- **production**（歌唱事件 · a unique sung vowel）  
  歌手在某一 mode 下、某 pitch 处，唱出一个独立的 vowel 单元。一条 production 通常被 4 个 mic 各采一次 → 同一 production 在数据集里有 4 个 audio samples。  
  *为何重要*：本数据集里 "样本数 3752 vs 13335" 的差就是 production 数 vs sample 数；后续做 train/test split 必须按 production id group，**不让同 production 跨 fold**（否则就是 mic leakage）。

- **nominal label**（名义标签 · intended singing mode）  
  歌手在录音前被要求唱的 mode。论文明确：这是「意图」而非「听感」。  
  *为何重要*：分类器在 nominal label 下能拿 95.3%，在 annotated label 下只能 81.3%——这 14 pp 的差距就是「歌手意图 vs 听者听感」的可量化差。

- **annotated label**（听感标签 · majority-vote expert annotation）  
  3 位标注者独立听每条音频投票后，多数票得到的 mode；367 个无多数的用 nominal 作 tie-breaker，仅当 nominal 也 ≥2:2 时能用，余 29 个 undecidable 被排除。  
  *为何重要*：训练分类器应用 annotated label，反映「真实分类需求」（用户问：这段听起来像哪种 mode）。

- **strong / weak consensus subset**（强/弱一致子集）  
  strong = 所有标注者一致（1843 productions，看作「模式中心」）；weak = 允许 1 票不一致（3355 productions，看作「模式边界」）。  
  *为何重要*：当你怀疑标注噪声拖累模型，先在 strong consensus 上训练看准确率提升幅度——本论文 strong 上 90.9% (Pret. ResNet34) vs full 80.9%。

- **phones-only subset**（手机子集）  
  仅用 iPhone + MotorolaOne 两路手机采的样本评估的子集。  
  *为何重要*：是「设备泛化」压力测试——证明模型不是只在电容麦上学到了什么，到低端 mic 同样有效。

- **ExcludedSamples**（排除样本 · in Zenodo repo）  
  标注前发现「未正常发声」的样本，被主数据集剔除，但 Zenodo 上单独提供供未来研究（如 "唱错检测"）。  
  *为何重要*：说明作者**没有把数据丢黑箱**，对 negative samples 保留诊断价值。

### T2 · CVT / EVT 声乐体系术语

- **CVT**（完全发声技术 · Complete Vocal Technique）  
  Cathrine Sadolin 创立的流行 / 商业唱法教学体系，目标是把「健康发声的任何声音」用一套术语 + 物理动作解释清楚。  
  *为何重要*：本论文以此为分类目标；你的 `cvt_analyse/` 项目所有 4-mode 分类都基于这个体系。

- **vocal mode**（发声模式 · 4 类离散术语）  
  CVT 把人声按声音特征离散为：**Neutral / Curbing / Overdrive / Edge**。不是刚性分类而是「色带」（color ray），边界是渐进的。  
  *为何重要*：本文所有实验都是预测这 4 个类的某一种 ground truth。

- **Neutral**（中性模式）  
  无 metal、可以有少量 hold 与 twang；CVT 里唯一允许**全 vowel 集**的 mode。  
  *为何重要*：本数据集里最频繁（42.8% 的 nominal production）。

- **Curbing**（克制模式）  
  「reduced metallic mode」——有 metal 但加了 hold（hold = 身体后缩 / 抑制感），**不使用 twang**。  
  *为何重要*：vowel 受限（只有 3 个：/'ɪ/, /'ɒ/, /'ʌ/）；跟 Overdrive 在混淆矩阵里有 6–8% 互换——模式中心难以区分。

- **Overdrive**（过载模式）  
  「full metallic mode」——全部 metal，无 hold；CVT 规定**男声上限 C5、女声上限 D5**。  
  *为何重要*：vowel 受限（EH, OH 两个）；Edge 的混淆来源之一。

- **Edge**（边缘模式）  
  Overdrive + twang = 最尖锐、嘶声感最强的金属模式；常见于 hard rock belting 顶峰。  
  *为何重要*：在 2–6 kHz 频段有强能量（声学线索：嘶声），跟 Overdrive 在混淆矩阵 11–12% 互换。

- **metal / hold / twang**（金属度 / 持感 / 鼻咽收紧）  
  CVT 三轴特征，共同决定 mode 位置：  
  - **metal** = 声音尖锐、明亮，常在喊类声音中听到  
  - **hold** = 「hold back」的体感，听起来像呻吟的「抑」  
  - **twang** = 鸭叫声音色，多家教学法都用的术语  
  *为何重要*：四 mode 由这三轴的不同组合决定——Neutral 无 metal；Curbing 部分 metal + hold，无 twang；Overdrive 全 metal，无 twang；Edge 全 metal + twang。

- **necessary twang**（必需的鼻咽收紧 · minimal twang required）  
  CVT 哲学：只要发声就有最低限度的 twang，是嗓音健康的标志。  
  *为何重要*：解释了 mode 间边界的连续性 —— 因为「必要 twang」是梯度而非开关。

- **density**（密度 · reduced / full）  
  CVT 用来描述声音「饱满 / 空洞」的属性；reduced density 比传统「mix register」更精确。  
  *为何重要*：Aaen 2019 提出 laryngeal tilt 是 density 的物理机制，对应主题文献 `aaen2019laryngeal_tilt`。

- **EVT / Estill Voice Training**（Estill 发声训练体系）  
  Jo Estill 创立的另一派声乐体系，用 6 qualities（Speech / Falsetto / Sob / Twang / Opera / Belt）描述发声；CVT 的 4 mode 与 EVT 的 6 quality 部分可对应（综述文档 §15 有映射表）。  
  *为何重要*：你综述文档里有专门 §6 EVT 文献；做跨体系标注映射时必备词汇。

### T3 · 通用音频 / ML / 信号处理术语

- **balanced accuracy**（平衡准确率）  
  每类的 recall 取算术平均。适合类别不平衡数据；balanced(acc) = (Σ per-class recall) / K.  
  *为何重要*：本论文所有 headline 数字都是 balanced accuracy，因为 Neutral 占 42.8%——plain accuracy 会高估。

- **Fleiss' κ**（Fleiss 多评分者一致性系数 · Fleiss' kappa）  
  衡量多个评分者对多分类一致性的统计量；区间 [-1, 1]，>0.4 算 substantial，>0.6 substantial-to-almost-perfect.  
  *为何重要*：本论文 Fleiss' κ = 0.45（边界 substantial）——是后续讨论「标注噪声拖累模型」的核心数字。

- **intra-rater agreement**（评分者自一致性）  
  同一评分者给同一样本两次，结果的一致度（κ 或 percent agreement）。  
  *为何重要*：3 个标注者的 intra-rater 在 0.68–0.77，比 inter-rater (0.61–0.65) 高——说明**评分者内部比相互之间更一致**，疲劳是合理担忧。

- **XGBoost**（极端梯度提升 · eXtreme Gradient Boosting）  
  Chen & Guestrin 2016 提出的梯度提升树实现；常见 ML baseline。  
  *为何重要*：本论文里**手工特征族**的代表，与 CVI `sol2023` 直接可比。

- **ResNet18 / ResNet34**（残差网络 18/34 层 · Residual Network）  
  He et al. 2016 提出的卷积神经网络，通过 skip connection 让深层可训练；ImageNet 预训练权重常用作迁移起点。  
  *为何重要*：本论文端到端 mel-spec baseline；18 vs 34 验证「更深是不是更好」——结论是 in this dataset, no.

- **Pret. / from-scratch**（预训练 vs 随机初始化）  
  Pret. = 用 ImageNet 权重初始化再 fine-tune；from-scratch = 随机初始化从零训练。  
  *为何重要*：本论文里 Pret. 与 from-scratch 差异 ≤ 2 pp——说明**数据集够大，不再需要 ImageNet 转移**。

- **balanced accuracy across 5-fold CV**（5 折交叉验证平衡准确率）  
  5 折划分 → 5 次 test → 平均，per-fold 各算 balanced accuracy。  
  *为何重要*：避免 90/10 split 的方差，给更稳定指标。

- **GroupKFold by production id**（按 production 分组 K 折）  
  K 折时同一 production 的所有 mic 样本都落在同一 fold——防止 mic leakage。  
  *为何重要*：你工程里也是同款（按歌手 group）；按 production group 是更严的版本，**比 singer-group 更不容易作弊**。

- **LNCC**（局部归一化互相关 · Locally Normalized Cross-Correlation）  
  Yoo & Han 2009 提出的时间序列对齐算法，用于本数据集从 Behringer 主样本切出其他 mic 对齐段。  
  *为何重要*：作者报告 isolated 100% 一致 + 大量聆听过未发现错切——non-trivial 信号工程问题有交代。

- **loudness / energy normalization**（响度 / 能量归一化）  
  loudness = 感知响度归一；energy = 信号能量峰值归一。本论文两次连用。  
  *为何重要*：消掉 Overdrive / Edge 天然能量高的"隐式特征 bias"——这是 ML 工程教科书级的坑处理。

- **LNCS**（Lecture Notes in Computer Science · Springer 丛书）  
  Springer 计算机科学会议论文集丛书；EvoMUSART 2026 论文以 LNCS 16523 形式发表。  
  *为何重要*：不是顶级期刊，但是**完整 peer review + Springer 索引** 的会议论文集——比纯 arXiv 论文多一层 credence。

- **condenser microphone**（电容麦克风 · studio-grade mic）  
  用电容换能器拾音，灵敏度高、频响宽，是录音棚主流（如 Behringer B-5、Neumann U87）。  
  *为何重要*：本论文用 Behringer B-5 + Stage Line ECM-40 这一对**互补电容麦**——"slightly different frequency responses" —— 单一 mic 的频响偏置（mic-coloration）会被无意中学成模型特征。

- **dynamic range / frequency response**（动态范围 / 频响曲线）  
  mic 在不同频率上的灵敏度曲线。任何 mic 都不是"理想平直"；所以**多 mic 组合做 augmentation** 比单 mic 更鲁棒。  
  *为何重要*：Edge mode 的高频"嘶声"在 mic 频响倾斜处会被放大或抑制，单 mic 容易把 mic 偏置当成 mode 特征。

- **phones-only subset**（手机子集 · mobile-mic-only evaluation）  
  仅评估 iPhone + MotorolaOne 录音；用于测试「模型在消费级 mic 上是不是仍可用」。  
  *为何重要*：HN 论文里 phones-only 准确率下降 < 0.5 pp = 「跨设备完全鲁棒」——证明 mic-augmentation 真的学到 mode-invariant 特征。这是你做"自己手机唱歌教学"应用的关键证据。

- **natural augmentation**（自然增广 · vs SpecAugment 等算法增广）  
  用多 mic / 多设备 / 多录音环境对同一 content 的多次采录作为 data augmentation；与频率 mask、时间 mask 等算法增广互补。  
  *为何重要*：HN 论文 §2.2 显式说要的就是这种「自然增广」——论文说 "can be **crucial** to achieve generalization"。

- **LNCC-based segmentation**（基于局部归一化互相关的段切分）  
  当同一条 production 被多 mic 同时录时，用 LNCC（Yoo & Han 2009）时间对齐算法切出各 mic 对应段。  
  *为何重要*：让你不用手工切 14k 段（仅 Behringer 手工切，其他三 mic 自动）。

- **SNR**（信噪比 · Signal-to-Noise Ratio）  
  信号功率 / 噪声功率的分贝数；>40 dB 算干净录音。  
  *为何重要*：HN 论文**没有**给出每条录音的 SNR，是改进机会。MototorolaOne 廉价 mic 在安静环境 SNR 也不一定差，但在房间空调 / 电脑风扇声场景 SNR 会掉。

---

## 9 · 待办与链接

- **§ 引用修复**：把综述文档 `§2 必读核心` 与 `§5 CVT 自动分类` 改成"ResNet18 81.3%（annotated）/ ResNet34 95.3%（nominal）"。**（已在交付时同步 patch 完成）**  
- **§ 数据集下载**：你也可借 Zenodo API 直接拉 csv + wav 文件（file list 见 Zenodo 页面，单文件 1.4 GB）
- **§ 复现工程化**：建议在 `cvt_analyse/external/hinrichs2026/` 建子目录，不要污染 `hinrichs_mixed/` 的私有数据流。
- **↔ 关联文献**：与笔记中阅读的 §`aaen2021deconstructing_timbre`、`sol2023cvt_xgboost`、`brixen2014onset_features`、`leppavuori2021mri_vocal_modes` 互补。
- **§ 批量推进**：本节 P1–P6 探针清单 + §8 Glossary 三层结构是后续 194 篇笔记的通用骨架——你看完本节感觉 OK 后，按 Top10 序继续 `sol2023cvt_xgboost`。
- **↔ 跨域方法论映射**：见 `paper/notes/_ad_hoc/fluid_fan2024.md` §B1（**Fluid 启示**）：mel-spec 是"连续 token"，与 VQ-phoneme 比有 Fluid §5.1 实证支持的 scaling 优势；你这条"端到端 mel-spec + ResNet18"路线**与 Fluid 的 continuous-token 路径同源**——下一步可尝试 MAR-style diffusion head（Fluid §4）看能否突破 85% acc。详见 ad_hoc/fluid_fan2024.md B1 结论 1。
- **↔ 早期奠基**：见 `paper/notes/Tier_A_core/proutskova2013phonation_detection.md`（phonation detection 鼻祖, 2013 JNMR）：**63% 是 phonation 检测在 2013 年的"上界"**——你的 81% 用了 18× 数据 + 端到端 mel-spec + ResNet，进步是真实的。详见 proutskova2013 §5.4 cross-paper baseline 对照表。
- **↔ OD vs Edge 喉镜真值**：见 `paper/notes/Tier_A_core/aaen2017overdrive_edge_belting.md`（CVT OD/Edge 学术化起点, 2017 J Voice）：**paired within-subject 20 歌手，5 维评估 4 H 全 reject**——证明 OD 和 Edge 在**声门上结构（supraglottic）**系统性渐进收紧：Edge ventricular folds 覆盖声带 52/72 vs OD 29/72，larynx height 66 vs 38。**重要启示**：OD-Edge 区分**F1 频率重合**（male ~250Hz / female ~500Hz）——所以 **F1 是 OD/Edge 分类的"无用特征"**，必须用 F2-F4 或 EGG/CPP。详见 aaen2017 §5.2 + §6.2 #11.
- **↔ Curbing 完整证据链**: 见 `paper/notes/Tier_A_core/thuesen2017curbing_metallic_inbetween.md`（CVT 4-mode 第 3 mode 完整 5 维实证）：**C 在 3 kHz 显著跌落 (singer formant 缺失)**——Hinrichs 81% 中 C 类别可能受 singer formant region 弱化影响，下一步**特征工程加 singer formant region 能量补偿**预计可提升 C 类别 acc 3-5%。详见 thuesen2017 §4.6 + §5.3.
- **↔ OD vs Edge 喉镜真值**：见 `paper/notes/Tier_A_core/aaen2017overdrive_edge_belting.md`（CVT OD/Edge 学术化起点, 2017 J Voice）：**paired within-subject 20 歌手，5 维评估 4 H 全 reject**——证明 OD 和 Edge 在**声门上结构（supraglottic）**系统性渐进收紧：Edge ventricular folds 覆盖声带 52/72 vs OD 29/72，larynx height 66 vs 38。**重要启示**：OD-Edge 区分**F1 频率重合**（male ~250Hz / female ~500Hz）——所以 **F1 是 OD/Edge 分类的"无用特征"**，必须用 F2-F4 或 EGG/CPP。详见 aaen2017 §5.2 + §6.2 #11.
- **↔ Curbing 完整证据链**: 见 `paper/notes/Tier_A_core/thuesen2017curbing_metallic_inbetween.md`（CVT 4-mode 第 3 mode 完整 5 维实证）：**C 在 3 kHz 显著跌落 (singer formant 缺失)**——Hinrichs 81% 中 C 类别可能受 singer formant region 弱化影响，下一步**特征工程加 singer formant region 能量补偿**预计可提升 C 类别 acc 3-5%。详见 thuesen2017 §4.6 + §5.3.

---

## 10 · 思考（与解读会话同步沉淀的 Q&A）

> **本节来源**：2026-07-17 解读会话中，针对 §4.3 注释矩阵、§5.2 混淆矩阵、§3 模式连续性的延伸推理。
> 目的是把"读完笔记后第一反应想到什么 → 为什么这么反应 → 怎么用"沉淀下来，让后续 194 篇笔记都能复用这个推理骨架。
> 形式：3 轮对话，按"问题 → 关键证据 → 推论 → 工程含义"四步走。

### 10.1 · "漂回"是什么意思？怎么得到的？

**Q1**：原文第 99 行写的"Curbing 漂回 Neutral（101/621 = 16%）"——"漂回"具体指什么？101 和 621 怎么来的？

**A**：**"漂回"是对混淆矩阵方向性的一种叙事简称**。把 §4.3 复刻的 Tab.2 行加和归一化后，Curbing / Overdrive / Edge 的样本都有显著比例"漂"到了比自身更"基础"的 mode 上：

| 漂移方向 | 分子 | 分母（行加和 = nominal 该类总数） | 比例 |
|---|---|---|---|
| Curbing → Neutral | 101 | 471 + 101 + 20 + 29 = **621** | **16.3%** |
| Overdrive → Neutral | 104 | 462 + 104 + 22 + 71 = **659** | **15.8%** |
| Edge → Overdrive | 71 | 723 + 71 + 31 + 13 = **838** | **8.5%** |

**为什么叫"漂回"**：漂移有**方向性**，总是从更难、更金属的模式往更基础、更省力的模式滑——Neutral 是唯一允许全 vowel 集的模式（§8 T2 层 Neutral 词条），对声带压力最小，所以是"漂"的引力中心。

**为什么这个数字卡住 ResNet18 的 81.3%**：
1. nominal ↔ annotated raw agreement 只有 **86.9%**（§4.3），即 13% 的标签冲突；
2. 模型用 annotated 训练，ground truth 本身有 13% 结构性噪声；
3. 训练目标的天花板 ≈ 100% − 13% ≈ 87%；
4. 叠加 Fleiss' κ = 0.45（§4.3）的标注者间不一致；
5. 实际 ResNet18 + annotated 5-fold CV = **81.3% balanced acc**，正好落在噪声上限附近；
6. 而 nominal 训练没有这个噪声 → Pret. ResNet34 = **95.3%**。

**所以 81.3% 不是模型能力问题，是 ground truth 本身就这么乱**——这是 §6.2 第 4 条 + §6.3 第 5 条选择双 ground truth 报告的根本理由。

### 10.2 · 这是否意味着 4 种发声模式的边界是模糊的？

**Q2**：基于这种 13% 的标签冲突，4 个 mode 之间的边界是模糊的吗？

**A**：**是的，但"模糊"在不同维度上含义不同，需要拆开讲才不会失真**。

**模糊的三个独立证据**：
- **感知层**：Fleiss' κ = **0.45**，排除最低 24 个半音后爬到 **0.54**——3 位受过 CVT 训练的专家互相能达成的共识才"substantial"边界，离"almost perfect"（>0.6）还差一截（§4.3）。
- **数据层**：nominal ↔ annotated raw agreement **86.9%**、balanced **82.7%**（§4.3）。
- **模型层**：Pret. ResNet34 nominal 95.3% vs annotated 80.9%，**14 pp 差距全部由"标签噪声"贡献**（§5.1）。

**模糊的三种含义**（分别对应不同的设计含义）：

1. **标签空间是色带而非刚性分类**：CVT 自己就承认 mode 由 hold / twang / metal 三轴**连续量**定义（§3 + §8 T2 层），离散 mode 只是色带上的"教学锚点"。
2. **漂移有方向性，不是随机噪声**：总是向 Neutral 漂（Tab.2 矩阵的不对称性），这是歌手**声带物理极限 + 训练不足**的反映，不是标注错。
3. **模式中心 vs 模式边界，混淆程度不对称**：strong consensus（1843 条，标注者 100% 一致）vs weak consensus（3355 条，允许 1 票不一致）——ResNet18 在 strong 上能从 81.3% → **89.4%**（§5.1）。模式中心清楚，模式边界本身就糊。

**模糊程度更细的不对称性**（§5.2 Tab.4a 复刻的混淆矩阵）：
- **Neutral 最孤立**（92% 自正确率），跟其他三类的错分都 ≤ 4%——它声学上最独特；
- **Curbing / Overdrive 互错 6%**——两者都"有 metal 但 twang/hold 不同"，声学上邻近；
- **Edge / Overdrive 互错 11–12%**——两者都是 full metal，区别只在 twang 是否激活；
- §9 引到的 `aaen2017overdrive_edge_belting` 进一步证明 OD/Edge 在 **F1 频率上重合**（male ~250Hz / female ~500Hz），连声门 source 都几乎一样，差别只在声门上结构（ventricular fold 闭合程度、larynx 高度）。

**工程化结论**：
1. 4 个 mode 不是离散类，是连续色带上的"标签锚点"——CVT 自己就承认（§3 + §8 T2）。
2. 模糊有方向性：总是向 Neutral 漂、从不向 Edge 漂——用 annotated 训练时，"分类错误"绝大多数是**低估 metal / twang 程度**（判成更基础的 mode）。
3. **不要把"突破 81%"作为模型目标**——那等于把"边界模糊"当 bug 修，实际上它是 feature，反映人声发声机制的真实连续性。
4. 更现实的目标分层：nominal（95%+） / annotated（81–85%）/ strong consensus（89–90%）三档分开报，对应不同应用场景。
5. 突破 annotated 上限的真正杠杆是**引入 onset-aware 特征**（§6.3 第 5 条 + §9 倒数第 3 条：GIF / WSN / F2-F4 / EGG/CPP），不是换更大的模型。

### 10.3 · 这种连续性对各类声学模型设计有什么作用？

**Q3**：基于"4 mode 是连续色带、模糊有方向性、OD/Edge 在 F1 重合"这些事实，对语音合成、音乐合成、VC 这类声学模型设计有什么具体含义？

**A**：**核心推论：人声不是离散符号系统，而是连续物理系统的离散观测。把 mode / style / technique 当离散 token 输入的模型，都在偷偷把连续的物理信号压缩成不可逆的离散决策边界——这是数据利用效率的下界，也是泛化能力的瓶颈。**

**对各类模型的具体杠杆点**：

#### (a) 语音合成 / 歌唱合成（SVS / TTS / DiffSinger / VISinger）

1. **离散 mode token 应当被替换为连续 latent**：把 `mode id embedding` 换成 **(hold, twang, metal) ∈ ℝ³** 的连续向量输入，训练时加高斯扰动避免过拟合边界，inference 时可"插值"出 CVT 没定义的中间色（如 belting with 30% twang）。§9 第 4 条链接的 `fluid_fan2024.md §B1` 已经从另一条路（mel-spec continuous token）独立得出同源结论。
2. **生成器需要 mode-anchor 抵抗数据分布塌缩**：§4.2 表里 Neutral 占 42.8%，是数据分布主峰——生成器容易"中性化"。应对：mode-balanced loss，或用 Hinrichs annotated 数据蒸馏一个 mode classifier 当 discriminator（不判真假，判 mode 落点）。
3. **onset-aware 特征是 mode 区分关键**：metal 模式的 onset 包含 ventricular fold 闭合 burst noise，twang 模式包含声门收紧高频 transient——这些在稳态谱里没有，必须显式建模（GIF / WSN / Spectral flux onset signature）。这是 §6.3 第 5 条 + §9 倒数第 3 条提示的方向。

#### (b) 语音转换（VC，含 RVC 主线）

1. **"音色"实际是 mode + singer × mic × room 的混合 latent**——RVC 现有解耦（content + timbre + prosody）少一个 mode 轴。所以**转换后容易"中性化"**，本质是 mode latent 被压回数据主峰。
2. **最小可行性改动**：在 HuBERT content encoder 之外并行一个 **mode encoder**（小 ResNet18 在 Hinrichs annotated 数据上预训练，输出 (h, t, m) 3 维），用 FiLM 注入 generator，加 mode-reconstruction loss——1–2 周可跑出 baseline。
3. **mode conversion 不该是分类任务**：是连续参数空间的插值 + 重新合成。训练目标用 (h, t, m) 上的 MSE / smooth-L1，不用 cross-entropy；FiLM 注入代替 embedding lookup。
4. **mic-augmentation 范式直接迁移**：§4.1 设计的 4-mic 范式（2 电容 + 2 手机）应当被 RVC 训练数据采用，避免 studio mic 单点频响偏置。`cvt_analyse/reproduce_hinrichs/` 跑一遍 ResNet18 + XGBoost baseline，可直接给 §17 决策树加 4-mode 跨歌手泛化对照基线。

#### (c) 音乐合成 / 数字人声建模（MusicLM / AudioLDM / Jukebox）

1. **离散 token 范式不够用**：MIDI note + velocity 离散，但 mode 连续。text-to-continuous-mode 接口应当支持（如 "male voice with 80% metal, 30% twang, no hold"），SVS 的 note-level mode 控制应改成 **frame-level**（mode 在一个 note 内可能变化）。
2. **mode-anchor guidance 抵抗 collapse**：diffusion / GAN 类生成器在 mode-conditional generation 时倾向 collapse 到 Neutral——必须用 classifier guidance 强制 P(mode|x) 落在目标 region。
3. **attack envelope 单独建模**：人声 attack 是 mode 的指纹（metal 的 ventricular burst、twang 的声门收紧 transient），不能依赖 frame-level mel-spec 隐式学。

#### (d) ASR / 说话人识别的副作用

1. **ASR 应被 mode 显式告知**：歌手唱 Edge 时 vowel space 受限（只有 3 个 /'ɪ/, /'ɒ/, /'ʌ/），intelligibility 显著下降。前端加 mode classifier，后端按 mode 调 vowel 集期望。
2. **speaker embedding 在 mode 上不稳定**：同一歌手 Neutral / Edge 时 embedding 距离可能 > intra-class threshold。训练时 mode-balanced sampling，或 mode-conditioned speaker embedding（每 mode 一组，retrieval 按 mode 选）。

#### (e) 评测指标设计的方法论启示

1. **mode-conditional generation 必须按 mode 分别报**：MOS / FAD / speaker similarity 不能全 mode 平均；speaker similarity 测 mode conversion 时必须**固定 mode**（否则测的是 mode shift 不是 timbre shift）。
2. **三套准确率必须分开报**：全集 acc + strong consensus acc + weak consensus acc——weak consensus 才是真正的"模型泛化能力测试"，只报 mean accuracy 的论文都该被挑战"边界准确率多少"（呼应 §4.4 + §5.1）。
3. **annotated 上限受 Fleiss' κ 制约，不要追求 100%**——balanced accuracy + 边界样本切片才是诚实的报告方式（呼应 §5 P5 + §6 P6）。

### 10.4 · 这个推理骨架怎么复用到后续 194 篇笔记？

> 这一节是会话结束后沉淀的元方法论：**当一篇论文揭示"标签有方向性漂移"+"标注者一致性 κ 边界值"+"模式中心可分、模式边界不可分"+"模型性能被 ground truth 噪声卡住"时，怎么系统推论到所有下游声学模型设计**。

**复用的 4 步推理**：

1. **先判断模糊的方向性**——漂移是双向对称，还是有"难→易"的引力中心？本篇有方向性（向 Neutral 漂），所以生成器会有"中性化"塌缩风险，模型评估要按 mode 分桶。
2. **再判断模糊的物理根因**——OD/Edge 在 F1 重合是声门上结构差异（§9 `aaen2017`），Curbing 在 3 kHz 跌落是 singer formant 缺失（§9 `thuesen2017`）——模糊不是标注错，是物理连续性的真实反映；这决定了"该补什么特征"而非"换什么模型"。
3. **然后分离"模式中心 acc" vs "模式边界 acc"**——strong consensus / weak consensus 切片（§4.4）应当成为所有 mode / style / technique 任务的标配评测，避免被"全集中位 acc"误导。
4. **最后把"为什么是 81% 不是 95%"作为方法论反射**——这个差值就是 ground truth 噪声的量化上限，应当被显式报告而非回避；下游引用这篇工作的论文也应当报这个上限，否则就是偷偷 inflate 性能。

**何时不要复用这个骨架**：当论文揭示的是**离散事件**（如 onset detection、phoneme boundary）而非**连续状态分类**时，骨架的第 1 步（方向性）和第 3 步（边界切片）不适用——但第 2 步（物理根因）和第 4 步（噪声上限）仍可参考。

### 10.5 · 待办与跨笔记链接

- 本节是 §6.2 第 4 条 + §6.3 第 5 条 + §9 `fluid_fan2024` 链接的**会话沉淀版**——把"为什么需要双 ground truth + onset-aware 特征"用 Q&A 形式讲透。
- 后续 194 篇笔记只要论文里出现"标签一致性 κ"+"混淆矩阵方向性"+"上限被 ground truth 噪声卡住"任一信号，就该建一个 §10 思考节沉淀类似骨架。
- 本节 RVC 最小可行性改动建议（10.3 (b) 第 2 条）建议同步写到 `Retrieval-based-Voice-Conversion-WebUI/cvt_analyse/roadmap.md` 当作 §R-5 "mode-aware RVC" 任务卡。

---

### 10.6 · 跨模态架构对应：为什么可灵选 DiT、为什么 LLM 不选 Diffusion、对声学模型有什么启发

> **来源**：2026-07-17 解读会话延伸问题——"LLM 训练的哪些文字类型的数据也是连续的吗，和音频数据有什么特征上的区别？" → 进一步追问到"为什么可灵选 DiT、为什么 LLM 不选 Diffusion"。
> **核心论点**：**架构选择 = 数据连续性结构 + 自回归偏置 + 工程生态**三者共同决定；CVT 4-mode 的连续性是这一框架下的特殊案例。

#### (1) 三模态对照表：连续性 × 因果性 × 生态

| 维度 | 文本 (LLM) | 图像/视频 (DiT 类) | 音频 (声学模型) |
|---|---|---|---|
| **数据维度** | 1D token | 2D 像素 / 3D 视频 | 1D–2D 波形 / mel-spec |
| **物理连续性** | 离散（token 是人为切分） | 连续（光子→像素） | 连续（声波→采样） |
| **语义连续性** | 连续流形（embedding） | 连续流形（latent） | 连续物理参数（mode 三轴） |
| **条件分布熵** | 低（next-token 高集中） | 高（pixel 多模） | 中高（mel 帧多模但有音高结构） |
| **时间/空间因果** | 强 left-to-right | 弱（双向） | 弱（短时平稳，无强方向） |
| **离散化损失** | 可控（BPE 成熟） | 大（VQ 信息损失） | 大（VQ mel 损失 onset 细节） |
| **主流架构** | Causal Transformer (GPT/LLaMA) | DiT / U-Net Diffusion | Transformer / Diffusion / 混合 |
| **为什么这样选** | 因果 mask 匹配 + 低熵分布 + 工程生态 | 空间各向同性 + 高熵分布 + 双向 attention | 取决于子任务 |

#### (2) 为什么可灵（Kling）选 DiT：视觉数据的 4 个特征

- **空间结构 2D 局部 + 全局，平坦无时序**：patchify + 全局 self-attention 匹配空间各向同性；比 U-Net 卷积偏置更通用，比 AR raster order 更不被束缚。
- **像素分布多模 / 高熵**：RGB 在 256³ 上多模分布；diffusion 的 score matching ∇log p(x) 在高维多模上是稳健估计（Hyvärinen 2005）。
- **视觉表征是色带型连续**：像素 RGB 物理连续，同物体不同光照连续过渡，语义流形连续——DiT 处理连续信号天然，AR 必须 VQ 离散化，损失细节。
- **长上下文 + 高分辨率**：视频是几万个 patch，DiT 全局 attention 比因果 attention 在长序列上并行度更高。

→ 反观 LLM：**因果 mask 是文本的天然偏置不是限制**；causal mask 在文本上是 inductive bias，去掉它不赚任何东西。

#### (3) 为什么 LLM 没有大规模用 Diffusion：4 个反向原因

- **文本 1D 强因果**：causal mask 匹配"从左到右读"物理直觉，diffusion 要换成"已去噪 / 仍带噪" mask，没归纳偏置优势。
- **文本条件分布低熵**：给定上文下一 token 集中在几个高频（"the cat sat on the ___" → "mat" 概率 ~0.3）；diffusion K 步迭代复杂度 O(K·L·d) 是 AR 一次 forward O(V) 的 10–50 倍，无精度收益。
- **BPE tokenization 已是有损离散化的最优解**：高频词占比极高时信息损失可控；diffusion 在 token embedding 上加连续噪声要重做 tokenizer，是新坑。
- **工程生态 / scaling law 锁定 AR**：FlashAttention / vLLM / KV-cache / PagedAttention / speculative decoding / RLHF / ICL 全围绕 causal attention 优化，切换沉没成本极高。

#### (4) 对声学模型训练的 5 个具体启发

| 子任务 | 数据特性 | 推荐架构 | 为什么 |
|---|---|---|---|
| **CVT mode 分类** | mel 帧 2D + mode 连续物理量 | ResNet18 + smooth-L1 in (h,t,m) space | 详见 §10.7 |
| **SVS（歌唱合成）** | 1D 强时序 + mode 连续 + onset 关键 | Causal AR Transformer + 连续 mode 注入（FiLM） | 因果 mask 匹配时序；mode 不能 VQ 离散化 |
| **TTS** | 1D 时序 + 风格离散 | Causal AR Transformer | 同 GPT 因果结构 |
| **VC / RVC** | content 1D 因果 + mode/style 连续 + speaker 离散 | Causal AR content + parallel mode encoder + FiLM | content 因果 + mode 连续解耦 |
| **声码器（mel→wave）** | 像素式高熵 2D | DiT 或 U-Net Diffusion | HiFi-GAN / Vocos / DiffWave 已验证 |
| **音频增强（denoise）** | waveform→waveform 像素式 | U-Net Diffusion | score matching 天然匹配 |
| **MusicGen 类音乐合成** | 1D token + 强时序 | Causal AR + continuous token（借鉴 Fluid） | LLM 范式 + 连续 token |

#### (5) 三个额外推论

- **mode-conditional 生成必须用 continuous injection 而非 class token**：DiT 用 adaLN-Zero 做条件注入（自适应 LayerNorm，零初始化 scale/shift），是条件与主干解耦的标准范式。声学模型对应：**FiLM 或 adaLM 注入 (h, t, m) 到每一层**——天然支持 inference 插值（如 "60% metal + 20% twang"）。
- **onset detection 用双向 attention，mode sequence 用因果**：双 stream 架构——onset stream（bidirectional）+ content/mode stream（causal），fusion 层 cross-attend。对应 DiT（视觉双向）+ LLM（文本因果）的音频中间地带：**"局部双向 + 全局因果"**。
- **Diffusion 架构对 mic-augmentation 更鲁棒**：score matching 在不同 mic 频响下学到的 score 是加噪后混合分布，天然处理 augmentation；CNN/CE 训练更易把 mic 频响当 mode 特征。vocoder 用 diffusion 比 GAN 在 phones-only subset 上多撑 1–2 pp（呼应 Hinrichs phones-only 退化 < 0.5 pp 目标）。

#### (6) 与 §9 跨笔记链接的对应

- **§9 第 4 条** `fluid_fan2024.md §B1`：mel-spec 是"连续 token"，AR + 连续 token + diffusion head 是 Fluid scaling 优势路径——本节 (4) 表里"声码器用 DiT"、"MusicGen 用 AR + continuous token"两条直接对应。
- **§9 第 5–6 条** `aaen2017` + `thuesen2017`：OD/Edge 在 F1 重合是声门上结构差异，Curbing 在 3 kHz 跌落是 singer formant 缺失——本节 (4) 表里"SVS / TTS 用连续 mode 注入"两条直接对应这些物理根因。

#### (7) 何时不要套这个对应表

- 当子任务是**离散符号预测**（phoneme recognition、ASR 解码、speaker ID）时，不适用"连续注入"——应当用 AR + cross-entropy（经典 CTC / Transducer 范式）。
- 当子任务是**离散控制信号生成**（music note prediction、lyrics-to-melody alignment）时，离散 token + AR 仍是最优，diffusion 没有优势。
- 当子任务是**音频检索 / matching**（哼唱检索、query by example）时，连续 embedding + metric learning 是主线，diffusion 也无关。

### 10.7 · CVT mode 分类的 loss 替换论证：cross-entropy 是次优，smooth-L1 in (h,t,m) space 是更优

> **来源**：本节把 §10.2 + §10.3 (a) + §10.6 第 (4) 表中"CVT mode 分类"那一行展开成可执行的 ResNet18 改动设计。
> **核心论点**：Hinrichs 用 4 类 CE loss 训 ResNet18 拿到 81.3% balanced acc；但 mode 的 ground truth 在物理上是连续量（§3 + §8 T2 层），CE 是次优选；改用 (h, t, m) 3 维回归 + smooth-L1 + FiLM-style 注入，预期能把 weak consensus acc 多抬 3–5 pp，逼近名义上限 87%。

#### (1) 为什么 CE 是次优

- **结构错配**：CVT mode 由 hold / twang / metal 三轴**连续量**定义（§3 + §8 T2 层 metal/hold/twang 词条），CE 把这三维空间强行切成 4 段离散类。
- **边界样本训练信号冲突**：weak consensus（3355 条，§4.4）位于 mode 边界，CE 在这里给 4 类互斥的 one-hot，但物理上同一样本可能 (h=0.4, t=0.1, m=0.7)——这既是 Curbing 也接近 Overdrive，CE 只能选一个 label，训练信号就冲突。
- **方向性漂移被 CE 丢弃**：§10.1 第 99 行揭示的"漂回 Neutral"是连续漂移，CE 当成分类错误处理；连续回归能直接捕捉"从 Overdrive 漂到 0.6 Overdrive + 0.4 Neutral 混合"——这是 CE 表达不了的中间状态。
- **加和归一化错误**：softmax 的概率和 = 1，强制 mode 之间互斥；但物理上 Neutral 和 Curbing 不是互斥（Neutral + hold = Curbing），softmax 表达不了"叠加"。

#### (2) 改动设计：ResNet18 + smooth-L1 in (h, t, m) space

**Backbone 保留**：ResNet18 + mel-spec 输入（§5.1 baseline），inference 时把 4 类 softmax 头替换为 3 维回归头。

**关键改动清单**：

1. **Ground truth 协议扩展**：标注者额外给每条样本一个 (h, t, m) ∈ [0,1]³ 连续评分（除了 4 类主标签）。或者用 Hinrichs 论文 §4.3 的 3 个标注者 vote 强度作为软标签 proxy：
   - 投票分布 (n_N, n_C, n_O, n_E) → 投影到 (h, t, m)：
     - h (hold) ∝ n_C（hold 是 Curbing 独有属性，n_C 是 hold 强度 proxy）
     - t (twang) ∝ n_E（twang 是 Edge 独有属性，n_E 是 twang 强度 proxy）
     - m (metal) ∝ n_C + n_O + n_E（任何 non-Neutral 都贡献 metal）
     - 然后归一化到 [0, 1] 区间。

2. **Loss 替换**：
   - 原：L = CE(logits, label) ∈ ℝ
   - 改：L = smooth-L1(pred, target_h_t_m) ∈ ℝ³ 求和或平均
   - **可选增强**：在 smooth-L1 基础上加 **angular loss**（让 (h, t, m) 之间的夹角也被约束），因为 mode 在物理空间里是正交的。

3. **Backbone 微调**：
   - ResNet18 的 conv 层不动（mel-spec 特征提取已经训好）
   - 把最后的 FC(512 → 4) 替换为 FC(512 → 3)，初始化为接近 0 的小随机
   - 加 dropout(0.3) 在 512 维后，防止过拟合到某个 (h, t, m) 区域

4. **Inference 时 mode 决策**：
   - 连续预测 (ĥ, t̂, m̂) → mode class via rule：
     - if m̂ < 0.2 → Neutral
     - elif t̂ > 0.5 → Edge
     - elif ĥ > 0.3 → Curbing
     - else → Overdrive
   - 这条规则对应 §3 + §8 T2 层定义的"三轴象限分类"
   - 比 argmax(softmax) 更稳健，因为 softmax 在边界样本上的峰值不可信

5. **评估指标加 3 维**：
   - 保留 balanced accuracy（向后兼容，对比 Hinrichs 81.3%）
   - 加 **MAE in (h, t, m) space**（衡量连续预测的物理偏差）
   - 加 **direction-wise error**（h / t / m 三个轴分别的 MAE，看模型在哪一轴最弱——预期 m 最弱，因为 Neutral/Curbing/Overdrive/Edge 都有 m 梯度）
   - 加 **mode-region F1**（把 (h, t, m) → mode class 后在 4 个 mode region 内分别算 F1，比 balanced acc 更细）

#### (3) 预期收益分析

| 指标 | Hinrichs ResNet18 当前 | 改 smooth-L1 后预期 | 提升来源 |
|---|---|---|---|
| Balanced accuracy | **81.3%** | **84–86%** | 弱共识样本训练信号不再冲突 |
| Mode-region F1 (Edge) | ~0.85 | **0.87–0.89** | Edge / Overdrive 边界 11–12% 互换被连续预测吸收 |
| Mode-region F1 (Curbing) | ~0.74 | **0.78–0.82** | Curbing / Overdrive 互错 6% 同理 |
| MAE in (h, t, m) | N/A（无此评估） | **0.12–0.18** | 新指标，给物理偏差绝对量 |
| Strong consensus acc | **89.4%** | **91–93%** | 模式中心被连续预测更准 |
| Nominal accuracy | **95.2%** | **96–97%** | nominal 干净，CE 已接近上限 |

→ **总体**：balanced acc 提升 3–5 pp 是合理的；接近 §10.1 论证的 87% 名义上限（100% − 13% raw disagreement），而不是 Hinrichs 81.3% 这个被 CE 锁住的下限。

#### (4) 与 §9 跨笔记链接的对应

- **§9 第 4 条** `fluid_fan2024.md §B1`：Fluid 在 vision 上证明 "continuous token + random order + diffusion head" 是 scaling 最优路径。本节的 (h, t, m) 连续回归对应 Fluid 的"连续 token"——把 mode 的物理连续性直接暴露给模型，而不是 VQ 化。
- **§9 第 5–6 条** `aaen2017` + `thuesen2017`：OD/Edge 在 F1 重合是声门上结构差异，Curbing 在 3 kHz 跌落是 singer formant 缺失——这些**物理根因决定了哪些特征该被显式建模**（F2-F4、singer formant region），不是"换更大模型"的玄学路线。

#### (5) 可执行性评估

| 任务 | 工作量 | 风险 |
|---|---|---|
| 标注协议扩展（加 (h,t,m) 评分） | 2–3 周（人工 + 多轮校准） | 标注者间一致性 κ 可能 < 0.5，要预留重标预算 |
| 数据预处理（vote → (h,t,m) 投影） | 1–2 天 | 投影函数需谨慎设计，避免引入先验偏差 |
| Backbone 改动 + Loss 替换 | 3–5 天（含消融） | 低，结构改动最小 |
| 评估 pipeline 加 4 个新指标 | 2–3 天 | 低 |
| 复现 Hinrichs baseline 对照 | 1 周（含 5-fold CV） | 中，要严格按 §6.1 checklist |
| **合计** | **5–7 周** | 中——最大风险是标注扩展 |

#### (6) 什么时候不要做这个改动

- 当论文重点是"探索 onset-aware 特征"（§6.3 第 5 条），而不是 mode 分类本身时——应当先把特征工程做完再考虑 loss 改动。
- 当数据集是 single-subject（你 RVC 自己录的歌手）而非跨歌手（§6.2 第 1 条 Hinrichs 4 歌手场景）时——single-subject 的 mode 边界更清晰，CE 可能就够用。
- 当训练数据 < 1000 条时——连续回归比 CE 需要更多样本才能稳定，Hinrichs 3723 条是够的边界。

### 10.8 · 待办与跨笔记链接（续 §10.5）

- **§10.6 + §10.7** 是 §10.5 的延伸——把"为什么可灵选 DiT、为什么 LLM 不选 Diffusion"和"CVT mode loss 替换"两个延伸问题沉淀成可执行的设计文档。
- **后续 194 篇笔记**凡涉及"架构选择 + 数据连续性"任一信号（不论是 vision / NLP / audio），都该建 §10.6 风格的对照表。
- **§10.7 改动设计**建议同步写到 `Retrieval-based-Voice-Conversion-WebUI/cvt_analyse/roadmap.md` §R-6 "CVT mode regression head" 任务卡，与 §R-5 "mode-aware RVC"（§10.5）形成上下游链路：先做 mode encoder 改造 RVC（§10.5），再做 mode regression 改造 ResNet18 baseline（§10.7）。
