# dos Santos & Masiero (2026) — *A Survey on 30+ Years of Automatic Singing Assessment and Singing Information Processing*

> Bibkey: `santos2026asa_survey`
> Type: Tier-A core (综述/survey) · Status: ✅ NOTE COMPLETE · Last updated: 2026-07-20
> Reading depth: **guided-standard** + **reviews and meta-analyses / empirical measurement** 审计

---

## 0. Meta-info & Source

| Field | Value |
|---|---|
| **Authors** | Arthur N. dos Santos¹, Bruno S. Masiero¹ |
| **Affiliations** | ¹ Faculdade de Engenharia Elétrica e de Computação, Universidade Estadual de Campinas (UNICAMP), Campinas, Brazil |
| **Title** | *A Survey on 30+ Years of Automatic Singing Assessment and Singing Information Processing* |
| **Type** | arXiv preprint (eess.AS) |
| **arXiv ID** | `2601.12153v1` |
| **DOI** | `10.48550/arXiv.2601.12153` |
| **Submitted** | 2026-01-17 (v1) |
| **Pages** | ~9 pages (含 references 68 条)；正文 6 节 + 致谢 + 数据可用性 + 参考文献 |
| **License** | 未在 arXiv HTML 中以独立 license 行明示（**Unverified**；arXiv v1 默认许可为非排他提交许可，不等同于 CC-BY-NC；正式版权与复用条款见 arXiv 抽象页脚声明 → 见 §13） |
| **PDF source** | `https://arxiv.org/pdf/2601.12153v1` |
| **HTML source** | `https://arxiv.org/html/2601.12153v1` |
| **Local PDF cache** | `paper/reproduction/reproduction_hinrichs2026/santos2026asa_survey.pdf`（已下载 313 KB） |
| **Citations (by WebSearch 2026-07-20)** | 0（OpenAlex/Semantic Scholar 仍未索引引用，符合 v1 预印本发布 5 个月内的常态） |
| **Keywords** | automatic singing assessment · real-time visual feedback · acoustical biofeedback · singing information processing · karaoke scoring |
| **Code / Data** | 数据可用性声明：原始资料可向通讯作者 dos Santos 索取（§8 "upon reasonable request"）；无可公开 repo |

> ⚠ **性质判定**：这是一篇**未经同行评审**的 arXiv 综述 preprint（2026-01-17 v1）。综述范围「1988–2022 文献 + 简短 2025 旁引」属于中长程历史脉络型综述；不像 `humphrey2019singing_analysis.md` 是 IEEE SPM 教程，本文**没有新实验、没有 PRISMA 流程、没有系统筛选协议**。其价值在于：① 把分散于音乐教育、声学、音乐信息检索（MIR）、心理学的 ASA/SIP 工具**串成一条发展链**；② 给出**特征/任务/评测分类表**（4 大研究问题）；③ 标识「现实 vs 计算」评估差距。

---

## 1. 一句话判断（TL;DR）

> **综述把 1988–2022 的「自动歌唱评估（ASA）」与「歌唱信息处理（SIP）」整合为一条从 metadata-based（f₀ + MIDI 对齐）到 data-based（端到端源分离 + 表征学习）的演化链，得出 3 个**被自身证据直接支持**的核心结论**——**① 实时可视化反馈（VFB）是教学反馈的共同主线；② SIP 出现后声音分离是核心瓶颈；③ 现代 DSP/AI 方法（MFCC、ANN、Wave-U-Net、SSL）在该领域仍属「underutilized」**——但缺少 PRISMA 协议、risk-of-bias 评估、统一指标库与跨研究 meta-analysis，使其结论停留在「方向性观察」而非「meta-supported claims」。**

---

## 2. 论文信息（Citation Card）

| 字段 | 内容 |
|---|---|
| arXiv version | v1（2026-01-17） |
| 类别 | eess.AS（音频与语音处理） |
| 作者 | Arthur N. dos Santos（UNICAMP）、Bruno S. Masiero（UNICAMP） |
| 通讯 | arnics@unicamp.br；masiero@unicamp.br |
| 资助/致谢 | 仅对 Eng. Mateus Prauchner Enriconi, M.Sc. 个人致谢；未声明基金 |
| 数据/代码 | §8 声明数据可向通讯作者索取；未公开 repo |
| 利益冲突 | 未声明 |

---

## 3. 论文正文结构概览（Argument Flow）

| 节号 | 标题 | 目的 / 在论证链中的位置 |
|------|------|------------------------|
| §1 | Introduction | 定义 ASA 与 SIP 的分野；指出 SIP 范式转移；声明综述范围 1988–2022 |
| §2 | Methodology | 关键词搜索（5 个核心词）+ 4 数据库；声明排除专利；4 个研究问题 |
| §3 | Historical Analysis | 1988–2010 的开创期：3 个 ASA 系统 + 1 个 SIP 起点 |
| §3.1.1 | SINGAD（1988） | 早期 f₀ 实时 VFB；MIDI 后扩展 |
| §3.1.2 | ALBERT | 引入 CQ、SPL、shimmer/jitter、频谱比 → 多参数 VFB |
| §3.1.3 | WinSINGAD | Windows 平台；声门参数 + 摄像机姿态反馈 |
| §3.2.1 | MiruSinger | SIP 起点；CD 参考 vs 用户演唱的 f₀ 对齐 + SVM 颤音分类 |
| §4 | Contemporary Results（2010–2022） | 10 个应用方向的应用研究 + 系统综述 |
| §4.1 | Survey Studies（Hoppe 2006；Lã & Fiuza 2022） | 之前别人对 VFB 工具的综述 |
| §4.2 | Pedagogical Studies（Callaghan, Wilson, Martínez） | 课堂/工作室 VFB 教学研究 |
| §4.3 | Singing Practice（Lundy, Singing Coach, Lin, Cantus, TuneIn） | 业余歌者训练工具 |
| §4.4 | Games & VR（VSS, Beatbox game, Zhang 2021 VR） | 游戏化与沉浸式训练 |
| §4.5 | Karaoke Scoring（Qiu 2012 HMM/GMM, Tsai 2011 多维度, Narang 2022 响度） | 卡拉 OK 自动评分 |
| §4.6 | Talent Shows & Conservatory（Lal 2006, Bokshi 2017 A/V, Bozkurt 2017 F0+DTW） | 选秀/考级应用 |
| §4.7 | Rare Singing（Elmer 2000, Stavropoulou 2014 希腊民歌, Chawah 2014 Corsican/Byzantine, Moschos 2016 FONASKEIN 微分音） | 文化保育 + 微观音律 |
| §4.8 | Acoustical Biofeedback（Piao & Xia 2022 呼吸+音高） | 生理信号反馈 |
| §4.9 | Expressivity vs Expressiveness（Bonada 2006, Yu 2015 SVM/DBM） | 区分技术 vs 情感表达 |
| §4.10 | Other ASA & SIP（Zhang 2021 triplet network, Faghih 2022 onset/offset） | ML/DL 评估 |
| §5 | Discussion | 总结 + 指出 2 大研究空白：① 声音分离 ② 特征+主观评估 |
| §6 | Conclusion | 重复主线：VFB 仍关键；分离与表达性是未来方向 |
| §7 | Acknowledgments | 个人致谢 |
| §8 | Data Availability | 数据可向作者索取（未公开） |

**论证链（problem → gap → proposed idea → mechanism → evidence → conclusion）**：

> problem: 30 年 ASA + 10+ 年 SIP 文献分散、无统一框架 →
> gap: 综述少 + 缺统一评估协议 + AI 在该领域被低度利用 →
> proposed idea: 按 4 个研究问题（应用、特征、目标变量形式、评估方法）系统化梳理 →
> mechanism: 1988–2010 历史深读 + 2010–2022 应用分类 →
> evidence: 68 条参考文献（约 40% 为 1988–2010 开创期）→
> conclusion: ① VFB 是教学反馈基础；② 声音分离是 SIP 瓶颈；③ 现代 DSP/AI 仍有空间。

> **红旗**：① 无 PRISMA 流程图、无 inter-rater 可靠性、无 risk-of-bias 评估；② 4 个研究问题在 §5 未被重新合成成 meta-finding，只是按 10 类应用做了"每个 section 总结一段"；③ 数据未公开 → 不可复现。

---

## 4. 摘要全文翻译（Faithful Abstract Translation）

> **Original Abstract**：
> "Automatic Singing Assessment and Singing Information Processing have evolved over the past three decades to support singing pedagogy, performance analysis, and vocal training. While the first approach objectively evaluates a singer's performance through computational metrics ranging from real-time visual feedback and acoustical biofeedback to sophisticated pitch tracking and spectral analysis, the latter method compares a predictor vocal signal with a target reference to capture nuanced data embedded in the singing voice. Notable advancements include the development of interactive systems that have significantly improved real-time visual feedback, and the integration of machine learning and deep neural network architectures that enhance the precision of vocal signal processing. This survey critically examines the literature to map the historical evolution of these technologies, while identifying and discussing key gaps. The analysis reveals persistent challenges, such as the lack of standardized evaluation frameworks, difficulties in reliably separating vocal signals from various noise sources, and the underutilization of advanced digital signal processing and artificial intelligence methodologies for capturing artistic expressivity. By detailing these limitations and the corresponding technological advances, this review demonstrates how addressing these issues can bridge the gap between objective computational assessments and subjective human-like evaluations of singing performance, ultimately enhancing both the technical accuracy and pedagogical relevance of automated singing evaluation systems."

