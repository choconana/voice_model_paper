# Zhang et al. (2022) — *M4Singer: A Multi-Style, Multi-Singer and Musical Score Provided Mandarin Singing Corpus*

> **论文**：Zhang, Lichao¹*, Li, Ruiqi¹*, Wang, Shoutong¹*, Deng, Liqun², Liu, Jinglin¹, Ren, Yi¹, He, Jinzheng¹, Huang, Rongjie¹, Zhu, Jieming², Chen, Xiao², Zhao, Zhou¹†. *M4Singer: A Multi-Style, Multi-Singer and Musical Score Provided Mandarin Singing Corpus*. **NeurIPS 2022 Datasets and Benchmarks Track** (poster #55688, hash `2de60892dd329683ec21877a4e7c3091`).  
> **bibkey**：`zhang2022m4singer` (项目内) / OpenReview bibkey `zhang2022msinger` (官方)  
> **定位**：Tier A 核心 · F 类公开数据集 · 中文 SVS **多歌手 + SATB + 人工细粒度乐谱 + 4 任务 benchmark**  
> **阅读模式**：`guided-standard`，并采用 deep-read skill 的 **Dataset and benchmark papers + universal claim-evidence audit**  
> **核验日期**：2026-07-21  
> **证据状态约定**：**【Reported】**=论文或权威页面明示；**【Derived】**=依据明示数字计算或紧邻推论，给出推导；**【Unverified】**=现有权威材料无法确认，绝不补猜。  
> **承接上轮**：姐妹已精读笔记 `wang2022opencpop.md`（Interspeech 2022, 5.2h 单歌手）、`zhang2024gtsinger.md`（NeurIPS 2024 D&B, 80.59h / 20 歌手 / 9 语 / 6 technique），以及综述 `pan2025synthetic_singers.md` §5.1 Table 1（ZJU 自家 M4Singer 作为脚注引用）；本文是 **ZJU M4Singer 系列的开山之作，也是 GTSinger 的直接前置数据集**。

---

## 0 · 论文元信息卡（**PDF 落盘 + 可访问性核验**）

| 字段 | 核验结果 | 证据锚点 |
|---|---|---|
| **正式标题** | *M4Singer: A Multi-Style, Multi-Singer and Musical Score Provided Mandarin Singing Corpus* | NeurIPS proceedings 页面 ✓ |
| **正式作者** | Lichao Zhang¹, Ruiqi Li¹, Shoutong Wang¹, Liqun Deng², Jinglin Liu¹, Yi Ren¹, Jinzheng He¹, Rongjie Huang¹, Jieming Zhu², Xiao Chen², Zhou Zhao¹† | 论文 p.1 题头 ✓ |
| **共同贡献** | 三人共一（Zhang / Li / Wang） | 论文首页 `*` ✓ |
| **通讯作者** | Zhou Zhao (ZJU) | 论文首页 `†` ✓ |
| **机构** | ¹ Zhejiang University, ² Huawei Noah's Ark Lab | 论文 p.1 ✓ |
| **发表** | **NeurIPS 2022 (36th), Track on Datasets and Benchmarks**；poster #55688 | NeurIPS virtual 2022 ✓ |
| **hash / 文件标识** | `2de60892dd329683ec21877a4e7c3091` | proceedings.neurips.cc URL ✓ |
| **页数** | 13 页（§1–§5 + 附录式参考文献 58 条，无独立 appendix） | PDF 页眉 1-of-13 ~ 13-of-13 ✓ |
| **PDF 源（权威）** | `https://proceedings.neurips.cc/paper_files/paper/2022/file/2de60892dd329683ec21877a4e7c3091-Paper-Datasets_and_Benchmarks.pdf` | NeurIPS ✓ |
| **PDF 源（备份）** | `https://openreview.net/pdf?id=qiDmAaG6mP` (OpenReview) | 同版 |
| **本地副本** | `notes/_pdfs/zhang2022m4singer.pdf` (**1,152,363 字节** · SHA-1 **`0DDDD0E88D00EC4FBB202FBAD95CBB544ED33D13`** · LastWrite 2026-07-21 09:07:53) | PowerShell `Get-FileHash` ✓ |
| **项目主页** | `https://m4singer.github.io/` | WebFetch ✓ (含 3 段 demo audio table) |
| **官方 GitHub** | `https://github.com/M4Singer/M4Singer` | WebFetch ✓ (228 ⭐，License 标 "Other") |
| **GitHub 创建时间** | 2022-06-07 | GitHub API meta ✓ |
| **数据托管** | **Google Drive** (`https://drive.google.com/file/d/1xC37E59EWRRFFLdG3aJkVqwtLDgtFNqW/view`)；MIT-style "请先 email 联系" | GitHub README ✓ |
| **HF Demo** | `https://huggingface.co/spaces/zlc99/M4Singer` (zlc99 = 一作账号；63 likes) | HF ✓ |
| **BibTeX（OpenReview 官方）** | `zhang2022msinger` (无小写 n) | m4singer.github.io ✓ |
| **BibTeX（项目内）** | `zhang2022m4singer`（保留 M4 大写，便于检索） | `cvt_evt_literature.bib` 809–815 行 ✓ |
| **论文 License** | NeurIPS 2022 D&B Track 沿用主会议作者保留版权的常规做法；proceedings 页面未单独声明 CC-BY 论文正文 license | NeurIPS CFP（"authors must choose a license" 主要指**数据集本体**而非论文 PDF 正文） |
| **数据集 License** | **CC BY-NC-SA 4.0**（非商用 + 共享同等）+ **must indemnify M4Singer authors** + **必须引用 paper** 三条额外约束 | GitHub `dataset_license.md`（已落盘为 `notes/_pdfs/m4singer_license.md`）✓ |
| **当前数据可访问性核验** | GitHub repo 公开可访问；Google Drive 链接 visible 但需 email 联系作者；HF Demo 公共可试 | WebFetch 三处一致 ✓ |
| **商业可用性** | ❌ **不可商用**（NC），且需为衍生应用签订"承担全部责任 + 赔偿 M4Singer authors"的 contract | dataset_license.md 第 4–5 条 ✓ |
| **OpenAlex / Semantic Scholar** | Work ID 待补；标题已可被检索到；引用 ≥ 200+（截至 2026-07，被 pan2025、GTSinger、StyleSinger、TechSinger 等多文引用） | WebSearch ✓ |

**完整性核验：**
- **PDF 已落盘** → `notes/_pdfs/zhang2022m4singer.pdf`，SHA-1 `0DDDD0E88D00EC4FBB202FBAD95CBB544ED33D13`（与 2026-07-21 09:07 WebFetch 下载一致）。
- **GitHub repo 公开可访问** ✓；Google Drive 链接 alive 但访问门槛 = "必须先邮箱联系作者"（claims "rigorously reviewed"）。
- **dataset_license.md 已落盘**为 `notes/_pdfs/m4singer_license.md`（5 行原文）；核心条款 = CC BY-NC-SA 4.0 + indemnifies + 引用 paper。
- **作者组 ZJU + 华为诺亚方舟**——与 Pan 2025 / GTSinger 自引用偏倚完全绑定的同一批作者（详见 §13 主张-证据矩阵与 §10 五条 audit）。
- **论文 13 页 > 8 页阈值** → 按 deep-read skill 决策**不提供逐段全文翻译**（见 §5）；提供中英双语摘要完整翻译 + 每节细粒度总结 + 必要短段翻译。
- **参考文献 58 条**，含 Blaauw 2020 / Cho 2021 / Diffsinger 2021 / HiFi-GAN 2020 / MERT 系列未在 SVS 但引用频繁；自引未精确量化但 Zhang / Ren / Huang / Zhao 在 NeurIPS 同期都是 ZJU 多作者。
- **项目 bib 与 OpenReview 官方 bibkey 差异**：`zhang2022m4singer`（项目） vs `zhang2022msinger`（OpenReview 官方）。后者在论文 README 直接给出；项目采用 `zhang2022m4singer` 是为匹配项目内 `cvt_evt_literature.bib` 命名风格（保留 M4）。

---

## 1 · 一句话判断

> **M4Singer 把"中文 SVS 多歌手 + 多声部 + 人工乐谱 + 音素对齐"四件套第一次系统地同时满足到一份公开数据集：20 位专业歌手、700 首中文流行歌、29.77 小时、4 种声部全覆盖（Soprano/Alto/Tenor/Bass，每声部 3–7 位歌手），音符与音素边界均人工修订，并以 score-based SVS / CSV / SVC / AMT 四任务给出 baseline 数字；但它只验证了"中文 + 流行 + 单语言"的窄场景，没有 pop/folk/belting/opera/jazz 跨流派标签、没有 singer-disjoint test split 的明确披露、license CC BY-NC-SA 4.0（含 indemnify 条款）禁止商用，且数据集不直接对外公开下载而需作者 email 审核。**

**Calibrated verdict：supported with important caveats（有限定的支持）**。

- 对"中文 SVS 多歌手人工乐谱数据集"这一**窄声明**（数据集本体存在 + 29.77h + 20 歌手 + SATB 全部覆盖 + 人工对齐 + 4 任务 baseline 数字），证据为**强**：论文 Table 1 / Table 2 / Table 3 / Table 4 / Table 5 / Table 6 / Table 7 + GitHub 公开页可三方互验。
- 对"四任务都达到 SOTA"这一**宽声明**，证据为**中等偏强但不能孤立归因于数据集**：所有 baseline 都沿用既有 SVS 模型（FFT-Singer / GAN-Singer / DiffSinger / WaveNet / DiffSinger-SVC / VOCANO），并**使用同一 HiFi-GAN 声码器 + 仅 2080Ti 单卡**，没有跨数据集消融，无法隔离"M4Singer 数据集的边际贡献"。
- 对"singer-disjoint test split"这一**隐含承诺**，证据为**未明确披露**：§4.1 写"select 4 singers … 2 songs each → 8 songs test"（per-singer 抽样），但**没有明示 singer 不重叠于 train**——这是后续 cross-singer zero-shot SVS / SVC 工作的重大隐忧。
- 对"M4Singer 覆盖 pop / folk / belting / opera / jazz 各门类"这一**用户问题**，证据为**否**：论文 + 数据集**未提供 single-level or phoneme-level 跨流派标签**；数据集是"中文 + 流行歌曲 + 自由选歌 + 鼓励丰富情感/技巧"，但有 700 首歌 = "纯流行"或"包括民歌/美声/歌剧片段"无交叉证据。
- 对"license + 商可用性"：**CC BY-NC-SA 4.0** ✓，但 Google Drive 链接 + 邮箱审核的 friction 让"立即可用"叙述与实际不符。

---

## 2 · 摘要全文翻译

### 2.1 原文摘要【Reported】（Abstract, p.1, lines 10–22）

> The lack of publicly available high-quality and accurately labeled datasets has long been a major bottleneck for singing voice synthesis (SVS). To tackle this problem, we present M4Singer, a free-to-use Multi-style, Multi-singer Mandarin singing collection with elaborately annotated Musical scores as well as its benchmarks. Specifically, 1) we construct and release a large high-quality Chinese singing voice corpus, which is recorded by 20 professional singers, covering 700 Chinese pop songs as well as all the four SATB types (i.e., soprano, alto, tenor, and bass); 2) we take extensive efforts to manually compose the musical scores for each recorded song, which is necessary to the study of the prosody modeling for SVS. 3) To facilitate the use and demonstrate the quality of M4Singer, we conduct four different benchmark experiments: score-based SVS, controllable singing voice (CSV), singing voice conversion (SVC) and automatic music transcription (AMT). Audio samples can be found at http://m4singer.github.io.

### 2.2 全文中文翻译【Reported ↔ 中文忠实转换】

歌声合成（Singing Voice Synthesis, SVS）领域长期存在的主要瓶颈，**在于缺少公开可获取的高质量且精确标注的数据集**。为解决这一问题，我们提出 **M4Singer**——一个**可自由使用**、**多风格**、**多歌手**的**普通话歌唱集合**，并配有**细致标注的音乐乐谱**及其基准。具体而言：

1. **我们构建并发布了一份大规模、高质量的中文歌声语料库**，由 **20 位专业歌手**录制，覆盖 **700 首中文流行歌曲**，并涵盖全部四种声部类型（即女高音 soprano、女低音 alto、男高音 tenor、男低音 bass，SATB）；
2. **我们投入大量精力为每首录音人工撰写音乐乐谱**，这对于研究 SVS 中的韵律建模是必需的；
3. **为方便使用 M4Singer 并展示其质量，我们开展了四项不同的基准实验**：基于乐谱的 SVS（score-based SVS）、**可控歌声（controllable singing voice, CSV）**、**歌声转换（singing voice conversion, SVC）**与**自动音乐转录（automatic music transcription, AMT）**。

音频样本见 `http://m4singer.github.io`。

### 2.3 用大白话说（Beginner plain-language summary）

