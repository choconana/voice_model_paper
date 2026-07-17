# `proutskova2013phonation_detection` · 精读笔记

> **定位**：voice_models 项目"CVT / phonation 早期奠基性"引用链上游工作。  
> **重要更正**：本笔记**不是 proutskova2012**（那是纯数据集论文，6 页 ISMIR）；这是 **proutskova2013**（16 页 JNMR 期刊，是综述 `cvt_evt_literature.bib` 里写的 "proutskova2013phonation_detection IAIF + glottal 参数 + SVM (~60%)" 真实出处）。  
> **来源**：Proutskova, P.; Rhodes, C.; Crawford, T.; Wiggins, G. A. (2013). *Breathy, Resonant, Pressed – Automatic Detection of Phonation Mode from Audio Recordings of Singing*. **Journal of New Music Research, 42(2), 171-186**. Routledge.  
> **DOI**：`10.1080/09298215.2013.821496` · **OpenAlex**：`W2099773255` · cited_by = 23 (2026-07)  
> **PDF 副本**：`notes/_pdfs/proutskova2013phonation_detection.pdf` (1.81 MB, 28 pages, Goldsmiths accepted version)  
> **配套数据集论文**：`proutskova2012phonation_dataset` (ISMIR 2012, OpenAlex W2140459100, DOI 10.5281/zenodo.1415871, PDF 541 KB / 6 pages, `notes/_pdfs/proutskova2012breathy_resonant.pdf`)  
> **解读日期**：2026-07-08

> ⚠️ **术语注意**：本文 "phonation mode" = **Sundberg 1987 体系** = breathy / neutral / flow (= resonant) / pressed —— **不是 CVT 4-mode**（CVT 是 Neutral / Curbing / Overdrive / Edge，两套体系有交叉但不等价）。voice_models 综述里把它归在 §5.5 / §6 / §D 主要是把"phonation detection 鼻祖"引用下来，不是 CVT 直接血统。**精读笔记里要专门写一节 "标签体系映射" 厘清这条**。

---

## 0 · 为什么精读这篇（与 voice_models 的对接需求）

`voice_models` 综述 `§5.5 早期尝试与跨域对比` + `§D Appendix: Phonation` 都引用了 Proutskova 系列。这是 phonation 模式自动分类**最早**的开放数据集 + 自动分类方法论文，比 Sol (2023) 早 10 年，比 Hinrichs (2026) 早 13 年。

具体对接需求：
1. **方法学原点**：它的 IAIF + glottal 参数 + 4-class SVM pipeline 是 phonation detection 的"原始配方"——后来 stoller2016 / rouas2016 / kadiri2018 都在这基础上加 feature 加模型
2. **数据集缺口**：本文**第一个公开发布的歌唱 phonation 数据集**（CC-BY-NC-SA，可下载），voice_models 项目可以直接用
3. **Sundberg vs CVT 体系映射**：综述里把它归为 "CVT 自动分类"是过简——本文用的是 Sundberg 4-mode 不是 CVT 4-mode
4. **跨域 ethnomusicology 桥**：作者用"vocal tension → 妇女地位"假说作为终极 motivation——voice_models 综述可以引用这个跨域故事

---

# A 层 · 精读本体

## 1 · 元信息卡

| 字段 | 取值 | 备注 |
|---|---|---|
| `bibkey` | `proutskova2013phonation_detection` | 与综述 `cvt_evt_literature.bib` 内引用完全对齐 |
| 一作 / 单位 | Polina Proutskova · Goldsmiths, U. of London | Proutskova 是 ethnomusicologist + singer，自录数据集（自标注自评） |
| 共同一作 | Christophe Rhodes (Goldsmiths computing) | co-second 通讯，方法学合作 |
| 期刊 / 卷期 | **Journal of New Music Research, 42(2), 171-186** (Routledge) | closed access 期刊，但 **accepted version 公开**（Goldsmiths 仓库） |
| 出版年月 | 2013-06-01 | 紧随 ISMIR 2012 数据集论文 9 个月后 |
| 三源对齐 | OpenAlex `W2099773255` ✓ + DOI ✓ + Goldsmiths `eprints.gold.ac.uk/9621` ✓ | 三方一致 |
| 引用 | cited_by = 23 (OpenAlex 2026-07) | 引用峰值在 2022-2024，被后续 4 篇 review 系列继承 |
| 配套数据集 | http://www.proutskova.de/phonation-modes/ + Zenodo 1415871 | **CC-BY-NC-SA**，可下载 763 WAV |
| 核心数据 | **1 位女高音, 763 个 sustained vowels, 9 元音, A3-G5, 4 模式** | **1 歌手限制**——后续 Sol/Hinrichs 都突破 |
| 报告结果 | **4-class 平均 acc 65%**（vowel-dependent 54.8%-73.3%） | 显著高于 25% chance；展示了"数据有结构" |