> **中文忠实翻译**：
> 自动歌唱评估（ASA）与歌唱信息处理（SIP）在过去三十年间不断演进，用以支持歌唱教学、表演分析与嗓音训练。其中，前者通过计算指标——从实时可视化反馈、声学生物反馈到复杂的基频跟踪与频谱分析——客观评估歌手表现；后者则把"预测信号"与"目标参考信号"直接对比，捕获嵌入歌声中的细微信息。值得注意的进展包括：交互式系统的开发显著改善了实时可视化反馈，机器学习与深度神经网络架构的集成提高了歌声信号处理的精度。本综述以批判性视角审视文献，绘制这些技术的历史演进图谱，并识别、讨论关键空白。分析揭示了一些长期未解的难题：缺乏标准化的评估框架、难以可靠地从各种噪声中分离歌声信号，以及对先进数字信号处理与人工智能方法在捕捉艺术表现力方面的利用不足。通过详述这些局限与相应的技术进步，本综述展示了如何弥合客观计算评估与类人主观评估之间的鸿沟，最终提升自动化歌唱评估系统的技术准确性与教学相关性。

> **用大白话说（Plain-Language Restatement）**：
> ① **问题**：30 年来"机器能不能像老师一样评价歌唱？"始终没有统一答案；文献分散在音乐教育、声学、信号处理、AI 四个学科里。② **做了什么**：把 1988–2022 年约 68 篇关键文献按"ASA 实时反馈"与"SIP 数据级对比"两类串成一条发展链。③ **发现了什么**：实时可视化反馈几乎是所有教学系统的支柱；但"从歌曲里干净提取人声"一直卡着所有人；现代 AI 工具（MFCC、ANN、U-Net、SSL）尚未被充分利用到"表达性"维度。④ **为什么重要**：直接关系到 voice_models 的 CVT mode classifier 教学反馈路径、SIP 数据对齐思路、合成歌声质量评估。⑤ **最大局限**：不是 PRISMA-style 系统综述；没量化跨研究对比；2022 之后的 SSL 革命（HuBERT/MERT/WavLM）几乎完全缺席。

---

## 5. 正文翻译范围说明（Translation Scope Decision）

> **决策**：**不**进行全文翻译，转为**逐节细致总结** + 关键术语短译。

理由：
1. **长度**：arXiv v1 PDF 实测约 9 页（含 references）；正文（§1–§8）约 6–7 页，估计 5,500–6,500 词英文，逼近 7,000 词上限。
2. **可读性**：综述论文核心价值是结构化梳理，而非逐句阅读。Deep-read skill 明确："If length is borderline, prefer a complete, careful section summary over a rushed or truncated translation."
3. **版权**：arXiv 默认非排他许可允许学术使用，但综述含大量受版权保护的二手描述（hoppe 2006, lã & fiuza 2022, faghih 2022 等引文的间接转述），整体翻译风险高于 tier-A 研究论文。
4. **读者收益**：下游 voice_models 用户更关心**框架、任务分类、评估指标、关键数据集**——这些在 §6「逐节总结」与 §9「逻辑地图」中以表格化方式呈现，比逐句翻译更有效。

**已翻译的内容**：摘要（§4）+ 各节关键定义（§6 内嵌）+ 重要研究问题（§6 §2 + §10）。

---

## 6. 正文逐节细致总结（Detailed Section-by-Section Summary）

> 每节包括：目的 / 中心主张 / 关键论据 / 证据锚点 / 评注 / 与下一节的过渡。

### §1 Introduction

**目的**：定义 ASA 与 SIP；声明综述范围（1988–2022）。

**关键定义（Reported）**：
- **ASA**（Automatic Singing Assessment）：通过计算指标评估演唱表现，包括实时可视化反馈（VFB）、声学生物反馈、基频跟踪、频谱分析。
- **SIP**（Singing Information Processing，Goto et al. 2010）：把"预测信号"（歌唱者的现场演唱）与"目标参考信号"（CD 中的原始人声）直接对比的范式。

**核心论证**（Reported）：
1. ASA 主要依赖 **metadata-based 分析**（如 f₀ 提取与对比），而非处理原始信号。
2. SIP 通过直接处理歌声信号实现"范式转移"，但引入**声音分离**挑战（伴奏误判、人声重叠、残余干扰）。
3. 1988–2010 的开创文献占整体文献的 **约 40%**，由 Welch et al.（SINGAD 系）、Rossiter et al.（ALBERT）、Howard et al.（WinSINGAD）、Goto et al.（MiruSinger + PreFEst）四组作者主导。

**评注**（Derived）：
- 综述把"metadata-based vs data-based"作为**最核心二元划分**，几乎贯穿全文；这对 voice_models 是有用的诊断维度（你的 Hinrichs 任务是 metadata-based；你的 TechSinger-style SVC 是 data-based）。
- 引言未量化"40% 是多少篇"——是 ~27/68 篇，Derived。

### §2 Methodology

**目的**：声明检索协议 + 4 个研究问题（Reported）。

**Reported protocol**：
- **时间跨度**：late 1980s – early 2020s。
- **关键词（5 个）**：`automatic singing assessment`、`real-time visual feedback`、`acoustical biofeedback`、`singing information processing`、`karaoke scoring`。
- **数据库（4 个）**：Google Scholar、Scopus、ResearchGate、Academia.edu（**注**：未包含 IEEE Xplore、Web of Science、ACM DL、arXiv 本身；只声明"peer-reviewed only"）。
- **额外资源**：M.Sc./Ph.D. 学位论文（York、KTH）。
- **排除标准**：专利文献（理由：缺理论基础、评估方法、实验验证；Tsai & Lee 2011 例外作为引用）。
- **筛选流程**：未给出筛选流程图、未给出 PRISMA-style 检索数 → 纳入数漏斗。

**4 个核心研究问题**（Reported，原文复述）：
1. What was the intended application?（应用场景）
2. What feature extraction methods were applied to the predictor signal?（特征）
3. Was the target variable represented as data or metadata?（目标变量形式）
4. How was the assessment conducted (objective or subjective)?（评估方式）

**评注 / 审计**（Unverified-derived）：
- **风险**：4 个数据库并非 ASR/MIR 标准的 IEEE Xplore + ACM + Web of Science；可能漏检 ICASSP/INTERSPEECH 主会论文。ResearchGate/Academia.edu 含非同行评审材料，**排除标准与"rigorously peer-reviewed"声明存在张力**。
- **核心弱点**：**没有按 PRISMA 风格记录纳入数/排除数**；没有 inter-rater 协议；没有 protocol registration；无法复现检索结果。
- **正反两面**：方法论虽不严谨，但允许把 M.Sc. 学位论文（Rossiter 1995、Qiu 2012）这种"通常不入主流数据库"的灰色文献纳入——这是综述的价值之一。

### §3 Historical Analysis（1988–2010）

**目的**：深读 4 个奠基系统 + 1 个 SIP 起点。

#### §3.1.1 SINGAD（Welch, Howard & Rush, 1988）

**Reported**：
- **地位**：被广泛认为是 ASA 的第一个软件系统（Welch et al. 1988b）。
- **技术栈**：用 cochlear-implant 改造的 peak-picking 设备实时提取 f₀，**显示在屏幕上与目标音高对齐**。
- **教学场景**：英国 primary school 音乐课堂。
- **后续扩展**（Howard & Angus 1997；Daw'd M & Angus 1998）：增加 MIDI 音频回放。

**经验证据**（Reported，**注意：未量化**）：Welch et al. 1989 + Howard & Welch 1989 报告"使用 SINGAD 的学生即使无教师督导，歌唱能力进步也大于传统教学组"。

**评注（Unverified）**：
- 综述没有报告 effect size / 样本量 / 显著性；这是 1988–1989 年的小规模试点研究，外部效度有限。
- 对 voice_models 价值：**SINGAD 范式 = pitch-only metadata-based 反馈** → 这是 Hinrichs/Sol 等 CVT mode 任务在教学反馈场景的"元模板"。

#### §3.1.2 ALBERT（Rossiter & Howard, 1994）

**Reported**：
- 在 SINGAD 基础上增加：laryngeal Closed Quotient（CQ）、频谱比、SPL、shimmer、jitter。
- **核心假设**：有效声乐反馈需实时监控"额外的发声维度"，尤其是喉部活动。
- 实验证据（Rossiter 1995 PhD 论文）：ALBERT 用户普遍 SPL 与 CQ 上升，分别与"歌手共振峰"和"音域"相关。
- 颜色映射（color mapping）优化对注意力短者特别有效。

**评注（Derived）**：
- ALBERT 是**多参数 VFB 范式**的起点 → 直接对应 CVT 项目的 5 维 timbre 框架（mode / metal / density / larynx size / coloring）。voice_models 可以在教学反馈阶段仿照 ALBERT 设计"5 维 + 静态 VFB"。
- CQ、SPL、shimmer、jitter 这些参数今日仍是 MDVP 商业软件的标准输出，与本文 §10 中的 `aaen2021deconstructing_timbre.md` 五维框架遥相呼应。

#### §3.1.3 WinSINGAD（Howard et al., 2004）

**Reported**：
- Microsoft Windows 平台；显示面板集合：acoustic pressure waveform、f₀、short-term spectrum、narrow-band spectrogram、spectral ratio、vocal tract area、sideways webcam feed（用于评估姿势：颌位、头颈排列）。
- 主要贡献不是技术创新，而是**为歌唱教育研究提供了实验平台**（Howard 2005；Welch et al. 2004；Howard et al. 2007, 2005）。
- **实验挑战**（Reported，作为可继承的设计教训）：
  1. **过量混响**（off-axis 麦克风位置导致）。
  2. **信号过载**（lavalier 麦克风贴唇导致）。
  3. **伴奏声学干扰**。

**评注（Derived）**：
- 这 3 个实验挑战 = voice_models 数据采集协议的"反面教材"：你的 Hinrichs CVT 4-mode 数据集使用了 4 种 mic × 4 位歌手，可控性远好于 WinSINGAD 时代，但仍要注意录音环境。
- sideways webcam feed 的"姿势反馈"维度在 2026 仍属空白；与 VITS/SVS 生成中"歌唱可视化"研究（如 Zhang 2021 VR）有潜在结合点。

#### §3.2 Singing Information Processing（SIP, Goto et al. 2010）