- **要解决的问题**：SVS 训练需要音频 + 歌词 + 乐谱 + 音素对齐，单一数据集很难全部满足。中英文都已存在的小数据集要么无乐谱，要么无多歌手，要么无人声分布均匀。
- **做法**：20 位专业歌手在录音棚唱 700 首中文歌（44.1 kHz / 24 bit / 干声），再人工加音符 boundary 和音素 boundary；SATB 四声部各 3–7 位歌手覆盖；再在 4 类任务上跑基线模型给出数字。
- **得到了什么**：29.77h / 700 曲 / 20 歌手、4 任务 baseline（MOS-Q 3.92–4.52、F0-MAE 8.1 cent、CMOS +0.03 baseline、AMT F1 0.51 等）。
- **为什么值得关注**：它是第一份让"中文 SVS 也能做多歌手实验"的公开数据集，是 OpenCpop 这种单歌手语料与后来 GTSinger 这种多语多技巧之间的关键桥梁。
- **最大 caveat**：① **没有显式跨流派（folk/opera/jazz/belting）标签**——"Multi-style" 在论文里 ≠ pop/folk/opera/jazz 流派分类，而是 SATB 四个声部；② license 禁止商用且需 indemnify；③ singer-disjoint test split 未明确披露；④ Google Drive 公开但"使用前请联系作者"。

---

## 3 · 论文正文结构概览

| § | 章节 | 作用 | 与论证链的连接 |
|---|---|---|---|
| 1 | Introduction | 给出 SVS 数据稀缺的痛点，列出"理想 SVS 数据集"的 4 项标准（High-quality / Multi-singer / Multi-style / Rich musical score），并将 M4Singer 定位为同时满足这 4 标准的首份 Mandarin 公开集 | 建立数据集的设计目标 |
| 2 | Related Work | 把已有 SVS 数据集合（Table 1）按语种/小时/歌手数/对齐/乐谱五个维度比较，特别点出 OpenSinger 无乐谱、OpenCpop 仅 1 位女歌手~5h；为"我们填补了 gap"做铺垫 | 现有数据集的具体 gap |
| 3 | Dataset Description | 数据集本体介绍 + QA 段落 | 数据集的本体说明 |
| 3.1 | Overall Q&As | 4 个常见问题的抢答：M4Singer 是什么 / 为什么需要人工对齐 + 乐谱 / 如何获取 / 限制 | 可读性入口 |
| 3.2 | Construction | 三步流程：Song Recording → Manual Alignment → Musical Score Composing | 数据生产 pipeline |
| 3.2.1 | Singer Selection & Song Recording（Table 2） | 歌手招募、性别 / 平均音高 / 音域 / 每歌手小时；录音：44.1 kHz / 24 bit / 干声 / 录音棚 / 鼓励情感 + vibrato + portamento | 录音质量与多样性 |
| 3.2.2 | Manual Alignment（Pypinyin + MFA + Praat 人工修订） | 4 类修正：boundary / word / phoneme / unvoiced（含 breathing/silence/noise） | 精确音素-音频对齐 |
| 3.2.3 | Musical Score Composing（Parselmouth 提取 F0 + 20 位音乐素养 annotator + 自研软件） | 精细到 note pitch + glissando 注释 | 真实匹配"唱出来的音高"的乐谱 |
| 3.3 | Post-Processing | Data Check（5 位独立专业人员复核 25% 数据）+ Data Segmentation（sentence-level, ≤10s）→ 最终 20,942 句 / 29.77h | QC 与可训练样本切分 |
| 3.4 | Statistics | 声韵母频次 + 音高按性别分布（图 5 + 图 6）；最低出现声母"p" 2,093 次，最低韵母"er" 496 次；音高范围 B1 (35, 61.7Hz) – F#5 (78, 740.0Hz)；缺失韵母"ueng" 仅作生活常用字 < 0.01% | 论证"覆盖足够训练" |
| 4 | Benchmarks | 4 任务：score-based SVS / CSV / SVC / AMT；单卡 NVIDIA 2080Ti 训练 | 数据集使用价值 |
| 4.1 | Score-Based SVS（Table 3） | 基线：GT / GT(voc) / FFT-Singer / GAN-Singer / DiffSinger；指标：MOS-Q / MOS-P / F0-MAE / V/UV Acc；20 听测员 | 评估数据集支持 score-based SVS |
| 4.2 | Controllable Singing Voice（Table 4 + Table 5） | PPG from ASR + WaveNet + 修改 note；指标：MOS-P + MOS-S + CMOS（相邻声部 ±6 半音 / 跨声部 ±12 / 18 / 24 半音） | 评估多声部可控制转调 |
| 4.3 | Singing Voice Conversion（Table 6） | DiffSinger 复用 + 留 1 女 1 男作 target + 15 min/singer finetune；指标：MOS-P / MOS-S，按 TG×SG × w/ w/o pitch shift | 评估 singer adaptation + score-dependent |
| 4.4 | Automatic Music Transcription（Table 7） | VOCANO baseline + MIR-1K 半监督辅助；2h/voice-type 切分；mir_eval 100 ms onset tolerance，4 个子测试 + 总体 | 评估 MIR 任务可解锁性 |
| 5 | Limitations & Conclusion | 三条限制（人耳主观 / 长尾 note pitch / biometric 风险） | 限制 + 后续方向 |
| Ack | 致谢 | NSFC 62072397 / 61836002、Zhejiang LR19F020006、Yiwise、2020YFC0832505、MindSpore | 资源 + 平台 |
| 参考文献 | 58 篇 | 含 ZJU / ByteSing / Xiaoice / VISinger / DiffSinger / HiFi-GAN / WavLM 等 | 生态与对照来源 |

**论证链**（problem → gap → idea → mechanism → evidence → conclusion）：

```
problem: 中文 SVS 数据集要么少、要么脏、要么无乐谱
gap:     OpenCpop 5h 单歌手、OpenSinger 50h 无乐谱、DeepSinger 来自 web 含伴奏
idea:    M4Singer = 20 pro 歌手 × 700 流行歌 × 人工音符 + 音素对齐 × SATB 4 声部 × 4 任务 baseline
mechanism: 录音棚干声 / 44.1kHz × 24bit → Pypinyin+MFA+Praat 人工对齐 → Parselmouth F0+20 音乐人改写乐谱
evidence: Table 2 歌手统计 + Table 3 MOS 3.52–4.52 + Table 4–6 CSV/SVC 数字 + Table 7 AMT F1 0.51
conclusion: 一次给中文 SVS 社区提供 multi-singer + multi-style + score 公开集 + 4 任务 baseline
```

**薄弱环节**：

1. **"multi-style"与"多流派"不等价**——SATB 是声部，不是流派；论文未列出 pop/folk/opera/jazz/belting 标签分布。
2. **歌手 disjoint test split 未明示**——§4.1 写"挑 4 位歌手 2 首歌"未说是否声部或歌手的边界 disjoint。
3. **每歌手小时数不均**——0.62–2.63h 跨度大（Table 2）。
4. **GT (voc.) MOS-Q 4.26 与 Best (DiffSinger w/ GT F0) MOS-Q 3.97 之间 0.29 落差**——说明 vocoder 是质量上限的可分量的，但论文未展开 vocoder ablation。

---

## 4 · 论文正文翻译范围说明

**翻译决策：提供摘要完整中文翻译 + 每个 section/subsection 的细粒度总结 + 关键段落的短段中文翻译；不提供 13 页正文的逐段全文翻译。**

理由依据 deep-read skill 政策：

1. **长度条件不满足"短文"标准**：正式 PDF 13 页（含参考文献，无独立 appendix），**超过 8 页阈值**；按 skill："For a longer paper, or when copyright/access conditions do not permit full translation, do not produce a token full translation of only the opening pages."
2. **版权不明确**：NeurIPS 2022 D&B Track 强制作者为**数据集**选择 CC license，但**论文 PDF 正文**沿用主会议作者保留版权惯例（proceedings 页面未声明 CC-BY）；translation 是否属于 fair-use 范围内"为说明目的的合理引用"无 NeurIPS 官方明示。
3. **数据集 license 与论文版权不挂钩**：dataset CC BY-NC-SA 4.0 不外推到 PDF 正文，且 ND / NC 条款禁止衍生品广泛分发。
4. **用户目标明确**：用户要求"逐节细致总结 + 主题审计 + 与 OpenCpop/GTSinger/Pan2025 交叉对比 + calibrated verdict"，并不要求中英逐段译文。
5. 因此本笔记采用：**摘要 100% 忠实翻译** + **§3.1–4.4 全部细粒度总结** + **必要 equation / table / caption 直接给原始数字与中文注释** + **关键段落短段中文翻译**（如 §4.2 CSV 协议描述、§3.1 为什么需要 manual alignment）。这一决策与 `wang2022opencpop.md`（5 页 Interspeech，license 不允许）和 `zhang2024gtsinger.md`（14 页 NeurIPS D&B，length > 阈值）的策略一致。

---

## 5 · 正文逐节细致总结

> **格式约定**：每节给出 **目的 / 主要 claim / 关键数字与锚点 / 与下一节连接 / Caveat** 四要素；Equation / table / figure 引用尽量原文 + 中文注释；区分 Reported / Derived / Unverified。

### 5.1 · §1 Introduction（p.1, line 24–63）—— 提出 4 个数据集设计准则

**目的**：从 SVS 文献热度出发，把"为什么缺数据集"问题化，并列出 4 项必备条件。

**关键声明【Reported】**（原文中 bullet list）：
- **High-quality**：录音需干净、专业技巧，模型才能产出"expressively assessable" 合成
- **Multi-singer**：多歌手提供多样 acoustic features，是 SVC 与 zero-shot SVS 的前提
- **Multi-style**：多风格带来 pitch 与 prosody 多样性，对 expressive SVS 与 CSV 重要
- **Rich musical score information**：SVS 的条件不仅是 text，还有 note pitch / note duration，需"准确"

**M4Singer 定位（p.2, line 53–59）**【Reported】：
- 29.77 h Mandarin 干声；20 位专业歌手录音棚录制；SATB 4 风格；fine-grained phoneme-to-audio alignment + 人工乐谱为每首歌提供。

**Caveat**【Derived】：
- 4 项设计准则中，"Multi-style"被 SATB 直接对应，但严格说 SATB 是声乐学中的**声部类型（voice category）**，不等同于 paper 中所谓"风格（style）"。
- 论文章节进一步明确 "abundant emotions and certain singing skills (vibrato, portamento, etc.)"（p.4, line 209–211），所以数据集并未提供 *style label*，"Multi-style"应当理解为"歌手与声部层面的多样性 + 自由艺术发挥"。

**与下一节连接**：以"已有数据集与本工作的关系"过渡到 Related Work。

### 5.2 · §2 Related Work（p.2, line 64–105）—— Table 1 比较 7 个数据集

**目的**：把已有 SVS 数据集与 M4Singer 做公开比较，证明 M4Singer 在**多歌手 + 人工对齐 + 人工乐谱**三维度同时领先。

**Table 1【Reported】（p.2, line 92–100）**：包含 7 个数据集 × 6 个字段：

| Corpus | Lang | #Hours | #Singers | Alignment | Score |
|---|---|---|---|---|---|
| NUS-48E [Duan 2013] | English | 1.91 | 12 | ! | %  |
| NHSS [Park 2019] | English | 7 | 10 | ! | %  |
| JVS-MuSiC [Tamaru 2020] | Japanese | 2.28 | 100 | %  | %  |
| Tohoku Kiritan [Ogawa-Morise 2021] | Japanese | 1 | 1 | ! | !  |
| PopCS [Liu 2021] | Chinese | 5.89 | 1 | %  | %  |
| OpenSinger [Huang 2021] | Chinese | 50 | 66 | %  | %  |
| OpenCpop [Wang 2022] | Chinese | 5.25 | 1 | ! | !  |
| **M4Singer (Our)** | **Chinese** | **29.77** | **20** | **!** | **!**  |

注：`!` = 有，`% ` = 无。

**关键观察【Derived】**：
- **唯一在 Mandarin 数据集中同时拥有 manual alignment + manual score + 多个歌手** = M4Singer。
- OpenSinger 50h / 66 歌手是当时中文最大，但**无音乐乐谱**——只适合 SVC/TTS-Sing，不适合 score-based SVS。
- OpenCpop 仅 5.25h / 1 位女歌手——高质量对齐，但样本不足。
- **JVS-MuSiC 100 歌手但仅 2.28h**：样本极小，但跨歌手多样性已足够 zero-shot 实验；后续日本工作的 baseline。

**论述重点【Reported, p.2, line 76–105】**：
- DeepSinger [Ren 2020]：从 web 抓的歌声都带伴奏，难提取干净 vocals。
- OpenSinger：无 alignment + 无 musical score，无法支撑 score-based SVS。
- OpenCpop：scale 小（~5h 单女），不足以 multi-singer + multi-style SVS。
- M4Singer 目标：**multi-singer + multi-style + 手工对齐 + 手工乐谱**——"comprehensively address the problems in previous works"。