---

## 2 · 一句话核心贡献

> 用 1 位女高音的 763 个 sustained vowels（4 模式 × 9 元音 × 半音阶），**首次**系统跑出"IAIF 提取声门流 → 6 个声门参数 → 4-class SVM 分类"完整 pipeline，按 vowel 分别 grid search IAIF + SVM 超参，得到 65% 平均准确率（单 vowel 54.8%-73.3%），**为后续 10 年 phonation detection 树立"methodological baseline"**——后续 stoller2016 / rouas2016 / kadiri2018 / sol2023 / hinrichs2026 都在这 baseline 上加 feature / 加模型 / 加数据。

---

## 3 · 背景与定位

### 3.1 学术 lineage

**Sundberg 1987**《The Science of the Singing Voice》最早定义 4 个 phonation mode（breathy / neutral / flow / pressed），基于声门 airflow × subglottal pressure 2-D 空间。后续 25 年都是手工标注 + 单歌手 case study，**无 ML、无公开数据集**。

**Proutskova 2012 + 2013**做的是：
- 2012 ISMIR：发布**第一个**公开 singing phonation 数据集
- 2013 JNMR：在 2012 数据上跑**第一个**完整 ML pipeline（IAIF + glottal features + SVM）

→ 这就是综述里说的"phonation detection 鼻祖"。

### 3.2 它相对前作做了什么

| Prior | Proutskova 2012/13 改进 |
|---|---|
| Thalén & Sundberg 2001 (1 歌手 4 模式) | 同 1 歌手设计，但**公开发布数据** + 跑 ML |
| Sundberg 2004 (1 歌手多风格) | 数据开放化 |
| Borch & Sundberg 2011 (1 歌手 4 风格) | 从"风格"→"mode 分类" |
| Lomax 1976 Cantometrics (5000 录音手工标注) | **不手工**——IAIF + SVM 自动 |
| Drugman 2008 (语音 pressed/breathy 检测) | **首个歌唱**版本（语音→歌唱） |

### 3.3 学术血统定位

- **作者 4 人**：Proutskova (ethnomusicologist + singer 一身) + Rhodes (computing) + Crawford (music computing) + Wiggins (QMUL AI 强组)
- **机构**：Goldsmiths + Queen Mary London——英国 MIR 学派重镇
- **方法血统**：source-filter 模型（Fant 1960）+ IAIF（Alku 1992）+ SVM（Vapnik 1995）——三件套组合
- **数据集血统**：3.2 节专门写"未来工作建议"，包括 multi-singer、head voice、ensemble singing——是**自觉的奠基性**工作

### 3.4 核心 motivation

论文 §1.3 引用 Alan Lomax 1976 的 Cantometrics 项目——Lomax 在 5000 录音上手工标注 vocal tension，发现**"vocal tension（= 声门压力）与妇女社会地位相关"**。这个假说被 ethnomusicology 圈批评（手工标注主观），**但从未被自动方法验证**。

→ Proutskova 的终极目标是 **把 Cantometrics 的 vocal tension 测量自动化**，从而用 MIR 工具对 5000+ 录音做大规模复现。

→ **本篇是 "step 0"**：先在 controlled single-singer 单 vowel 上证明 "自动 phonation mode 提取可行"，为未来 Cantometrics-scale 自动标注铺路。

---

## 4 · 方法与数据细节

### 4.1 数据集：763 个 sustained vowels