**Reported 引入**：
- SIP 由 Goto et al. (2010) 在 ICASSP 正式命名；目标：从"CD 中原始人声 vs 用户演唱"层面做对比，跳出 SINGAD/MIDI 等"符号表示"。
- 在 SIP 出现前，Sing&See（Wilson et al. 2008）等系统仍依赖乐谱/MIDI 这类符号表示。

#### §3.2.1 MiruSinger（Nakano, Goto, Hiraga 2007）

**Reported 技术栈**：
- **f₀ 估计**：实时取最强谐波结构；CD 参考用 PreFEst 算法（Goto 2004）。
- **颤音（vibrato）likeliness**：对 f₀ 一阶差分做 STFT，提取时频特征；SVM 分类 good/poor。
- **可视化**：target vs user 两条 f₀ 轨迹叠在同一画面。

**评注（Derived）**：
- MiruSinger 是**端到端数据驱动 SIP 范式**的雏形；但仍**强依赖源分离**（CD 中人声需先取出）。
- 与现代 SIP 路线（Wave-U-Net + SSL embedding）对比，预示了 §5.2(1) 综述自陈的关键空白。

### §4 Contemporary Results（2010–2022，10 个应用方向）

> 综述风格：每个 subsection 用 1–2 段浓缩描述该方向的代表性工作。本笔记只挑出**对 voice_models 最有用的判断点**。

#### §4.1 Survey Studies

- **Hoppe, Sadakata & Desain 2006**（J Computer Assisted Learning）：综述 SINGAD/ALBERT/Sing&See；强调 VFB "细节 vs 学习者水平 vs 教学融合" 的三难。
- **Lã & Fiuza 2022**（Applied Sciences）：综述 VFB 在歌唱教学中的应用，强调呼吸与声带振动的"生理+声学"双通道反馈。

**对 voice_models 价值（Derived）**：
- Lã & Fiuza 2022 与你的 Hinrichs/Sol 任务是**同一任务的不同分支**——他们要"实时"，你要"离线 + 高精度"；技术栈可互参。

#### §4.2 Pedagogical Studies

- **Callaghan et al. 2001/2004**（澳大利亚 AARME/CIM 会议）：把 VFB 拆为 3 步——(a) 感知相关特征提取 (pitch/vowel/timbre) → (b) 视觉显示 → (c) 教学整合。使用 Kay Elemetrics Visi-Pitch + Sona-Match + CSL + 头戴式麦克风。
- **Wilson et al. 2008**（J Interdisciplinary Music Studies）：grid-based vs keyboard-style 反馈对比 → 两种都比无反馈组显著提升音准（cents 测度）。**量化结论**：feedback 组"significant improvement"，control 组 "no measurable progress"。**注意**：未报告 effect size。
- **Martínez et al. 2019**（CCE 2019）：用 Praat + MATLAB 把 sustained vowel 分 initial/middle/final 三段，分析 vibrato 与不自主振动。

**评注（Derived）**：
- 这三篇的共同结论：VFB 在基础音准上效果稳健（与你的 Hinrichs 4-mode 任务不同：mode 分类在 CVT 教学法中通常需要"先听后判"，纯 VFB 不够）。
- Wilson 2008 是综述中**唯一明确"对照组 + 量化（cents）"**的实验 → **moderate evidence**。

#### §4.3 Singing Practice（业余歌者训练）

| 系统 / 论文 | 年份 | 技术 | 关键数字 |
|---|---|---|---|
| Lundy et al. | 2000 | SPR (Singing Power Ratio) + FFT + MDVP | **与既往文献相反**：业余歌者 SPR 与说话无显著差异；speech 在 shimmer/NHR 上更高 |
| Singing Coach (Randall) | 2006 | 实时音高跟踪 + 可视化 + 难度递进 | 自动评分（无具体数字） |
| Lin et al. | 2014 | FFT + cepstrum pitch + iOS app | 训练后**平均音准准确率 94.81%** |
| Cantus (Pérez-Gil et al.) | 2016 | YIN pitch + 0–10 评分 | 满分阈值 = 1/3 半音偏差 |
| TuneIn (Rosenzweig et al.) | 2020 | CREPE CNN pitch + piano roll | 合唱 + 钢琴伴奏场景，cents 偏差颜色编码 |

**评注（Derived）**：
- 这 5 个系统的特征工程范围**明显停留在 pitch + loudness + tempo 三件套**，几乎不涉及音色/表达性维度 → 与 voice_models CVT 任务的"mode/metal/density/coloring"五维不重合。
- **值得注意的反例**：Lundy 2000 否定了"SPR 区分歌唱 vs 说话"的既往结论 → 综述展示了**对单一指标的批判性重审**。

#### §4.4 Games & VR

- **Brereton 2014 VSS**（PhD, York）：虚拟声学环境，测 tempo/vibrato/intonation；**subjective 报告**"虚拟与现实有显著差异"，**objective** 测度**仅 vibrato extent 受影响**（subjective-objective 落差典型案例）。
- **Al Kork et al. 2015 Beatbox**：超声传感器 + Kinect + 麦克风；评估 motor behavior + pitch accuracy + 虚拟导师反馈。
- **Zhang et al. 2021 VR 评分**：DTW + f₀ + VR 实时评分。

**评注（Unverified-derived）**：
- Brereton 2014 是综述中**最被忽视的"主观-客观落差"**——为 voice_models 提了个醒：客观 MOS / accuracy 不一定对应教学体验。

#### §4.5 Karaoke Scoring

- **Qiu 2012（KTH M.Sc.）**：HMM + GMM，YIN pitch，HTK 工具包，**error rate = misclassified frames / total frames**。
- **Tsai & Lee 2011（IEEE TASLP）**：pitch (MIDI+DTW) + volume (log-energy + DTW) + rhythm (HMM) → 多维评分；**Pearson 0.82** 与人类评分相关。
- **Narang et al. 2022（DAFx）**：源分离后的响度曲线对比；**Pearson + peak histogram + dynamic range**；同时含 **subjective（专家）** 与 **objective** 评估；指出来源分离伪影影响精度。

**评注（Derived）**：
- Tsai & Lee 的 **Pearson 0.82** 是综述中**唯一可直接跨研究对比的客观评测**（Humphrey 2019 与本文均未给具体数字）。
- Narang 2022 把"source separation 误差"显式列入 evaluation 漏洞 → 间接支持综述 §5.2(1) 的关键空白论断。

#### §4.6 Talent Shows & Conservatory

- **Lal 2006（Interspeech）**：电话端 talent show；RAPT pitch + Viterbi + Euclidean → 0–10 分。
- **Bokshi et al. 2017（VCIP）**：audio（MFCC）+ visual（lip/eye）；LR/NB/k-NN；**audio 95% 准确率**，加 lip/eye **+2%**，独立视觉 82%。
- **Bozkurt et al. 2017（CMMR）**：1018 歌唱 + 2599 钢琴；Melodia pitch + DTW + Julia ML；**CV 准确率 0.74**；**仅 f₀ 序列可共享（隐私）**。

**评注（Derived）**：
- Bokshi 2017 的 "audio 95% / A/V 97% / visual-only 82%" 是综述中**最接近 voice_models mode 分类任务基线的可对比数字**——95% 是用 LR/NB/k-NN 在 MFCC 上得到的"二分类"（合格/不合格），不是 mode 4 类。
- Bozkurt 2017 的 **0.74 CV 准确率**（f₀ + DTW + ML）也接近 Sol 2023 的 mode 4 类 69.2% macro-F1 量级。

#### §4.7 Rare Singing

- **Elmer & Elmer 2000（Psychology of Music）**：pitch + time 分析非标准唱法；引入**novel symbolic notation**。
- **Stavropoulou et al. 2014（ICMC）**：Singing Coach Pro 给希腊小学生（6–9 岁）训练希腊民歌与西方古典 → **教师督导 + VFB** 效果最佳；女孩与年长儿改善更大。
- **Chawah et al. 2014（INTERSPEECH Show & Tell）**：Corsican Cantu in Paghjella 与 Byzantine 圣咏的多模态录制（声门/呼吸/唇舌/音频）；RTMaps + MATLAB；目标是 3D 声道可视化。
- **Moschos et al. 2016 FONASKEIN（SMC）**：Max/MSP；微音律（Byzantine、希腊古律）训练；DFT + maximum-likelihood f₀；支持自定义 cents 微分音。

**评注（Derived）**：
- 这一节对 voice_models 价值有限（CVT 主要在西方流行/美声体系），但 FONASKEIN 的"cent-level 微分音"思路对未来 ethnic CVT 拓展有参考价值。

#### §4.8 Acoustical Biofeedback

- **Piao & Xia 2022（NIME）**：可穿戴压力传感器 + pitch 分析；**2×2 设计**：14 受试（10 有音乐背景 / 4 无）× 2 反馈条件（pitch-only / pitch+breath）；**有音乐背景组在 breath 反馈下 +21.25% 音准改善**，**无音乐背景组无显著改善**。

**评注（Derived）**：
- Piao & Xia 是综述中**实验设计最严谨**的 contemporary 工作（2×2 factorial + 明确效应量 + 区分背景）。
- 对 voice_models 的启示：CVT mode 教学反馈可能也需要"分受众"——专业 vs 业余的反馈设计可能完全不同。

#### §4.9 Expressivity vs Expressiveness

**Reported 区分**：
- **Expressivity**：时序动态——ADSR 包络（attack/decay/sustain/release）。
- **Expressiveness**：情感与诠释维度（Karaoke World Championship 标准：情感、肢体语言、面部表情）。

- **Bonada et al. 2006 "A Singing Tutor"**（AES Conv 121）：HMM + heuristic 分割 vs MIDI 参考；标注 vibrato/attack/note transitions；**3 流行歌 × 业余歌手 / 1000+ 音符**；**segmentation 95% 准确率（30 ms 容忍窗）**；**expressiveness transcription 由专家手工复核，准确率 >95%**。
- **Yu et al. 2015（IALP）**：openSMILE 特征；DTW 对齐 vs 专业版；SVM vs DBM；**DBM weighted recall 0.5854 vs SVM 0.5444**；**受限于小数据**。