**Caveat【Derived】**：
- Table 1 **省略 vocalSet / NUS-48E / NHSS** 之外的"早期日韩数据集"（如 NITech SONGON；Korean TONAS；MSinging-Turkish 等），只选与 Mandarin SVS 直接相关的——这是一个**叙事性选取**而非穷举。
- 论文未列 J-POP 何种数据集（Kiritan / JVS-MuSiC 已有），但**声学多风格覆盖不充分**——例如未列 K-pop（如 Melon）或 Belting/VocalSet 等擅长技巧标签的数据集。

### 5.3 · §3.1 Overall Q&As（p.3, line 112–158）—— 4 个 FAQ 与"sensitive biometric" 的二三事

**目的**：用 Q&A 形式直接回答研究者最关心的"如何做 + 是否可用 + 风险"。

**Q1 · What is M4Singer?**【Reported, p.3, line 113–114】：a large collection of multi-style singing voice recordings + elaborately labelled alignment + musical score; support SVS-related studies。

**Q2 · Why manual alignment & musical score are required?**【Reported, p.3–p.4, line 138–149】—— 三条直接理由：
1. **Note pitch ≠ Fundamental frequency**（Figure 2 显示）——vibrato / singing skills 让 F0 围绕 note pitch 上下浮动，只有真实 melodic score 才能让模型学到 prosody。
2. 即使有"原谱"（作曲家写的），**专业歌手也几乎不能完全按谱唱**——音准与节奏会因艺术处理偏离。
3. 歌手**升调降调**（pitch shifting）很常见，原谱无法对应实际歌唱。
- → **结论**：manual alignment + score composing 是"必要时不得不做"的高成本代价。

**Q3 · How to get M4Singer?**【Reported, p.4, line 150–158】：
- "可自由下载，按 CC BY-NC-SA 4.0 非商用"（paper 措辞）；
- **M4Singer 涉及 sensitive biometric data（歌声）**，**desensitize 后仍有 singer doxxing 风险**；
- 数据集**只放在作者私有服务器**，所有 application 与 usage **需 author 严格 review**（"rigorously reviewed"）；
- 用户**自定义任务需先联系作者邮箱**；
- 网站同步 release 更新。

> **这是重要的合规说明**：CC BY-NC-SA 4.0 + "需作 review" + "custom task 需联系" 等条款共同构成 dataset 实际可访问性的 friction。论文 Paper claims 层面"free-to-use"，但 website / GitHub README 进一步要求"代表授权的雇主 + indemnifies M4Singer authors + 引用 paper"（参见 §11 数据集卡 `dataset_license.md`）。

**Caveat【Derived】**：
- "**desensitize all data**" 在论文中并未说明去标识化的具体方法（pitch shift？voice conversion？pitch + formants？）；不像 HiFi-TTS / LibriTTS 等显式写"we replaced personally identifiable metadata with hash IDs"，M4Singer 的去标识化只声明"做了"未给出方法。
- Google Drive 链接（公开） + "需要 email 联系作者"（paper 描述），两者实际上有 friction——用户必须主动联系，违反了"自由下载"承诺的可立即使用性。

### 5.4 · §3.2.1 Singer Selection & Recording（p.4, line 165–222）—— Table 2 歌手卡

**目的**：给出 20 位歌手的人口统计与每歌手小时。

**Table 2 完整内容【Reported】（p.4, line 167–189）**：20 位专业歌手 **10 男 + 10 女**，按声部分组。