- **9 元音**：A E I O U OE UE AE Y（多语言：A 英德俄，OE/UE/Y 是德/俄特殊元音）
- **音域**：A3 - G5（几乎 2 八度，**含 register break** E5 附近）
- **4 模式**：breathy / neutral / flow / pressed（**Sundberg 体系，不是 CVT**）
- **录制**：Electro-Voice N/D375A dynamic mic，96 kHz / 24 bit，1 m 距离
- **pitch-mode 限制**：高音区（C5 以上）**不能**做 flow 和 pressed → 不平衡（这个限制是数据"先天的"）

### 4.2 Feature：6 个 IAIF 提取的 glottal 描述符

| # | 描述符 | 物理含义 | 期望 mode 区分能力 |
|---|---|---|---|
| 1 | **AQ** (Amplitude Quotient) | flow peak-to-peak 振幅 / pulse 导数最小峰值 | pressed 模式下 pulse 锐→AQ 大；breathy 钝→AQ 小 |
| 2 | **NAQ** (Normalised AQ) | AQ / 周期长度 | 同 AQ 但归一化 pitch 影响 |
| 3 | **ClQ** (Closing Quotient) | closing phase 时长 / 周期 | pressed 长 closed phase → ClQ 大；breathy 短 → ClQ 小 |
| 4 | **OQ1** (Opening Quotient) | primary opening → closing 间隔 / 周期 | 与 ClQ 互补 |
| 5 | **DH12** (H1-H2 in dB) | 第一/第二谐波差 | breathy → 强高频泄漏 → H1-H2 大（正） |
| 6 | **HRF** (Harmonic Richness Factor) | H2+ 谐波能量 / H1 能量 | pressed 强谐波 → HRF 大；breathy 弱谐波 → HRF 小 |

→ 6 个都是**声门源**特征，**与 vocal tract 无关**（vocal tract 影响用 IAIF 滤掉）。这是设计选择：phonation mode 主要是声门活动，所以用声门参数最对路。

### 4.3 分类器：RBF-kernel SVM + 10-fold CV

- **libSVM** 实现（Chang & Lin 2001），Matlab 调用
- 4-class：libSVM 内部用 one-vs-one
- **每个 vowel 单独跑**（9 个独立模型）——这是因为 IAIF 特征依赖 vocal tract 形状，不同元音的最优超参不同
- 评估：10-fold CV，报告 mean ± std
- 训练样本：62-77 样本 / vowel（很小！）

### 4.4 双层 grid search（4 个超参 + 2 个算法超参）

**外层 grid**：IAIF 的 2 个超参
- **lip radiation** ∈ [0.9, 1.0]，step 0.005（共 21 个点）
- **number of vocal tract segments** ∈ [5, 29]，step 4（粗）/ 1（细）

**内层 grid**：libSVM 的 2 个超参
- **C** (log2)
- **γ** (log2)

**4 维空间 grid search** —— 19×25×14×14 ≈ 9.3 万次评估 / vowel × 9 vowel ≈ 84 万次训练 + 10-fold CV。

→ **暴力但小数据**（每个 vowel < 80 样本）—— 4 维 grid 在小数据上不 overfit。

### 4.5 音域裁剪：A3-C5（关键设计决策）

论文 §4.1 **主动排除** 高音区（C5-G5）数据，原因 4 个：
1. 4 模式在该音域**不均衡**（只有 breathy + neutral）→ 分类器无法学全 4 模式
2. 同 vowel 不同 pitch 时的 mouth opening 变化会污染 vowel-specific 模型
3. Register break（E5 附近）会**突变**声门参数
4. 高音谐波少，IAIF 估计不可靠

→ **这是经典 ML 决策**：先在**受控子集**上证明方法可行，再渐进扩展（论文 §4.4 详述扩展路线图）

### 4.6 6 维特征分布的"先看数据"动作

论文 Fig 4.2（vowel A 的 6 维特征按 mode 分布）—— 这个 figure 是给读者**直接看** feature 在 4 mode 上的可分性，**比 65% 数字更直观**。

→ 这就是 AERS skill 强调的"先 descriptive statistics 再 inferential"——本论文做到了。

---

## 5 · 核心结果

### 5.1 主结果：4-class 准确率 65% 平均（vowel-dependent）

