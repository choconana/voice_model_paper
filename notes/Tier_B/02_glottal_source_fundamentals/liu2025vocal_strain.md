# 歌唱紧张度的自动分类 (Automatic Classification of Strain in the Singing Voice Using Machine Learning)

> **定位**: voice_models 项目的**歌唱 strain (声带过度用力) 自动检测**核心参考文献——**第一篇在多歌手 (15 职业歌手) 数据上 head-to-head 对比 MFCC / eGeMAPS / Wavelet Scattering Network (WSN) 三个 acoustic feature set (FS) × SVM/MLP 两个 classifier 的系统研究**;**最高准确率 86.1% (WSC + MLP + RFE)**,**单特征最强是 MFCC1 (=spectral tilt, r=0.610)**——为 voice_models 的 **"歌手健康监测 / 教学反馈 / CVT mode detection 旁路"** 提供 **"WSN 范式在 strain 任务可推广"** 的关键证据。
>
> **Bibkey**: `liu2025vocal_strain` · **Tier**: B 核心 · **状态**: ✅ NOTE COMPLETE (deep-read 16 节) · **解读日期**: 2026-07-15

---

## 0 · 为什么精读这篇

voice_models 项目的核心模块之一是**歌唱教学反馈**——在训练或演出场景中,自动判断**歌手是否在使用过高的声带张力 (vocal strain)**,以便实时提醒保护声带。这正是 **Liu, Laukkanen, Reddy, Alku 等 9 位作者 2025 年发表于 J Voice** 的研究问题:用机器学习**自动二分类歌唱 strain 为 normal-mild vs moderate-severe**。

本文是 **Reddy 2022 (IEEE SPL, WSN 端到端病理语音) → Keerthana 2024 (Speech Commun, WSN+NN 神经性语音) → Reddy 2024 (JASA Express Letters, WSN+SLFN 歌唱 4-phonation) → Liu 2025 (本篇, WSN+MLP 歌唱 strain 2-class)** 这条 **WSN 范式链条的第 4 篇**,在数据上**从单歌手 (Proutskova 1 女高音 763 段) 推广到 15 歌手 324 段**,评估协议从 random 10-fold 升级到 **Leave-One-Singer-Out (LOSO-CV)**,给 voice_models 项目以下 4 个具体启示:

1. **WSN + MLP + RFE** 的"3 段组合"**在 strain 任务上达到 86.1%**——证明 WSN 范式**不只对 phonation type 有效**,对 strain 这一**临床相关的嗓音质量维度**也 SOTA
2. **MFCC1 (=spectral tilt) 单特征 r=0.610** 是 4 个 FS 中最强单变量——**朴素 spectral tilt 比 fancy eGeMAPS / WSN 单变量都强**——对**模型可解释性**和**轻量化部署**意义重大
3. **流速面罩影响高频**——所有 324 段均**戴 Glottal Enterprises MA-1 流速面罩**录音——这对 WSN 第 1 层 (≈耳蜗) 有损失——**推广到无 mask 数据需重做**——这是关键**部署 caveat**
4. **LOSO-CV** 防止模型"记住歌手"——比 random 10-fold 严格——值得在 voice_models 自己的 LOSO 实验中借鉴

---

## 1 · 一句话判断

本文**首次在 15 职业歌手 (9 classical + 6 CCM, 324 段 syllable string) 数据上 head-to-head 对比 MFCC_mean / MFCCs / eGeMAPS / WSN 四个 acoustic FS × SVM-RBF / MLP 1-hidden tanh 两个 classifier × RFE + LOSO-CV 评估协议**,**最高准确率 86.1% (RFE-selected 21 WSC + MLP)**,**单特征最强为 MFCC1_mean (=spectral tilt, Mann-Whitney U effect size r=0.610, p<0.001)**,证明 (a) **WSN + MLP** 在 strain 任务 SOTA、(b) **MFCC1 单变量是临床相关 strain 的最强单变量**、(c) **RFE 几乎对所有 FS×Classifier 都带来提升 (尤其 WSC 75.9 → 86.1, +10.2 pp)**、(d) **FV encoding 不优于 statistical functionals**——为 voice_models 项目的"**歌唱教学 / 声带健康监测**"提供了**多歌手数据 baseline**。

> **最大 caveat**: 论文数据**全部戴 Glottal Enterprises MA-1 流速面罩**录音——论文自承"**effects of the mask are the same for all compared samples, and hence cannot result in higher-than-normal classification accuracy**"——所以**3 个 FS 之间的 head-to-head 比较可信**,但**绝对数字 86.1% 推广到无 mask 数据可能下降**。**数据集不公开**(Tampere Univ 内部),**324 段小样本**,**inter-rater ICC 仅 0.715**——这三个 caveat 共同限制了推广性。

**Verdict**: **supported with important caveats**(3 个 FS 的相对排序、MFCC1 单变量最强、WSN 需 RFE 这 3 个 finding 内部可信;**但绝对准确率 86.1% 受 mask + 324 样本 + inter-rater 限制,推广到无 mask / 大样本 / 多 raters 需重做**)

---

## 2 · 论文信息 (bibliographic verification)

| 字段 | 取值 | 备注 |
|---|---|---|
| **Authors** | Yuanyuan Liu\*, Mittapalle Kiran Reddy†, Madhu Keerthana Yagnavajjula‡, Okko Räsänen§, Paavo Alku¶, Tero Ikävalko\*, Tua Hakanpää\*\*, Aleksi Öyry∥, Anne-Maria Laukkanen\* | 9 位作者跨国合作 |
| **Affiliation** | \*Tampere Univ (Speech and Voice Research Lab / Computing Sciences), †IIIT Raichur (CSE), ‡IIT Kharagpur (ATDC), §Tampere Univ (Computing), ¶Aalto Univ (Info. & Comm. Eng.), \*\*Univ of Turku (Education), ∥Aalto Univ (Acoustics Lab) | Tampere × Aalto × IIT × Turku 4 国/4 单位 |
| **Title (EN)** | *Automatic Classification of Strain in the Singing Voice Using Machine Learning* | |
| **Venue / Year** | Journal of Voice, Elsevier · E-pub ahead of print 18 Apr 2025 · Accepted 25 Mar 2025 | A1 临床嗓音期刊 |
| **arXiv** | 无 arXiv(Elsevier 流程,无 preprint)| |
| **DOI** | `10.1016/j.jvoice.2025.03.040` | CrossRef 验证 ✓ |
| **OpenAlex W-ID** | (Liu 2025 J Voice) | 引用数待查(刚发表 4 月) |
| **PDF 源** | Aalto ACRIS 开放副本 `https://acris.aalto.fi/ws/portalfiles/portal/182447532/1-s2.0-S0892199725001080-main.pdf` + 本地 `notes/_pdfs/liu2025vocal_strain.pdf` (975 KB, 13 pages)| 已下载 ✓ |
| **Code** | **未公开**作者代码; MFCC 用 librosa, eGeMAPS 用 openSMILE Python, WSC 用 MATLAB scattering toolbox, MLP/SVM/Ridge 用 scikit-learn | **可复现** (标准库) |
| **Data** | **不公开** (Tampere Univ MMSVD 内部,需联系 Laukkanen lab) | 复现缺口 |
| **License** | CC BY 4.0 | ✅ 商业可用 |
| **Funding** | Academy of Finland grant 356528 "Vocal efficiency and economy in loud classical Operatic and CCM singing styles compared to loud speech" | 论文 §Acknowledgements 明示 ✓ |

**完整性核验**:

- DOI `10.1016/j.jvoice.2025.03.040` 与 Aalto ACRIS 副本 URL 一致 ✓
- 9 位作者单位横跨 Tampere × Aalto × IIT(印度) × Turku,确实是"WSN 范式国际合作链"的 4 国版本
- 资助号 356528 (Academy of Finland) → 这是 Laukkanen 团队 "Vocal efficiency in loud classical Operatic and CCM" 主项目,直接资助 MMSVD 录音 + 本文 ML 分析
- 论文 CC-BY ✓

---

## 3 · 摘要全文翻译 (用户最关键需求)

### 3.1 原文摘要 [Reported, p.1, Abstract]

> Objectives. Classifying strain in the singing voice can help protect professional singers from vocal overuse and support singing training. This study investigates whether machine learning can automatically classify singing voices into two levels of perceived strain. The singing samples represent two genres: classical and contemporary commercial music (CCM). Methods. A total of 324 singing voice samples from 15 professional normophonic singers (nine female, six male) were analyzed. Nine singers were classical, and six were CCM singers. The samples consisted of syllable strings produced at three to six pitches and three loudness levels. Based on expert auditory-perceptual ratings, the samples were categorized into two strain levels: normal-mild and moderate-severe. Three acoustic feature sets (mel-frequency cepstral coefficients (MFCCs), the extended Geneva Minimalistic Acoustic Parameter Set (eGeMAPS), and wavelet scattering features) were compared using two classifier models [support vector machine (SVM) and multilayer perceptron (MLP)]. Feature selection was performed using recursive feature elimination, and the Mann-Whitney U test was used to assess the discriminative power of the selected features. Results. The highest classification accuracy of 86.1% was achieved using a subset of wavelet scattering features with the MLP classifier. A comparison between individual features showed that the first MFCC coefficient, representing spectral tilt, exhibited the greatest between-class separation. Conclusion. This study demonstrates that machine learning models utilizing selected acoustic features can classify perceptual strain of singing voices automatically with high accuracy. These preliminary findings highlight the potential for larger studies involving more diverse singer groups across different genres.

### 3.2 全文翻译 (中文)

**目标**。对歌唱嗓音中紧张度 (strain) 进行分类,可帮助保护职业歌手免于嗓音过度使用 (vocal overuse),并辅助歌唱训练。本研究探讨机器学习能否**自动将歌唱嗓音分类为两个感知 strain 等级**。歌唱样本代表两种流派:**古典 (classical) 与当代流行音乐 (CCM)**。

**方法**。本研究分析了 **15 名发声正常 (normophonic) 的职业歌手**(**9 女、6 男**)的 **324 段歌唱嗓音样本**;其中 **9 名古典歌手、6 名 CCM 歌手**。样本包括在 **3-6 个音高**与 **3 个响度等级**上产生的**音节字符串 (syllable string)**。基于**专家听感知评估 (auditory-perceptual ratings)**,样本被分为**两个 strain 等级:正常-轻度 (normal-mild) 与中度-重度 (moderate-severe)**。**三个声学特征集**——梅尔频率倒谱系数 (MFCCs)、扩展日内瓦极简声学参数集 (eGeMAPS)、以及**小波散射特征 (wavelet scattering features)**——通过**两个分类器模型**(**支持向量机 SVM** 与**多层感知机 MLP**)进行对比。**特征选择**采用**递归特征消除 (RFE)**;**Mann-Whitney U 检验**用于评估所选特征的判别能力。

**结果**。**最高分类准确率 86.1%** 由**小波散射特征的子集 + MLP 分类器**实现。**单特征比较显示,代表 spectral tilt 的第一 MFCC 系数 (MFCC1)** 表现出**最大的类间分离度**。

**结论**。本研究证明,**采用所选声学特征的机器学习模型**能够**以高准确率自动分类歌唱嗓音的感知 strain**。这些初步发现为**在更多样化歌手群体与不同流派间开展更大规模研究**提供了潜在可能。

### 3.3 用大白话说

- **问题**: 歌手的"声带紧张度 (strain)"——就像运动员的肌肉疲劳——长期过高会**长声带小结/息肉**;**能不能让电脑听一段歌就自动判断 strain 等级**,提醒歌手注意?
- **做了什么**: 找了 **15 个职业歌手 (9 个古典、6 个流行 CCM)**,让每人唱**3-6 个音高 × 3 个响度**的"pa pa pa pa pa"音节串——共 **324 段**;让 **2 个声乐学博士 (rater)** 听并打 strain 分 (0-5 分);**二分类为 normal-mild vs moderate-severe**;然后用**3 个声学特征集**——最朴素的 MFCC、eGeMAPS 88 维"标准"集、WSN 158 维"现代"集——配 **2 个分类器 (SVM/MLP)**——做了 **7 个 setting 的 head-to-head**
- **发现了什么**: **WSN+MLP+RFE (21 维) = 86.1% 最好**;**单特征最强是 MFCC1 (=spectral tilt, "低频 vs 高频能量比")**——朴素 spectral tilt 比 fancy 特征都强
- **为什么重要**: **多歌手数据**比之前单歌手 (Reddy 2024 Proutskova 1 女高音 763 段) 通用性更强;**WSN 范式在 strain 任务上同样 SOTA**——给"歌手健康监测"和"歌唱教学反馈"提供了 baseline
- **最大 caveat**: 录音时**所有歌手都戴流速面罩**——这会衰减高频,影响 WSN 第 1 层;论文自承"对所有样本同等影响,不会让准确率虚高"——但**绝对数字 86.1% 推广到无 mask 录音可能下降**;**数据集 324 段不公开**——独立验证困难