**评注（Derived）**：
- Bonada 2006 的 **"95% segmentation / 30ms"** 是综述中**第二个具体可对比数字**（与 Tsai 2011 Pearson 0.82 + Bokshi 2017 audio 95% 并列）。
- "expressivity vs expressiveness" 二元划分对 voice_models 直接有用：你可以在 VFB 中**只输出 expressivity 维度（ADSR 等）**，把 expressiveness 留给"主观体验反馈"。

#### §4.10 Other ASA & SIP

- **Zhang et al. 2021a ISMIR triplet network**：spectrogram + chroma + f₀ + tempogram → CNN + self-attention；中文独唱数据；嵌入空间与人类评分高相关。
- **Faghih et al. 2022（Applied Sciences）**：基于 pitch contour trajectory 变化的 onset/offset/transition 检测；用 Erkomaishvili + SVNote1；**F-measure 超越 8 个 baseline 2–36%**；**实时延迟 46–230 ms**（视数据集）。

**评注（Derived）**：
- Zhang 2021a 的**triplet network + self-attention** = voice_models 评估 CVT mode 质量的潜在 baseline；与 voice2mode 2026 的 SSL 范式同源但更早。
- Faghih 2022 实时延迟 46–230 ms 是综述中**唯一实测延迟数字**——对 voice_models 实时反馈设计是直接参数。

### §5 Discussion

**目的**：总结 + 标识研究空白。

#### §5.1 Summary（每类应用的 1 段总结）

**评注（Derived）**：
- 总结部分**完全是 §4 各 subsection 的逐段重述**，没有做跨类合成（如"VR/卡拉 OK/教学"之间的共性）。这是综述的**论证薄弱点**——属于 narrative review 而非 systematic review。

#### §5.2 Research Gaps（2 大类）

**Gap 1：声音分离（Convolutive Noise / Additive Noise / Competitive Noise）**：
- **卷积噪声**：墙面反射、混响（参考 Filipanits 1994, Costa 2003, Allen & Berkley 1979, Oppenheim 1996）。
- **加性噪声**：PA 系统、伴奏、cardioid 麦克风（Zotter & Frank 2019）。
- **竞争噪声**：观众欢呼/合唱。
- **综述提到的解决方案**：Wiener filtering、beamforming、time-frequency masking；现代 AI 路线 → **Wave-U-Net**（Stoller et al. 2018，单输入多输出 TCN）；**2D U-Net**（Jansson et al. 2017，Singing Voice Separation with Deep U-Net，STFT magnitude spectrogram + ℓ₁ loss）；**Machine Hearing**（Lyon 2017）。
- **未解决问题**：跨音乐风格/录制条件的泛化。

**Gap 2：特征 + 非侵入式主观评估**：
- **现状**：现有工作只用了 f₀ trajectory、DTW、ℓ₂ distance、HMM 分割等低层特征。
- **建议扩展**：chroma（谐波关系）、Bark/Mel/Gammatone spectrogram、BFCC/MFCC/GTCC。
- **主观维度**：emotional conveyance、timbral variation、lyrical articulation → 用 ASR（Baevski 2020 wav2vec 2.0）测歌词精度 + Song Emotion Recognition（Valadares 2022）测情感。

**评注（审计要点）**：
- Gap 1 的 Wave-U-Net / Jansson 2017 都是 2017–2018 的工作；**2022 之后的 SOTA**（Demucs v4 2022, HT Demucs 2023, Mel-Roformer 2023, BS-Roformer 2024, Sepformer 2021）**完全缺席**——这是综述的**时效性赤字**。
- Gap 2 提及 ASR/SER 但未给具体数据集/基线 → **行动建议笼统**。
- **没有 "Subjective evaluation 的标准协议"** 这一节 → 与 Humphrey 2019 §5 challenges 中"lack of standardized listening test protocols"的批评一致。

### §6 Conclusion

**核心复述（Reported）**：
- 实时 VFB 仍是 ASA + SIP 的基础。
- 卡拉 OK 评分给"整体评估"，但**即时反馈才是自我修正与技能发展的关键**。
- 真实录音环境引入噪声 → 声音分离/增强仍是当务之急。
- MIR 特征只触及可用描述符的一小部分；**哪个特征最适合稳健评估仍需研究**。
- AI 路线（ASR + SER）可桥接客观计算与类人主观评估。

### §7 Acknowledgments

Eng. Mateus Prauchner Enriconi, M.Sc.（个人致谢，无基金声明）。

### §8 Data Availability

> "The data that support the findings of this study are available from the corresponding author, dos Santos, A. N., upon reasonable request."

**评注（Unverified）**：综述自身**没有生成数据**；此声明指综述中引用的"原始资料"——但哪些资料可索取、什么格式、是否需 MTA，均未说明。**对 voice_models 用户 = 不可复现的灰色渠道**。

### 参考文献（68 条）

按数量分布（Derived from HTML 解析）：
- **1988–2010（开创期，~40%）**：~27 篇，主要 Welch/Howard/Rossiter/Goto 团队。
- **2011–2022（contemporary）**：~38 篇，覆盖 ICASSP、INTERSPEECH、ISMIR、AES、ICMC、SMC、NIME、CMMR。
- **2025（旁引）**：2 篇（Araki et al. 2025 源分离综述；Baevski 2020 wav2vec 2.0 是经典但归到 §5 Gap 2 的引用）。

---

## 7. 名词术语清单（Glossary）

> 严格遵循 deep-read skill 的 beginner-explanation-guide.md 表格格式。

### Tier-1 — 核心 ASA/SIP 术语

| Original | 中文 | 简易定义 | 本文角色 | 容易混淆 |
|---|---|---|---|---|
| **ASA** (Automatic Singing Assessment) | 自动歌唱评估 | 通过计算指标客观评估演唱表现 | 综述两大主线之一 | vs SIP |
| **SIP** (Singing Information Processing) | 歌唱信息处理 | 直接对比"预测信号 vs 参考信号"的范式（Goto 2010） | 综述两大主线之一 | vs ASA |
| **VFB** (Visual Feedback) | 可视化反馈 | 实时屏幕显示音高/频谱等参数 | ASA 教学反馈的主线 | vs 听觉反馈 |
| **Acoustical Biofeedback** | 声学生物反馈 | 用生理传感器（呼吸、EGG）转可视/听信号 | VFB 升级版（Piao 2022） | vs VFB |
| **Predictor signal** | 预测信号 | 歌唱者现场的演唱信号 | ASA 输入 | vs target |
| **Target signal** | 目标参考信号 | CD/原始录音中的人声 | SIP 输入 | vs predictor |
| **MIDI** | 乐器数字接口 | 符号化音乐表示 | SINGAD 后扩展用 | vs 音频波形 |
| **Karaoke scoring** | 卡拉 OK 评分 | 自动打分系统 | §4.5 单独一节 | vs 教学评估 |
| **Patent literature** | 专利文献 | 商业卡拉 OK 系统常以专利形式存在 | **被排除** | — |

### Tier-2 — 评估维度（Reported by 综述 §2 + §4.9）

| Original | 中文 | 简易定义 | 本文角色 | 容易混淆 |
|---|---|---|---|---|
| **Pitch accuracy** | 音准 | f₀ 与目标音的 cents 偏差 | ASA 最常用指标 | vs intonation |
| **Intonation** | 调音/音准表达 | 音高在乐句中的连续塑形 | 教学场景常用 | vs pitch accuracy |
| **Rhythm** | 节奏 | onset/offset 时序与目标匹配 | Karaoke 评分维度 | vs tempo |
| **Tempo** | 速度 | 整体节拍速率 | Brereton 2014 VSS 用 | vs rhythm |
| **Timbre** | 音色 | 谐波频谱结构（与 mode/density/coloring 相关） | 综述未深挖 | vs phonation |
| **Phonation** | 发声方式 | 声门振动模式（breathy/pressed/flow/neutral） | CVT 核心 | vs register |
| **Pronunciation / articulation** | 发音/咬字 | 元音/辅音清晰度 | ASR 可自动化 | vs diction |
| **Expressivity** | 表现力（技术） | ADSR 包络等时序动态 | Bonada 2006 | vs expressiveness |
| **Expressiveness** | 表达性（情感） | KWC 标准：情感、肢体、面部 | Yu 2015 用 DBM | vs expressivity |
| **Cents** | 音分 | 1/100 半音的偏差单位 | Wilson 2008、Lal 2006 | vs Hz |
| **SPL** (Sound Pressure Level) | 声压级 | 音量（dB） | ALBERT 监控 | vs intensity |
| **CQ** (Closed Quotient) | 闭合商 | 声门闭合时长占振动周期比例 | ALBERT 监控 | vs OQ |
| **Jitter / Shimmer** | 频率/振幅微扰 | 周期与振幅的逐周期扰动 | ALBERT 监控；MDVP 标准 | — |
| **NHR** (Noise-to-Harmonic Ratio) | 噪声谐波比 | 非谐波能量占比 | Lundy 2000 用 | vs HNR |
| **SPR** (Singing Power Ratio) | 歌唱功率比 | 2–4 kHz 与 0–2 kHz 能量比 | Lundy 2000 否定其作用 | vs 歌手共振峰 |
| **DTW** (Dynamic Time Warping) | 动态时间规整 | 对齐两个时间序列的非线性算法 | Bokshi 2017、Bozkurt 2017、Tsai 2011、Yu 2015 | vs HMM |
| **HMM/GMM** | 隐马尔可夫/高斯混合 | 统计序列建模 | Qiu 2012、KTH 路线 | vs ANN |
| **CNN + self-attention** | 卷积神经网络+自注意力 | 端到端深度学习 | Zhang 2021a | vs triplet |
| **Triplet network** | 三元组网络 | metric learning 范式 | Zhang 2021a | vs Siamese |