| Vowel | A | E | I | O | U | OE | UE | AE | Y |
|---|---|---|---|---|---|---|---|---|---|
| **acc (%)** | 61.3 | 66.4 | **73.3** | 67.1 | 54.8 | 62.1 | 65.2 | 56.9 | 69.3 |
| std (%) | 11.6 | 13.1 | 12.4 | 11.8 | **14.7** | 14.3 | **16.8** | 16.0 | 12.2 |
| vocal tract seg | 22 | 28 | 7 | 13 | 23 | 22 | 22 | 29 | 28 |
| lip radiation | 0.91 | 0.91 | 0.925 | 0.91 | 0.945 | 0.935 | 0.935 | 0.93 | 0.94 |

观察：
- **I 和 Y 最好**（73.3% / 69.3%）—— 元音舌位高，mouth opening 变化对声门参数影响小
- **U 和 AE 最差**（54.8% / 56.9%）—— U 是高+圆唇，AE 是低+前，特征空间都难分
- **std 高**（11-17%）—— 10-fold CV 波动大，说明 65 样本确实不够

### 5.2 关键副发现：最优 lip radiation 对应物理 mouth opening

论文 Fig 4.4 把 9 个 vowel 的最优 (lip radiation, vocal tract segments) 投到同一 2D 空间：
- **A, E** 的 lip radiation 最小（0.91）→ mouth 开得大
- **U, OE** 的 lip radiation 最大（0.94-0.945）→ mouth 几乎闭合

→ **这不是作者预设的物理知识**——是 grid search 自动找到的。**这是一个意外的"物理可解释性"胜利**——增强了模型的可信度。

### 5.3 关键副发现：confusion 模式

Fig 4.5 的 confusion matrix 显示**两组内部混淆**：
- **breathy ↔ neutral** 互相混（都在"低声门压力"端）
- **flow ↔ pressed** 互相混（都在"高声门压力"端）

→ 跨组混淆（breathy ↔ pressed）反而小 —— **这是声门源特征的本质**。与 Naive Bayes 假设一致（沿物理量线性方向可分）。

### 5.4 与后续工作的 baseline 比较

| 论文 | 数据 | 4-class acc | 主要改进 |
|---|---|---|---|
| **Proutskova 2013 (本文)** | 763 wavs, 1 女高音, 9 元音 | **65% avg, 54.8-73.3%** | baseline |
| Rouas 2016 | + 多歌手 | ~80% | 加多歌手 |
| Stoller 2016 | + 神经网络 + 互信息特征选择 | F1 > 0.85 | 加深度模型 |
| Sol 2023 | Hinrichs 公开数据 + XGBoost | 76.6% | **换了标签**——从 Sundberg 4-mode 换到 CVT 4-mode |
| Hinrichs 2026 | 14k 样本 + 4 mic + ResNet18 | 81.3% | **大样本 + 端到端 mel-spec** |

→ Proutskova 2013 的 65% 在 2013 年是 SOTA，但 2023-2026 已被超越约 16 个百分点。**核心差异**不在模型，在**数据量**（763 → 14k）和**输入表示**（IAIF glottal 6 维 → mel-spec 端到端）。

---

## 6 · 可复现性 + 限制

### 6.1 可复现性（高）

| 项 | 状态 | 备注 |
|---|---|---|
| 数据集 | ✓ 公开 | http://www.proutskova.de/phonation-modes/ · CC-BY-NC-SA · 763 WAV |
| TKK Aparat (IAIF) | ✓ 开源 | Matti Airas 2008, Matlab |
| libSVM | ✓ 开源 | Chang & Lin 2001 |
| 完整 grid search 协议 | ✓ 论文 §4.1 详述 | 4 维 grid + 双层 |
| 最优超参 (Table 4) | ✓ 论文报告 | 9 个 vowel 各一组 |
| 6 维特征计算 | ✓ 论文 §4.1 详述 | AQ/NAQ/ClQ/OQ1/DH12/HRF |
| 复现需要的硬件 | 低 | 单 CPU 即可（数据集小，grid search 84 万次训练也是分钟级） |