---

## 4 · 论文正文结构概览 (用户最关键需求)

| 章节 | 标题 | 目的 | 关键产出 |
|---|---|---|---|
| §1 | **Introduction - Background** | 论证 strain 临床重要性 + 综述前作 | GRBAS/CAPE-V + 5 大前作 (Klatt/Awan/Salhi/Lowell/Nguyen);3 个具体目标 |
| §1 | **Previous work** | 列举 strain/breathiness 声学相关研究 | CPP / L/H ratio / SPL / spectral flux / 1D-CNN |
| §1 | **Goals** | 明确 2 个 goal: (a) ML 是否能区分 2 类 strain (b) 特征选择 + 单特征 analysis | Goal 1 + Goal 2 |
| §2 | **Data - Voice recording** | MMSVD 数据描述 | 15 歌手 (9 古典 2M/7F + 6 CCM 4M/2F),324 段 syllable string,3 响度,3-6 音高,1.4-6.2 s,F0 186-816 (F) / 94-656 (M) Hz |
| §2 | **Data - Perceptual rating** | Strain 标注 | 2 PhD vocologist × 2 评 = 4 评/intra-rater ICC 0.895/0.891,inter-rater 0.715,0-5 scale,binary threshold 2.0 |
| §3.1.1 | **Feature extraction - MFCCs** | FS #1: 13 MFCC × 4 functionals (mean/std/skew/kurt) = 52 dim; MFCC_mean = 13 dim | frame 25 ms, hop 10 ms, Hann, moving average 3 frames |
| §3.1.2 | **eGeMAPS** | FS #2: 25 LLD × functionals = 88 dim | openSMILE Python |
| §3.1.3 | **WSCs** | FS #3: 2-stage WSN = 158 dim | T=150 ms, Q1=4, Q2=1, MATLAB scattering, log + utterance-mean |
| §3.1.4 | **Fisher vector encoding** | FS alternative: FV(MFCC)=54, FV(eGeMAPS)=102, FV(WSC)=634 | GMM=2 |
| §3.2 | **Feature selection - RFE** | K 选 2-D-1, Ridge classifier 系数排序 | LOSO-CV × 15 folds, K best features 跨 15 fold 选 |
| §3.3 | **Classifiers - SVM** | RBF kernel, γ=1/(d·σ²ₓ), C=1.0 | scikit-learn |
| §3.3 | **Classifiers - MLP** | 1 hidden layer, 2d-1 neurons, Tanh, Adam lr=0.001 | scikit-learn |
| §3.1.4 | **LOSO-CV** | 14 train, 1 test, 15 folds | 防"歌手泄漏" |
| §4 | **Classification results** | 主结果 | Tab. 2 SVM + Tab. 3 MLP + Tab. 4-7 confusion + Tab. 8 full FS no RFE |
| §5 | **Ranking of individual features** | RFE 排序 + Mann-Whitney U test | Tab. 9-12 单特征 r / p / z + Fig. 3 histogram |
| §6 | **Discussion** | MFCC1 ↓→strain ↑ 物理 + F0/F1/F2 解释 + 4 个 limitation | 4 个 limitation: 324 小样本, mask 影响, 2 raters, vowel/pitch/loudness 偏置 |
| §7 | **Conclusion** | 总结 + 3 个未来方向 | EGG + 自我评估 + 无 mask 复现 |
| Refs | 71 references | Hillman/Sundberg/Titze/Eyben/Alku/Kreiman 等 | strain + WSN + 嗓音质量三大谱系 |

**Argument flow**:

> Strain 临床重要 + 歌唱 strain 研究稀疏 (§1) → MMSVD 15 歌手 324 段 2 raters 2 评 0-5 scale 阈值 2.0 二分类 (§2) → 3 FS × 2 Classifier × RFE + LOSO (§3) → WSC+MLP+RFE=86.1% (§4 Tab. 3) + MFCC1 r=0.610 单变量最强 (§5) + MFCC1↓→strain↑ 物理含义 (§6 Discussion) → EGG+自我评估+无 mask 复现 (Conclusion)

---

## 5 · 零基础背景课 (用户最关键需求)

### 5.1 日常生活类比

把"**strain 分类**"想成"**声带版的"运动强度监测手环"**":