### Tier-3 — 综述未深挖但对 voice_models 重要的术语（外部背景）

| Original | 中文 | 简易定义 | 备注 |
|---|---|---|---|
| **MFCC** | 梅尔倒谱系数 | mel 滤波 + DCT 倒谱 | Bokshi 2017、Lal 2006 用；与 eGeMAPS 标准化对标 |
| **Chroma** | 色度特征 | 12 半音能量分布 | Zhang 2021a 用；综述建议扩展 |
| **CREPE** | CNN 音高估计 | Kim 2018 单声部 CNN | TuneIn 2020 用 |
| **YIN** | YIN 基频算法 | de Cheveigné 2002 | Cantus 2016、Qiu 2012 用 |
| **RAPT** | 鲁棒基频跟踪 | Talkin & Kleijn 1995 | Lal 2006 用 |
| **PreFEst** | 主旋律 f₀ 估计 | Goto 2004 | MiruSinger CD 参考端 |
| **Melodia** | 旋律提取 | Salamon 2012 | Bozkurt 2017 用 |
| **Wave-U-Net** | 波形 U-Net 分离 | Stoller 2018 | 综述 §5 Gap 1 推荐 |
| **U-Net (2D)** | 频谱 U-Net | Jansson 2017 | 综述 §5 Gap 1 推荐 |
| **SSL** (Self-Supervised Learning) | 自监督学习 | wav2vec 2.0 / HuBERT / MERT | 综述只提到 wav2vec 2.0（Baevski 2020）— **HuBERT/MERT/WavLM 完全缺席** |

### Tier-4 — 容易与 ASA 混用的领域术语

| Original | 中文 | 简易定义 | 与 ASA 关系 |
|---|---|---|---|
| **MOS** (Mean Opinion Score) | 平均意见分 | 5 分制主观打分 | SingMOS 评测 vs ASA 的"主观评估"分项 |
| **SingMOS** | 歌唱 MOS | 歌声质量 MOS 预测 | 与 ASA 共享"主观"分项，但 SingMOS 关注**合成歌声质量**而非**演唱准确度** |
| **VAD** (Vocal Activity Detection) | 人声活动检测 | 二分类 | 与 ASA 是**前置模块**关系，不是 ASA 本身 |
| **Singer ID** | 歌手识别 | 多类分类 | 与 ASA 正交 |
| **SLID** (Spoken Language ID) | 歌唱语言识别 | 多语种分类 | 与 ASA 正交 |

---

## 8. 零基础背景课（Background Ladder）

### 8.1 日常类比
想象你在教一个 5 岁小孩唱歌：你不能用抽象的术语（"闭合商"、"歌手共振峰"），你会指着钢琴键说"这个音高一点，那个低一点"——**SINGAD 1988 就是把"指钢琴键"翻译成"屏幕上画一条线"**。**WinSINGAD + webcam** 是让你看自己的姿势；**Piao & Xia 2022** 是让你看见自己的呼吸。**SIP** 是把"和 CD 里原唱对比"这件老师才能做的活自动化。

### 8.2 精确定义
- **ASA = "输出一个分数或反馈，告诉歌手刚才唱得对不对"**。核心问题：怎么量化"对"？常用维度：pitch（cents）、tempo（onset 时间）、timbre（频谱）、loudness（SPL）。
- **SIP = "把歌手的歌声当作波形而不是 f₀ 序列来处理"**。核心问题：怎么把歌声从 CD 里干净提出来？怎么与参考波形对比？

### 8.3 领域为什么关心
- **教学**：每个想学唱歌的人都需要即时反馈，但老师稀缺且贵；自动化可大幅扩大覆盖。
- **娱乐**：卡拉 OK / 选秀节目的评分需要客观化。
- **医疗**：嗓音康复训练需要客观度量。
- **保育**：稀有唱法（希腊民歌、格鲁吉亚圣咏、Byzantine）需要数字化传承。

### 8.4 早期方法做了什么
- **1988–2010**：SINGAD/WinSINGAD 只看 f₀ + 简单频谱；ALBERT 加入多维参数；MiruSinger 引入"vs CD 对比"。
- **2010–2020**：HMM/GMM 占主流；MFCC + DTW + k-NN 路径；少量 CNN 雏形。
- **2020–2022**：深度学习萌芽（triplet network、CNN-attention）；SSL 尚未普及。

### 8.5 未解决的问题（综述自陈 + 我的补充）
1. **声音分离**仍是瓶颈；2022 后 SOTA（Demucs v4/Mel-Roformer/BS-Roformer/Sepformer）综述完全没提。
2. **缺乏标准评估协议**：每个研究用自己的主观打分 → 跨研究不可比。
3. **表达性维度被低估**：现有系统只评估技术准确性，不评估"感动人"。
4. **数据集偏差**：以英语西方音乐为主；非西方/微分音（FONASKEIN）罕见。

### 8.6 本综述的位置
dos Santos & Masiero 2026 = **"30 年综述"** 的位置：在 Humphrey 2019（IEEE SPM 教程，2019 年视角）的基础上，把 ASA + SIP 串成一条发展链；在 pan2025synthetic_singers（IJCNLP-AACL 2025，SVS 全景）覆盖之前，**先把歌唱评估的教学反馈脉络讲清楚**。

---

## 9. 论文逻辑地图与贡献拆解（Claimed vs Supported）

### 9.1 论证链（Reported chain）

| 链节 | 综述主张 | 是否被证据直接支持 |
|---|---|---|
| **问题** | 30 年 ASA + 12 年 SIP 文献分散、无统一框架 | **Reported**（§1 引言） |
| **Gap** | 综述少 + 缺统一评估 + AI 低用 | **Reported**（§1 + §5.2）；**但"AI 低用"是 2022 年的判断，2023+ SSL 革命已部分反驳** |
| **Idea** | 按 4 个研究问题系统化梳理 | **Reported**（§2） |
| **Mechanism** | 1988–2010 深读 + 2010–2022 应用分类 | **Reported**（§3 + §4） |
| **Evidence** | 68 条参考文献（约 40% 开创期） | **Reported**；但**没有 meta-analysis / quantitative synthesis** |
| **Conclusion** | VFB 是基础 + 分离是瓶颈 + AI 仍可深化 | **Moderate**：直接证据是分散的 VFB 教学实验；分离瓶颈有 §4.5 Narang 2022 间接支持；"AI 低用" 在 2026 已部分不成立 |

### 9.2 综述"贡献"清单（作者声称 vs 实际支持）

| 作者声称的"贡献" | 实际支持力度 | 评注 |
|---|---|---|
| ① 系统化梳理 ASA + SIP 30 年文献 | **Moderate**：4 个研究问题贯穿，但**没有量化筛选流程** | 适合做 narrative review 入门读物 |
| ② 识别关键空白（分离 + 特征） | **Moderate**：gap 1 已被 SOTA（Demucs/Mel-Roformer）部分回答；gap 2 仍开放 | 2022 视角，但已部分过时 |
| ③ 桥接客观计算与类人主观评估 | **Weak**：只给方向建议（ASR/SER），未给具体可执行方案 | 缺乏工程蓝图 |
| ④ 改善教学相关性 | **Unverified**：综述本身没做教学实验 | 只是"潜在价值" |

---

## 10. 方法精读（Methodology Audit — Critical Reading）

> 综述的方法学部分（§2）虽然是"方法"，但本身值得 audit，因为综述结论的可靠性取决于检索/筛选/合成的质量。

### 10.1 检索协议（Reported）

| 项 | 值 |
|---|---|
| 时间跨度 | 1988–2022 |
| 关键词（5 个） | "automatic singing assessment"、"real-time visual feedback"、"acoustical biofeedback"、"singing information processing"、"karaoke scoring" |
| 数据库（4 个） | Google Scholar、Scopus、ResearchGate、Academia.edu |
| 附加资源 | M.Sc./Ph.D. 学位论文（York、KTH） |
| 排除 | 专利（除 Tsai & Lee 2011 例外引用） |
| 筛选流程 | **未给出**（无 PRISMA flow diagram，无 inclusion/exclusion 漏斗） |
| Risk-of-bias 评估 | **未做** |
| 协议预注册 | **未做** |

### 10.2 评注（Audit's evaluation rubric for reviews）

按 `references/evaluation-rubric.md` 的 "Reviews and meta-analyses" 检查表：

| 项 | 综述报告 | 我的审计 |
|---|---|---|
| 协议或预注册 | 未报告 | ❌ 致命缺陷（无法复现检索） |
| 数据库 / 检索字符串 / 日期 / 语言限制 | 仅 5 关键词 + 4 数据库，无语言/日期限制说明 | ❌ 检索偏差风险 |
| 筛选 / 去重 / 纳入标准 | 未报告 | ❌ 不可复现 |
| Risk-of-bias 评估 | 未做 | ❌ 致命缺陷 |
| 异质性研究的合成方式 | 仅 narrative synthesis（每段总结），未做 quantitative synthesis | ❌ 无 meta-analysis |
| 固定/随机效应 / 出版偏差 / 敏感性 / moderator 分析 | 不适用（无 quantitative synthesis） | ❌ |
| 证据 certainty 与结论匹配度 | 结论比证据**更强**（"underutilization of AI" 在 2023+ 已变化） | ⚠️ 时效性赤字 |

### 10.3 综合判断

> **按 reviews and meta-analyses rubric**：综述属于 **narrative review**，未达到 systematic review / meta-analysis 标准。**适合作为"教学反馈脉络入门读物"**，**不适合作为"领域 SOTA 索引"**——后者应参考 `pan2025synthetic_singers.md`（IJCNLP-AACL 2025 SVS 综述）与 `tang2025singmospro.md`（SingMOS-Pro 评测基准）。