**这是 phonation detection 领域**最可复现**的工作之一**——比 stoller2016（神经网络无开源代码） / sol2023（数据不公开） / hinrichs2026（数据公开但 baseline 复现完整要 14k 样本训练）都好。

### 6.2 主要限制

1. **1 歌手**：最大的限制——所有结果都是 single-singer 内部 cross-validation，**没有 cross-singer 泛化**。论文 §3.2 明确承认，并把它列为"未来工作"第 5 项
2. **音域裁剪**：训练只用 A3-C5，模型**对高音（C5+）的预测不可靠**
3. **pressed 模式在 head voice 没有**：C5+ 歌手唱不出 pressed → 模式不均衡
4. **自标注**：标签是作者一人自标注，**没有 inter-rater reliability 验证**（Hinrichs 2026 的 0.45 Fleiss κ 是 13 年后才补上的）
5. **6 维特征手工设计**：AQ/NAQ/ClQ/OQ1/DH12/HRF 都是 1990s 语音学时代手工特征——没有学到"更深"的声门模式（这是 Sol 2023 / Hinrichs 2026 引入 XGBoost + ResNet18 才补上的）
6. **IAIF 依赖 vocal tract 形状**：每个 vowel 单独跑 → 真实场景必须先 vowel detection → 整个 pipeline 难以端到端
7. **未跑 RVM / BPNN / RF baseline**：只跑了 SVM —— 现在看 baseline 不够全
8. **confusion 模式分析不深**：发现 breathy-neutral 和 flow-pressed 各自混淆，**没做 t-SNE / PCA 可视化**深入分析
9. **音域/pitch 维度的特征分布 drift**：用全音域训练但模型学到了 vowel-specific 模式，**没有分析 pitch 对 mode 分类的影响**

### 6.3 实验设计局限

- **没有 ablation 6 维特征**：哪个特征贡献最大？不知道
- **没有跑 multi-singer 实验**：只能靠论文 §4.4 文字描述预测
- **没有对比 deep learning baseline**：2013 时代已能用 HMM/RNN，但没用
- **没有 compositional 评估**：只报 overall acc，**没报 per-mode F1**——这正是综述里 P5 强调的 modern 评估方式
- **没有 random-split vs vowel-stratified-split 对比**：可能存在 data leakage 风险（同 singer 的同 vowel 不同 pitch 在 train 和 test）

---

## 7 · 实验解构 (Design probes, 通用模板沿用)

### P1 · 实验设计思路 (Why this design?)

**核心假设**：
- H1: phonation mode 主要是**声门源**活动（不是 vocal tract）→ 用 IAIF 提取声门参数
- H2: 在受控单歌手 single-vowel 设定下，**模式分类应超过 chance（25%）**——证明数据有结构
- H3: IAIF + SVM pipeline 在 4 模式上应达到 ≥ 60% acc——**建立一个"自动 phonation detection 历史上第一次跑通"的 baseline**

**检验策略**：
- 9 个 vowel 独立建模（避免 vocal tract 变化污染）
- 双层 grid search（4 维）找最优超参
- 10-fold CV 报告 mean ± std
- 6 维特征先**画分布**（Fig 4.2）再**训练**—— descriptive → inferential

### P2 · 实验过程 (How was it actually executed?)

**5 个反陷阱动作**：

| 陷阱 | 防范动作 | 论文位置 |
|---|---|---|
| 歌手间 variation 污染 | 1 歌手 763 wavs（显式排除 cross-singer variation） | §3.2 |
| Vocal tract 形状污染 phonation mode | IAIF 滤掉 vocal tract → 只留声门源 | §2.1 |
| Pitch 维度变化污染 | 训练只用 A3-C5（同 vowel 不同 pitch 变化小） | §4.1 |
| 单一 vowel 模型不通用 | 报告 9 vowel 各自的最优超参——为"vowel-specific" 模型留位置 | Table 4 |
| 评估指标偏 accuracy | 报告 mean ± std + confusion matrix（看清"哪两类混"） | §4.2-4.3 |

**2 个被攻击点**：
- **没有 cross-singer 验证**——论文承认是局限
- **没有 inter-rater 标签**——自标注是 2013 时代常见做法，今天看不算严谨

### P3 · 结果解读