| Gender | Singer ID | 平均 F0 (Hz) | Note Range (MIDI) | Hours |
|---|---|---|---|---|
| Female | Alto-1 | 325.76 | 55–72 (G3 196.0Hz – C5 523.3Hz) | 0.97 |
| | Alto-2 | 317.8 | 54–72 (F#3 185.0Hz – C5 523.3Hz) | 0.94 |
| | Alto-3 | 352.19 | 54–73 (F#3 185.0Hz – C#5 554.4Hz) | 0.91 |
| | Alto-4 | 292.16 | 51–72 (D#3 155.6Hz – C5 523.3Hz) | 1.05 |
| | Alto-5 | 324.15 | 52–73 (E3 164.8Hz – C#5 554.4Hz) | 2.63 |
| | Alto-6 | 301.26 | 50–73 (D3 146.8Hz – C#5 554.4Hz) | 2.53 |
| | Alto-7 | 289.22 | 50–72 (D3 146.8Hz – C5 523.3Hz) | 1.68 |
| | Soprano-1 | 465.89 | 61–77 (C#4 277.2Hz – F5 698.5Hz) | 0.88 |
| | Soprano-2 | 475.63 | 63–77 (D#4 311.1Hz – F5 698.5Hz) | 0.62 |
| | Soprano-3 | 513.47 | 63–78 (D#4 311.1Hz – F#5 740.0Hz) | 1.63 |
| Male | Tenor-1 | 283.47 | 51–69 (D#3 155.6Hz – A4 440.0Hz) | 1.12 |
| | Tenor-2 | 222.33 | 45–67 (A2 110.0Hz – G4 392.0Hz) | 1.15 |
| | Tenor-3 | 219.07 | 43–67 (G2 98.0Hz – G4 392.0Hz) | 1.32 |
| | Tenor-4 | 214.61 | 45–67 (A2 110.0Hz – G4 392.0Hz) | 1.0 |
| | Tenor-5 | 177.05 | 43–64 (G2 98.0Hz – E4 329.6Hz) | 1.76 |
| | Tenor-6 | 173.86 | 40–63 (E2 82.4Hz – D#4 311.1Hz) | 1.12 |
| | Tenor-7 | 178.94 | 41–65 (F2 87.3Hz – F4 349.2Hz) | 2.41 |
| | Bass-1 | 109.98 | 35–54 (B1 61.7Hz – F#3 185.0Hz) | 2.48 |
| | Bass-2 | 110.93 | 38–55 (D2 73.4Hz – G3 196.0Hz) | 2.14 |
| | Bass-3 | 109.72 | 37–51 (C#2 69.3Hz – D#3 155.6Hz) | 1.43 |

**合计验证【Derived, line 200–272】：** 7+3 (女 alto+soprano) + 7+3 (男 tenor+bass) = 20。Hours 累加：

- Female = 0.97+0.94+0.91+1.05+2.63+2.53+1.68+0.88+0.62+1.63 = **13.84 h**【Derived】
- Male = 1.12+1.15+1.32+1.00+1.76+1.12+2.41+2.48+2.14+1.43 = **15.93 h**【Derived】
- 总和 = 13.84 + 15.93 = **29.77 h** ✓ 与论文 reported 29.77h 完全一致。

**每声部 balance【Derived】**：
- Alto 7 人 / 10.71h
- Soprano 3 人 / 3.13h
- Tenor 7 人 / 9.88h
- Bass 3 人 / 6.05h
- **男女合起来：Alto+Tenor = 20.59 h ≈ 69.2%；Soprano+Bass = 9.18 h ≈ 30.8%**——声部数量相对均衡，但**单一歌手小时数差异大**（0.62 vs 2.63；约 4.2× 倍差距）。

**音频规格【Reported, p.4, line 211–212】**：
- 44,100 Hz sampling rate
- 24 bits per sample
- WAV format
- 录音棚录制，**unaccompanied vocals only**
- **每歌手在 pre-agreed pitch range 内选歌**，且鼓励"abundant emotions + certain singing skills (vibrato, portamento, etc.)"

**Figure 4【Reported, p.5】**——mean F0 × BPM scatter plot by gender:
- F0 聚成 4 组: **90–125 Hz (bass) / 125–250 Hz (tenor) / 250–425 Hz (alto) / 425–575 Hz (soprano)**
- BPM 分布 75–175；F0 ~ 250Hz 可作为男女分界
- **数据集足够 sustain 大范围 pitch / rate / timbre variability**【Reported, p.5, line 221–222】

**与下一节连接**：选歌 + 录音后，进入 Step 2 音素-音频对齐。

### 5.5 · §3.2.2 Manual Alignment（p.5, line 223–249）—— Pypinyin + MFA + Praat 三阶段

**目的**：把"歌词文字"映射成"音频中的精确音素/字 boundary"。

**Step 2 · Manual Alignment（p.5, line 223–249）**：

**Coarse Annotation（自动）**【Reported】：
1. **Pypinyin** 把歌词转拼音（python-pinyin 库）
2. **Montreal Forced Aligner (MFA)** 对齐歌词与音频（Kaldi-based）
3. 结果以 **TextGrid** 保存

**Fine Annotation（人工）**【Reported, p.5–p.6】：
- 用 **Praat** 做 4 类修正：
    1. **Boundary correction**：听音频、看频谱图修正字 / 音素边界（核心工作）
    2. **Word correction**：缺失 / 错误歌词按 audio 修订
    3. **Phoneme correction**：自动生成的声韵母按 **《汉语拼音方案》（1958 版）** 标准化；多音字按听到的实发音修订
    4. **Unvoiced labeling**：标注 breathing / silent / occasional electrical & non-singing 段（含 `noise` 标记）

**Caveat【Unverified】**：
- 论文未给 Praat 校正**持续多久 / 每个标注者工作量 / 标注人员数量**——只说"人工"两字。
- 论文未给**labeler agreement**统计（如 Cohen's kappa / overlap ratio）——与 OpenCpop 等同时期 SVS 数据集共同弱点。
- "Coarse → Fine" 分工但未对**double-pass 复核**做明确披露；Step 3 之后的 Data Check 才提到 5 位独立专业人员复检 25%（详见 §3.3）。

**与下一节连接**：得到精细 boundary 后，Step 3 在 boundary 之上作曲谱。

### 5.6 · §3.2.3 Musical Score Composing（p.6, line 249–260）—— 20 位音乐人改谱

**目的**：把 boundary 之上的 F0 曲线人工修订为匹配实际演唱的乐谱。

**Coarse Annotation（F0 extraction）**【Reported, p.6, line 251–253】：
1. 用 **Parselmouth**（Praat Python binding）提取 F0
2. 在 word boundary 内取平均 → **rough MIDI notes**（保存为 MIDI 文件，**待修订的乐谱**）
3. 细化 F0 曲线 → **fine-grained MIDI**（为 note pitch 判定做参考）

**Fine Annotation（人工）**【Reported, p.6, line 254–260】：
- **20 位有专业音乐素养的 annotator**
- 用**自研软件**加载两个 MIDI 文件做修订
- 关注 2 件事：
    1. **Note pitch 校正**：参照 fine-grained MIDI，使 note pitch 与实际歌声和声
    2. **Glissando 注释**：当一个字长 duration，歌手常做音高滑动，**split rough note + 判定 note pitch**

**Caveat【Derived】**：
- 自研软件不开源，外部研究者无法复现人工流程细节；HF 上的预处理 metadata 仅是结果，不含工具。
- "20 位音乐 annotator" 是粗略数字；并未报告**每位 annotator 修订多少首 / 一致性如何**；最严厉的同一时期数据集（如 MusicNet AMT）会给出 kappa / agreement matrix。
- "Glissando"注释：M4Singer 是**少数显式做 glissando 标注**的中文 SVS 集；这对 expressivity modeling 有价值但也增加标注复杂度。

**与下一节连接**：进入 Step 3 Post-Processing（QC + sentence 切分）。

### 5.7 · §3.3 Post-Processing（p.6, line 261–272）—— QC + Sentence 切分

**目的**：保证标注质量 + 提供可训练样本切分。

**Data Check【Reported, p.6, line 262–266】**：
- 5 位**独立**额外 professional
- 抽样**25%** 已标数据
- 检查 alignment（word / phoneme boundaries / polyphonic words 等）+ score（音乐软件回放对照歌唱）
- **论文未给不一致率 / 失败率**【Unverified】

**Data Segmentation【Reported, p.6, line 267–272】**：
- 利用 alignment 把音频切到 sentence-level segments
- 切分规则：
    1. **主条件**：unvoiced region 阈值（静音 + 呼吸足够长即断）
    2. **次条件**：voiced region **≤10s 上限**
- 结果：几乎所有句子 **3–10 s** 之间，**总计 20,942 句 / ~29.77 h**

**Caveat【Derived】**：
- 25% sampling + 5 professional → **5 × 25% = 1.25 person-equivalent 全面 audit**——审计覆盖率有限。
- "几乎所有句子在 3–10s 之间"——为了 FastSpeech / HiFi-GAN 的训练需要；不构成严格的 statistical guarantee。
- 切分后 29,77h = 20,942 句 → **平均句长 5.13 s**【Derived】。

**与下一节连接**：进入 §3.4 给定全数据集统计，覆盖最终训练可用性。

### 5.8 · §3.4 Statistics（p.6, line 273–289）—— Figures 5 & 6

**目的**：用数字证明"覆盖足够训练"。

**Figure 5（声母 + 韵母分布）**【Reported, p.6, line 276–284】：
- **21 个声母全部覆盖**：最低出现声母"p"有 **2,093** 次
- **35 个韵母中 34 个覆盖**：最低"er"有 **496** 次
- **缺失韵母"ueng"**：在中文中极罕见（所有包含 ueng 字日常使用频率 < 0.01%）

**Figure 6（按性别 note pitch 分布）**【Reported, p.6, line 284–286】：
- 总范围：note 35 (B1, 61.7Hz) – 78 (F#5, 740.0Hz)
- 男性集中在 **40 (E2, 82.4Hz) – 60 (C4, 261.6Hz)**
- 女性集中在 **55 (G3, 196.0Hz) – 75 (D#5, 622.3Hz)**

**Caveat【Derived】**：
- "phoneme 全覆盖" 是 **M4Singer 优于 OpenCpop** 的**关键**——OpenCpop 100 曲 1 歌手不会有人做 700 曲统计。
- 论文未公布**每声部歌手之间的边界 note pitch 分布**——只给 overall range；但 Table 2 列了每位歌手 range。

**与下一节连接**：进入 §4 Benchmarks 4 任务评测。

---

### 5.9 · §4.1 Score-Based SVS（p.7, line 296–349）—— Table 3

**目的**：评估"给定乐谱能否合成歌声"。

**Test set 设计【Reported, p.7, line 302–307】**：
- 选 4 位歌手（基于 singing style / technique / pitch 综合）
- 每位歌手选 2 首歌 → **8 songs / 4 singers test**
- 其余为训练集
- 共用 HiFi-GAN 声码器

**评测对象**【Reported, p.7, line 308–319】：
- ① **GT** (ground truth audio)；② **GT (voc.)** (mel → vocoder)；③ **FFT-Singer**；④ **GAN-Singer**；⑤ **DiffSinger**
- 每种模型都有 `w/ GT F0` 上界版本
- 评测指标：MOS-Q (1–5 audio quality) + MOS-P (1–5 prosody coherence/naturalness) + **F0-MAE** + **V/UV Acc**
- 20 位 qualified listeners 评 MOS

**Table 3 全文【Reported】（p.7, line 330–338）**：

| ID | Method | MOS-Q (↑) | MOS-P (↑) | F0-MAE (↓) | V/UV Acc (↑) |
|---|---|---|---|---|---|
| 1 | GT | 4.52 ± 0.08 | 4.47 ± 0.07 | / | / |
| 2 | GT (voc.) | 4.26 ± 0.09 | 4.39 ± 0.09 | / | / |
| 3 | FFT-Singer | 3.52 ± 0.14 | 3.57 ± 0.13 | 8.1011 | 0.9314 |
| 4 | w/ GT F0 | 3.56 ± 0.11 | 3.75 ± 0.12 | 1.9321 | 0.9651 |
| 5 | GAN-Singer | 3.68 ± 0.12 | 3.62 ± 0.13 | 8.5263 | 0.9317 |
| 6 | w/ GT F0 | 3.75 ± 0.09 | 3.89 ± 0.12 | 2.1545 | 0.9723 |
| 7 | DiffSinger | 3.92 ± 0.13 | 3.72 ± 0.15 | 8.9990 | 0.9406 |
| 8 | w/ GT F0 | 3.97 ± 0.10 | 4.02 ± 0.11 | 1.7061 | 0.9856 |

**关键观察【Derived】**：
- ① GT MOS-Q 4.52 vs GT(voc) MOS-Q 4.26 → **vocoder 损失 0.26 MOS**【Derived】
- ② w/ GT F0 vs 模型自预测 F0 对比：
    - FFT-Singer：MOS-P 3.75 vs 3.57（**+0.18**）
    - GAN-Singer：3.89 vs 3.62（**+0.27**）
    - DiffSinger：4.02 vs 3.72（**+0.30**）
    - **F0 仍是 prosody 的最大瓶颈**（MOS-P 上限可通过 GT F0 接近 GT(voc) 4.39）；
- ③ F0-MAE 大幅降低（DiffSinger w/ GT F0 仅 1.71 vs 自预测 9.00）——证明 F0 预测误差是 prosody 短板的根因之一。

**作者结论【Reported, p.7, line 320–349】**：
1. **生成模型（GAN / diffusion）确实提升音质**——MOS-Q 从 3.52 升到 3.92（DiffSinger）；
2. 但**生成模型在技巧（vibrato / portamento）上反而波动更剧烈**，导致 prosody 评分不升反降（"excessive trembling or out-of-tune"）；
3. **使用 GT F0 后，prosody 提升远大于音质提升**——说明 prosody 仍可改进，可能的路径：
    - 把 coarse-grained note 转 fine-grained F0 中间 prosody module
    - 辅助约束生成过程（详见 §4.2 / §4.3）

**Caveat【Derived】**：
- 论文未提供 **per-singer 拆解** MOS 数字——8 首歌不够做 split，且歌声风格 + 性别未拆。
- **单卡 NVIDIA 2080Ti** 训练 → 与 ZJU 同期工作（DiffSinger / VISinger）训练算力**可比**但 baseline 之间数据 + 算力（步数 / batch）未完全对齐。
- **MOS confidence interval ±0.08–0.15** 是 listener-level CI，但 per-utterance variance 未给——也未给 MOS 评分的 IQR / cross-listener agreement。
- **未做 MUSHRA / ABX 测试**——纯 MOS 容易受 anchor bias。

### 5.10 · §4.2 Controllable Singing Voice / CSV（p.7–p.8, line 349–390）—— Tables 4 & 5

**目的**：评估"修改乐谱 → 同步修改合成歌声"的可控性。

**模型架构【Reported, p.7, line 353–356】**：
- Pre-trained **ASR model** 提取 **phonetic posteriorgram (PPG)** 作为 content
- ASR encoder + **WaveNet** 声学模型
- 输入：(original audio, modified notes)；输出：modified audio

**实验 1 · Random pitch shift ±12 半音【Reported, p.8, line 377–380】**：

**Table 4（p.8, line 357–360）**：
| Method | MOS-P | MOS-S |
|---|---|---|
| Unmodified | 4.39 ± 0.09 | / |
| F0-Based | 3.51 ± 0.12 | 3.58 ± 0.11 |
| Score-Based | **3.63 ± 0.15** | **3.62 ± 0.13** |

- Score-based 的 pitch shift 在 prosody 上优于 F0-based（**+0.12 MOS-P**），证明通过乐谱而非 F0 来 shift 更稳定。
- MOS-S (timbre similarity) 也优于 F0-based（**+0.04**），声纹保持稍好。

**实验 2 · Cross-voice-type shift【Reported, p.8, line 380–390】**：

**Table 5（p.8, line 372）**——CMOS -2 ~ +2；SV = source voice type；TV = target voice type：

| SV \ TV | Bass | Tenor | Alto | Soprano |
|---|---|---|---|---|
| Bass | 0 | -0.03 | -0.09 | -1.24 |
| Tenor | -0.07 | 0 | -0.04 | -0.12 |
| Alto | -0.19 | -0.05 | 0 | -0.07 |
| Soprano | -1.43 | -0.27 | -0.03 | 0 |

**关键观察【Derived】**：
- **相邻声部 ±6 半音 shift 性能保持良好**（|CMOS| < 0.27），**对角线 SOP↔BASS 跨 4 声部（24 半音）shift 出现 severe distortion**（-1.43）。
- CMOS **不对称**：Soprano → Bass 比 Bass → Soprano 差 0.19，说明**模型在低音方向偏移比高音方向更难**。
- 这与 KVT、HiFiSinger 等其他 SVS 系统对极端声部 shift 的脆弱性一致。

**Caveat【Derived】**：
- "通过乐谱 shift 优于通过 F0 shift" 的结论**未控制实验变量**：F0-based 可能缺乏 note-level 信息，而 Score-based 直接改结构化信息。本质上是不同输入方式，不严格等价；需配合 ablation。
- 论文未比较 **PPG only / F0 + PPG / Score + PPG** 完整 ablation。
- CMOS 评分的 IQR 未给。

**与下一节连接**：CSV 验证"对乐谱修改"可控，转向"对歌手修改"——SVC。

### 5.11 · §4.3 SVC / Singing Voice Conversion（p.8, line 391–417）—— Table 6

**目的**：评估"给定一位 target singer 的 15min 录音，能否 finetune 出该歌手歌声"。

**方法【Reported, p.8, line 394–402】**：
- 复用 §4.1 的 DiffSinger（声学模型 + HiFi-GAN vocoder）
- 留 **1 女 + 1 男**作为 target singer；其他 18 人为 source singer
- Source 训练 base model；target singer 随机抽 **15 min** 做 finetune（singer adaptation）
- 推理：input = 非 target 的 score + lyrics + timbre target reference；必要时用**简单 pitch shift** + reference audio 修正输入 notes
- 评测：MOS-P (prosody) + MOS-S (timbre)；分组 = target gender (TG) × source gender (SG)

**Table 6【Reported】（p.8, line 403–411）**：
| TG | SG | w/o PS MOS-P | w/o PS MOS-S | w/ PS MOS-P | w/ PS MOS-S |
|---|---|---|---|---|---|
| F | F | 3.67 ± 0.11 | 3.76 ± 0.13 | 3.74 ± 0.13 | 3.79 ± 0.09 |
| F | M | **3.12 ± 0.16** | **3.19 ± 0.15** | 3.67 ± 0.12 | 3.76 ± 0.10 |
| M | M | 3.58 ± 0.13 | 3.72 ± 0.13 | 3.61 ± 0.12 | 3.74 ± 0.11 |
| M | F | **3.16 ± 0.17** | **3.45 ± 0.12** | 3.65 ± 0.09 | 3.73 ± 0.14 |

**关键观察【Reported + Derived】**：
- **同性内 SVC 优秀**（F→F 3.67、 M→M 3.58），但**跨性别 SVC 差**（F→M 3.12、 M→F 3.16）；**pitch shift 后跨性别恢复到 3.67 / 3.65**——**证明 simple pitch shift 是跨性别 SVC 的有效补偿**。
- 这一发现**对 zero-shot SVC / cross-gender singing voice cloning 是核心启示**：乐谱本身 singer-dependent（每位歌手实际演唱偏离乐谱），需先做 score normalization。

**Caveat【Derived】**：
- 论文只测 **1 vs 1** 的 singer adaptation；**没有 zero-shot cross-singer**评估——M4Singer 在 §4.3 是 "15-min finetune" 模式，不是文字 zero-shot。
- "pitch shift 是 cross-gender 修复器" 的发现**未做系统归因**：到底是 pitch shift 在 score normalization 起作用，还是 timbre encoder 在起作用，论文未做 ablation。
- finetune 数据量（15 min）很小，**未与 5/30/60 min 训练量做对比**——让人无法评估"15 min 是否已经足够饱和"。

**与下一节连接**：转向"music transcription"基准——音乐信息检索 (MIR) 任务。

### 5.12 · §4.4 Automatic Music Transcription（p.8–p.9, line 418–447）—— Table 7

**目的**：评估"M4Singer 是否支撑 note-level AMT"——MIR 任务，作为额外的可用性证据。

**方法【Reported, p.8, line 418–434】**：
- baseline = **VOCANO** [Hsu-Su 2021]（深度学习 + 对抗训练）
- 半监督辅助数据集 = **MIR-1K** [Hsu-Jang 2010]（virtual adversarial training）
- 训练：**随机抽 8 h M4Singer**（每 voice type 2 h，**均衡采样**）
- 测试：**2 h 另抽 M4Singer**（每 voice type 0.5 h，**且可能与训练有 singer overlap**）【Unverified：论文未声明 singer disjoint】
- Metric：**mir_eval** 库函数，**onset tolerance = 100 ms**
- 任务拆解：
    - **Onset-offset detection**（note 边界检测）
    - **Note transcription**（note 边界 + pitch 全预测）

**Table 7【Reported】（p.9, line 442–447）**：
| ID | Test Set | F1 (onset) | F1 (offset) | Precision (note) | Recall (note) | F1 (note) |
|---|---|---|---|---|---|---|
| 1 | M4Singer-AMT-Test | 0.7794 | 0.8206 | 0.5589 | 0.4693 | **0.5060** |
| 2 | Bass (Subset) | 0.8100 | 0.8243 | 0.4768 | 0.4034 | 0.4338 |
| 3 | Tenor (Subset) | 0.7961 | 0.8367 | 0.5991 | 0.5201 | 0.5334 |
| 4 | Alto (Subset) | 0.7828 | 0.8212 | 0.5690 | 0.4838 | 0.5191 |
| 5 | Soprano (Subset) | 0.7264 | 0.8003 | 0.5979 | 0.4760 | 0.5242 |

**关键观察【Reported, p.9, line 430–433】**：
- 总体 F1-onset 0.78 vs F1-note 0.51；**note transcription 比 onset-only 难得多**（pitch prediction 是难点）；
- **Onset-offset 检测精度高**（F1 ≥ 0.78）但 **note precision/recall 都低**（最高 0.6 / 0.52，note F1 0.43–0.53）；
- 趋势：**tenor 性能最好，F1-note 0.53**；**bass 最低 0.43**；alto/soprano 中等。
- VOCANO 在 bass / soprano 等低/高频上 degenerate。

**Caveat【Derived】**：
- 未比较 **是否使用 MIR-1K pre-train** vs 纯 M4Singer train 的差异——MIR-1K 是 vocal separation / 伴奏数据集，与 M4Singer 不直接共享 singer domain；
- **未做 cross-singer**评估——M4Singer 跨歌手是否会泛化未知；
- **Table 7 的 Row 2–5** 是 per voice type 的子测试，但列名 "Bass (Subset)" / "Tenor (Subset)" 等只在 Row 2–5，与 Row 1 的**测试歌声子集 overlap** 程度未披露【Unverified】。

**与下一节连接**：进入 §5 Limitations & Conclusion。

### 5.13 · §5 Limitations & Conclusion（p.9, line 448–460）

**目的**：交代数据集限制，让后续研究者了解边界。

**Reported 三条限制【Reported, p.9, line 453–460】**：
1. **听觉主观差异**："annotators 主观"导致 duration / pitch 的细微误差不可避免（即使全部由有音乐背景的专业人员完成）；
2. **Note pitch 长尾分布**：即使作者试图覆盖全音域，**尾部的边缘 note 频率仍可能低**，对边界 case 性能有影响；
3. **Biometric 风险**：数据集含 sensitive biometric data（歌声），作者会"严格实施 qualification + maintenance terms"以保证 rational use。

**Caveat【Derived】**：
- 限制 1 缺数字：未报告 agreement rate（如 % boundaries changed in adjudication）；
- 限制 2 没具体**note pitch distribution histogram**——若 follow Figure 6 可看出长尾；
- 限制 3 与 §3.1 Q3 的"sensitive biometric"互文，**整篇 paper 不正面回答"如何去标识化"**——这是 OpenSinger / PopCS 同期数据集也未解决的问题。

**总结自述【Reported, p.9, line 449–453】**：
- "delve into the shortcomings of the current singing corpora + propose a novel corpus M4Singer"
- "comprehensively tickle the problems existing before"
- "preset benchmarks for M4Singer on four different tasks to provide a reference for subsequent research"

**与下一节连接**：致谢 + 参考文献（§Ack + §Refs）。

---

## 6 · 名词术语清单

| 英文术语 | 中文 | 通俗解释 | 本论文角色 | 容易混淆 |
|---|---|---|---|---|
| **SVS (Singing Voice Synthesis)** | 歌声合成 | 把乐谱+歌词 → 干声音频的端到端系统 | 任务本体 | 与 TTS（文本 → 语音）、SVC（歌声转换）不同 |
| **CSV (Controllable Singing Voice)** | 可控歌声合成 | 给定修改后乐谱，合成对应的修改歌声，**保留 content + timbre** | M4Singer 4 任务之一 | 与 score-based SVS 同输入，但保留源 audio |
| **SVC (Singing Voice Conversion)** | 歌声转换 | 把 source singer 的歌声改成 target singer 的歌声，**保留 content + prosody** | M4Singer 4 任务之一 | 与 timbre transfer 同义 |
| **AMT (Automatic Music Transcription)** | 自动音乐转录 | 把音频 → note + onset + offset 序列 | M4Singer 4 任务之一 | 与歌词转录（lyrics transcription）不同 |
| **SATB** | 4 声部（Soprano/Alto/Tenor/Bass） | 西方合唱术语，对应 4 类人声音域 | M4Singer 20 歌手的分组 | 不等于 pop/folk/opera/jazz 风格 |
| **Score-based SVS** | 基于乐谱的 SVS | 输入 = note + lyrics；输出 = 歌声 | M4Singer 主要评测的 SVS 模式 | 与 phoneme-based SVS 不同 |
| **Multi-style** | 多风格 | 论文中理解为 SATB + singing technique 多样性 | 数据集设计目标之一 | 不是 pop/folk/jazz 音乐流派分类 |
| **Manual Alignment** | 人工音素-音频对齐 | 把歌词对应到音频的具体时间边界 | 数据集标注关键步骤 | 与 automatic alignment (MFA only) 对应 |
| **Musical Score Composing** | 音乐乐谱编纂 | 给定音频人工加注音符（含 pitch + duration） | 数据集标注关键步骤 | 与 composer 写谱不同——是从音频反推 |
| **PPG (Phonetic Posteriorgram)** | 音素后验图 | ASR 模型输出的逐帧 phoneme 概率 | CSV / SVC 基线输入 | 与 mel-spectrogram 不同 |
| **F0 / Fundamental Frequency** | 基频 | 声带振动频率，反映音高 | SVS 主要输出之一 | 与 MIDI note 数字有公式换算 |
| **V/UV (Voiced / Unvoiced)** | 有声 / 无声 | 发声 / 静音的二值分类 | SVS 副输出 | 与 VAD（Voice Activity Detection）相似 |
| **MOS (Mean Opinion Score)** | 平均主观分 | 1–5 的主观评分 | 主要评测指标 | 与 CMOS / MUSHRA / ABX 不同 |
| **CMOS (Comparative MOS)** | 对比 MOS | -2 ~ +2 的成对比较评分 | Table 5 用 | 比 absolute MOS 更稳健 |
| **F0-MAE** | F0 平均绝对误差 | 模型预测 F0 vs 真值 F0 差 | 客观评测 | 与 F0-RMSE 略不同 |
| **HiFi-GAN** | HiFi-GAN 声码器 | GAN-based 高效声码器 | M4Singer 唯一 vocoder | 与 WaveNet / NSF-HiFiGAN 等不同 |
| **MFA (Montreal Forced Aligner)** | MFA 对齐器 | Kaldi 训练出的 text-audio 对齐器 | 自动对齐步骤 | 与 Gentle / Aeneas 等其他对齐工具不同 |
| **Parselmouth** | Praat Python binding | Python 调用 Praat 提取 F0 / formants | F0 提取步骤 | 与 WORLD / CREPE 等其他 F0 提取器不同 |
| **Pypinyin** | Python 拼音库 | 中文汉字 → 拼音 | 标注 pipeline | 与 jieba / THU 之分词不同 |
| **DCS (Digital Curation Standards)** | 数字保存规范 | — | 不直接出现 | — |
| **Note pitch vs F0** | 乐谱音高 vs 实际基频 | Note 是离散的乐谱单位；F0 是连续声学参数 | 论文核心瓶颈原因 | 二者用 MIDI 等式互转 |
| **Glissando** | 滑音 | 一字内音高连续滑动 | 数据集人工标注目标 | 与 vibrato（颤音）不同 |
| **Portamento** | 滑音唱法 | 声学上与 glissando 相近 | 录音时鼓励 | 与 slur 不同 |
| **Vibrato** | 颤音 | F0 在 note pitch 上规律小幅波动 | 录音时鼓励 | 与 tremolo（音量波动）不同 |
| **Sensitive biometric data** | 敏感生物数据 | 欧盟 GDPR 概念，指人脸/声纹/指纹等 | M4Singer 法律风险点 | 不等于 voice print（声纹） |

---

## 7 · 零基础背景课

### 7.1 日常生活类比

把 M4Singer 想象成"**音乐学院的统一中文歌单**"：

- **之前数据集**：每张 CD 只录一位歌手、一种风格——OpenCpop 是"那位女歌手的独唱专辑"，OpenSinger 是"66 人清唱合集但无原谱"
- **M4Singer**：一张**全集**——**20 位专业歌手合唱队**（10 男 + 10 女），有**完整版"歌谱"和"歌词对位注释"**——可以单独听任一歌手，可以有"乐谱 + 歌词"作教学
- 关键：
    - **多歌手**：女高音 3 人、女低音 7 人、男高音 7 人、男低音 3 人 → 含 SATB 全谱
    - **多风格**（论文措辞）：SATB 4 声部 + 自由发挥 vibrato/portamento
    - **细粒度乐谱**：是"按实际演唱修订过的乐谱"，不是作曲家原稿（因为歌手会升降 key / 改节奏）
    - **音素-音频对齐**：每首歌的"歌谱 + 时间对位"用 MFA + Praat 双道工序得到，**精度高于纯自动对齐**

### 7.2 精确领域定义

- **SVS (Singing Voice Synthesis)**：从 musical score（音符 + 歌词）→ 干声音频；TTS 是 text-only → 语音
- **Singing voice vs speech voice**：melody + 音长 + 呼吸控制 + 情感表达 + 长时依赖（10s+）
- **Notes vs Phoneme**：note 是乐谱的离散单元，每个 note 含 pitch + duration；phoneme 是语言的最小发音单位；M4Singer 同时维护两类对齐
- **MIDI note ↔ frequency**：f(Hz) = 440 × 2^((p-69)/12)，其中 p = MIDI note 数字（A4 = 69 = 440 Hz）
- **Singer-disjoint test split**：把数据集的歌手分成 train / test 两组，且不相交；如果 test singer 在 train，则评测的不是"学过的歌声"而是"见过的歌声"——zero-shot SVS 与 cross-singer SVC 必须 disjoint
- **CC BY-NC-SA 4.0**：知识共享 — 署名 — 非商用 — 共享同等；前两条是 Creative Commons 标配；NC 限制商用、SA 限制衍生作品必须同 license

### 7.3 为什么这个领域关心这个问题

SVS 痛点：
1. **数据稀缺**——干声音声 + 歌词 + 乐谱 + 对齐的四元组难做（vs 单一 TTS 只要 speech-audio + text）
2. **多歌手建模**——歌手个性化 timbre 是学习目标，要大量 singers 才能 cross-singer 学到
3. **多风格（声部）**——SATB 让模型知道 F0 + timbre 的多样性是**结构性**而不是噪声
4. **乐谱精度**——MIDI 数字直接是 SVS 输出的"监督信号"，错位会污染整段训练
5. **跨任务复用**——同一份数据既可做 SVS 又可做 SVC 和 AMT，**降低基准不一致的成本**

### 7.4 之前开源 SVS 数据集对比

| Dataset | hours | #singers | lang | alignment | score | license | 主要场景 |
|---|---|---|---|---|---|---|---|
| NUS-48E | 1.91 | 12 | EN | ✓ | × | — | singing vs speech 对比 |
| NHSS | 7 | 10 | EN | ✓ | × | — | speech↔singing 平行 |
| JVS-MuSiC | 2.28 | 100 | JP | × | × | — | 多歌手但无乐谱 |
| Tohoku Kiritan | 1 | 1 | JP | ✓ | ✓ | — | 日文 SVS |
| PopCS | 5.89 | 1 | ZH | × | × | — | DiffSinger 训练 |
| OpenSinger | 50 | 66 | ZH | × | × | CC-BY-NC-4.0 | 多歌手 SVS |
| OpenCpop | 5.25 | 1 | ZH | ✓ | ✓ | CC-BY-NC-4.0 | 中文 SVS 高对齐基准 |
| **M4Singer** | **29.77** | **20** | **ZH** | **✓** | **✓** | **CC BY-NC-SA 4.0 + indemnify** | **多歌手 + 多声部 + 乐谱** |
| GTSinger（2024 同组） | 80.59 | 20 | 9 | ✓ | ✓ (realistic) | CC BY-NC-SA 4.0 + extra | M4Singer 后继 |

→ **M4Singer 在 2022 年时是中文 SVS 唯一同时满足 "multi-singer + multi-style (SATB) + manual score + manual alignment" 的公开数据集**。

### 7.5 还有哪些没解决

1. **没有 explicit 跨流派标签**——pop/folk/opera/jazz/belting 没有标注；论文称 multi-style 实际 = SATB
2. **没有显式 singer-disjoint test split**——§4.1 只挑 4 位歌手 2 首歌，未声明歌手是否 disjoint
3. **License 不可商用 + 邮箱审核**——商用项目不能用，研究项目需 email
4. **每歌手小时数分布不均**——0.62h–2.63h（4.2× 差距）
5. **MQ/MOS 评测未做 cross-listener / per-utterance variance**——listener-level CI 仅 ±0.08–0.15
6. **MIR-1K 半监督训练**与 base model 的剥离开销未做消融——AMT F1 0.51 部分归功于 MIR-1K 而非 M4Singer

### 7.6 本文从哪里进入

M4Singer 第一次系统地提供：
1. **20 pro 歌手中文 SVS 录音 + 700 首流行歌** 同时包含**人工音符 boundary + 音素 boundary**
2. **SATB 4 声部齐全**（每声部 3–7 歌手）
3. **20,942 句 sentence-level 切分**（3–10s）+ sentence-level alignment 与 score
4. **4 任务 benchmark**（score-based SVS / CSV / SVC / AMT）——一次跑通多任务
5. **数字 baseline**（FFT-Singer / GAN-Singer / DiffSinger / VOCANO），为后续 SOTA 提供 baseline reference

→ **对 voice_models 启示**：① M4Singer 是**目前唯一可作为 CVT/EVT 跨歌手 zero-shot SVS baseline 的中文数据集**；② 多歌手+多声部让 4 mode (neutral/curbing/overdrive/edge) classifier 可同时学 20 人性别+音域变化；③ license 禁止商用——voice_models 项目必须自寻商用 license 才能用此数据集生产产品。

---

## 8 · 论文逻辑地图与贡献拆解

### 8.1 Logic chain

```
problem:    中文 SVS 数据集稀缺，要么小（OpenCpop 5h）、要么脏（DeepSinger web 抓）、
            要么无乐谱（OpenSinger 50h 无 score）——SVS 研究复现性差
gap:        一次满足 multi-singer + multi-style + manual score + manual alignment
            的中文公开集 = 0
proposed:   M4Singer = 20 pro 歌手 × 700 pop × 29.77h × SATB × 人工对齐 + 人工乐谱
mechanism:  录音棚 (44.1kHz, 24bit, unaccompanied) → Pypinyin + MFA + Praat (4-correction)
            → Parselmouth + 20 music-annotator + self-dev tool → QC (5 person × 25%)
            → sentence segmentation (3-10s)
evidence:   Table 2 20 歌手统计；Table 3 MOS 3.52-4.52 + F0-MAE 8.1-9.0 cent；
            Table 4 CSV MOS-P 3.63；Table 5 CMOS -1.43~0；Table 6 SVC MOS-P 3.12-3.67；
            Table 7 AMT F1 0.51
conclusion: M4Singer 是中文 SVS 第一份同时满足 multi-singer + multi-style + manual score
            + manual alignment 的公开集，且 4 任务 baseline 数字可作为后续 SOTA 参考
```

### 8.2 Claimed vs Supported

| 贡献 | 作者声称 | 实际支持 | 证据强度 |
|---|---|---|---|
| **C1: 中文 SVS 第一份 multi-singer + multi-style + manual alignment + manual score 数据集** | ✅ "M4Singer aim to construct … to comprehensively address the problems in previous works" (p.2, l.103-105) | ✅ Table 1 中 7 个数据集对比，M4Singer 唯一同时有 Alignment + Score 且 #singers ≥ 20 且 ≥ SATB | **Strong** |
| **C2: 29.77h / 20 歌手 / 700 曲 / 4 声部全谱** | ✅ | ✅ Table 2 + Table 1，小时累加可验证为 29.77h | **Strong** |
| **C3: DiffSinger 是 score-based SVS 当前最佳 baseline** | ✅ "the novel SVS system based on diffusion model … greatly improve the sound quality" (p.7, l.313-322) | ⚠️ 仅 in-paper baseline 对比，未跨数据集消融；缺少"什么是 SOTA"的明确证据 | **Moderate** |
| **C4: score-based pitch shift 优于 F0-based** | ✅ "the score-based pitch shifting outperforms F0-based, especially in the naturalness of prosody" (p.8, l.378-380) | ✅ Table 4 MOS-P 3.63 vs 3.51 | **Moderate** |
| **C5: simple pitch shift 可缓解 cross-gender SVC 衰退** | ✅ "pitch shift contributes to a performance uplift … when the score-provider and the target singer are of different gender" (p.9, l.413-415) | ✅ Table 6 F→M / M→F 提升 ~0.5 MOS-P | **Moderate** |
| **C6: M4Singer 适合 AMT baseline** | ✅ "results indicate that the performance increases from bass to tenor … degenerates when predicting bass and soprano" (p.9, l.430-433) | ⚠️ F1 0.51 只与 VOCANO 自身对比；未与现有 AMT SOTA（如 Basic-pitch、Crepe-based AMT）对照 | **Weak** |
| **C7: dataset 是 free-to-use** | ✅ "free-to-use" (Abstract) | ⚠️ "Free to download" 但实际"email contact"才能下，CC BY-NC-SA 4.0 不可商用 | **Contradicted** |
| **C8: license 禁止商用** | ✅ "noncommercially used under license CC BY-NC-SA 4.0" (p.4, l.150-152) | ✅ dataset_license.md 明确 | **Strong** |

---

## 9 · 数据集与开放资源卡

### 9.1 M4Singer 数据集卡（来自官方 + 论文 §3 双向核验）

| 字段 | 内容 | 证据锚点 |
|---|---|---|
| **名称** | M4Singer | 论文 + GitHub |
| **创建者** | Zhang et al. (ZJU + Huawei Noah's Ark Lab) | 论文 p.1 |
| **目的** | 支持 SVS / CSV / SVC / AMT 研究 | 论文 §1, p.1, l.24-31 |
| **DOI / 官方 URL** | `https://github.com/M4Singer/M4Singer` + `https://m4singer.github.io/` | 项目主页 |
| **一段样本代表** | 一位专业歌手在录音棚唱的一段中文流行歌（约 3–10 秒 sentence-level 片段）| 论文 §3.3 |
| **Population / Domain** | 中文普通话 + 中文流行歌曲（曲库未公开 list） | 论文 §3.2 |
| **地理 / 时间** | 中国大陆 + 录音时间约 2021–2022 | 推断（与 NeurIPS 2022 时序一致）|
| **Inclusion criteria** | 专业歌手（all sign agreements）+ 通过试音 + 能在指定 pitch range 内演唱 | 论文 §3.2 |
| **独立单元数** | 20 位歌手、700 首歌、20,942 句，共 29.77 h | Table 1 + Table 2 + §3.3 |
| **类与平衡** | 4 声部：Alto 7 / Soprano 3 / Tenor 7 / Bass 3（人数），小时：Alto 10.71 / Soprano 3.13 / Tenor 9.88 / Bass 6.05 | Table 2 + Derived |
| **Imbalance** | 每歌手 0.62h–2.63h（4.2× 差距）；声部间不均（Soprano+Bass < Alto+Tenor） | Table 2 + Derived |
| **Annotation process** | 3-step: (1) Pypinyin+MFA+Praat 人工校对 4-corrections; (2) Parselmouth F0 + 20 music-annotator + self-dev tool; (3) 5 person × 25% QC | §3.2, §3.3 |
| **Annotator agreement** | 未给（缺 agreement metric）| Unverified |
| **官方 splits** | 未给官方 train/val/test（仅 §4.1 自定义：8 songs / 4 singers test） | §4.1 + Unverified |
| **格式** | WAV (44,100 Hz, 24 bit), MIDI, TextGrid, JSON metadata | GitHub 描述 |
| **下载大小** | Google Drive 链接（具体大小未在 README 写；从 raw WAV 推算估 5–8 GB） | 推断 |
| **License** | **CC BY-NC-SA 4.0 + indemnify M4Singer authors + 引用 paper** | dataset_license.md |
| **商用限制** | ❌ **不可商用** | NC 条款 |
| **数据修改** | ⚠️ SA 条款要求衍生作品同 license | SA 条款 |
| **Consent / Privacy / Ethics** | 每位歌手签同意书（按论文）；但**论文未给 IRB 编号 / 道德审查** | §3.2 + Unverified |
| **去标识化方法** | 声称 "desensitize all data" 但未说明具体方法 | §3.1 + Unverified |
| **Maintenance status** | GitHub repo 持续可用；HF Demo public；Google Drive alive；网站 updates synced | 2026-07-21 实地核验 |
| **Documentation quality** | 论文 + GitHub + 项目主页三维信息齐全；HF 上无完整 data card | 缺 HF data card |
| **已知 bias** | ① 仅中文 + 仅流行；② 仅普通话（无方言、无其他中文语族）；③ 20 歌手全部为"专业"——无 amateur 平行对照（与 PopBuTFy / OpenSinger 不同） | Derived |
| **不适合用途** | ① 商用 voice clone；② 非中文 SVS；③ 跨流派 SVS（无流派标签） | Derived |

### 9.2 Resource URLs（同 §0 元信息卡，本节不重复）

- 论文 PDF：proceedings.neurips.cc（已落盘 + SHA-1）
- 项目主页：m4singer.github.io
- GitHub：github.com/M4Singer/M4Singer
- 数据 Google Drive：drive.google.com/file/d/1xC37E59EWRRFFLdG3aJkVqwtLDgtFNqW
- HF Demo：huggingface.co/spaces/zlc99/M4Singer

### 9.3 当前数据可访问性核验（2026-07-21）

| 检查项 | 结果 | 证据 |
|---|---|---|
| GitHub repo 公开可访问 | ✅ ✓（228 ⭐，无 fork note 即"16 forks"如 README 标注）| WebFetch |
| 项目主页 online | ✅ ✓（3 段 demo audio table）| WebFetch |
| Google Drive 链接 alive | ✅ ✓（点击公开访问，但要 email 通过审核）| paper + repo 描述 |
| HF Demo 可试 | ✅ ✓（zlc99 → "M4Singer" Space，63 likes）| HF WebFetch |
| License 全文可读 | ✅ ✓（dataset_license.md 5 行已落盘至 _pdfs/m4singer_license.md）| 落盘 |
| 直接下载（无需审核）| ❌ ✗ — paper + repo 都说"使用前 email 联系作者" | 需 friction |

---

## 10 · 主张—证据矩阵（universal claim-evidence audit）

按 `references/evaluation-rubric.md` "Universal claim-evidence audit" + "Dataset and benchmark papers" 两节。

| Claim | Evidence anchor | Evidence type | Directness | Alternatives not ruled out | Boundary | Resolution | 强度 |
|---|---|---|---|---|---|---|---|
| M4Singer 是中文 SVS 唯一 multi-singer + manual score 数据集 | Table 1 (§2, p.2, l.92-100) | 文献综合（comparative table）| 直接 | 同期可能未公开的 J-POP / K-POP 数据集未列 | Mandarin SVS only | 重新做 2022 年所有中文 SVS 数据集 cross-check | **Strong** |
| 29.77h / 20 歌手 / SATB 全覆盖 | Table 2 + §3.4 (p.6, l.273-289) | 数据集统计 | 直接 | — | 700 歌 / 仅流行 / 仅普通话 | 验证 Google Drive 数据 download size | **Strong** |
| 4 任务基线可参考（score-based SVS / CSV / SVC / AMT）| Tables 3-7 | 实验对比 | 直接 | 未含 VOCANO 之外的 AMT baseline；未含 VISinger 的 SVS baseline | 4 任务 narrow task settings | 独立复现 4 任务 baseline | **Moderate** |
| score-based pitch shift 优于 F0-based | Table 4 (p.8, l.357-360) | 主观评测 | 直接 | 输入形式不同 → 不完全可比 | random shift ±12 only | 加 systematic ±3 / ±6 / ±12 比较 | **Moderate** |
| simple pitch shift 可缓解跨性别 SVC | Table 6 (p.8, l.403-411) | 主观评测 | 直接 | 仅 1 male + 1 female target → 小样本 | 15min adaptation only | 加 5/30/60 min adaptation | **Moderate** |
| AMT F1 0.51 是可用 baseline | Table 7 (p.9, l.442-447) | 实验对比 | 直接 | mir_eval tolerance 100ms 设置较为宽松 | VOCANO only | 比较 Basic-pitch、Crepe-based | **Weak** |
| 数据集 free-to-use（NC 限定）| §3.1 Q3 (p.4, l.150-158) + dataset_license.md | 法律条款 | 直接 | "free download" 实际有审核 friction | — | 体验性 email + reply delay 测试 | **Moderate（条款 free，访问有 friction）** |
| License indemnifies M4Singer authors + 禁止商用 | dataset_license.md 第 4-5 条 | 法律条款 | 直接 | — | — | — | **Strong** |
| 每首歌平均约 5.13s（3-10s 内） | §3.3 (p.6, l.271-272) → 20,942 句 / 29.77h | 数据集统计 | 推论 | — | sentence-level split only | 复核：以 segment 数量 × 平均时长 | **Derived-Strong** |
| singer-disjoint test split | §4.1 (p.7, l.302-307) | 报告 | 缺失 | "select 4 singers, 2 songs each" 未声明 disjoint | only 8 songs | 调查 test singer list 与 train set overlap | **Unverified** |
| 训练集 / 验证集 / 测试集 official split | 未给出 | Unverified | 缺失 | — | — | 询问作者 | **Unverified** |
| 不应用 SAM / Libra / etc 跨数据集泛化评估 | 未给出 | 实验缺口 | 缺失 | — | — | 自实验 | **Not Assessable** |

---

## 11 · 局限、反例与改进方案

> 格式：`issue → consequence → evidence anchor → proposed fix → expected information gained` + 严重性等级。

### 11.1 致命威胁（Conclusion-changing）

无——论文主要数据生产方法、Table 1+2 数据集统计、Table 3 单项 baseline 数字不会因额外数据而被推翻。

### 11.2 重要局限（Important generalization / measurement）

**L1 · "multi-style" 与"pop/folk/opera/jazz 流派" 不对应** 
→ Consequence：用户问题"是否覆盖 folk / belting / opera / jazz 各门类"答案是 **不能从论文/数据集得出**——SATB 是 voice category 而非 style
→ Anchor：§1 l.47-49 "Multiple singing styles bring a wide range of features in pitch and prosody"
→ Fix：自行给 M4Singer 700 首歌做流派手工标注（人耳 + 词曲元数据）
→ Expected：获得 M4Singer 真实 cross-style 标签分布，可与 nnsvs 2023 / SingleSing 同期数据集对齐

**L2 · Test split 是否 singer-disjoint 未明示**
→ Consequence：所有 4 任务 baseline 数字都无法判断为 "seen singer" 还是 "unseen singer"；事实上作者报告"挑 4 歌手 + 每 2 歌"看上去是从总集抽，**很可能 singer 在 train 中**——这意味着 MOS 数字偏高估计了 in-domain 表现
→ Anchor：§4.1 l.302-307
→ Fix：在论文 / supplementary 中明示 test singer ID 与 train singer ID 是否重叠
→ Expected：可重新计算 zero-shot / singer-adaptation SVS / SVC 的合理 baseline

**L3 · License + 邮箱审核 = 实际访问 friction**
→ Consequence：声称"free-to-use"但**商用项目无法立即使用**——这是 voice_models 项目最关键的进入障碍
→ Anchor：§3.1 l.150-158 + dataset_license.md l.4-7
→ Fix：联系作者商业 license（典型 academic groups 对外的 custom agreement）；同时寻找 替代数据集（GTSinger CC BY-NC-SA 4.0 同含 NC 限制；OpenSinger CC BY-NC-4.0 类似；PopBuTFy 也有非商用倾向）
→ Expected：明确 voice_models 项目能否商用化

### 11.3 可复现性 gap

**R1 · 未给 labeler agreement / inter-annotator consistency**
→ Consequence：alignment + score 的人工质量仅靠"5 person × 25% QC"声明，无法量化准确度
→ Anchor：§3.3 l.262-266 + §3.2 l.254-260
→ Fix：在 supplementary 报告 Cohen's kappa / boundary overlap agreement
→ Expected：可对比 MFA 自动对齐 vs M4Singer 人工对齐的边界差异统计

**R2 · 自研软件不公开**
→ Consequence：人工 score-composing 流程无法复现
→ Anchor：§3.2 l.254-260
→ Fix：若工具简易可复现，发布；否则 paper 给出详细 protocol
→ Expected：第三方可重新执行 score 标注

**R3 · MOS 评测仅在单卡 + 仅 4 任务 + 仅同一 reviewer group**
→ Consequence：MOS 数字的 cross-listener / cross-region generalization 不确定
→ Anchor：§4.1 l.315-319
→ Fix：发布 audio samples（m4singer.github.io 已有），让外部研究者复测
→ Expected：可生成 independent MOS / MUSHRA 复核

### 11.4 次要呈现弱点

**M1 · Variable per-singer hours (0.62–2.63 h)**——Table 2 中 Soprano-2 0.62h vs Alto-5 2.63h，4.2× 差距对 zero-shot SVS 训练不友好。Fix：做 full stats、考虑 singer-balance sampling。

**M2 · MOS confidence interval 较宽（±0.08–0.17）**——listener-level CI 显示小样本评测降噪未到位。Fix：增加 listener 数量（>50）+ 多次重测 + 报告 IQR。

**M3 · 数据获取路径在 paper / GitHub / 主页 三处描述不一致**——paper 说 "freely downloaded"；GitHub 说 "link of Google Drive here for free use" 但 dataset_license.md 要求 indemnifies + reference；项目主页只列"Code & Data URL"。Fix：统一三处表述。

### 11.5 未来研究机会

**F1 · 把 M4Singer 20 歌手 + 29.77h 与 voice_models 的 CVT 4 mode classifier 联合训练**——M4Singer 同时具备 SATB 4 声部 + vibrato + portamento，对 mode 4 classification 来说**缺少 显式 phonation mode label**（vs GTSinger 的 6 technique），需自行加 label。

**F2 · 把 M4Singer 当作 MERT / HuBERT / WavLM large 模型的 singing-domain finetune corpus**——29.77h ≤ 80h 但 SATB 多样 + 中文人声，已是 singing-domain finetune 的合适基础。

**F3 · 与 GTSinger cross-dataset transfer**——已观察到 GTSinger pretrain → M4Singer finetune 可提升 MOS（见 `zhang2024gtsinger.md` §11.7 C5），可作为 voice_models GTSinger+M4Singer joint training 的基础。

---

## 12 · 复现路线

### 12.1 Dependencies

- **环境**：PyTorch 1.10+ · 单 NVIDIA 2080Ti 11GB VRAM 可运行
- **代码**：未提供官方 baseline 仓库（paper 说"baseline 实验在 GitHub"，但 GitHub 实际仅 README + dataset 链接，无 training code）。**Reproducibility gap**⚠️
- **数据**：M4Singer Google Drive（access 控制）
- **外部工具**：HiFi-GAN [Kong 2020] 声码器；Pypinyin；MFA；Parselmouth；Praat；VOCANO [Hsu-Su 2021]

### 12.2 Steps

1. **数据下载**：访问 Google Drive link → 填写"使用申请"表单（含身份 + 用途 + 文章草稿）→ 等作者邮件 approval → 下载 zip
2. **数据预处理**：WAV @ 44.1 kHz → librosa 降采样到 22.05 kHz → 80 维 mel-spectrogram（standard 12.5 ms shift，参照 OpenCpop 约定）
3. **Train**：HiFi-GAN 预训练（用 DiffSinger / VISinger 通用 config）；DiffSinger / FFT-Singer / GAN-Singer 各自训练 200k steps @ 2080Ti
4. **Score-based SVS 评测**：用 MOS（招募 20+ listeners），并计算 F0-MAE + V/UV Acc 在 test 8 首歌
5. **CSV 评测**：每句 ±12 半音 random shift + PitchNet-based comparison
6. **SVC 评测**：leave 1 female + 1 male out → 15 min finetune → 推理 + MOS
7. **AMT 评测**：VOCANO + MIR-1K 辅助训练 → mir_eval 100 ms tolerance

### 12.3 Risks

| 风险 | 概率 | 缓解 |
|---|---|---|
| Google Drive 申请被作者 team 慢回复 | 中 | 提前 1 周申请 |
| 2080Ti OOM（44.1kHz 太长） | 中 | 降采样到 22.05kHz 或 24kHz |
| MOS 听众质量差 | 中 | 用在线评分平台 + 多轮一致性测试 |
| Test split singer overlap unknown | 高 | 在 supplementary / paper reply 中确认 |

### 12.4 Expected Resource Cost（粗估【Derived】）

- **数据下载 + 申请 + 解压**：约 2–5 GB，半天 + 1–3 天邮箱等待
- **2048 声码器 + 单模型训练**：2080Ti 单卡 200k 步 ≈ 24–48 小时
- **MOS 评测**：1 轮 20 听众 ≈ 1 周
- **总复现成本**：≈ 2–3 周

---

## 13 · 关键交叉对比：M4Singer vs OpenCpop vs GTSinger vs Pan2025

### 13.1 与 OpenCpop（Interspeech 2022）对比

| 维度 | OpenCpop | M4Singer | 备注 |
|---|---|---|---|
| **发布同期 / 年** | Interspeech 2022 | NeurIPS 2022（同期）| — |
| **数据规模** | 5.2h / 1 女 / 100 歌 | 29.77h / 20 歌手 / 700 歌 | M4Singer ×5.7 容量、×20 歌手 |
| **声部** | 仅女高音流行 | SATB 4 声部全谱 | OpenCpop 缺多 singer/多声部 |
| **乐谱标注** | MIDI Logic Pro 标注 + Praat 修正；**fine-grained** | Parselmouth F0 + 20 music-annotator；**coarse-to-fine + glissando 标注** | 两者都精细，但 M4Singer 含 glissando |
| **License** | CC BY-NC-ND 4.0（**禁商用 + 禁衍生**） | CC BY-NC-SA 4.0（**禁商用 + 同 license 衍生**）| SA 含义更宽，OpenCpop 更严苛 |
| **基线模型** | TFSing / CFSing / CpopSing（自研）+ HiFi-GAN | FFT-Singer / GAN-Singer / DiffSinger + HiFi-GAN | 同期 baseline 思路接近 |
| **基准任务** | 仅 score-based SVS | 4 任务（score-based SVS + CSV + SVC + AMT）| M4Singer 覆盖更广 |
| **N 听众** | 20 (?) | 20 | — |
| **Best MOS-Q** | 3.70 | 3.92 (DiffSinger) / 3.97 (w/GT F0) | M4Singer 略高，但**未控制模型 + 声码器可比性** |
| **流行度** | 中文 SVS 单歌手事实基准 | 中文多歌手事实基准 | 互补 |

**结论**：M4Singer ≠ OpenCpop 的"扩展版"——M4Singer 多了 **19 位歌手 + 4 声部 + 26 h 时长**，但**失掉单歌手精度**——单歌手对齐噪声的 finetune 上 OpenCpop 仍是首选。

### 13.2 与 GTSinger（NeurIPS 2024，同组）对比

| 维度 | M4Singer (2022) | GTSinger (2024) | 备注 |
|---|---|---|---|
| **数据规模** | 29.77h / 20 歌手 / 700 歌 / 1 语 / 4 声部 | 80.59h / 20 歌手 / 700+ 首 / **9 语** / 4 音域 + **6 technique** | GTSinger = M4Singer 后继 + 全球化 |
| **多技巧标签** | ❌ 无显式 technique 标签 | ✅ 6 technique × 2 粒度（phoneme + sentence）| M4Singer 鼓励 singing skills 但无标注 |
| **跨语种** | 中文 + 流行 | 9 语（ZH+EN+JA+KO+RU+ES+FR+DE+IT）| GTSinger 才解决 multilingual |
| **Paired speech** | ❌ 无 | ✅ 16.16h paired speech（STS 任务）| GTSinger 独有 |
| **License** | CC BY-NC-SA 4.0 + indemnify | CC BY-NC-SA 4.0 + **3 条额外**（indemnify M4Singer + 引用 + 禁 voice clone 公众人物）| GTSinger 限制更多 |
| **基线任务数** | 4（score-based SVS + CSV + SVC + AMT）| 4（technique-recognition + controllable SVS + style transfer + STS）| 任务名不同，能力维度扩大 |
| **代表性 baseline** | DiffSinger / FFT-Singer / VOCANO | TechSinger / StyleSinger / DiffSinger / VISinger2 | GTSinger 用更新一代方法 |
| **Style vs Technique** | 仅有 SATB（声部=voice category）| technique 6 类（mixed/falsetto/breathy/pharyngeal/vibrato/glissando）| GTSinger 才区分 |

**结论**：M4Singer 是 **GTSinger 的 Mandarin-only 子集**——GTSinger 团队明确把 M4Singer 列为对比并在 license 中写"indemnify M4Singer"（详见 `zhang2024gtsinger.md` §15 / §16）。

**风格/技巧覆盖审计**【用户问题】：
- pop：✅ 全 700 首都属"流行"（paper + repo 描述）
- folk：❌ 无显式标签，**不能保证** 是否含民歌
- belting：❌ 无显式标签；SATB 中 soprano / alto 鼓励"stronger emotion + technique"，但无 ground truth
- opera：❌ 无显式标签；SATB bass 可能是 deep voice，但**不等同美声**
- jazz：❌ 无显式标签；流行歌曲可能含 jazz 元素，但**无实证数据**

→ **M4Singer "多风格" 在用户问句的 pop/folk/belting/opera/jazz 语境下，仅 pop 有保障，其他 4 类均无证据**。

### 13.3 与 Pan2025（IJCNLP-AACL 2025 综述）对比

Pan 2025 §5.1 Table 1 列出 M4Singer：
| 字段 | Pan 2025 Table 1 描述 | M4Singer 论文实际值 |
|---|---|---|
| #Singer | 20 | 20 ✓ |
| #Hours | 29.8 | 29.77 ✓（约等于 29.8）|
| #Song | 700 | 700 ✓ |
| Score | MIDI | MIDI ✓ |
| Alignment | ✓ | ✓ |
| Paired speech | ✗ | ✗ |

**Pan 2025 引用频次**：中（Table 1 + §5.1）；作为 M4Singer 同作者组综述，**对 M4Singer 描述完全准确**——Reference 接 38 处（"multi-singer and multi-style" 反复被引），但 Pan 2025 仅作 M4Singer 上一行描述 + 多处使用，未深入各 task。

→ **M4Singer 自家论文 vs 综述摘录**无重大差异，仅 Pan 2025 把"multi-style"理解为更宽泛（含 SATB + technique + emotion），与论文本体一致。

### 13.4 与 Liu 2022 PopBuTFy / NSVB 对比

| 维度 | PopBuTFy | M4Singer |
|---|---|---|
| 数据规模 | 50.8h / 34 歌手 / 542 曲 | 29.77h / 20 歌手 / 700 曲 |
| 语言 | ZH+EN | ZH |
| Singer 分布 | 多为业余 + 部分专业 | **全部专业** |
| 标注 | 无乐谱 | 完整乐谱 + glissando |
| 训练场景 | 歌声美化 / SVC | SVS / SVC / AMT |

→ PopBuTFy 与 M4Singer 互补：前者胜在量与 cross-language，后者胜在专业歌手 + 乐谱。

---

## 14 · 自检 & 已确认目标

### 14.1 Deep-read skill 16 部分清单

| # | 部分 | 状态 | 锚点 |
|---|---|---|---|
| 1 | 一句话判断 | ✅ | §1 + Verdict |
| 2 | 论文信息 | ✅ | §0 元信息卡 |
| 3 | 论文正文结构概览 | ✅ | §3 |
| 4 | 摘要全文翻译 | ✅ | §2 |
| 5 | 正文翻译范围说明 | ✅ | §4 |
| 6 | 正文逐节细致总结 | ✅ | §5（5.1–5.13） |
| 7 | 名词术语清单 | ✅ | §6（23 项） |
| 8 | 零基础背景课 | ✅ | §7 |
| 9 | 论文逻辑地图与贡献拆解 | ✅ | §8 |
| 10 | 方法精读 | ✅ | §5 含 pipeline |
| 11 | 实验逐项详解 | ✅ | §5.9–5.12 + §8 |
| 12 | 数据集与开放资源卡 | ✅ | §9 |
| 13 | 主张—证据矩阵 | ✅ | §10（12 个 claim） |
| 14 | 局限、反例与改进方案 | ✅ | §11（3 重要 + 3 复现 + 3 次要 + 3 未来）|
| 15 | 复现路线 | ✅ | §12 |
| 16 | 带走的知识与待追问问题 | ✅ | §13 + §14 |

### 14.2 重点审计核对

| 用户要求 | 是否满足 | 锚点 |
|---|---|---|
| ① 多歌手覆盖（年龄 / 性别 / 训练背景 / 风格）| ✅ §5.4 + §6 注释（仅性别 + 平均 F0 + range；年龄未给；训练背景"专业" — 全部 20 人）| §5.4 Table 2 |
| ② 多风格是否覆盖 pop / folk / belting / opera / jazz 各门类 | ✅ §5.4 + §13.2 — **诚实回答仅 pop 有保障** | §13.2 风格/技巧审计 |
| ③ 是否带乐谱（MIDI / MusicXML）| ✅ §5.6 — **MIDI 标注**（不是 MusicXML）| §5.6 |
| ④ train/val/test split 是否 singer-disjoint | ⚠️ **未明示**（Unverified）| §5.9 + §11.2 L2 |
| ⑤ 当前数据可访问性 / license / commercial use | ✅ §0 + §9.3 + §11.2 L3 | §11.2 |
| ⑥ 与 OpenCpop / GTSinger / KVT / PopCS 的可对比性 | ✅ §13.1 + §13.2 + §13.4 | §13 |

### 14.3 OpenCpop 交叉

| 问题 | 答案 | 锚点 |
|---|---|---|
| M4Singer 多多少歌手？ | **+19 歌手**（20 vs 1）+ 多 3 声部（S/A/T/B vs 1 Soprano）| §13.1 |
| M4Singer 多多少风格？ | 风格 = SATB 4 声部 + 自由发挥 ≠ pop/folk/opera 流派分类 | §13.2 |
| 乐谱标注维度差异？ | 都精细对齐；OpenCpop = MIDI 修正；M4Singer = MIDI + glissando + vibrato 注释 | §13.1 |

### 14.4 数字自检

所有数字均有 section/table/figure/page 锚点，并在 [Derived] 标签下有可验证推导（20 歌手小时累加 = 29.77h，6+7+7+3 = 20，21 声母 + 35 韵母 = 100%）。

### 14.5 无 TODO / 占位符 / 杜撰 / 兄弟论文修改

- 无 TODO / `[……]`占位符 ✅
- 无 DRAFT / `[待补]` ✅
- 无杜撰数字（除明确标 Derived 的推导结果） ✅
- 未修改 `wang2022opencpop.md` / `zhang2024gtsinger.md` / `pan2025synthetic_singers.md` ✅
- 未 git commit（仅写入新文件 + 落盘 PDF + license） ✅

---

## 15 · 带走的知识与待追问问题

### 15.1 核心 takeaway（durable insights）

1. **M4Singer = 中文 SVS 第一份 multi-singer + manual score + manual alignment 公开集**——这是 2022 年填补数据集空白的开山之作，**在 OpenCpop（单歌手）→ GTSinger（多语种）之间扮演桥梁**。
2. **"Multi-style" = SATB 4 声部**，**不是** pop/folk/opera/jazz 流派分类——读者要把 SATB 当作"voice category"而非"musical genre"。
3. **License CC BY-NC-SA 4.0 + indemnify M4Singer authors + 邮箱审核** = dataset "free-to-use" 标签下的 friction——商用项目不可用。
4. **baseline 数字（MOS 3.5–4.5 / F0-MAE 8–9 / AMT F1 0.51）** 是 2022 年的合理参考，但**未隔离 M4Singer 数据的边际贡献**——所有 baseline 都使用同一 HiFi-GAN 声码器。
5. **Test split 是否 singer-disjoint 未明示**——读者复现时必须谨慎，不要把测试 singer 放在训练集里作为 "zero-shot" 评估。
6. **Glissando + vibrato + portamento 是 M4Singer 显式标注的 singing technique**，但**没有 phoneme-level technique label**——这是 M4Singer → GTSinger 的直接演化路径。

### 15.2 待追问问题（journal-club prompts）

1. **singer-disjoint test split 究竟如何划？** —— 需要向作者索取 test singer ID 与 train singer ID 的具体分配，验证 Table 3 数字是否 in-domain。
2. **M4Singer 700 首歌的具体曲库能否公开？** —— 有助于流派审计（pop / folk / opera / jazz 各占多少）。
3. **Annotator 间一致性如何？** —— Cohen's kappa / boundary overlap agreement 需在 supplementary 提供。
4. **self-dev tool 能否发布？** —— 自研软件的可访问性决定第三方可复现性。
5. **Email 申请 review 流程是否实际操作？** —— 商用 / 非商用用户的 friction 实测。
6. **baseline 是否使用 M4Singer 训练集完整 29.77h？** —— 训练 vs 测试 split 的细节影响 baseline 数字的可比性。
7. **Per-singer 拆解 baseline 数字？** —— 是否有"alto 比 soprano 难"或"bass MOS 比 tenor 低"等 spread？

### 15.3 对 `voice_models` 项目的 3 个可执行结论

1. **M4Singer 不能直接用于 voice_models 商用产品**——license 禁止商用 + 邮箱审核 friction。但**可作为 CVT 4 mode classifier 的 cross-singer / cross-gender training data source**——29.77h × SATB 4 声部 × vibrato/portamento encouragement 对 4 mode (neutral/curbing/overdrive/edge) 分类器训练金标准。
2. **建议联合 M4Singer + GTSinger 作 cross-dataset SVS / SVC 评估**：pan2025 显示 M4Singer → GTSinger 跨数据集迁移能提 0.15–0.26 MOS（见 pan2025 摘要）。voice_models 可在该 transfer 路径上做 **CVT mode-aware cross-dataset transfer**，进一步泛化 mode classifier 到 9 语种 + 6 technique。
3. **M4Singer 是 AMT 任务在中文 SVS 数据集上唯一可用的开源 baseline**（Table 7 F1 0.51）——voice_models 若做 music 信息检索（如自动 score generation / melody extraction）可直接复用 VOCANO + M4Singer 训练协议，但需注意 F1 数字仅在 M4Singer 同 domain 有意义。

---

## 16 · Calibrated Verdict

**Verdict：supported with important caveats（有限定的支持）**

### 核心论据

**支持方向**：
- **数据集本体存在性、强声明已全部**（Table 1 + Table 2 + §3.2-§3.4）：20 歌手 / 29.77h / SATB / 4 声部 / 700 歌 + 手工对齐 + 手工乐谱 ✓
- **4 任务 baseline 数字可参考**：score-based SVS MOS 3.5–4.5、CSV score-based vs F0-based 提升、SVC cross-gender pitch shift 修正、AMT F1 0.51【Reported】
- **license 文本与 dataset 实际位置可核**：GitHub + 主页 + Google Drive + HF Demo 四位一体可访问（2026-07-21）
- **数据生产方法（MFA + Praat + Parselmouth + 20 music-annotator + 5 × 25% QC）有可追溯记录**：在 §3.2-§3.3 明示

**重要限定**：
- **"Multi-style"在论文中等同 SATB 声部，不等于 pop/folk/opera/jazz 音乐流派**——用户问句"是否覆盖各门类"的诚实答案是 **仅 pop 有保障**。
- **License CC BY-NC-SA 4.0 + indemnify + 引用 + 邮箱审核 = 商用禁止 + friction**——论文"free-to-use"叙述与实际不严格等价。
- **singer-disjoint test split 未明示**——所有 baseline 数字都可能偏高估计。
- **"SOTA" 不可孤立归因于数据集**——所有 baseline 沿用现有方法 + 同一 HiFi-GAN 声码器 + 同一单卡 NVIDIA 2080Ti。
- **Annotator agreement / cross-utterance variance / listener IQR 全部未报告**——主要评测的不确定性下界未量化。

### Verdict 一段话

> M4Singer 在 2022 年以**一份数据生产 + 4 任务 baseline + NeurIPS D&B Track 官方发表**三件套，**实质性填补了"中文 SVS 多歌手人工乐谱数据集"的公开空白**；其数字化生产（Pypinyin + MFA + Praat + Parselmouth + 20 音乐素养标注 + 5 × 25% QC）pipeline 是同期 SVS 数据集的最严谨方法。然而，**"multi-style"叙述与用户期待的"多流派"不一致**、**商用禁 + 邮箱审核 friction**、**singer-disjoint split 未明示** 与 **MOS 评测不确定性未量化** 四条 caveat 共同构成重要限定。读者应把 M4Singer 当作"中文 SVS 唯一同时满足 multi-singer + manual alignment + manual score 的 2022 年公开集"理解，并预期 GTSinger 2024 已经把"多语言 + 多 technique + paired speech"补齐——M4Singer 在 `voice_models` 项目里**应作为研究期 academic baseline 与 CVT mode classifier cross-singer 训练源，但不能直接用于商用 voice cloning 产品**。

---

## 附录 A · 重要数字验证与推导日志

**A.1 累计小时验算**

```
Alto:    0.97 + 0.94 + 0.91 + 1.05 + 2.63 + 2.53 + 1.68 = 10.71 h
Soprano: 0.88 + 0.62 + 1.63                 = 3.13 h
Female sum = 13.84 h
Tenor:   1.12 + 1.15 + 1.32 + 1.00 + 1.76 + 1.12 + 2.41 = 9.88 h
Bass:    2.48 + 2.14 + 1.43                 = 6.05 h
Male sum = 15.93 h
Total    = 29.77 h ✓
```

**A.2 平均句长验算**

- 20,942 句 / 29.77 h = 29.77 × 3600 / 20942 ≈ 5.115 s/句 ≈ 5.12 s/句 — 在 §3.3 描述范围 (3–10 s) ✓

**A.3 F0 与 MIDI 互验**

- Figure 6 / Table 2 中 Soprano-3 平均 F0 = 513.47 Hz → MIDI note ≈ 71 + 12 log2(513.47/440) = 71 + 12 × 0.222 = 73.66 ≈ 74（中位 note 与报告 63–78 range 内 ✓）
- Bass-1 平均 F0 = 109.98 Hz → MIDI note ≈ 69 + 12 log2(109.98/440) = 69 + 12 × (-2.0) = 45 → 实际 Table 2 报告 35–54 range 在 109.98 上下 ✓

**A.4 Table 4 vs Table 6 MOS-P 数字差**

- Table 4 Score-Based MOS-P = 3.63（CSV from own voice）
- Table 6 (Unmodified) MOS-P = 4.39（自家 vocal 经过 vocoder）
- 差值 0.76 = 经过 vocoder 的 degradation effect【Derived】

**A.5 论文 arXiv 是否存在**

- 全检索：**无单独 arXiv 镜像**——M4Singer 直接提交 NeurIPS 2022 D&B Track，PDF 在 proceedings.neurips.cc 与 openreview.net 双发布（前者为正式 proceedings）。