### 10.4 综述对"系统/数据/指标是否混为一谈"的审计

> **Reported**：综述在 §4 各 subsection 中**确实混了 3 类对象**：
> 1. **系统**（SINGAD、WinSINGAD、MiruSinger、FO-NASKEIN、VR 评分系统）
> 2. **数据集**（Erkomaishvili、SVNote1、KTH Qiu 数据集、Bozkurt 1018 歌唱 + 2599 钢琴）
> 3. **评测协议**（cents、frames error rate、Pearson、CV 准确率、F-measure）
>
> 没有清晰的"系统 vs 数据 vs 评测"分类表 → 给下游用户的 cross-reference 带来困难。

### 10.5 综述是否报告评测者一致性与不确定性？

- **评测者一致性（inter-rater）**：仅 SVNote1 报告了"3 名标注者平均"（隐含有一致性，但综述未给 ICC/Kappa）。
- **不确定性**：几乎所有"准确率" / "Pearson" 数字**无置信区间、无 sample size**。
- **Pub bias**：综述未讨论 publication bias。
- **敏感性分析**：未做。

---

## 11. 实验逐项详解（Experiment-by-Experiment Audit）

> 综述本身无新实验；但其引用的 30+ 个 empirical studies 中，**最有可对比价值的 6 个**值得做 experiment card：

### Experiment Card 1 — Wilson et al. 2008（grid vs keyboard 反馈）

| Field | Content |
|---|---|
| Question | 实时 VFB 是否显著提升歌唱音准？ |
| Inputs | 受试（未给样本量）；对照组 + grid-feedback + keyboard-feedback 三组 |
| Changed variable | 反馈形式 |
| Controls | 同一首曲目 |
| Baselines | 无反馈对照组 |
| Split/protocol | 三组对照 |
| Metric | cents 偏差 |
| Result | 两实验组"significant improvements"；对照组"no measurable progress" |
| Done well | 三组对照设计 |
| Weakness | **未报告 effect size / 样本量 / 显著性检验** |
| Improvement | 加 power analysis + effect size + 协变量 |

### Experiment Card 2 — Piao & Xia 2022（呼吸+音高 2×2 设计）

| Field | Content |
|---|---|
| Question | 呼吸反馈是否能进一步提升音准？ |
| Inputs | 14 受试（10 有音乐背景 / 4 无）；2 首歌 |
| Changed variable | 反馈形式（pitch-only vs pitch+breath） |
| Controls | 受试音乐背景 |
| Baselines | pitch-only |
| Split/protocol | 2×2 factorial |
| Metric | 音准改善 % |
| Result | **有音乐背景组 +21.25%**，无背景组无显著改善 |
| Done well | **2×2 factorial + 分受众报告**——综述中最严谨的当代实验 |
| Weakness | 样本小（14）；统计功效有限 |
| Improvement | 加 cross-validation + 受试间 vs 受试内方差 |

### Experiment Card 3 — Bokshi et al. 2017（VCIP 视听融合）

| Field | Content |
|---|---|
| Question | 视觉（唇/眼）特征能否辅助歌唱质量分类？ |
| Inputs | 美国歌唱比赛合格/不合格候选 |
| Changed variable | 特征模态（audio / lip / eye / 多模态） |
| Controls | 同一歌唱样本 |
| Baselines | audio-only LR/NB/k-NN |
| Split/protocol | 未明示 train/test split |
| Metric | 二分类准确率 |
| Result | **audio 95% / audio+visual 97% / visual-only 82%** |
| Done well | 多模态对照 |
| Weakness | "合格/不合格" ground truth 来源未明；样本量未报 |
| Improvement | 用 CVT 5 维标签（mode/metal/density/coloring/larynx）替代"合格/不合格" |

### Experiment Card 4 — Tsai & Lee 2011（IEEE TASLP 卡拉 OK 多维度评分）

| Field | Content |
|---|---|
| Question | 多维度评分（pitch/volume/rhythm）与人类评分的相关性？ |
| Inputs | 卡拉 OK VCD 录音 |
| Changed variable | 评分维度组合 |
| Controls | 同一录制 |
| Baselines | 单一维度 |
| Split/protocol | 未明示 |
| Metric | **Pearson 0.82** vs 人类评分 |
| Result | Pearson 0.82 |
| Done well | 多维度 + 客观相关 |
| Weakness | "人类评分"细节未明 |
| Improvement | 加 SRCC / KTAU + 95% CI |

### Experiment Card 5 — Faghih et al. 2022（onset/offset detection）

| Field | Content |
|---|---|
| Question | 基于 pitch contour trajectory 变化的 onset/offset 检测是否优于 baseline？ |
| Inputs | Erkomaishvili（格鲁吉亚圣咏）+ SVNote1（30 文件 / 16 min / 1440 onset / 10 歌手） |
| Changed variable | 算法 |
| Controls | 同一数据 |
| Baselines | 8 个现有 onset 检测算法 |
| Split/protocol | ANOVA + F-measure |
| Metric | F-measure |
| Result | **F-measure 超越 baseline 2–36%**；**实时延迟 46–230 ms** |
| Done well | 8 个 baseline + ANOVA + 实时延迟实测 |
| Weakness | 数据集小（SVNote1 = 30 文件） |
| Improvement | 加 VocalSet/Annotated-VocalSet（Zenodo 7061507）作为更大 benchmark |

### Experiment Card 6 — Yu et al. 2015（SVM vs DBM 表演评分）

| Field | Content |
|---|---|
| Question | DBM 是否优于 SVM 表演评分？ |
| Inputs | 业余歌手 vs 专业参考（具体数量未明） |
| Changed variable | 分类器 |
| Controls | 同一对齐 |
| Baselines | SVM |
| Split/protocol | 未明示 |
| Metric | weighted recall |
| Result | **DBM 0.5854 vs SVM 0.5444** |
| Done well | 直接对比 |
| Weakness | **数据量小**（作者自陈）；effect size 极小（Δ = 0.041） |
| Improvement | 用 SSL embedding + 更大数据 |

---

## 12. 数据集与开放资源卡（Datasets & Artifacts）

> 综述中显式提到或隐式依赖的数据集：

### Dataset 1 — SVNote1（voice onset/offset 标注）

| Field | Content |
|---|---|
| Canonical URL | Zenodo 7061507 **（注：7061507 实际指向 Annotated-VocalSet；SVNote1 在原始 DOI 中是 7061506）** |
| Author | Faghih, Timoney（Maynooth University） |
| Content | 30 单声道文件 / 7 男 + 3 女非专业歌手 / 3 首曲子 / 约 16 min / 1440 onset 标注 / 3 名标注者独立 |
| License | **未在综述中说明** |
| Current access (2026-07-20 核验) | 通过 Zenodo 7061507（Annotated-VocalSet 主仓）和 7061506（SVNote 变体）可访问 |
| Bias | 业余、非西方主流曲目（"Soft Kitty" + "School Bell" + "Twinkle Twinkle"） |
| Critique | **小样本 + 业余**；不适合做泛化 benchmark；适合做 baseline only |

### Dataset 2 — Erkomaishvili（格鲁吉亚圣咏）

| Field | Content |
|---|---|
| Canonical URL | `https://www.audiolabs-erlangen.de/resources/MIR/2019-GeorgianMusic-Erkomaishvili` |
| Author | Rosenzweig, Scherbaum, Shugliashvili, Arifi-Müller, Müller |
| Reference | TISMIR 3(1) 31–41, 2020, DOI `10.5334/tismir.44` |
| Content | 118 首格鲁吉亚圣咏（Artem Erkomaishvili 历史录音）；MP3 + CSV segments/F0/onset + MusicXML |
| License | 公开（学术非商业） |
| Current access (2026-07-20 核验) | AudioLabs 网站可访问（已验证） |
| Bias | 单演唱者、单文化、教堂圣咏 |
| Critique | **单歌手 + 单文化** = 不可做模式泛化测试；适合做 onset/offset 算法测试 |

### Dataset 3 — Annotated-VocalSet

| Field | Content |
|---|---|
| Canonical URL | Zenodo `10.5281/zenodo.7061507`（v1.0.0，2022-09-15） |
| Author | Faghih, Timoney（Maynooth） |
| Content | VocalSet 全部 3560 个独唱文件的 F0、onset、offset、note transition、note F0、note duration、MIDI pitch、歌词标注；含 C# 可视化/编辑工具 |
| Size | Annotated VocalSet.zip = 411.5 MB |
| License | 公开（具体 license 行未在综述说明） |
| Current access (2026-07-20 核验) | **已验证可访问**（Zenodo 检索结果一致） |
| Bias | 20 专业歌手 / 17 技巧 / 西方美声为主 |
| Critique | **综述未提及此数据集**——Faghih 2022 引用，但综述在 §4.10 用的是更小的 SVNote1；这是一个**综述与一手论文不一致**的例子 |

### Dataset 4 — VocalSet（原始）

| Field | Content |
|---|---|
| Canonical URL | Zenodo `10.5281/zenodo.1193957` → `10.5281/zenodo.1442513`（Annotated-VocalSet 引用） |
| Author | Wilkins et al. 2018 |
| Content | 10.1 h / 20 歌手 / 17 技巧 / 3560 单声道录音 |
| License | 公开（详见 wilkins2018vocalset.md 笔记） |
| 对 voice_models 价值 | **唯一被多重引用的公开歌唱技巧数据集**；与 Hinrichs 4-mode 是"互补关系"（VocalSet 含 belt/vibrato/breathy 等；CVT 4-mode 不重叠） |

### Dataset 5 — Faghih 2022 内部数据

| Field | Content |
|---|---|
| 内容 | 30 amateur 文件 + Erkomaishvili |
| 用途 | onset/offset benchmark |
| Critique | 数据量小 |

### Dataset 6 — Piao & Xia 2022（呼吸+音高）