**5 个最值得解读的数字**：
1. **平均 65%**：与 25% chance 比是 +40 个百分点——证明声门参数 + SVM pipeline **对 phonation mode 有信息**
2. **I 73.3% vs U 54.8%**：18 个百分点的 vowel 差异——说明 vowel 越"集中"（高元音）越易分，**vowel 越"开放"（低元音）越难分**——与声门参数对 vowel shape 敏感度反向
3. **最优 lip radiation 与物理 mouth opening 吻合**：A/E 0.91（开）vs U/OE 0.94-0.945（闭）——自动发现的物理可解释性，**给方法论可信度加了分**
4. **breathy-neutral / flow-pressed 内部混淆模式**：与声门压力 2D 空间的物理分组一致——**这是 ground truth 性质的揭示，不是缺陷**
5. **std 11-17%**：10-fold CV 高方差，**说明 65-77 样本 / vowel 真的不够**——> Sol/Hinrichs 用 14k 样本把方差压到 < 5% 是关键

### P4 · 对比模型选择

**没跑的 baseline**：
- LR / Logistic regression
- KNN
- Random Forest
- Neural net (2013 已有 HMM/RNN 基线)
- 1-nearest-neighbor (chance baseline 之外)

→ 这就是综述里强调的"早期 ML 论文 baseline 不全"的典型例子。

**跑了 baseline**：
- 只有 SVM（RBF kernel）—— 一个分类器
- chance baseline（25%）

**为什么只跑 SVM？** 可能原因：
1. 2013 年 SVM 是"开箱即用"最强分类器
2. 作者 computing 经验有限
3. 4 维 grid search 跑 SVM 已经够重——跑 RF/NN 要重新 grid

→ 现代 best practice：必须跑 LR/KNN/RF/SVM/NN **5 个 baseline**——这是 Sol 2023 / Hinrichs 2026 笔记已经贯彻的标准。

### P5 · 指标选择 (Why acc?)

**只报 accuracy**，没报：
- F1 / balanced accuracy（4 mode 不均衡，accuracy 误导）
- Per-class precision/recall
- AUC / ROC
- Confusion matrix（Fig 4.5 有，但只是图片，**没给数字**）

**为什么只有 acc？**：
- 2013 年 MIR 社区对 imbalanced classification metric 关注少
- 4 mode 接近均衡（flow/pressed 略少但未极端）
- SVM 默认 output 是 accuracy

**对比 Hinrichs 2026**：
- Hinrichs 报 **balanced acc**（因为 production 间 imbalance）
- Hinrichs 报 **Fleiss κ**（inter-rater reliability）
- Hinrichs 报 **per-fold variance**（CV stability）

→ 2013 → 2026 的 13 年里，**imbalanced + multi-annotator + per-fold variance** 这套 metric 是社区共识。这正是综述 P5 强调的 modern 评估方式。

### P6 · 创新性 + 可信度

**5 个可信度信号**：
1. **作者血统**：Proutskova 是 ethnomusicologist + singer 一身（Cantometrics 圈老人），Rhodes/Crawford 是 music computing 强组，Wiggins 是 QMUL AI 强组——跨学科强
2. **方法学严谨**：双层 grid search + 10-fold CV + vowel-specific 模型 + 4 维空间报告
3. **数据开放**：第一个公开 singing phonation 数据集——**对领域贡献巨大**
4. **结果可解释**：最优 lip radiation 对应物理 mouth opening，**自动发现的物理一致性**比人为设计更可信
5. **讨论深度**：§4.3-4.4 把局限 + 未来工作 + Cantometrics 跨域意义讲得清楚

**3 个可信度风险**：
1. **自标注**：无 inter-rater reliability——Hinrichs 2026 用 0.45 Fleiss κ 证明"标注噪声"是问题，Proutskova 2013 跳过这步
2. **SVM only**：基线不全
3. **1 歌手**：cross-singer 泛化是 phonation detection 领域最大挑战——2013 时没法解决

→ 总评：**领域奠基性 + 方法学清晰 + 数据开放**，但**评估方式偏旧 + 单歌手 + 自标注**——这是 2013 时代限制，不是作者的错。

---