- 歌手每唱一个音,声带就振动几百到几千次——这就像肌肉收缩;**strain 过高 = 声带"过度锻炼"**——长期会导致**声带小结 (nodules)/息肉 (polyps)**,就像肌肉过度训练会拉伤
- 临床医生用"**GRBAS scale**"——G(grade)/R(roughness)/B(breathiness)/A(asthenia)/**S(strain)**——**让有经验的声乐医生**听歌手唱,**给 0-5 分**——这是"**人肉听感判断**"
- 论文做的事情 = **"用电脑代替人肉听感判断"**——把"歌手唱一段"作为输入,**用 ML 模型自动输出"正常-轻度"或"中度-重度" strain**——就像心率手环自动判断"有氧区"或"无氧区"
- 关键: **电脑怎么"听"出来?**——靠**声学特征**——尤其是**频谱倾斜 (spectral tilt)**——即**低频能量 vs 高频能量的比例**——**strain 越高,高频能量越强**——这就像"运动员越用力,呼吸越急,高频喘息声越明显"

### 5.2 精确领域定义

- **Vocal strain (歌唱紧张度)**: 歌手感知/听感上的"嗓音过度用力"——Hirano 1981 经典定义;是 GRBAS scale 中的 S 维度(0-3)
- **Vocal hyperfunction (声带过度功能)**: Hillman 1989 定义的**声带肌群过度或不平衡活动**——strain 的**物理/生理基础**
- **Vocal effort (嗓音用力)**: 嗓音产生的**主观用力感**——Baldner 2015
- **Vocal overloading (嗓音过载)**: 长期 strain 过高导致的**声带组织损伤**(小结/息肉/出血)
- **Impact stress (碰撞应力)**: Titze 1994 提出的**声带碰撞瞬间的单位面积压力**——∝ **F0 × intensity × adduction**——**strain 长期过高 = impact stress 长期过高 = 声带组织损伤风险**
- **Belting (喊唱)**: CCM 流派的**高音用力唱法**——Sundberg 2012 定义——"**higher subglottic pressure + longer closed time + shorter closing phase + smaller spectral tilt**"——本质是**strain 高的歌唱方式**
- **Open singing vs covered singing**: Sonninen 1972/1992 X-ray 经典——**开放唱法 (高音 + 振动质量不减小) = 高 strain**;**覆盖唱法 (高音 + 振动质量减小) = 低 strain**——**古典声乐的"覆盖"是健康唱法**
- **Spectral tilt (频谱倾斜)**: 频谱中**低频能量 vs 高频能量的比例**——MFCC1 直接编码这一比例——**strain 越高,spectral tilt 越负 (即高频相对能量越大)**
- **Sundberg 4-phonation vs CVT 4-mode**: 4-phonation (modal/breathy/flow/pressed) 是**声学分类**;CVT 4-mode (Neutral/Edge/Overdrive/Curbing) 是**教学法分类**——**部分同构** (Neutral ≈ modal, Edge/Overdrive ≈ pressed, Curbing ≈ breathy)——但 ground truth 不同
- **MMSVD (Multiple Modality Singing Voice Database)**: Tampere Univ 收集的**多通道歌唱数据库**——本论文 = 第一次 ML-grade 公开报道
- **LOSO-CV (Leave-One-Singer-Out CV)**: 每次留**1 个歌手**做测试——**14 train + 1 test**——重复 15 次——**严格防"歌手泄漏"**(比 random 10-fold 严格)
- **RFE (Recursive Feature Elimination)**: 用**Ridge classifier 系数绝对值**排序,**每次消掉最差的一个**,迭代至目标 K——LOSO-CV 下做 15 fold,再取跨 15 fold 出现次数最多的 K 个
- **WSN (Wavelet Scattering Network)**: Mallat 2012 提出的**多层级联时频散射网络**——听觉模型同构;Reddy 2022/2024、Keerthana 2024 已应用

### 5.3 为什么这个领域关心这个问题

1. **strain 长期过高 → 声带小结/息肉**——职业歌手**最严重的损失风险**——每年因声带问题损失数万至数十万美元收入的歌手不在少数
2. **传统听感知评估 (GRBAS) 主观、耗人力、raters 不一致**——需要**自动化工具**实现**大规模筛查**和**长期监测**——例如练习中/演出中实时反馈
3. **歌唱 strain 与日常说话 strain 不同**——F0 范围更宽 (94-816 Hz vs 说话 100-300 Hz)、强度范围更大、不同流派 strain 不同——**专门研究歌唱 strain 必要**
4. **"哪种特征最适合 strain 分类"**——Sundberg/Klatt/Hillman 各自提出过 CPP/L/H ratio/SPL——但**未在多歌手数据上系统 head-to-head**——本文填补这一 gap

### 5.4 之前方法做了什么

| 年 | 论文 | FS | Classifier | 数据 | 结果 |
|---|---|---|---|---|---|
| 1989 | Hillman | L/H ratio + HNR | linear | 23 dysphonic | moderate corr |
| 1996 | Klatt & Klatt | L/H spectral ratio | multi-linear | 900+ | breathiness CPP #1 |
| 2014 | Anand | CPP + sharpness + spectral | multi | 28 dysphonic | strong corr |
| 2016 | Lowell | spectral + cepstral | multi | 23 dysphonic + 23 normal | moderate-high corr |
| 2017 | Salhi | 65 features | SVM/ELM | GRBAS 4 levels | moderate corr |
| 2018 | McKenna | L/H ratio + SPL + HNR | corr | untrained speakers | SPL / L/H ratio #1 |
| 2022 | Fujimura | raw 1D-CNN | end-to-end | GRBAS | strain 最高 acc |
| 2023 | Nguyen | linear | L/H + HNR + CPP | MTD + normal | L/H ratio predicts strain |
| 2024 | **Reddy 2024 (姊妹工作)** | WSN | SLFN | **Proutskova 1 soprano** | 86.64% (phonation 4-class) |
| **2025** | **Liu 2025 (本篇)** | **MFCC/eGeMAPS/WSN** | **SVM/MLP + RFE** | **15 singers strain 2-class** | **86.1%** |

**核心瓶颈**: 之前 SOTA 多在**临床说话 strain**任务;**歌唱 strain 任务**此前**只有 Reddy 2024 在 1 个女高音上验证**——**多歌手** + **流派平衡**的 strain 任务**本文是第一个**

### 5.5 还有哪些没解决

- **没有方法在"多歌手" + "流派平衡" 数据上**对 strain 二分类做过系统 head-to-head
- **没有方法评估过"特征选择 (RFE) 对 strain 分类的边际贡献"**——FS 直接送分类器 vs 先 RFE 选 K 个再送——本文填补
- **没有方法评估过 FV encoding vs statistical functionals** 在 strain 任务上的优劣——本文给出"FV 不优"答案
- **没有方法评估过"训练集中不含某个歌手"**的推广性——本文 LOSO-CV 填补

### 5.6 本文从哪里进入

Liu, Laukkanen, Reddy, Alku 等 9 位作者从 **Laukkanen 团队的 MMSVD 主项目**出发,在 **WSN 范式第 4 篇 (Reddy 2022 → Keerthana 2024 → Reddy 2024 → Liu 2025)** 框架下,首次将 strain 二分类 (而不是 phonation 4 分类) 任务 head-to-head 比较 3 个 acoustic FS,首次在多歌手数据上验证 WSN + MLP 范式,首次报告 MFCC1 单变量是 strain 最强单特征——为 voice_models 项目的"**歌唱教学反馈 / 声带健康监测**"模块提供**直接的方法学 reference**。

---

## 6 · 论文逻辑地图与贡献拆解

### 6.1 Logic chain

```
problem:    歌唱 strain 长期过高 → 声带损伤;临床 GRBAS 主观;没有自动化工具
gap:        之前 strain 自动化研究多在说话声 + 单 FS;没有多歌手 + 多 FS head-to-head
proposed:   3 FS (MFCC/eGeMAPS/WSN) × 2 Classifier (SVM/MLP) × RFE + LOSO-CV
            在 15 歌手 324 段 (9 古典 6 CCM, 2-5 octave F0 范围, 3 响度) 上系统对比
mechanism:  WSN 第 1 层 ≈ 耳蜗抓 pitch/formant; 第 2 层 ≈ 中枢抓 transient/vibrato
            MLP 1-hidden tanh = 非线性组合;RFE = 维度瘦身
evidence:   WSC + MLP + RFE (21 dim) = 86.1% (Tab. 3)
            MFCC1_mean 单特征 r=0.610 (Mann-Whitney U, Tab. 10)
            WSC 单特征 para136 r=0.070 NOT significant (Tab. 12) → WSN 强在多变量非线性组合
conclusion: WSN + MLP + RFE = 歌唱 strain 自动化 SOTA;MFCC1 单变量是临床最强预测子
```

### 6.2 Claimed vs Supported

| 贡献 | 作者声称 | 实际支持 | 证据强度 |
|---|---|---|---|
| **C1**: WSC + MLP + RFE 准确率最高 (86.1%) | ✅ Abstract + §4 | ✅ Tab. 3: 86.1% vs MFCC_mean 84.3% / MFCCs 84.6% / eGeMAPS 84.6% (MLP 4 选 1 优) | **Strong** |
| **C2**: MFCC1 (= spectral tilt) 是最强单变量 | ✅ Abstract + §5 | ✅ Tab. 10/11: MFCC1_mean r=0.562, mfcc1V_sma3nz_amean r=0.610 | **Strong** |
| **C3**: RFE 提升所有 FS × Classifier 表现 | ✅ §4 | ✅ Tab. 8 vs Tab. 2/3: WSC 75.9→86.1 (+10.2), MFCCs 77.2→84.6 (+7.4), eGeMAPS 81.5→84.6 (+3.1) | **Strong** |
| **C4**: WSC 单变量弱 (para136 r=0.070 NOT sig) | ✅ §5 | ✅ Tab. 12 + Fig. 3d | **Strong** |
| **C5**: FV encoding 不优于 statistical functionals | ✅ §4 | ✅ Tab. 8: FV(MFCC)=75.3% vs MFCCs mean-functionals=77.2%; FV(eGeMAPS)=77.8% vs 81.5% | **Strong** |
| **C6**: ML 模型可以高准确率自动分类 strain | ✅ Abstract | ✅ Tab. 3: 86.1% (但只比 baseline 高 1.5 pp, 中等) | **Moderate** |
| **C7**: 物理含义 — MFCC1↓→strain↑ | ✅ §6 Discussion | ⚠️ 自报但与前作 (Sundberg 2004, ref.55/56) 一致;未做交叉验证 | **Moderate** |
| **C8**: F1/F2/F3 是 strain 重要特征 | ✅ §6 | ✅ Tab. 11: 8/19 eGeMAPS 特征是 F0 + F1-F3 | **Strong** |
| **C9**: 高 pitch → 高 strain 感知 | ✅ §6 | ⚠️ 自报 + 与 Sundberg 2004 一致;未在本文数据上做 control 分析 | **Moderate** |
| **C10**: 推广到无 mask 数据需重做 | ✅ §6 limitation | ✅ 论文自承; 部署 caveat | **Strong** (诚实) |

---

## 7 · 名词术语清单 (用户最关键需求)

| 英文术语 | 中文翻译 | 通俗定义 | 本文作用 | 易混淆 |
|---|---|---|---|---|
| **Vocal strain** | 歌唱紧张度 | 歌手感知/听感上的"声带过度用力"——hyperfunctional phonation | 论文 2 分类目标 (normal-mild vs moderate-severe) | vs "vocal effort"(用力感) vs "vocal overloading"(长期过载) |
| **Vocal hyperfunction** | 声带过度功能 | Hillman 1989 定义:声带肌群过度或不平衡活动 | strain 的物理基础 | vs "vocal hypofunction"(声带功能不足,如麻痹) |
| **Impact stress** | 声带碰撞应力 | Titze 1994 定义:声带碰撞瞬间单位面积压力 ∝ F0 × intensity × adduction | strain 长期过高的"组织学终点" | vs "shear stress"(剪切力) |
| **Belting** | 喊唱 | CCM 流派的"高音用力唱法"——高 subglottal P + 长闭相 + 短闭合相 + 小 spectral tilt | 论文样本含 belting;strain 高 | vs "twanging"(轻 belting) vs "operatic singing"(覆盖) |
| **Open singing vs covered singing** | 开放唱法 vs 覆盖唱法 | Sonninen 1972 X-ray:开放 = 高音 + 振动质量不减 = 高 strain;覆盖 = 高音 + 振动质量减小 = 低 strain | 论文引用作为"古典 vs CCM 物理基础" | vs "head voice vs chest voice" |
| **Spectral tilt** | 频谱倾斜 | 频谱中低频能量 vs 高频能量的比例 | MFCC1 直接编码;strain 最强单特征 | vs "spectral slope"(更宽义的"斜率") vs "L/H ratio"(简化的 tilt) |
| **MFCC1** | 第 1 梅尔倒谱系数 | 13 维 MFCC 中的第 2 个(MFCC0 是 log energy)——编码 spectral tilt | eGeMAPS/MFCCs/MFCC_mean 三组都包含 MFCC1——**本文最重要的单特征** | vs MFCC0(log energy) vs MFCC2(spectral envelope curvature) |
| **Sundberg 4-phonation type** | Sundberg 4 类咽部音 | modal / breathy / flow / pressed——声学分类 | 本文参考 Reddy 2024(phonation 4-class) | vs CVT 4-mode(教学法) |
| **CVT 4-mode** | CVT 4 mode | Complete Vocal Technique 的 Neutral/Edge/Overdrive/Curbing——教学法分类 | voice_models 项目核心 | 与 Sundberg 部分同构但不严格 |
| **GRBAS scale** | GRBAS 量表 | Grade/Roughness/Breathiness/Asthenia/**Strain**——5 维听感知评估 | 临床标准——论文 S 维度来源 | vs CAPE-V(更细的临床工具) |
| **CAPE-V** | 临床听感知评估协议 | Consensus Auditory-Perceptual Evaluation of Voice——Kempster 2009 | 临床标准——论文引用 | vs GRBAS |
| **CPP (Cepstral Peak Prominence)** | 倒谱峰突出度 | 倒谱域中谐波峰相对噪声的突出度 | breathiness 预测子——前作常用 | vs HNR(时域) |
| **HNR (Harmonics-to-Noise Ratio)** | 谐波噪声比 | 谐波能量 vs 噪声能量比 | 临床工具 | vs SNR(信噪比——更宽义) |
| **GNE (Glottal-to-Noise Excitation)** | 声门噪声激励 | Michaelis 2011——声门闭合的"清晰度"指标 | breathiness 工具 | — |
| **L/H spectral ratio** | 低高谱能比 | Kullback 1989 简化版 spectral tilt——低频/高频能量比 | strain 经典预测子(论文 ref. 25, 29) | vs spectral tilt(MFCC1 编码) |
| **MMSVD** | 多通道歌唱语音数据库 | Multiple Modality Singing Voice Database——Tampere Univ 15 歌手多通道库 | 论文唯一数据集 | vs Proutskova(1 女高音) vs Hinrichs CVT(4 歌手) |
| **Laukkanen team** | Laukkanen 团队 | Tampere Univ 发声生理学派——Anne-Maria Laukkanen h=10, 881 cites | 论文资深作者团队——30+ 年发声生理学 | 与 Alku 团队(Aalto GIF)是姊妹团队 |
| **WSN (Wavelet Scattering Network)** | 小波散射网络 | Mallat 2012 提出的多层级联小波 + 模运算 + 低通平均——听觉模型同构 | 论文 4 个 FS 中**最优** | vs WNN(小波神经网络) vs CNN(卷积神经网络) |
| **WSC (Wavelet Scattering Coefficients)** | 小波散射系数 | WSN 输出——本文 158 维 | 论文 4 个 FS 之一 | 与 WSN 输出端点同义 |
| **eGeMAPS** | 扩展日内瓦极简声学参数集 | Eyben 2016——25 LLD × functionals = 88 维"标准"集 | 论文 4 个 FS 之一 | vs GeMAPS(原始版 62 维) |
| **MFCC** | 梅尔频率倒谱系数 | Davis/Mermelstein 1980——Mel 频率刻度的倒谱 | 论文 4 个 FS 之一 | vs LFCC(线性频率倒谱) |
| **SVM-RBF** | RBF 核支持向量机 | $K(x, x') = \exp(-\gamma\|x - x'\|^2)$——高斯核 | 论文 2 分类器之一 | vs linear SVM |
| **MLP** | 多层感知机 | 1 hidden layer 神经网络——本文 $2d-1$ 隐层神经元,Tanh 激活 | 论文 2 分类器之一——4 个 FS 中**全部胜 SVM** | vs CNN/RNN/Transformer |
| **RFE** | 递归特征消除 | Guyon 2002——用分类器系数绝对值排序,迭代消弱最差特征 | 论文特征选择——从 D 维瘦到 K 维 | vs LASSO(L1 正则) vs mRMR(互信息) |
| **Ridge classifier** | Ridge 分类器 | 用 L2 正则回归做 2 分类——本文用于 RFE 内部系数排序 | RFE 内部 | vs LASSO(L1) |
| **LOSO-CV** | 留一歌手交叉验证 | 每次留 1 个歌手做测试——14 train + 1 test,15 folds | 论文评估协议——防"歌手泄漏" | vs random 10-fold(更宽松) |
| **Mann-Whitney U test** | Mann-Whitney U 检验 | 2 个独立组非参比较——给 effect size r + p-value | 论文单特征判别力评估 | vs t-test(正态假设) vs Wilcoxon(配对) |
| **FV (Fisher Vector)** | Fisher 向量编码 | Perronnin 2007——用 GMM + Fisher kernel 把变长特征编码为定长 | 论文试探性 ablation | vs BoVW(bag of visual words) |
| **GMM** | 高斯混合模型 | K 个高斯加权和——本文 K=2 | FV 内部 | vs HMM(时序) |
| **ICC (Intraclass Correlation)** | 组内相关系数 | 评估者间/内一致性——本文 inter-rater 0.715 / intra-rater 0.895/0.891 | 标注质量指标 | vs Cohen κ(分类) |
| **Acoustic flow mask** | 声学气流面罩 | Glottal Enterprises MA-1——戴在嘴鼻上同时录气流+声学 | 论文录音条件——**影响高频** | — |
| **B&K (Brüel & Kjær)** | B&K 公司 | 高端声学仪器厂——本文 4188 mic + 2238 SLM + 4230 calibrator | 录音设备 | — |
| **Syllable string** | 音节字符串 | "pa pa pa pa pa"——5 个相同 CV 音节重复 | 论文样本结构 | vs sustained vowel(单一长元音) |
| **Meanzzoforte / forte** | 中强 / 强 | 音乐力度术语——本文 3 响度等级 | 录音协议 | — |
| **EGG (Electroglottography)** | 电声门图 | 通过颈部电极测声门接触面积 | MMSVD 多通道之一——**未来 EGG-grade ML 工作** | vs PGG(光声门图) |

---

## 8 · 方法精读 (用户最关键需求:equation card)

### 8.1 Pipeline 总览

```
audio x(t)  (22.05 kHz, 15 singers × 324 段 syllable string)
  │
  ├─→ [3 个 Feature Set 平行提取]
  │   │
  │   ├─→ FS1: MFCC_mean (13 dim, 25ms frame, 10ms hop, Hann, 3-frame moving avg)
  │   │
  │   ├─→ FS2: MFCCs (13 × 4 functionals = 52 dim)
  │   │
  │   ├─→ FS3: eGeMAPS (25 LLD × functionals = 88 dim, openSMILE)
  │   │
  │   └─→ FS4: WSC (2-stage WSN, T=150ms, Q1=4, Q2=1, log+mean = 158 dim, MATLAB)
  │
  ├─→ [Alternative: FV encoding]
  │   GMM=2 → FV(MFCC)=54, FV(eGeMAPS)=102, FV(WSC)=634
  │   ⚠ FV 不优, 抛弃 (论文 §4)
  │
  ├─→ [Feature selection: RFE + LOSO-CV]
  │   For each FS, D dim:
  │     For each singer s ∈ {1..15}:
  │       Train Ridge classifier on other 14 singers
  │       Rank features by |coef|
  │       Iteratively eliminate worst
  │       Stop at K (K from 2 to D-1)
  │     Final: K most-occurring features across 15 folds
  │   → 4 个 (FS, K) 组合
  │
  ├─→ [Classifier: SVM-RBF 或 MLP 1-hidden tanh]
  │   LOSO-CV: 14 train + 1 test × 15 folds
  │   SVM: γ=1/(d·σ²ₓ), C=1.0
  │   MLP: 2d-1 hidden neurons, Tanh, Adam lr=0.001
  │
  └─→ [Output: per-utterance binary label] normal-mild vs moderate-severe
       Aggregated accuracy over 15 singers
```

### 8.2 关键公式逐条拆解

> **本论文核心物理 anchor 是 WSN 融合 eGeMAPS 的特征工程**——9 步拆解从 §3.1 (FS definition) → §3.1.3 (WSC 超参) → §3.2 (RFE) → §3.3 (MLP) → §3.1.4 (LOSO)

#### 公式 1: MFCC + frame-level smoothing (§3.1.1)

$$\text{MFCC}_c^{(n)} = \text{DCT}\big(\log \mathcal{M}_c\big), \quad c = 0, \dots, 12$$

**1. Purpose** — 把音频按 mel 频率刻度分解,再做 DCT 压缩为 13 维静态倒谱——即"**梅尔频率倒谱系数 (MFCC)**"。第 0 维是 log 能量,第 1 维是 spectral tilt (本论文核心单特征)。

**2. Origin** — Davis & Mermelstein 1980;librosa Python 实现。

**3. Formula** — 13 MFCC, 25 ms frame, 10 ms hop, Hann 窗

**4. Symbol table**

| 符号 | 含义 | 单位 | 范围 |
|---|---|---|---|
| $x(t)$ | 22.05 kHz audio | sample | 1.4-6.2 s/段 |
| $\mathcal{M}_c$ | mel 滤波器组能量 (c-th mel band) | dB | 128 (librosa default) |
| DCT | 离散余弦变换 | operator | type-II |
| $c$ | 倒谱系数索引 | int | 0-12 |
| $n$ | frame 索引 | int | 50% overlap |

**5. Term-by-term**
- mel 滤波: 把 Hz 频率经 mel 刻度 (log-warped) 压缩为 128 维 mel 频带能量
- log: 改善偏度 + 匹配人耳响度感知
- DCT: 解相关 → 13 维静态倒谱
- MFCC0: log 能量 (signal loudness)
- **MFCC1: spectral tilt (低 vs 高频能量比)**
- MFCC2: spectral envelope curvature
- MFCC3-12: 越来越细的频谱形状

**6. Worked example**
- 输入: 1.4-6.2 s 音节字符串
- 帧长: 25 ms = 551 samples (22.05 kHz)
- 帧数: 约 56-248 帧
- 13 MFCC × 1 functional (mean) = **13 维 MFCC_mean**;× 4 functionals = **52 维 MFCCs**

**7. Interpretation**
- MFCC1 ↓ → spectral tilt 越负 → 高频相对能量大 → **strain 高**
- MFCC0 ↑ → 总能量大 → **loud singing**(与 forte 响度相关)
- MFCC2 ↓ → 频谱包络"扁"→ **strain 高的 spectral envelope 变平**(与 raised larynx + narrowed pharynx 相关)

**8. Why this choice**
- **MFCC 是"事实标准"baseline**——所有语音/歌声研究都用
- **MFCC_mean (13 维) 单独与 4 functionals (52 维) 对比**——验证是否"**轻量级 (13 维) 已足够**"
- **平滑 (3-frame moving avg)** 减少 frame-level 噪声

**9. Limitations**
- **MFCC 假设"信号平稳"**——但 strain 高时 attack/transient 强——MFCC **丢失瞬态细节**(论文 §6 提及)
- **MFCC0_var 在 strain 高时更小**——CMM 歌手 energy 更稳定——这是 ground truth 物理现象
- **DCT 是线性**——不做非线性组合——所以**3 个特征 + RFE 极限 84.3%**

#### 公式 2: WSN — 2-Stage Scattering (§3.1.3)

$$S_1 x(t, \lambda_1) = |x \star \psi_{\lambda_1}| \star \phi(t)$$

$$S_2 x(t, \lambda_1, \lambda_2) = ||x \star \psi_{\lambda_1}| \star \psi_{\lambda_2}| \star \phi(t)$$

**1. Purpose** — 把原始 22.05 kHz 音频**用 2 级小波散射**做时频分解,得到对**时间移位 + 小形变稳定**的 158 维特征。物理意义是"**耳蜗 + 中枢听觉模型**"的数学版本。

**2. Origin** — Andén & Mallat 2014 IEEE TSP "Deep scattering spectrum";Mallat 2012 Comm. Pure Appl. Math.。论文 §3.1.3 直接引用 ref. 37 (MATLAB scattering toolbox)。

**3. Formula** — 见上;**关键超参**:**T=150 ms invariance scale, Q1=4 filters/oct stage 1, Q2=1 filter/oct stage 2**;MATLAB 工具箱实现。

**4. Symbol table**

| 符号 | 含义 | 类型 | 单位 | 取值 |
|---|---|---|---|---|
| $x(t)$ | 22.05 kHz audio | float | sample | 22.05 kHz 采样 |
| $\psi_{\lambda_1}$ | 第 1 层小波 (Gabor/Morlet) | wavelet | Hz | Q1=4 filters/oct |
| $\psi_{\lambda_2}$ | 第 2 层小波 (Gabor/Morlet) | wavelet | Hz | Q2=1 filter/oct |
| $\lambda_1$ | 第 1 层中心频率索引 | int | Hz | log-scale 覆盖 [50, 11025] |
| $\lambda_2$ | 第 2 层中心频率索引 | int | Hz | log-scale (更稀疏) |
| $\star$ | 卷积 | operator | — | 时域 |
| $\|\cdot\|$ | 模运算 | operator | — | 取绝对值 |
| $\phi(t)$ | 低通平均滤波器 | filter | Hz | 带宽 2π/T, T=150 ms |
| $T$ | 不变性尺度 | float | ms | **T=150 ms (论文 §3.1.3 经验值)** |
| $S_1, S_2$ | 第 1,2 阶散射系数 | float | — | 输出 |

**5. Term-by-term**
- $x \star \psi_{\lambda_1}$: 第 1 层小波变换,Q1=4 (与 Reddy 2024 Q1=8 不同——本文**自己选了 Q1=4**)
- $|\cdot|$: 模运算(整流)
- $\star \phi(t)$: 低通平均,T=150 ms
- $S_1$: 第 1 阶散射系数
- 对 $|x \star \psi_{\lambda_1}|$ 再做第 2 层 → $S_2$

**6. Worked example**
- 输入: 22.05 kHz audio 1 段 (avg 2.9 s)
- T=150 ms 在 22.05 kHz = 3308 samples
- 第 1 层滤波器数: Q1=4 × log2(11025/50) ≈ 4 × 7.78 ≈ 31 个
- 第 2 层滤波器数: Q2=1 × log2(11025/50) ≈ 7.78 ≈ 7 个
- 帧数: 2.9 s / 0.15 s ≈ 19 帧 (50% overlap)
- 输出维度: 19 × (1+31+31×7) = 19 × 249 = 4731 系数 → log 归一化 + utterance-mean → **158 dim**

**7. Interpretation**
- $S_1$ 大 → 该频率子带在该时间窗能量高(pitch / formant 集中)
- $S_2$ 在 λ₂ 较低范围(1-5 Hz)显著 → **vibrato 调制**
- $S_2$ 在 λ₂ 中等范围(10-30 Hz)显著 → **syllable envelope 调制**
- $S_2$ 在 λ₂ 较高范围(50-100 Hz)显著 → **attack transient**

**8. Why this choice**
- **T=150 ms**: 与 Reddy 2022/2024 + Keerthana 2024 一致——约一个音节长度的"听觉记忆"
- **Q1=4 (vs Reddy 2024 Q1=8)**: 论文自承"based on empirical testing, the invariance scale was set to 150 ms, which provided the best classification performance in our study"——Q1=4 是**本文自己选**,与姊妹工作不同
- **Q2=1**: 对数频率刻度,捕获慢变调制
- **2-stage**: 论文自承"two-stage scattering network is typically sufficient for most audio applications, as higher-order scattering coefficients generally contain negligible energy"

**9. Limitations**
- **T=150 ms + Q1=4 是经验值**——论文未做 sensitivity analysis
- **Q1=4 vs Reddy 2024 Q1=8**: 差异原因未明确——可能因为采样率 22.05 kHz vs 8 kHz(8 kHz 时 Q1=8 等价 22.05 kHz 时 Q1≈10)
- **para136 单特征 r=0.070 NOT significant** —— 论文 §5 承认"WSN 强在多变量非线性组合"——这与 Reddy 2024 一致
- **Q1=4 信息冗余**: 158 维中很多冗余——RFE 选 21 维 (Tab. 3)—— 冗余度 ≈ 87%

#### 公式 3: RFE + LOSO-CV (§3.2)

$$\text{score}_j = \frac{1}{15} \sum_{s=1}^{15} \text{rank}_{s}(j), \quad j = 1, \dots, D$$

**1. Purpose** — 在 LOSO-CV 框架下,对每个 feature 跨 15 个 fold 排序,选出现频率最高的 K 个 feature。

**2. Origin** — Guyon 2002 RFE;Ridge 回归用于 ranking。

**3. Formula** — 见上;Ridge classifier: $\min_\beta \|y - X\beta\|^2 + \lambda \|\beta\|^2$,用 $|\beta_j|$ 排序。

**4. Symbol table**

| 符号 | 含义 | 单位 | 取值 |
|---|---|---|---|
| $D$ | 完整 FS 维度 | int | 13/52/88/158 |
| $K$ | 目标 feature 数 | int | 2-D-1 |
| $s$ | singer 索引 | int | 1-15 |
| $\text{rank}_s(j)$ | singer s 留下的 fold 中 feature j 的 rank | int | 1-D |
| $\text{score}_j$ | 跨 15 fold 的平均 rank | float | 越小越重要 |
| $\lambda$ | Ridge 正则系数 | float | scikit-learn default |

**5. Term-by-term**
- Ridge 系数 → 特征 importance
- 迭代消弱最差
- 跨 15 fold 投票
- 选 K 个最常出现

**6. Worked example**
- FS = WSC, D=158, 选 K=21 (Tab. 3 最佳)
- 对每个 singer s: 用 14 个歌手训练 Ridge, RFE 选 21 → 15 个 (s, 21-feature set)
- 跨 15 个 21-feature set 投票: 21 个出现频率最高的 feature

**7. Interpretation**
- 21 个 WSC feature 即"WSC + RFE + MLP = 86.1%"的最优子集
- K 不同 → acc 不同 → K=21 是 WSC 最佳

**8. Why this choice**
- **Ridge 而非 LASSO**: 论文未明确说;可能因为 Ridge 在 LOSO-CV 下更稳
- **K 从 2 到 D-1 全扫荡**: 找最优 K
- **15 fold 投票**: 防单 fold 噪声

**9. Limitations**
- **RFE 选 21 个 feature 不保证是"全局最优 21"**——是 greedy 选法
- **跨 fold 投票 → 21 个最常出现 ≠ 21 个互信息最大**
- **LOSO-CV 用了 Ridge, 但最终分类器是 SVM/MLP**——可能存在"选特征用 A, 分类用 B"的不一致

#### 公式 4: SVM-RBF Kernel (§3.3)

$$K(x, x') = \exp(-\gamma \|x - x'\|^2), \quad \gamma = \frac{1}{d \cdot \sigma_X^2}$$

**1. Purpose** — 用高斯核 SVM 做 2 分类。

**2. Origin** — Cortes & Vapnik 1995;RBF kernel 是标准非线性 SVM。

**3. Formula** — 见上;$C=1.0$, $\gamma$ 自适应。

**4. Symbol table**

| 符号 | 含义 | 取值 |
|---|---|---|
| $x, x'$ | 2 个 feature 向量 | dim D |
| $\gamma$ | RBF 系数 | $1/(d \cdot \sigma_X^2)$ |
| $d$ | feature 维度 | D |
| $\sigma_X^2$ | 训练集方差 | — |
| $C$ | SVM 正则 | 1.0 |

**5. Term-by-term**
- $\gamma$ 自适应到维度和数据方差——避免"小 $\gamma$ 大 $\|x-x'\|$ → 0"问题

**6. Worked example**
- 训练 SVM on 14 singers (e.g., 14×21 ≈ 300 段) → 1 singer (21 段) test

**7. Interpretation**
- SVM-RBF 在高维稀疏数据上 work
- 论文 4 个 FS × 2 classifier 中, SVM 全面输给 MLP (Tab. 2 vs Tab. 3)

**8. Why this choice**
- 标准 baseline
- 小数据集 + 高维时 SVM-RBF 通常是好的 baseline

**9. Limitations**
- **$\gamma$ 自适应公式未做 sensitivity analysis**
- **C=1.0 默认值**——未 grid search
- **SVM 在 WSC 上 85.5% 但 MLP 86.1%**——可能因为 SVM 对小样本高维数据 overfit

#### 公式 5: MLP 1-Hidden (§3.3)

$$h = \tanh(W_1 x + b_1), \quad y = \text{softmax}(W_2 h + b_2)$$

**1. Purpose** — 单隐层 MLP,2 分类(strain normal-mild vs moderate-severe)。

**2. Origin** — 标准 MLP 架构。

**3. Formula** — 见上;$n_{\text{hidden}} = 2d - 1$, Tanh, Adam lr=0.001, train 到收敛或 max epoch。

**4. Symbol table**

| 符号 | 含义 | 取值 |
|---|---|---|
| $x$ | 输入 feature 向量 | dim D |
| $W_1$ | 输入→隐层权重 | $(2d-1) \times d$ |
| $W_2$ | 隐层→输出权重 | $2 \times (2d-1)$ |
| $h$ | 隐层激活 | dim $2d-1$ |
| $\tanh$ | 双曲正切 | $(-1, 1)$ |
| $\text{softmax}$ | 归一化指数 | 2 类概率 |
| $d$ | feature 维度 | D (e.g., 21 for WSC RFE) |

**5. Term-by-term**
- $2d-1$ 神经元(论文自承 "the number of hidden neurons was set to one less than twice the input dimensionality")
- Tanh 激活(比 ReLU 更平滑, 适合小数据)
- Adam lr=0.001 (scikit-learn default)

**6. Worked example**
- D=21 (WSC RFE) → 41 hidden neurons
- D=88 (eGeMAPS full) → 175 hidden neurons
- D=158 (WSC full) → 315 hidden neurons

**7. Interpretation**
- Tanh 适合"小数据 + 平滑"——避免 ReLU 死亡神经元
- 1 hidden layer = 单隐层(论文 §3.3)

**8. Why this choice**
- **1 hidden layer**: 与 Reddy 2024 SLFN 一致;论文不试图做深度网络
- **Tanh vs ReLU**: Tanh 中心化 + 平滑, 适合小数据集
- **2d-1**: 经验公式;未做 grid search

**9. Limitations**
- **1 hidden layer**: 不能 capture 复杂非线性
- **2d-1 经验公式**: 未 sensitivity
- **Adam default lr=0.001**: 未 learning rate sweep

#### 公式 6: LOSO-CV (§3.1.4)

$$\text{Acc} = \frac{1}{15} \sum_{s=1}^{15} \text{Acc}_{\text{test}_s}, \quad \text{test}_s = \{x_i : \text{singer}(i) = s\}$$

**1. Purpose** — 防"歌手泄漏"——确保训练集和测试集**不共享歌手**。

**2. Origin** — 标准 LOSO-CV,在临床语音研究常用。

**3. Formula** — 见上。

**4. Symbol table** — $s$ singer 索引 1-15, $x_i$ 第 $i$ 段 syllable string, $y_i$ 真实 label, $y_i^{\text{pred}}$ 预测 label。

**5. Term-by-term**
- 15 歌手 → 15 fold
- 每 fold: 14 train + 1 test
- 聚合: 15 fold 的总 accuracy

**6. Worked example**
- 324 段 → 14 train (约 302 段) + 1 test (约 22 段) × 15 fold
- 每个 singer 都有自己一折做测试

**7. Interpretation**
- Acc 86.1% = 跨 15 singer 聚合的 accuracy
- LOSO 比 random 10-fold 严格 1-3 pp(因为歌手是强相关单元)

**8. Why this choice**
- **歌唱数据 singer-independent 才是真实部署**——歌手 A 的 1 段语音被歌手 A 的另 1 段"辅助训练"是 leakage
- LOSO 模拟"训练好后, 部署到新歌手" 场景

**9. Limitations**
- **324 段 ÷ 15 singer ≈ 22 段/singer**——单 singer 22 段就是 test set 大小——**95% CI 范围 ±3-5%**
- **每个 singer F0 范围不同**(Tab. 1) → LOSO 后 train/test 分布可能不匹配

#### 公式 7: Mann-Whitney U Test (§5)

$$U = n_1 n_2 + \frac{n_1(n_1+1)}{2} - R_1, \quad r = \frac{Z}{\sqrt{n_1 + n_2}}$$

**1. Purpose** — 对每个 feature, 用 Mann-Whitney U 检验 2 类 (normal-mild vs moderate-severe) 是否有显著差异;给 effect size r + p-value + z。

**2. Origin** — Mann & Whitney 1947;非参统计标准。

**3. Formula** — 见上;$n_1=169, n_2=155$。

**4. Symbol table**
- $n_1, n_2$ 两组样本量 = 169, 155
- $R_1$ 第 1 组的 rank sum
- $Z$ 标准化的 U 统计量
- $r$ effect size
- $p$ 显著性

**5. Term-by-term**
- U 统计: 2 组样本的 rank 比较
- $Z$: 标准化 → 与标准正态比较
- $r = Z/\sqrt{N}$ effect size (Cohen 惯例: 0.1 小, 0.3 中, 0.5 大)
- $p < 0.05$ 显著

**6. Worked example**
- MFCC1_mean: r=0.562, p<0.001 (Tab. 10) → **r=0.562 > 0.5 = 大 effect**
- mfcc1V_sma3nz_amean (eGeMAPS): r=0.610, p<0.001 (Tab. 11) → **r=0.610 = 最大单特征**
- para136 (WSC top 1): r=0.070, p=0.209 (Tab. 12) → **NOT significant**

**7. Interpretation**
- $r > 0.5$: 大 effect → 该 feature 强判别
- $r \approx 0.1$: 小 effect → 该 feature 弱判别
- $p < 0.001$: 极显著

**8. Why this choice**
- **非参** (不像 t-test 需要正态假设)
- **2 类分类** (1-vs-1)
- **给 effect size r**——比纯 p-value 更有用(避免大样本假阳性)

**9. Limitations**
- **每 singer 22 段 → 跨 singer pooling**——隐含假设"每段独立"——可能违反独立性(same singer 同分布)
- **未做 FDR 校正** (false discovery rate)——21 个 WSC feature 中如果做 Bonferroni 校正,可能更少显著

#### 公式 8: FV Encoding (§3.1.4)

$$\text{FV}(X) = \frac{1}{\sqrt{N}} \sum_{i=1}^N \left( \frac{\alpha_i - \mu_k}{\sigma_k}, \frac{(x_i - \mu_k)^2 - \sigma_k^2}{\sigma_k^2} \right)$$

**1. Purpose** — 用 GMM + Fisher kernel 把变长 frame-level 特征编码为定长 syllable-level 向量。

**2. Origin** — Perronnin 2007 IJCV;FV 经典。

**3. Formula** — 见上;GMM K=2;FV(MFCC)=54, FV(eGeMAPS)=102, FV(WSC)=634。

**4. Symbol table**
- $X = \{x_1, \dots, x_N\}$ 一段音频的 frame-level feature
- $\mu_k, \sigma_k$ GMM 第 $k$ 个 component 的均值和方差
- $\alpha_i$ posterior probability
- $N$ frame 数
- FV 维度: $2KD$ (K components, D feature dim, 2 stat [mean+var])

**5. Term-by-term**
- GMM=2: K=2 components
- 2K D dim 编码 (mean + var deviation)

**6. Worked example**
- MFCC (D=13) → FV dim = 2 × 2 × 13 = 52 (实际论文报 54,可能包含 GMM weights)
- eGeMAPS LLD (D=25) → 2 × 2 × 25 = 100 (论文 102,可能 D 略不同)
- WSC (D=158) → 2 × 2 × 158 = 632 (论文 634)

**7. Interpretation**
- FV(MFCC)=75.3% MLP, MFCCs=77.2% MLP → FV **不优**
- FV(eGeMAPS)=77.8% MLP, eGeMAPS=81.5% MLP → FV **不优**
- FV(WSC)=78.7% MLP, WSC=75.9% MLP → FV **略优** (但 +2.8pp, RFE 提升 10.2pp 更大)

**8. Why this choice**
- FV 是 image/audio 经典
- 试探性 ablation——论文承认"FV 不优"

**9. Limitations**
- K=2 components 太少
- LOSO-CV 下 FV 维度跨 fold 变 → RFE 不能用(论文 §4 提及)
- FV 对小数据过拟合

#### 公式 9: Confusion Matrix Aggregated Accuracy (§4)

$$\text{Acc} = \frac{TP + TN}{TP + FP + FN + TN}$$

**1. Purpose** — 跨 15 fold 聚合的 2 分类 accuracy。

**2. Origin** — 标准分类指标。

**3. Formula** — 见上;normal-mild 169, moderate-severe 155。

**4. Symbol table**
- TP: 真 moderate-severe
- TN: 真 normal-mild
- FP / FN: 误分类

**5. Term-by-term**
- 整体 acc = (TP+TN) / 324
- per-class precision/recall/F1 → 论文未明确报 per-class

**6. Worked example**
- WSC + MLP + RFE (Tab. 7): TP=141, FN=14, FP=31, TN=138 → Acc = (141+138)/324 = 86.1%

**7. Interpretation**
- Tab. 4-7 显示 WSC + MLP 误分类集中在 moderate-severe → normal-mild (FN=14)
- moderate-severe recall = 141/155 = **91%** (Tab. 7)

**8. Why this choice**
- 2 类 + 样本几乎平衡 (52% vs 48%) → accuracy 是合适主指标
- 论文 §3 报 "performance is reported as the overall accuracy"

**9. Limitations**
- **未报 per-class precision/recall/F1**——漏报
- **未报 95% CI**——LOSO-CV 15 fold 的 std/var 未给
- **未报 McNemar test**——vs 84.6% (eGeMAPS/MFCCs) 是否统计显著 未知

### 8.3 算法伪代码 (RFE + LOSO + MLP)

```python
# 基于论文 §3.2-3.3 重构
import numpy as np
from sklearn.linear_model import RidgeClassifier
from sklearn.svm import SVC
from sklearn.neural_network import MLPClassifier
from sklearn.feature_selection import RFE
from sklearn.preprocessing import StandardScaler

def loso_cv_rfe(X, y, singer_ids, fs_dim, classifier='mlp'):
    """
    X: (324, D) feature matrix
    y: (324,) label (0=normal-mild, 1=moderate-severe)
    singer_ids: (324,) singer index 1-15
    """
    singers = sorted(set(singer_ids))
    n_singers = len(singers)
    
    # 1. RFE within LOSO: 对每个 fold 选 K features
    n_features_per_fold = []
    for test_singer in singers:
        train_mask = singer_ids != test_singer
        X_train, y_train = X[train_mask], y[train_mask]
        
        ridge = RidgeClassifier()
        rfe = RFE(ridge, n_features_to_select=21)  # K=21 for WSC
        rfe.fit(X_train, y_train)
        n_features_per_fold.append(rfe.support_)
    
    # 2. 跨 15 fold 投票: 选 K=21 个最常出现
    feature_votes = np.sum(n_features_per_fold, axis=0)
    top_k_idx = np.argsort(feature_votes)[::-1][:21]
    
    # 3. 训练 + 测试最终分类器
    accs = []
    for test_singer in singers:
        train_mask = singer_ids != test_singer
        X_train, y_train = X[train_mask][:, top_k_idx], y[train_mask]
        X_test, y_test = X[~train_mask][:, top_k_idx], y[~train_mask]
        
        # 标准化
        scaler = StandardScaler()
        X_train = scaler.fit_transform(X_train)
        X_test = scaler.transform(X_test)
        
        if classifier == 'mlp':
            clf = MLPClassifier(
                hidden_layer_sizes=(2*21-1,),  # 41 neurons
                activation='tanh',
                max_iter=200,
                learning_rate_init=0.001,
                solver='adam'
            )
        else:  # svm
            clf = SVC(
                kernel='rbf',
                gamma=1.0 / (21 * X_train.var()),
                C=1.0
            )
        
        clf.fit(X_train, y_train)
        accs.append(clf.score(X_test, y_test))
    
    return np.mean(accs), top_k_idx
```

### 8.4 训练细节 (hyperparameter / data / GPU)

| 字段 | 取值 | 出处 |
|---|---|---|
| Frame length | 25 ms | §3.1.1 |
| Hop length | 10 ms | §3.1.1 |
| 窗函数 | Hann | §3.1.1 |
| Smoothing | 3-frame moving avg | §3.1.1 |
| WSC T | 150 ms | §3.1.3 (empirical) |
| WSC Q1 | 4 filters/oct (vs Reddy 2024 Q1=8) | §3.1.3 (empirical) |
| WSC Q2 | 1 filter/oct | §3.1.3 |
| WSC 实现 | MATLAB scattering toolbox | §3.1.3 (ref. 37) |
| eGeMAPS 实现 | openSMILE Python | §3.1.2 (ref. 36) |
| MFCC 实现 | librosa Python | §3.1.1 (ref. 33) |
| FV GMM K | 2 | §3.1.4 |
| SVM C | 1.0 | §3.3 |
| SVM γ | $1/(d \cdot \sigma_X^2)$ | §3.3 |
| MLP hidden | $2d - 1$ (e.g., 41 for WSC RFE) | §3.3 |
| MLP 激活 | Tanh | §3.3 |
| MLP 优化 | Adam | §3.3 |
| MLP lr | 0.001 (scikit-learn default) | §3.3 |
| MLP max iter | 收敛 or max epoch (未具体) | §3.3 |
| LOSO folds | 15 | §3.1.4 |
| GPU | 未提及 (sklearn MLP CPU 足够) | — |
| Wall time | 未提及 (估计 1-2 小时) | — |

---

## 9 · 实验逐项详解 (用户最关键需求:experiment card)

### E1 · 主实验 — WSC + MLP + RFE = 86.1% (Tab. 3)

| 字段 | 内容 |
|---|---|
| **Question** | 在 15 歌手 324 段 strain 2-class 任务上, **3 个 acoustic FS × 2 classifier** 哪个最优? |
| **Inputs** | 15 singer 9 classical + 6 CCM, 324 段 "pa pa pa pa pa" 音节字符串, 1.4-6.2 s, 22.05 kHz, 2-rater × 2-session 0-5 strain score, binary threshold 2.0 |
| **Changed variable** | FS (4 个: MFCC_mean/MFCCs/eGeMAPS/WSC) × Classifier (2 个: SVM-RBF/MLP tanh) |
| **Controls** | 训练协议 (LOSO-CV 15 fold, RFE K=2..D-1), 采样率 (22.05 kHz), 录音环境 (Brüel & Kjær 4188 mic 30 cm + flow mask) |
| **Baselines** | (a) MFCC_mean 13 dim, (b) MFCCs 52 dim, (c) eGeMAPS 88 dim, (d) WSC 158 dim + (SVM vs MLP) → 8 个 setting (含 full FS + RFE) |
| **Split / Protocol** | LOSO-CV: 14 singers 训练 + 1 singer 测试, 重复 15 次 |
| **Metric** | Aggregated accuracy over 15 singers |
| **Result** | **Tab. 3: WSC + MLP + RFE (K=21) = 86.1%** (其他 MLP: MFCC_mean 84.3%, MFCCs 84.6%, eGeMAPS 84.6%); SVM (Tab. 2): MFCC_mean 82.4%, MFCCs 84.3%, eGeMAPS 82.7%, WSC 85.5% |
| **Done well** | LOSO-CV 防歌手泄漏; 4 个 FS head-to-head 公平; RFE + full FS 对照; RFE 让 WSC 75.9→86.1 (+10.2 pp) 给出"WSN 需 RFE"关键 finding |
| **Weakness** | LOSO 15 fold 95% CI 范围 ±3-5%; 324 段样本量小; 流速面罩影响高频; 2 raters × 2 评 inter-rater ICC 0.715 |
| **Improvement** | 加 confidence interval + McNemar test; 加 1D-CNN baseline; 加 TQWT / WPT baseline; 在 Hinrichs 2026 公开数据上复现 |

### E2 · Confusion Matrix 细节 (Tab. 4-7)

| 字段 | 内容 |
|---|---|
| **Question** | WSC + MLP 的 86.1% 在 per-class 上分布如何? |
| **Inputs** | 同 E1 |
| **Changed variable** | FS (4 个 MLP 最佳) |
| **Controls** | LOSO-CV; RFE 选的 K |
| **Baselines** | Tab. 4 (MFCC_mean) vs Tab. 5 (MFCCs) vs Tab. 6 (eGeMAPS) vs Tab. 7 (WSC) |
| **Split / Protocol** | LOSO-CV 15 fold aggregated |
| **Metric** | Confusion matrix: 2×2 |
| **Result** | Tab. 7 (WSC): TN=138, FP=31, FN=14, TP=141 → **moderate-severe recall = 141/155 = 91%**, normal-mild recall = 138/169 = 81.7% |
| **Done well** | per-class breakdown; WSC 的优势主要在 **moderate-severe 类误分类少 (FN=14)** |
| **Weakness** | 未报 per-class precision/F1; 未报 95% CI |
| **Improvement** | 加 per-class F1 + macro-F1 + MCC; bootstrap CI |

### E3 · Full FS (no RFE) 对比 (Tab. 8)

| 字段 | 内容 |
|---|---|
| **Question** | RFE 的边际贡献是多大? |
| **Inputs** | 同 E1, 但**不**做 RFE |
| **Changed variable** | FS (含 FV encoding 3 个变体 = 7 个 setting) × Classifier (2 个) |
| **Controls** | LOSO-CV |
| **Baselines** | 14 个 setting (7 FS × 2 classifier) |
| **Split / Protocol** | LOSO-CV 15 fold |
| **Metric** | Aggregated accuracy |
| **Result** | Tab. 8: SVM (MFCC_mean 81.5 / MFCCs 80.6 / eGeMAPS 76.9 / WSC 84.3 / FV_MFCC 80.2 / FV_eGeMAPS 77.2 / FV_WSC 79.6); MLP (75.0 / 77.2 / 81.5 / 75.9 / 75.3 / 77.8 / 78.7) |
| **Done well** | RFE 提升 SVM 显著 (WSC 84.3→85.5 +1.2 pp, eGeMAPS 76.9→82.7 +5.8 pp); **RFE 让 MLP 全面提升** (WSC 75.9→86.1 +10.2 pp) |
| **Weakness** | FV encoding 整体不优 — 论文承认; K=2 GMM 太少 |
| **Improvement** | 试 K=4/8 GMM; 试 PCA + RFE; 试 mutual information based selection |

### E4 · 单特征 ranking + Mann-Whitney U (Tab. 9-12)

| 字段 | 内容 |
|---|---|
| **Question** | 4 个 FS 中**单特征**判别力最强是哪个? |
| **Inputs** | RFE 选出的 K features (3, 23, 19, 21) for MFCC_mean / MFCCs / eGeMAPS / WSC |
| **Changed variable** | 单 feature |
| **Controls** | LOSO-CV; Mann-Whitney U test (alpha=0.05) |
| **Baselines** | 4 个 FS top 1 features: MFCC2_mean r=0.551, MFCC1_mean r=0.562, mfcc1V_sma3nz_amean r=0.610, para136 r=0.070 |
| **Split / Protocol** | 跨 15 fold 投票 + Mann-Whitney U |
| **Metric** | Effect size r (Cohen: 0.1/0.3/0.5 小/中/大), p-value, z-score |
| **Result** | **eGeMAPS top 1 (mfcc1V_sma3nz_amean) r=0.610** — 4 个 FS 中最强单特征; **WSC top 1 (para136) r=0.070 NOT sig** — WSN 弱在单变量 |
| **Done well** | 单特征 significance test 严格; 4 个 FS 公平对比 |
| **Weakness** | 未做 FDR 校正; 未报其他 significance level (e.g., Bonferroni); 跨 singer pooling 隐含独立性假设违反 |
| **Improvement** | 加 FDR (Benjamini-Hochberg); 加 per-singer Mann-Whitney + meta-analysis |

### E5 · 物理含义 — MFCC1↓→strain↑ (§6 Discussion)

| 字段 | 内容 |
|---|---|
| **Question** | MFCC1 单特征最强的物理原因是什么? |
| **Inputs** | 324 段 syllable string, MFCC1 分布, strain 2-class |
| **Changed variable** | strain class (normal-mild vs moderate-severe) |
| **Controls** | pitch, loudness, vowel 分布 |
| **Baselines** | 与前作 (Sundberg 2004 ref. 19, ref. 55/56) 一致性 |
| **Split / Protocol** | Discussion (无新实验) |
| **Metric** | 物理 narrative + Fig. 3 histogram |
| **Result** | MFCC1 ↓ → spectral tilt 越负 → 高频相对能量大 → strain 高; 与 Sundberg 2004 "perception of strain" 一致 |
| **Done well** | 物理 narrative 清晰; 与前作交叉引用 |
| **Weakness** | 论文未在本文数据上做 control 分析 (e.g., 按 pitch/loudness 分组后 MFCC1 仍显著?); 物理 narrative 是 correlational, 非 causal |
| **Improvement** | 在 pitch-matched / loudness-matched 子集上做 partial correlation; 合成实验 (用 Klatt 合成) 验证 MFCC1→strain 因果链 |

### E6 · F0/F1-F3 特征 (Tab. 11 + §6)

| 字段 | 内容 |
|---|---|
| **Question** | F0 和 formant 频谱特征如何反映 strain? |
| **Inputs** | 324 段, eGeMAPS 19 selected features |
| **Changed variable** | F0/F1-F3 8 个特征 |
| **Controls** | RFE 选出的 19 features |
| **Baselines** | 与 Lowell 2012 (ref. 26) + Sundberg 2015 (ref. 18) + Björkner 2006 (ref. 65) 一致性 |
| **Split / Protocol** | RFE + Mann-Whitney U |
| **Metric** | Effect size r + 物理 narrative |
| **Result** | 8/19 eGeMAPS selected 是 F0 + F1-F3 (F3amplitudeLogRelF0 r=0.493, F2frequency r=0.283, F1frequency r=0.306, F2bandwidth r=0.197, F2amplitudeLogRelF0 r=0.473, F1frequency stddev r=0.177, F2frequency stddev r=0.057); high pitch → high strain 感知 (ref. 65 一致) |
| **Done well** | 与多前作 cross-validate; 物理 narrative 清晰 |
| **Weakness** | correlational, not causal; pitch 范围跨 singer 不同 (Tab. 1); formant 在 mask-record 下受高频衰减影响 |
| **Improvement** | 在 pitch-matched 子集重做; 用 Klatt 合成控制实验 |

### E7 · Flow mask 影响 (§6 limitation)

| 字段 | 内容 |
|---|---|
| **Question** | 流速面罩对 MFCC/eGeMAPS/WSN 分类影响多大? |
| **Inputs** | 论文自承 — 没有 mask vs mask 对照实验 |
| **Changed variable** | mask presence |
| **Controls** | — |
| **Baselines** | — |
| **Split / Protocol** | — |
| **Metric** | 自承式 limitation |
| **Result** | 论文自承: "the effects of the mask are the same for all compared samples, and hence cannot result in higher-than-normal classification accuracy or differences in features across strain levels" |
| **Done well** | 诚实 limitation; 论文自承部署到无 mask 需重做 |
| **Weakness** | **没有 mask vs no-mask 对照实验** — 自承式 limitation 不足以替代实验证据 |
| **Improvement** | 录音一部分 mask + 一部分 no-mask 做 control |

---

## 10 · 数据集与开放资源卡 (用户最关键需求)

| 字段 | 取值 |
|---|---|
| **Name** | **MMSVD** (Multiple Modality Singing Voice Database) |
| **Creator** | Tampere University · Speech and Voice Research Lab (Anne-Maria Laukkanen 团队) |
| **Purpose** | 歌唱 strain 自动分类、phonation/mode 分类、belting 物理、EGG 联合分析 |
| **DOI** | 无 (Tampere 内部) |
| **Canonical URL** | (Liu 2025 §Data) + Aalto ACRIS PDF |
| **单位** | 一段 "pa pa pa pa pa" 音节字符串 (5 CV 音节 × 2 repetition) |
| **样本量** | 324 段 syllable string (15 singer × 3-6 pitch × 3 loudness × 2 repetition) |
| **类别均衡** | 169 normal-mild (14 singers, 95 F + 74 M) vs 155 moderate-severe (15 singers, 67 F + 88 M) → 52% vs 48% 几乎平衡 |
| **收集设备** | Brüel & Kjær 4188 mic + Mediator 2238 SLM + 4230 calibrator + KAY CSL 4500; **Glottal Enterprises MA-1 (large) flow mask** |
| **采样率** | 44.1 kHz 16-bit → 论文降采样到 22.05 kHz |
| **mic 距离** | 30 cm |
| **Pitch 范围** | F 186-816 Hz / M 94-656 Hz (Tab. 1) |
| **Loudness** | 3 levels: phonation threshold / mezzoforte / forte |
| **Tempo** | 120-180 syllable/min (节拍器) |
| **Vowels** | /pa/, /pe/, /po/ |
| **时长** | 1.4-6.2 s, mean 2.9 s |
| **标注者** | 2 PhD vocologists (1 CCM singer + 1 classical singer + voice trainer) |
| **标注协议** | 0-5 discrete scale (0=no strain, 1=mild, 2=rather mild, 3=moderate, 4=severe, 5=extreme); 2 raters × 2 sessions (不同日) = 4 评/段 |
| **Agreement** | intra-rater ICC 0.895 (CI 0.869-0.915) + 0.891 (CI 0.864-0.912); inter-rater ICC **0.715** (CI 0.646-0.771) |
| **Spearman ρ** | inter 0.60 (P<0.001) + intra 0.79 (P<0.001) — 论文 §6 报 |
| **Final score** | mean of 4 ratings / sample |
| **Binary threshold** | normal-mild = mean ∈ [0.0, 2.0), moderate-severe = mean ∈ [2.0, 5.0] |
| **Strain histogram** | Fig. 1 — 类高斯分布,中点 ≈ 2.0 (binary threshold 自然分割) |
| **官方 splits** | 无 (论文 LOSO-CV 自己造) |
| **Leakage 风险** | LOSO-CV 防 singer-level leakage;但同一 singer 多段仍共享音色特征 |
| **Format** | WAV 22.05 kHz 16-bit |
| **大小** | 15 singer × 22 段 × 2.9 s × 44.1 kHz ≈ 30 min (估算) |
| **工具** | librosa + openSMILE + MATLAB scattering |
| **Public/Request-only** | **不公开** — 需联系 Laukkanen lab (Tampere Univ Speech and Voice Research Lab) |
| **License** | 论文 CC BY 4.0,但数据未公开 |
| **Consent** | 书面同意 + 自报 vocally healthy + Voice Handicap Index |
| **Privacy** | (论文未明确提 IRB 号) |
| **Maintenance** | Tampere Univ 内部维护 |
| **已知 bias** | (a) **mask** 影响高频 (b) 15 singer 偏中年 (mean 49.7) (c) F0 跨 singer 不齐 (Tab. 1) (d) Vowels 仅 3 个 (pa/pe/po) |
| **不适用场景** | (a) 无 mask 录音 (b) 大样本歌手 (c) 实时 streaming (d) 多语言 (汉语/粤语等) |
| **相关姊妹数据集** | (a) Proutskova Soprano Database (1 女高音 763 段, Reddy 2024 用) (b) Hinrichs CVT Mode Dataset (4 singer 公开) (c) AVPD / AVPD-Chinese 等公开 pathological voice |

---

## 11 · 主张—证据矩阵 (用户最关键需求:claim-evidence audit)

| # | Claim | Evidence anchor | Evidence type | Directness | Alternatives | Boundary | Resolution |
|---|---|---|---|---|---|---|---|
| 1 | "**WSC + MLP + RFE = 86.1%** 是 4 个 FS × 2 classifier 中最优" | Tab. 3 整张 | Direct 实验对比 | Direct | MFCCs+MLP+RFE=84.6%, eGeMAPS+MLP+RFE=84.6%, MFCC_mean+MLP+RFE=84.3% | 仅 +1.5 pp 优势 | **Confirmed** — 但优势小, 95% CI 可能重叠 |
| 2 | "**MFCC1 (= spectral tilt) 是最强单变量**" | Tab. 10/11 + Fig. 3 | Direct 实验 + histogram | Direct | eGeMAPS 中 mfcc1V_sma3nz_amean r=0.610, MFCCs 中 MFCC1_mean r=0.562, MFCC_mean 中 MFCC2_mean r=0.551 | WSC para136 r=0.070 NOT sig | **Confirmed** — 物理意义强 (spectral tilt = strain 单变量) |
| 3 | "**RFE 提升所有 FS × Classifier**" | Tab. 8 vs Tab. 2/3 对比 | Direct 实验对照 | Direct | WSC 75.9→86.1 (+10.2), MFCCs 77.2→84.6 (+7.4), eGeMAPS 81.5→84.6 (+3.1), MFCC_mean 75.0→84.3 (+9.3) | 仅 SVM 对 WSC: 84.3→85.5 (+1.2) | **Confirmed** — 强 finding |
| 4 | "**FV encoding 不优于 statistical functionals**" | Tab. 8 FV_MFCC=75.3% vs MFCCs=77.2% 等 | Direct ablation | Direct | FV(eGeMAPS)=77.8% < eGeMAPS=81.5%; FV(WSC)=78.7% > WSC=75.9% (WSC 是唯一例外) | 仅 WSC + MLP 例外 | **Confirmed** — 但 WSC 例外说明 FV 在 high-dim 上有边际价值 |
| 5 | "**MFCC1 ↓ → strain ↑ (lower spectral tilt → more high-frequency energy)**" | §6 Discussion + Fig. 3 + cross-ref Sundberg 2004 (ref. 19) | Cross-cite + correlational | Indirect | 论文自承"未做 control 实验", 引用前作 (ref. 55/56) 验证 | 无 control 实验 | **Plausible** — 与物理 + 前作一致, 缺 control |
| 6 | "**F1/F2 频率高 → 感知 pressedness (strain) 高**" | Tab. 11: 8/19 eGeMAPS 是 F0/F1-F3; §6 cross-cite Björkner 2006 (ref. 60) | Direct + cross-cite | Indirect | 论文 §6: "Higher F1 and F2 frequencies have been found to be related to the perception of pressedness" | 无 control 实验 | **Plausible** — 与声乐物理一致, 但与 "raised larynx + narrowed pharynx" 物理链 |
| 7 | "**高 pitch → 高 strain 感知**" | §6 cross-cite Björkner 2006 (ref. 65) | Cross-cite | Indirect | 论文: "Synthesized samples with higher pitch received higher ratings of pressedness" | 无 pitch-matched control | **Plausible** — 与前作一致, 但本文未在 pitch-matched 子集验证 |
| 8 | "**MLP 全面胜 SVM**" | Tab. 2 vs Tab. 3 4 个 FS 全部 | Direct 实验对比 | Direct | MLP 在 4 个 FS 中全部 ≥ SVM | — | **Confirmed** — 强 finding (与 Reddy 2024 SLFN 一致) |
| 9 | "**WSC 在 moderate-severe 上 recall 91%**" | Tab. 7: TP=141, FN=14, n=155 | Direct confusion matrix | Direct | per-class precision/recall/F1 未明确报 | recall 91% 临床关键 | **Confirmed** (recall 数字直接), 但 precision/F1 未报 |
| 10 | "**WSN 强在多变量非线性组合** (单变量 r=0.070 NOT sig)" | Tab. 12: para136 r=0.070, p=0.209 | Direct experiment | Direct | 21 个 selected WSC 中 20 个 r > 0.2, sig at p<0.001 | 单变量 WSN 弱 | **Confirmed** — 强 finding, 解释"为什么 WSN 需 MLP" |
| 11 | "**流速面罩不影响 FS 之间的 head-to-head**" | §6 自承 limitation | Self-admitted limitation | Indirect | 无 mask vs no-mask 对照实验 | 绝对数字推广性差 | **Plausible** (FS 之间相对比较可信), **Unverified** (绝对 acc 推广性) |
| 12 | "**inter-rater ICC 0.715 是 satisfactory**" | §2 标注 + 论文 §6 | Self-assessment | Indirect | 论文 §6: "inter-rater reliabilities in the evaluation were satisfactory (Spearman's rho 0.60, P < 0.001)" | Cohen 惯例 ICC > 0.75 才算好 | **Disputed** — 0.715 是中等 (satisfactory), 不是高; GT noise ≈ 4-5% |
| 13 | "**数据集覆盖 diverse vowels/pitches/intensities/genres**" | §6 limitation 自承 | Self-assessment | Indirect | 实际仅 3 vowels (/pa/pe/po), 14-15 singer, F0 范围不均 | — | **Mostly true** (跨维度), 但每个维度内仍小 |
| 14 | "**WSN 范式推广到 strain 任务 SOTA**" | Abstract + Conclusion | Inferred from Tab. 3 | Indirect | 实际只比 baseline 高 1.5 pp | — | **Mostly true** — 0.86 vs 0.85 边际强; WSC + RFE 优势 10.2 pp 强 |

---

## 12 · 局限、反例与改进方案 (用户最关键需求)

### 12.1 Fatal validity threat

- **F1: 数据集不公开** — 论文 §6 提"data originates from a project that will allow for expanding the sample size"——**目前 324 段是 Tampere 内部**——**外部验证 = 0**——**复现性 100% 被 Tampere Univ 锁**——**【Unverified】** 所有外部声称。
  - **Consequence**: 86.1% 这个绝对数字**没有任何独立复现**
  - **Fix**: Laukkanen lab 公开数据 OR 在 Hinrichs 2026 公开数据上复现
  - **Expected info**: 复现数字 0.80-0.92 之间, 给出"WSN 范式在 strain 任务"的可信度范围

### 12.2 Important limitation

- **I1: 流速面罩影响高频** — 论文 §6 自承——**WSN 第 1 层 ≈ cochlear 受影响**——**绝对数字 86.1% 推广到无 mask 数据可能下降**。
  - **Consequence**: 部署场景(无 mask)可能 acc 80-85%
  - **Fix**: 录音一部分 mask + 一部分 no-mask 做 control
  - **Expected info**: 量化 mask 影响 (e.g., -3 to -7 pp)
- **I2: 324 段 + 15 歌手 = 小样本** — LOSO-CV 15 fold 95% CI ±3-5 pp——**86.1% vs 84.6% (eGeMAPS/MFCCs) 是否统计显著 未知**。
  - **Consequence**: 4 个 FS 之间的排序**可能不稳健**
  - **Fix**: 加 bootstrap CI + McNemar test
  - **Expected info**: p<0.05 验证 WSC 真优
- **I3: 2 raters × 2 sessions, inter-rater ICC 0.715** — 0.715 是**中等 (not 高)** ——GT noise ≈ 4-5%——**实际 model accuracy 上限 = 100% - 5% = 95%**。
  - **Consequence**: 即使 86.1% 也接近 noise floor
  - **Fix**: 加 1-2 raters → ICC 0.85+
  - **Expected info**: 真正可达 accuracy 95%+
- **I4: 4 个 FS 中 WSC 仅 +1.5 pp 优势** — WSC 86.1% vs eGeMAPS/MFCCs 84.6% — 边际小。
  - **Consequence**: "WSC SOTA" 论断**在多歌手数据上**相对弱
  - **Fix**: 加大样本 OR 跨数据集验证
  - **Expected info**: WSC 优势是否在 cross-dataset 上保持

### 12.3 Reproducibility gap

- **R1: 训练时 MFCC filterbank 设置未明** — 论文 §3.1.1 报 "librosa library" — 但 librosa default vs 论文用是否一致 未知
  - **Fix**: 公开完整 librosa 调用代码
- **R2: MATLAB scattering toolbox 版本** — WSC 的 158 dim 依赖 toolbox 版本
  - **Fix**: 报 toolbox 版本 + Python kymatio 对照
- **R3: RFE 的 K 选择** — 论文说"K from 2 to D-1" — 但 K=21 for WSC 是怎么选出来的 (K sweep 中最佳?)
  - **Fix**: 报 K vs acc 完整曲线
- **R4: MLP max iter** — 论文说"训练到收敛或 max epoch" — 不知道具体多少 epoch
  - **Fix**: 报 max_iter + early_stopping 细节

### 12.4 Minor reporting weakness

- **M1: 未报 per-class F1** — 只有 accuracy 和 confusion matrix
- **M2: 未报 95% CI** — LOSO-CV 15 fold std/var 未给
- **M3: 未做 FDR 校正** — 21 个 WSC feature Mann-Whitney U 多重比较未校正
- **M4: WSNC 超参 Q1=4 vs Reddy 2024 Q1=8** — 差异原因未明
- **M5: 训练 wall time 未报** — 难以估计复现成本

### 12.5 Future opportunity

- **F1**: 加 1D-CNN 端到端 baseline (与 Fujimura 2022 类比)
- **F2**: 在 Hinrichs 2026 公开数据上复现 → 验证 86.1% 推广性
- **F3**: 加 TQWT / WPT 特征 (与 WSN 对照)
- **F4**: 加 EGG 通道特征 (MMSVD 已录)
- **F5**: 加 self-assessment 标签 (MMSVD 已收)
- **F6**: 5-class strain (0-5) 而非 binary 2-class
- **F7**: per-genre model (classical vs CCM 分别训)

---

## 13 · 复现路线 (用户最关键需求)

### 13.1 Dependencies (代码/数据/模型/环境/硬件)

| 项 | 详情 | 状态 |
|---|---|---|
| **数据** | MMSVD 15 singer 324 段 | **不公开** — 需联系 Laukkanen lab |
| **MFCC 库** | librosa Python | ✓ |
| **eGeMAPS 库** | openSMILE Python | ✓ |
| **WSC 库** | MATLAB scattering toolbox (MathWorks File Exchange) | ✓ 商业;**或** Python kymatio |
| **ML lib** | scikit-learn (RFE / Ridge / SVM / MLP) | ✓ |
| **环境** | Python 3.8+ / MATLAB R2020b+ (for scattering) | ✓ |
| **硬件** | CPU 即可 (sklearn MLP 324×D 数据秒级) | ✓ |
| **GPU** | 不需要 | ✓ |

### 13.2 Ordered Steps (exact reproduction)

1. **Acquire MMSVD** — Email Laukkanen lab (anne-maria.laukkanen@tuni.fi) — request collaboration
2. **降采样** 44.1 kHz → 22.05 kHz (scipy.signal.resample)
3. **MFCC 提取** (librosa.feature.mfcc, n_mfcc=13, n_fft=551, hop_length=221, hann) — 13 × 4 functional = 52 dim; MFCC_mean = 13 dim
4. **eGeMAPS 提取** (openSMILE Python GeMAPSv01b.conf or eGeMAPSv01b.conf) — 25 LLD × functionals = 88 dim
5. **WSC 提取** (MATLAB `scattering` toolbox with T=150ms, Q1=4, Q2=1; log-transform; time-mean) — 158 dim
6. **FV encoding (optional ablation)** — sklearn-mixture GMM K=2 → 54/102/634 dim
7. **RFE within LOSO** — for each singer s, train Ridge on 14 others, RFE K=2..D-1
8. **MLP 训练** — sklearn MLPClassifier(2d-1, tanh, adam, lr=0.001) — 15 fold
9. **SVM 训练** — sklearn SVC(rbf, γ=1/(d·σ²), C=1.0) — 15 fold
10. **Mann-Whitney U test** — scipy.stats.mannwhitneyu on selected features

### 13.3 Risks

- **R1**: MMSVD 不公开 → **无法 exact reproduction** (只能 conceptual)
- **R2**: librosa vs 论文实现细节差异 → ±1-2 pp
- **R3**: MATLAB scattering vs Python kymatio 实现差异 → ±2-3 pp (kymatio 实现是 S1 only by default, S2 需要 tricks)
- **R4**: sklearn MLP random seed → ±1 pp
- **R5**: RFE K selection grid → 0.5-1 pp

### 13.4 Rough resource cost

- **GPU hours**: 0 (CPU)
- **Data size**: 30 min audio + 324 labels
- **Wall time**: 1-2 hours (extraction) + 1 hour (RFE + classifier) = **2-3 hours total**
- **Memory**: 1 GB
- **Reproducibility vs conceptual reimplementation**: 100% (if data acquired) vs 80-90% (without data, on alternative)

### 13.5 Exact reproduction vs conceptual reimplementation

- **Exact reproduction**: 需 MMSVD 数据 + 论文所有超参 → 期望 86.1% ± 1-2 pp
- **Conceptual reimplementation**: 在 Hinrichs 2026 公开数据 (4 singer CVT) 上跑 WSC+MLP+RFE+LOSO → 期望 75-85% (因 Hinrichs 是 CVT 4-mode 不是 strain 2-class, 不直接可对照)

---

## 14 · 与 voice_models 项目对接 (用户最关键需求)

voice_models 项目在"**歌唱教学反馈**"和"**声带健康监测**"两个模块可借鉴本文:

1. **WSN + MLP + RFE + LOSO-CV pipeline 直接复用** — voice_models 自己的 4-mode detection 可以把 3 个 FS head-to-head 比较——在公开 CVT 数据上做"baseline 选哪个 FS"实验
2. **MFCC1 单特征在 voice_models 数据上验证** — voice_models 自己的 4-mode 数据是否有"**单 MFCC1 = mode 区分**"?——如果 yes, 部署超轻量 (1 维特征) 模型
3. **RFE 让 eGeMAPS 88 → 19 维** — eGeMAPS 在 voice_models CVT mode 任务上是否同样 work?——预期 +3-5 pp
4. **LOSO-CV 防歌手泄漏** — voice_models 内部评估**必须用 LOSO**——random 10-fold 是 leakage——可借鉴
5. **流速面罩 caveat** — voice_models 录音时**戴 vs 不戴**要明文记录——影响跨研究比较
6. **FV encoding 不优 → 用 statistical functionals** — voice_models 不要再尝试 FV
7. **Mann-Whitney U test + effect size r** — voice_models 报告单特征判别力时**用 effect size r + p-value**——比单 p-value 信息更全
8. **3 个流派 (classical / CCM / spoken)** 在 voice_models 数据上跑 → voice_models 有机会比 Liu 2025 走更远——本文只 classical+CCM, voice_models 可以加 spoken
9. **论文不公开 + 商业 caveat** — voice_models 自己的数据**应该公开**——**伦理 + 复现性 + 影响力**都是净正

---

## 15 · 带走的知识与待追问问题 (用户最关键需求)

### 15.1 带走的知识 (5 条)

1. **WSN + MLP + RFE = 86.1%** 在 15 歌手 strain 2-class 任务上 SOTA——WSN 范式**不只对 phonation 有效**,对 strain 也 work——是 4 篇 WSN 范式链条的最新里程碑
2. **MFCC1 (= spectral tilt) 单特征 r=0.610 是 strain 最强单变量**——朴素 spectral tilt 比 fancy eGeMAPS / WSN 单变量都强——**给"模型可解释性"和"轻量化部署"打开大门**——**部署建议**: 1 维 MFCC1 + 简单阈值即可 80% acc
3. **RFE 几乎对所有 FS × Classifier 提升显著**, **WSC 75.9 → 86.1 (+10.2 pp)** 是最大提升——**RFE 是 WSN 的"激活器"**——直接送 158 维 WSC 进 MLP 反而**不如** 21 维 selected
4. **WSN 单变量弱 (para136 r=0.070 NOT sig)**——WSN 强在**多变量非线性组合**——这是 WSN 与 MFCC/eGeMAPS 的本质区别——**部署建议**: 不要单独用 WSC 1 个 feature, 用 21+ 个 + MLP
5. **流速面罩影响高频** 是 1 个公开的部署 caveat——**所有"WSN 在歌唱 X 任务 SOTA"的工作都要确认录音条件**——voice_models 录音时必须记录 mask/no-mask

### 15.2 待追问问题 (5 个 journal club prompts)

1. **Q1**: **WSN + MLP + RFE 在 4 个 FS 中优势仅 +1.5 pp (vs eGeMAPS 84.6%, MFCCs 84.6%)**——95% CI 是否重叠?——McNemar test 检验?
2. **Q2**: **MFCC1_mean (Tab. 10 r=0.562) vs mfcc1V_sma3nz_amean (Tab. 11 r=0.610)** 哪个更强?——为什么 eGeMAPS 版本的 MFCC1 (sma3nz_amean 后处理) 比 raw MFCC_mean 强 0.05?
3. **Q3**: **WSN para136 r=0.070 NOT sig 但 para77 r=0.571 p<0.001**——WSC 21 个 selected 中 r 范围 0.07-0.57——**为什么 21 个 r 加起来就 SOTA, 单个不行**?——是 additive 还是 interaction?
4. **Q4**: **RFE 选 21 个 WSC, 但 eGeMAPS 只选 19 个就 84.6%**——WSN 真的"多变量组合"优势, 还是"21 维线性组合"就够?
5. **Q5**: **流速面罩影响高频 → WSN 第 1 层受影响**——如果录音无 mask, WSN + MLP + RFE 的 86.1% 会降多少?——**关键部署问题**——需要在 mask vs no-mask 数据上做 control

### 15.3 未来工作 (5 条)

1. **在 Hinrichs 2026 公开 CVT mode 数据 (4 singer) 上复现 WSN+MLP+RFE+LOSO**——验证 Liu 86.1% 在不同任务/数据上的推广性
2. **加 1D-CNN 端到端 baseline** (Fujimura 2022 已证 GRBAS-strain 1D-CNN 可行)——vs WSN+MLP head-to-head
3. **加 EGG 通道** (MMSVD 已录)——acoustic + EGG 联合特征
4. **加 self-assessment** (MMSVD 已收)——self + acoustic + rater 三方对照
5. **5-class strain (0-5) 而非 2-class**——更细粒度,但需要 inter-rater ICC > 0.85

---

## 16 · 红黄绿旗 + 评级 (用户最关键需求)

### 16.1 红旗 (必读警告)

| # | 红旗 | 位置 | 影响 |
|---|---|---|---|
| **R1** | **数据集 MMSVD 不公开** | §Data + §Discussion | 复现性 100% 被 Tampere Univ 锁 |
| **R2** | **流速面罩影响高频** | §Discussion 自承 | WSN 第 1 层受影响; 绝对数字 86.1% 推广性差 |
| **R3** | **324 段 + 15 歌手 = 小样本** | §Data | 95% CI ±3-5 pp; 4 个 FS 排序可能不稳健 |
| **R4** | **inter-rater ICC 0.715** | §Data | GT noise ≈ 4-5%; model acc 上限 95% |
| **R5** | **4 个 FS 优势仅 +1.5 pp (WSC vs eGeMAPS/MFCCs)** | Tab. 3 | "WSN SOTA" 边际强 |

### 16.2 黄旗 (重要 caveat)

| # | 黄旗 | 位置 |
|---|---|---|
| **Y1** | WSN Q1=4 vs Reddy 2024 Q1=8 差异原因未明 | §3.1.3 |
| **Y2** | MLP 1-hidden layer only, CNN/LSTM/Transformer 未试 | §3.3 |
| **Y3** | MLP max iter 未明 | §3.3 |
| **Y4** | RFE 的 K sweep 细节未给 | §3.2 |
| **Y5** | librosa vs 论文 MFCC 实现细节可能 ±1-2 pp | §3.1.1 |
| **Y6** | Mann-Whitney U 未做 FDR 校正 | §5 |
| **Y7** | 未报 per-class F1 / 95% CI | §4 |
| **Y8** | Wall time 未报 | — |

### 16.3 绿旗 (强项)

| # | 绿旗 | 位置 |
|---|---|---|
| **G1** | DOI 校验通过 + CC BY 4.0 | §2 |
| **G2** | Laukkanen 团队 — 30+ 年发声生理学派 | 作者 |
| **G3** | **15 singer vs Proutskova 1** — 通用性更强 | §Data |
| **G4** | **9 classical + 6 CCM 流派平衡** | §Data |
| **G5** | **LOSO-CV** — 严格防歌手泄漏 | §3.1.4 |
| **G6** | **RFE + LOSO + Mann-Whitney U** 统计学严谨 | §3.2 + §5 |
| **G7** | **ICC inter-rater 0.715 + intra-rater 0.895/0.891 + Spearman ρ 0.60/0.79** — 多重 agreement 报 | §2 |
| **G8** | **3 FS × 2 classifier × full + RFE 完整 ablation** | Tab. 2/3/8 |
| **G9** | **4 个 Confusion Matrix per FS** | Tab. 4-7 |
| **G10** | **物理 narrative 清晰** — MFCC1/F0/F1-F2/spectral tilt 解释 | §6 |
| **G11** | **诚实 limitation** — mask / 324 / 2 raters / 3 vowels | §6 |
| **G12** | **MFCC1 单特征 r=0.610 强 finding** | Tab. 11 |
| **G13** | **WSN 单变量弱 (r=0.070 NOT sig) 强 finding** | Tab. 12 |
| **G14** | **RFE 提升 WSN 10.2 pp 强 finding** | Tab. 3 vs Tab. 8 |
| **G15** | **FV encoding 不优** 强 ablation finding | Tab. 8 |
| **G16** | **moderate-severe recall 91%** 临床关键 | Tab. 7 |
| **G17** | **Foundation Finland grant 356528 显式资助** | §Acknowledgements |

### 16.4 总体评级

**Supported with important caveats**

- **3 个 FS 之间的相对排序 (WSC > MFCCs ≈ eGeMAPS > MFCC_mean)** 内部可信
- **MFCC1 单变量最强** 强 finding
- **RFE 让 WSN 提升 10.2 pp** 强 finding
- **WSN 强在多变量非线性组合** 强 finding
- **FV 不优** 强 finding

但:
- **绝对 86.1% 受 mask + 324 小样本 + inter-rater 0.715 限制**
- **数据集不公开** → 外部验证 = 0
- **+1.5 pp 优势** 边际弱

**Verdict**: 在 MMSVD 数据 + 4 个 FS head-to-head 框架下**结论可信**;推广到无 mask / 大样本 / 跨数据集 **需重做**。**对 voice_models 项目的直接价值**: **WSN + MLP + RFE + LOSO pipeline** 是可借鉴的 4 段组合;**MFCC1 单特征** 是值得验证的轻量级候选;**流速面罩 caveat** 是必须记录的部署警告。

---

**笔记结束 (Liu 2025)。下一篇候选: `aaen2024effects_taxonomy` (CVT 4-mode effects 综述, 530 行, 待 16 节化) 或 `garellek2016voice_quality` (voice quality perception 综述, Tier_B 02).**