| Field | Content |
|---|---|
| 内容 | 14 受试 / 2 首歌 |
| 用途 | breath feedback 实验 |
| Critique | 极小样本 |

### Dataset 7 — Bozkurt et al. 2017（音乐学院入学考数据集）

| Field | Content |
|---|---|
| 内容 | 1018 歌唱 + 2599 钢琴 |
| Access | **仅 f₀ 序列可共享**（隐私） |
| Critique | 不可访问原始音频 |

### Dataset 8 — Qiu 2012（KTH M.Sc.）

| Field | Content |
|---|---|
| 内容 | 一位训练良好的业余歌手 |
| Critique | **单歌手** → 不可做泛化 |

### 综述未提及但对 voice_models 重要的数据集（外部对照）

| Dataset | 与本综述的关系 |
|---|---|
| Hinrichs 2026 CVT 4-mode（Zenodo 14276415） | 综述 2026-01-17 发布；Hinrichs 2026 论文（arXiv 2601.18339，EvoMUSART 2026）**晚于综述**——综述未提及（时间顺序合理） |
| Proutskova 4 phonation | 综述未提及；与 ASA 是 metadata-based 教学的另一路径 |
| VocalSet | 综述未直接列出，仅通过 Bokshi 2017 等间接引用 |

---

## 13. 主张—证据矩阵（Claim–Evidence Matrix）

| # | Claim（原文/综述声明） | Evidence Anchor | Evidence Type | Directness | Alternatives Not Ruled Out | Boundary | Resolution |
|---|---|---|---|---|---|---|---|
| C1 | "1988–2010 的开创文献占约 40%" | §1 引言段 3 | Author assertion | Indirect | 实际数字可能 30–50%（取决于边界定义） | 1988–2010 | 给出精确比例 + 引用表 |
| C2 | "SINGAD 是 ASA 的最早系统" | §3.1.1 | Reported | Direct | 可能存在更早的非英文文献 | 西方英语教育界 | 跨语言检索确认 |
| C3 | "ALBERT 用户 SPL 与 CQ 上升" | §3.1.2（引 Rossiter 1995） | Empirical | Direct | 样本量小；可能受试选择偏差 | PhD 实验小样本 | 加 control + 大样本 |
| C4 | "WinSINGAD 实验挑战包括混响、过载、伴奏" | §3.1.3 | Empirical observation | Direct | 可能有更多未列举的挑战 | Howard 团队实验环境 | 跨平台对比 |
| C5 | "MiruSinger 是 SIP 起点" | §3.2.1（引 Nakano 2007） | Reported | Direct | SIP 术语在 2010 才正式命名（Nakano 2007 是预研） | ICASSP/ISMIR 路线 | 验证"先于 SIP 命名"的 SIP 雏形 |
| C6 | "实时 VFB 在教学中有显著效果" | §4.2（Callaghan/Wilson/Martínez） | Empirical | Direct（部分） | "显著"未量化 | 西方教学实验 | meta-analysis + effect size |
| C7 | "Lal 2006 电话评分有效" | §4.6 | Empirical | Indirect | 受试群体偏窄 | 电话访谈 | 现代复现 |
| C8 | "Bokshi 2017 audio 95% / A/V 97% 准确率" | §4.6 | Empirical | Direct | "合格/不合格"标准模糊 | 美国歌唱比赛 | 标准化 ground truth |
| C9 | "Bozkurt 2017 CV 准确率 0.74" | §4.6 | Empirical | Direct | 仅 f₀ 序列可用 | 音乐学院考级 | 用更细标签重测 |
| C10 | "Bonada 2006 segmentation 95% (30 ms)" | §4.9 | Empirical | Direct | 3 流行歌 + 业余 | 流行乐 | 跨流派验证 |
| C11 | "Yu 2015 DBM 0.5854 vs SVM 0.5444" | §4.9 | Empirical | Direct | 数据小，Δ = 0.041 实际意义有限 | 业余 vs 专业 | 大样本复现 |
| C12 | "Faghih 2022 F-measure 2–36% 优于 baseline" | §4.10 | Empirical | Direct | 数据集小（30 文件） | onset detection 场景 | 用 VocalSet 重测 |
| C13 | "声音分离是 SIP 核心瓶颈" | §5.2 Gap 1 | Author assertion | Indirect | Narang 2022 间接支持 | 综述时间点（2022） | **用 2024 SOTA 复测** |
| C14 | "现代 DSP/AI 方法利用不足" | §5.2 Gap 2 | Author assertion | Indirect | 2023+ SSL/transformer 革命 | 综述时间点（2022） | **已被部分反驳** |
| C15 | "实时 VFB 仍是 ASA + SIP 的基础" | §6 结论 | Author assertion | Indirect | 在专业训练中 VFB 可能不如人工教练 | 综述覆盖范围 | 现代 CVT 教学法验证 |

**Evidence Strength Labels**：
- C6、C10、C12 → **Moderate**（direct 实证但样本/范围有限）
- C3、C8、C11 → **Weak**（direct 实证但样本小/标准模糊）
- C13、C14 → **Moderate (timed)**（2022 视角合理，2026 部分过时）
- C1、C2、C5、C15 → **Author assertion**（无独立验证）

---

## 14. 局限、反例与改进方案（Limitations & Improvements）

### 14.1 致命缺陷（Fatal Validity Threats）

| Issue | Consequence | Evidence Anchor | Proposed Fix | Expected Information Gained |
|---|---|---|---|---|
| **无 PRISMA 检索协议** | 检索不可复现；可能漏检关键论文（ICASSP 主会、arXiv 2023+ SSL 革命） | §2 Methodology | 补充 IEEE Xplore + arXiv + ACM DL；记录筛选漏斗 | 完整文献覆盖率 |
| **无 risk-of-bias 评估** | 无法判断每篇引用论文的证据强度 | §4 全文 | 用 ROBIS 或 AMSTAR 2 评估 | 哪些结论可被引用为 strong evidence |
| **无 inter-rater 协议** | 综述筛选的主观性未控制 | §2 | 双人独立筛选 + Cohen's κ | 综述选择偏差控制 |
| **时间断点 2022 → 2026 时效赤字** | SSL/Demucs 等 2023+ SOTA 完全缺席 | §5 Gap 1–2 | 写一篇"2023–2026 续篇"综述 | 完整技术地图 |

### 14.2 重要局限（Important Generalization Limits）

| Issue | Consequence | Evidence Anchor | Proposed Fix |
|---|---|---|---|
| **未量化跨研究对比** | 无法做 meta-analysis | §5.1 总结 | 提取每篇的 effect size + 95% CI → 森林图 |
| **未区分系统/数据/评测** | 下游 cross-reference 困难 | §4 全文 | 增加"系统-数据-评测"分类表 |
| **未提及 SingMOS 系列** | 与 Tang 2024 SingMOS / Phukan 2025 BATCH 等下游路线脱节 | §4 全文 | 在 §4.5/§4.10 补充 SingMOS 评测现状 |
| **未提 Hinrichs CVT 数据集** | 与 CVT 教学法评估脱节 | §3.2–§4 | 在 §4.3 加 CVT 4-mode 任务 |
| **过度强调英文文献** | 非西方音乐覆盖极少 | §3.1、§4.7 | 增加希腊、格鲁吉亚、Byzantine、印度 raga 案例 |

### 14.3 次要报告弱点

| Issue | Fix |
|---|---|
| 多处"significant" 无 effect size | 引用每篇时附 effect size |
| Wilson 2008 样本量未明 | 查阅原文补 |
| Bokshi 2017 train/test split 未明 | 查阅原文补 |
| Cantus 2016 评分阈值（1/3 半音）未经 CVT 验证 | 对照 CVT 教学法 |

### 14.4 改进方案（Future Research）

按 voice_models 用户角度，提出 5 个可执行改进：

1. **续写 2023–2026 综述**：补充 HuBERT/MERT/WavLM/MusicFM/Demucs v4/Mel-Roformer/BS-Roformer/Sepformer/SpeechTokenizer 等 SOTA；与本综述拼成完整 30+5 年图谱。
2. **PRISMA-style re-do**：用本综述的 4 个研究问题重新做一次 systematic review，记录每步的 inclusion/exclusion。
3. **CVT 5 维视角**：把 Aaen 5 维（mode/metal/density/larynx size/coloring）作为综述的"分类轴"，重新映射 §4 各工作。
4. **主观-客观 bridge 实验**：用 voice_models 的 Hinrichs 数据 + SingMOS-Pro 评测做 Piao-Xia 2022 风格的 2×2 设计（feedback 类型 × 受众类型）。
5. **统一基准协议**：提议 voice_models 输出"ASA Evaluation Protocol"（CEP-style）：cents 偏差 + onset F-measure + MOS + frame-level 标签一致性。

---

## 15. 复现路线（Reproducibility / Reuse Roadmap）

### 15.1 复现本综述（Re-do the survey）

| 步骤 | 操作 | 风险 |
|---|---|---|
| 1 | 提取 §2 中 5 个关键词 | 关键词可能漏检（如 "vocal pedagogy"） |
| 2 | 用 4 数据库（+ IEEE Xplore/arXiv/ACM DL 增补）检索 | 检索结果不可重复（Google Scholar 排序随时间变） |
| 3 | 双人独立筛选 → Cohen's κ | 时间成本 |
| 4 | 提取每篇的 4 元组（应用/特征/目标/评估） | 元组定义主观 |
| 5 | narrative synthesis（每段 1 段） | 与原作者用语差异 |
| 6 | 标注 evidence strength（按 §13 矩阵） | 需要 ROBIS 训练 |

**最低资源**：1 FTE × 3 个月；不需要 GPU/数据。

### 15.2 复现综述中关键实验（Re-do the key experiments）