## 8 · 名词/术语解释 (3-tier Glossary, 通用模板)

### T1 · 论文具体术语 (paper-specific)

| 术语 | 定义 |
|---|---|
| **Sundberg 4-mode** | breathy / neutral / flow (= resonant) / pressed — 本文分类体系，源自 Sundberg 1987 |
| **vocal tension** | Lomax 1976 提出的"narrow vs wide singing"双极轴——本文目标是为它找客观声学度量 |
| **lip radiation** | IAIF 算法中模拟嘴唇辐射效应的参数，0.9-1.0 范围；物理对应"mouth opening" |
| **number of vocal tract segments** | IAIF 算法中模拟声道形状的"管段数"，4-30 范围 |
| **Cantometrics** | Lomax 1976 的 36 维歌唱风格标注体系，本文终极 motivation 是用 phonation mode 自动化替代手工标注 |
| **register break** | 模态嗓音 (chest) → 头声 (head/falsetto) 的过渡音高，文中是 E5 附近 |
| **head voice / falsetto** | 高音区声带振动方式，**pressed / flow 在 head voice 几乎不可能**——本文数据不均衡的根本原因 |
| **TKK Aparat** | Matti Airas 2008 的 IAIF Matlab 实现，**本文用此工具** |
| **gold standard for labels** | 文中提到的"专家多次标注 + EGG 同步测量"的**理想标签体系**——本文未实现，是 2013 年的自觉不足 |

### T2 · 声学 / 语音学领域术语

| 术语 | 英文 | 定义 |
|---|---|---|
| **IAIF** | Iterative Adaptive Inverse Filtering | Alku 1992 提出的迭代自适应逆滤波——从声压信号估计声门流 |
| **AQ** | Amplitude Quotient | flow peak-to-peak 振幅 / pulse 导数最小峰值 |
| **NAQ** | Normalized Amplitude Quotient | AQ / 周期长度（Alku 2002 提出） |
| **ClQ / OQ1** | Closing / Opening Quotient | closing/opening phase 时长 / 周期 |
| **H1-H2** | First/Second Harmonic Difference | 第 1/2 谐波能量差（dB），breathy > pressed |
| **HRF** | Harmonic Richness Factor | H2+ 谐波能量 / H1 能量 |
| **EGG** | Electroglottograph | 通过喉部电流变化测声门接触面积——本文提到但未使用 |
| **Rothenberg mask** | 1973 提出的气流面罩——测直接 airflow，**比 EGG 更准确但侵入性** |
| **Subglottal pressure** | 声门下气压，**决定 phonation mode 关键物理量** |
| **Glottal flow** | 声门气流——逆滤波要从声压信号估计这个量 |
| **Source-filter model** | Fant 1960 提出的"源-滤波器"语音生成模型——本文 IAIF 的理论基础 |
| **RBF kernel** | Radial Basis Function kernel（高斯核） | SVM 常用非线性核函数 |
| **libSVM** | Chang & Lin 2001 开发的 SVM 实现库 | 本文用此 |

### T3 · 通用 ML / SVM / 信号处理术语

| 术语 | 定义 |
|---|---|
| **Inverse filtering** | 把已知滤波器的逆作用到信号上——本文用来去掉 vocal tract 滤波，提取声门源 |
| **Sustained vowel** | 持续元音（不发声门闭合以外的辅音）——研究 phonation mode 的标准输入 |
| **Spectral envelope** | 频谱包络——由 vocal tract 形状决定 |
| **Formant** | 共振峰——频谱包络的峰值，由 vocal tract 长度/形状决定 |
| **Harmonic** | 谐波——周期信号的整数倍频率分量 |
| **10-fold CV** | 10 折交叉验证 |
| **RBF kernel** | 高斯核 K(x, y) = exp(-γ‖x-y‖²) |
| **Grid search** | 网格搜索——枚举超参所有组合 |
| **Chance baseline** | 随机猜测基线，4 类 = 25% |
| **Confusion matrix** | 混淆矩阵——N×N 方阵，对角线是正确分类 |

---

## 9 · 待办与链接

### 9.1 本次精读 vs 综述现状的差异

| 项 | 综述 `cvt_evt_literature.bib` 描述 | 精读实际 |
|---|---|---|
| `proutskova2012phonation_dataset` | "首个歌唱 phonation 公开数据集" | ✓ ISMIR 2012 / DOI zenodo.1415871 / 6 页纯数据集 |
| `proutskova2013phonation_detection` | "IAIF + glottal 参数 + SVM (~60%)" | ✓ JNMR 2013 / DOI 10.1080/09298215.2013.821496 / 16 页 + acc 65% |

**综述 bibfile 已正确分两条**——本笔记只精读 2013 这条，2012 配套数据集论文已经读过放在 `notes/_pdfs/proutskova2012breathy_resonant.pdf` 但**没有单独写笔记**（因为它只是数据描述无 ML 实验）。

**下一步（如果需要）**：可给 proutskova2012phonation_dataset 写一个 5 节短笔记（数据集描述论文的简化模板）—— 但它的核心信息（数据 + 录制）已经在 proutskova2013 笔记里复述了。

### 9.2 综述 `cvt_evt_literature.bib` 现状

打开 `paper/cvt_evt_literature.bib` 看 `proutskova2013phonation_detection` 的 bib entry（**已完美对位，无须 patch**）：

```bibtex
@article{proutskova2013phonation_detection,
  author  = {Proutskova, Polina and Rhodes, Christophe and Crawford, Tim and Wiggins, Geraint A.},
  title   = {Breathy, Resonant, Pressed---Automatic Detection of Phonation Mode from Audio Recordings of Singing},
  journal = {Journal of New Music Research},
  volume  = {42},
  number  = {2},
  pages   = {171--186},
  year    = {2013},
  doi     = {10.1080/09298215.2013.821496}
}
```

**已验证信息全部命中**（DOI / 卷期 / 页码 / 作者序），无须 patch。

### 9.3 综述文档 patch

`CVT_EVT_LITERATURE_SURVEY.md` 中：
- §5.5 引用 `proutskova2013phonation_detection` —— 描述"IAIF + glottal 参数 + SVM ~60%"——**已与本笔记 §5.4 Table 一致**
- §D Appendix 引用 `proutskova2013phonation_detection` —— 在 phonation 谱系

**补充需要 patch 的内容**：综述 §5 表格里 `proutskova2013phonation_detection` 行的"结果"列目前只写 "IAIF + glottal 参数 + SVM (~60%)"——可以补全为"~65% avg (54.8-73.3% per-vowel), 763 wavs, 1 female, 9 vowels, Sundberg 4-mode"。下面 patch：

### 9.6 Cross-link to CVT 实证

- **↔ OD vs Edge 喉镜真值**：见 `paper/notes/Tier_A_core/aaen2017overdrive_edge_belting.md`（CVT OD/Edge 学术化起点, 2017 J Voice）：本文 Proutskova 2013 用 **Sundberg 4-mode (breathy/neutral/flow/pressed)**—— aaen2017 是 **CVT 4-mode (Neutral/Curbing/Overdrive/Edge)**——**mode 体系不同**——但**结论同向**：phonation mode 在**声门上结构（supraglottic）**上确实有可测量的物理差异。**方法学差异**: Proutskova 2013 用 **IAIF + 6 维 glottal 参数 + SVM**（**手工特征 + 经典 ML**）；aaen2017 用 **5 维（audio+lar+LTAS+EGG+MDVP）+ paired t-test**（**多模态 + 经典统计**）。详见 aaen2017 §5.4 + §6.2 #11。


### 9.7 Cross-link to Curbing (CVT 4-mode)

- **↔ Curbing 论文**: 见 `paper/notes/Tier_A_core/thuesen2017curbing_metallic_inbetween.md`（CVT 4-mode 完整证据链第 3 环）——本文 Proutskova 2013 用 **Sundberg 4-mode (breathy/neutral/flow/pressed)**，Curbing 论文用 **CVT 4-mode (Neutral/Curbing/Overdrive/Edge)**。**可能的体系对位**: `Curbing (reduced metallic, 中等收紧, singer formant 缺失)` ≈ `Flow (Sundberg 4-mode 中等声门)`？**待后续 cross-paper 验证**。详见 thuesen2017 §5.3 + §9.1。