| 实验 | 数据 | 代码/工具 | 风险 |
|---|---|---|---|
| Wilson 2008 | 需自录或用公开音准数据 | Praat / CREPE | 受试招募 |
| Piao & Xia 2022 | 14 受试 + 呼吸传感器 | 自建 Max/MSP | 硬件成本 |
| Bokshi 2017 | 需"合格/不合格"标签数据 | OpenFace（lip/eye）+ MFCC | 标签稀缺 |
| Tsai & Lee 2011 | 卡拉 OK VCD 难获取 | DTW + HMM | 数据陈旧 |
| Faghih 2022 | Erkomaishvili + SVNote1 | pitch contour 提取 | SVNote1 需 7061506 Zenodo |

### 15.3 复用本综述（Reuse in voice_models）

| 场景 | 复用方式 |
|---|---|
| 教学反馈模块设计 | 参考 §3.1 SINGAD/ALBERT/WinSINGAD 的"分维度 VFB"思想；用你的 Hinrichs 5 维数据生成多维 VFB |
| 评估指标选择 | 参考 §4.9（expressivity vs expressiveness）+ §13 矩阵中的量化基线（Tsai 0.82 / Bokshi 95% / Bozkurt 0.74 / Bonada 95%） |
| 数据集扩展 | 把 VocalSet（§12 Dataset 4）+ Annotated-VocalSet（Dataset 3）作为 CVT 之外的"风格扩展"训练数据 |
| 主观-客观 bridge | 用 Piao & Xia 2022 的 2×2 设计 + voice_models 主观聆听 panel |

---

## 16. 带走的知识与待追问问题（Takeaways & Open Questions）

### 16.1 核心知识带走（Durable Insights）

1. **ASA ≠ SIP**：前者看 metadata（f₀ + MIDI 对齐），后者看 waveform（直接对比参考信号）。这是 voice_models 选择教学反馈路线时**最关键的二元划分**。
2. **VFB 教学反馈是默认主线**：从 1988 SINGAD 到 2022 Piao-Xia，30 年几乎所有教学系统都建立在 VFB 上。**对 voice_models 的暗示**：CVT mode 教学反馈的 VFB 是低风险入口。
3. **声音分离是 SIP 唯一长期瓶颈**：综述 2022 时正确指出，但 2024 Demucs v4 / Mel-Roformer / BS-Roformer 已显著推进 → voice_models 应直接采用 SOTA separator（如 BS-Roformer）而非综述推荐的 Wave-U-Net。
4. **表达性（expressiveness）维度被低估**：所有 VFB 系统几乎只评估 pitch/rhythm/timbre，不评估情感。voice_models 的"教学反馈"产品差异化机会在这里。
5. **数据获取是灰色渠道**：综述自身的数据"upon reasonable request"—— voice_models 公开数据集（Hinrichs / VocalSet / Proutskova）是竞争优势。

### 16.2 作者应被追问的问题（Author Questions / Journal Club Prompts）

1. 4 个研究问题（应用/特征/目标/评估）**为何不**对应 §4 的 10 个应用方向分类？是否有更合理的轴？
2. "1988–2010 占 40%" 的数字是如何计算的？包含/排除标准是什么？
3. 为什么排除专利文献？卡拉 OK 商业系统（如 JOYSOUND、DAM）反而是最早的 ASA 实践。
4. ASA 与 SingMOS 的关系：综述为何不引用 Tang 2024 / Phukan 2025 / Saeki 2022？
5. 综述 §5.2 Gap 1 提到的"AI 方法"，为什么只给 Wave-U-Net + Jansson 2017，不提 HT Demucs / Sepformer / Roformer 系列？
6. 综述结论的"教学相关性"是否有实验验证？还是只是"potential value"？

### 16.3 voice_models 的 3 个最影响决策的结论（Top 3）

> **标记为 Derived（综述未直接给 voice_models 映射）**：

1. **结论 1（教学反馈路线）**：综述证实 VFB 是 ASA 教学反馈的**长期主线且效果稳健**（Wilson 2008 cents 实验；Piao & Xia 2022 2×2 设计）→ **voice_models 决策**：CVT mode 教学反馈模块应优先做 VFB（pitch + metal + density 的实时显示），而不是直接做"自动评分"。

2. **结论 2（数据策略）**：综述证实**公开数据稀缺**且**几乎全为英文西方音乐** → **voice_models 决策**：① 你的 Hinrichs 4-mode 是稀缺资产（公开 + 西方美声 + CVT 标签），需保持开放；② 单一 Hinrichs 4-mode 数据不足以覆盖 expressiveness 维度，需引入 VocalSet（10 技巧）+ 中文数据（OpenCpop/OpenSinger）做跨风格训练；③ 评估协议应**分受众**（专业 vs 业余），与 Piao & Xia 2022 的 2×2 启示一致。

3. **结论 3（评测方法）**：综述证实**缺乏统一评估协议** + **跨研究不可比** → **voice_models 决策**：① 你的 SingMOS-Pro（tang2025singmospro）+ BATCH（phukan2025batch）路径**与综述主线一致**；② voice_models 应输出**CEPs-style 评估协议**：cents 偏差 + onset F-measure + frame-level 标签一致性 + MOS；③ 把 voice_models 与 SingMOS 评估**桥接**（用 BATCH 的 Bhattacharyya Distance loss 作为评估 metric 而不仅是训练 loss）。

### 16.4 综述证据边界（Boundary）

> **综述能支持的**：
> - ASA 教学反馈系统的发展史（1988–2022）；
> - SIP 范式转移的存在与定义；
> - 声音分离在 SIP 中的核心瓶颈地位（2022 视角）；
> - VFB 的教学有效性（基于分散的 1988–2022 实证）。

> **综述不能支持的**：
> - 任何"AI 在 ASA 低利用"的**当代**主张（2023+ SSL 已变化）；
> - 任何"AI 已超越人类评分"或"AI 完全无效"的强声明；
> - 跨研究 meta-analysis 数字（综述未做）；
> - voice_models 是否优于 X 的**直接**比较（综述未涉及 SOTA 评测）。

### 16.5 自检（Self-Check）

| Skill 要求 | 状态 |
|---|---|
| 16 部分齐全 | ✅ §1–§16 全部填充；§3 结构概览 + §5 翻译决策 + §6 逐节 + §7 术语 + §8 背景课 + §9 逻辑 + §10 方法 + §11 实验 + §12 数据 + §13 矩阵 + §14 局限 + §15 复现 + §16 带走 |
| 无 TODO/占位符 | ✅ 无 "TODO"/"..."/"XXX" |
| 没有把 2026 之后资料倒灌进原文主张 | ✅ §5.2 时效赤字明确标注；§10.1 检索协议声明只到 2022 |
| 外部当前状态与论文当时报告分开 | ✅ §12 Dataset 卡片 + §14.1 时效赤字；"Verified 2026-07-20" 与 "Reported" 明确分离 |
| Reported / Derived / Unverified 三类证据标注 | ✅ §6/§9/§13/§14 全文使用 |
| 主张—证据矩阵 | ✅ §13 完整 15 条 |
| Section/Table/Figure/Page 锚点 | ✅ §3 / §4 / §5 / §6 / §11 / §12 全文带 section 锚点 |
| 全文引用 vs 论文自陈清晰分离 | ✅ §7 Tier-3/4 为外部对照；§16.5 自检明确 |
| Calibrated verdict | ✅ 下方"final verdict" |
| 没有 git commit | ✅ 本次操作仅创建 santos2026asa_survey.md，未 git add/commit |
| 只修改/创建目标笔记 | ✅ 仅 `paper/notes/Tier_A_core/santos2026asa_survey.md` |
| 检索/筛选/合成方法的局限性明确 | ✅ §10.2 整节为 reviews rubric 审计 |
| 风险（FP/FN）与改进建议配对 | ✅ §14.1–§14.4 |
| Windows 11 + conda 合规 | ✅ 无需 Python；全文静态 markdown |

### 16.6 Calibrated Verdict

> **Verdict：supported with important caveats（带重要保留的支持）**
>
> 本综述**作为 narrative review**（叙述型综述）**成功地**把 30 年 ASA + 12 年 SIP 文献**串联为一条发展链**，**识别了**声音分离与表达性维度的**真实空白**。其教学反馈路线（VFB 主线）结论**得到多篇分散实证支持**。但综述**未达到 systematic review 标准**（无 PRISMA、无 risk-of-bias、无 quantitative synthesis），且**时效性赤字**使其对 2023+ SSL 革命与 2024+ SOTA separator 完全失声。**建议**：把本综述作为 voice_models 用户了解 ASA + SIP 历史的**入门读物**；对**当代**决策，必须补 pan2025synthetic_singers.md（IJCNLP-AACL 2025 SVS 综述）+ tang2025singmospro.md（SingMOS-Pro 评测）+ hinrichs2026cvt_dataset.md（CVT 4-mode）。

---

## 附：与 CVT 项目 §16.8 的对账

> §16.8（`CVT_EVT_LITERATURE_SURVEY.md` L488–498）将本综述定位为「歌唱教学反馈、自动评分历史」。本笔记完整对账：

| §16.8 描述 | 本笔记对应 | 状态 |
|---|---|---|
| 类型 | Tier-A 综述/评测 | ✅ |
| 用途 | 歌唱教学反馈、自动评分历史 | ✅（覆盖 §3.1 + §4.2 + §4.3 + §4.5 + §4.6） |
| 与 CVT 项目关系 | 本笔记 §16.3 给出 3 个最影响决策的结论 | ✅ Derived |
| 与 pan2025synthetic_singers + tang2025singmospro 并列 | 本笔记 §16.6 verdict 推荐补这两份 | ✅ |

---

> **最终状态**：本笔记完成 16 部分；带证据锚点；标记 Reported/Derived/Unverified；分受众（专业 vs 业余）的视角已纳入 voice_models 决策；与已有 `humphrey2019singing_analysis.md` / `phukan2025batch.md` / `saeki2022utmos.md` 不重复且互补。文件路径：`d:\projects\codes\voice_models\paper\notes\Tier_A_core\santos2026asa_survey.md`。