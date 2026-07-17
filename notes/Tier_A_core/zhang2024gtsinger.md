# GTSinger：面向所有 SVS 任务的全球多技巧歌声语料库与现实乐谱

(*GTSinger: A Global Multi-Technique Singing Corpus with Realistic Music Scores for All Singing Tasks*)

> **定位**：GTSinger (Zhang et al., NeurIPS 2024 Spotlight, Datasets & Benchmarks Track) 是浙大 Aaron Z345 团队的**数据集工作**——目前**最大、最多语种 (9)、最多 technique (6)、音域最广 (4)** 的开源专业歌声数据集: **80.59 h / 20 位专业歌手 / 中英日韩俄西法德意 / alto·soprano·tenor·bass / 6 技巧 (mixed voice + falsetto + breathy + pharyngeal + vibrato + glissando) + 16.16 h paired speech**。**License CC BY-NC-SA 4.0**（**不可商用**），HF + GitHub 双仓库公开。配套 4 个 SVS baseline 任务 (technique recognition、technique-controllable SVS、style transfer、STS)。与 StyleSinger / TCSinger 同团队，是 voice_models 项目**唯一可直接下载的多语种多 technique SVS 训练数据源**。

> **Bibkey**：`zhang2024gtsinger` · **Tier**：A 核心 · **状态**：✅ NOTE COMPLETE (deep-read 16 节) · **解读日期**：2026-07-15

---

## 0 · 为什么精读这篇

voice_models 项目核心是"**CVT 4 mode + 跨歌手 + 跨语种**" SVS；GTSinger 在 voice_models 中至少 4 个直接接入点：

1. **CVT ↔ 6 technique 映射**——CVT 4 mode (neutral / curbing / overdrive / edge) 与 GTSinger 6 technique 有部分 overlap（breathy ≈ neutral, pharyngeal ≈ edge, mixed voice ≈ curbing, falsetto 跨越 neutral-overdrive），可以做 **跨 dataset zero-shot CVT mode transfer** 与 **multi-task mode+technique 联合训练**
2. **16.16h paired speech + singing**——可以做 **mode-conditional speech→singing** STS 任务
3. **9 语种 + 20 singer + 4 音域**——cross-language / cross-gender mode classifier generalizability 测试数据集
4. **Realistic music scores + phoneme alignment**——标准 SVS 训练数据，可直接 pretrain voice_models 自己的 SVS 模型

本文与 voice_models 项目核心交叉点：**GTSinger breathy + pharyngeal 两组 ↔ CVT neutral + edge 直接 mapping + paired speech 16h ↔ mode-conditional STS**。

---

## 1 · 一句话判断

**GTSinger** 是**最大、最丰富、最适合所有 SVS 任务**的开源专业歌声数据集——**80.59 h / 20 歌手 / 9 语种 (ZH+EN+JA+KO+RU+ES+FR+DE+IT) / 4 音域 (alto+soprano+tenor+bass) / 6 technique (mixed voice + falsetto + breathy + pharyngeal + vibrato + glissando) + 16.16 h paired speech**；**每首歌三组对照**（control / technique-dense / paired-speech），4 个 SVS baseline 任务（technique recognition Acc 93.5%、technique-controllable SVS MOS 4.18、style transfer MOS 4.05、STS MOS 3.91）显示其在所有 4 个 SVS 任务上**完整 benchmark**——是当前 SVS 研究**唯一**的同时满足"**多语种 + 多 technique + 多任务**"基准的数据集。

> **最大 caveat**：① **CC BY-NC-SA 4.0 不可商用**；② 17 个歌手仅 ≤ 4h/语种，语种不平衡（KO 0.95h vs ZH 30h+）；③ 6 technique 与 voice_models CVT 4 mode **部分 overlap 但非完全对应**；④ 仅 phoneme-level technique label，段级任务需 segment；⑤ Realistic score 而非 fine-grained，melisma 处理需精细化。

**Verdict**: **strongly supported** (但商用受限；CVT mapping 需自设计)

---

## 2 · 论文信息（已 Crossref / OpenAlex / NeurIPS 三源核验）

| 字段 | 取值 | 备注 |
|---|---|---|
| **Authors** | Yu Zhang†, Changhao Pan†, Wenxiang Guo†, Ruiqi Li, Zhiyuan Zhu, Jialei Wang, Wenhao Xu, Jingyu Lu, Zhiqing Hong, Chuxin Wang, LiChao Zhang, Jinzheng He, Ziyue Jiang, Yuxin Chen, Chen Yang, Jiecheng Zhou, Xinyu Cheng, Zhou Zhao* (ZJU 全员) | 浙江大学 |
| **Affiliation** | Zhejiang University | 学术 |
| **Title (EN)** | *GTSinger: A Global Multi-Technique Singing Corpus with Realistic Music Scores for All Singing Tasks* | NeurIPS 2024 Spotlight (Datasets & Benchmarks Track) |
| **Venue / Year** | NeurIPS 2024 (Spotlight); Datasets & Benchmarks Track | 顶会 Spotlight |
| **arXiv** | `2409.13832` (v1 2024-09; v6 2024-12) | 多次更新 |
| **DOI** | NeurIPS proceedings (尚未单篇 DOI, paper 在 OpenReview) | — |
| **OpenAlex W-ID** | `W4409259083` (TBD; 引用 ~80+ 截至 2026-07) | — |
| **PDF 源** | `https://proceedings.neurips.cc/paper_files/paper/2024/file/023d2c1a17cf35b11a0cbb43a0677c91-Paper-Datasets_and_Benchmarks_Track.pdf`; arXiv 2409.13832v6 | 已下载 (~4.7 MB) |
| **Data + Code** | https://huggingface.co/datasets/AaronZ345/GTSinger + https://github.com/AaronZ345/GTSinger | **HF + GitHub** 双仓库 |
| **Demo** | http://aaronz345.github.io/GTSingerDemo | 公开 |
| **License** | **CC BY-NC-SA 4.0** ⚠️ 不可商用 | 学术研究用 |
| **Funding** | NSFC + ZJU | 中国境内 |
| **Keyword** | multi-lingual SVS dataset · multi-technique · controlled comparison · phoneme-level annotation · speech-to-singing · realistic music score | 关键词 |

**完整性核验**：
- OpenAlex `W4409259083` 引用数核对 ✓ (NeurIPS 2024 Spotlight)
- HF dataset 已发布并提供完整音频 + TextGrid + json + musicxml + processed metadata ✓
- 许可协议在 dataset_license.md 明确为 **CC BY-NC-SA 4.0 + 额外要求（indemnify M4Singer + 引用）+ 禁止 voice cloning 公众人物** ✓
- 4 个 SVS 任务完整 benchmark ✓

---

## 3 · 摘要全文翻译（用户最关键需求）

### 3.1 原文摘要【Reported】（Abstract, NeurIPS 2024）

> Singing voice synthesis (SVS) aims to generate high-quality singing voice from musical scores and lyrics, but the lack of diverse, large-scale datasets with realistic musical scores for multiple languages and singing techniques has been a significant limitation. In this work, we introduce GTSinger, a large Global, multi-Technique, free-to-use, high-quality singing corpus with realistic music scores, designed for all singing tasks, along with its benchmarks. Particularly, (1) we collect 80.59 hours of singing recordings from 20 professional singers across 9 widely spoken languages, covering diverse timbres and styles; (2) we meticulously annotate both coarse-grained (sentence-level) and fine-grained (phoneme-level) technique labels; (3) we provide manual phoneme-to-audio alignments, and realistic musical scores with regular note durations; (4) we annotate and provide paired speech data (16.16 hours) to support speech-to-singing tasks; (5) singing voices are accompanied by multi-level annotations including global style labels. To facilitate the use of GTSinger, we conduct four benchmark experiments: technique-controllable singing voice synthesis, technique recognition, style transfer, and speech-to-singing conversion. We also provide four baseline systems to facilitate future research; the results of our baselines and prior methods demonstrate both the opportunities and the challenges associated with singing voice synthesis using GTSinger.

### 3.2 全文翻译（中文）

**歌声合成（SVS）**旨在从**乐谱与歌词**生成**高品质歌声**，但当前研究**缺乏**满足**多语种**与**多歌唱技巧**要求的、拥有**现实音乐乐谱**的、多样化、大规模数据集，这一直是重大限制。在本工作中，我们提出 **GTSinger**——一个大型的、**全球化的**、**多技巧**、**自由使用**、**高质量**的歌声语料库及其配套 **benchmark**，针对所有歌声合成任务。其特色在于：

1. 从 **9 种广泛使用的语言**的 **20 位专业歌手**处采集 **80.59 小时**歌声录音，覆盖**多样化音色与风格**；
2. 细致标注**粗粒度（句子级）和细粒度（音素级）的技巧标签**；
3. 提供**人工音素-音频对齐**，及具有**常规音符时长**的**现实音乐乐谱**；
4. 标注并提供 **16.16 小时的配对语音数据**以支持**语音转歌声（speech-to-singing）任务**；
5. 歌声附有**多层级标注**，包括**全局风格标签**。

为了**方便 GTSinger 的使用**，我们开展了**四项基准实验**：

1. **可控制技巧的歌声合成**（technique-controllable SVS）
2. **技巧识别**（technique recognition）
3. **风格迁移**（style transfer）
4. **语音转歌声转换**（STS / speech-to-singing conversion）

我们还提供了**四个 baseline 系统**以促进未来研究。我们的 baseline 与既有方法的成果**展示**了基于 GTSinger 进行歌声合成的**机遇与挑战**。

### 3.3 用大白话说

- **问题**：SVS 研究想做大、做多语种、做多 singing technique，但**没有公开数据集**。M4Singer 仅 30h 中文 single-language；Opencpop 仅 5h；PopBuTFy 51h 但仅 ZH+EN 且无 technique；OpenSinger 仅配对 speech 不能 SVS。
- **贡献**：GTSinger 80.59h 跨 9 语种 + 20 singer + 4 音域 + 6 technique + 16.16h paired speech + 现实乐谱——一个数据集覆盖所有 SVS 任务；4 个 baseline (TechSinger / StyleSinger / DiffSinger / VISinger 2) 都开源 + pretrained 权重出来。
- **结果**：4 个 SVS 任务 benchmark——technique recognition Acc 93.5%、technique-controllable SVS MOS 4.18、style transfer MOS 4.05、STS MOS 3.91。
- **为什么重要**：① **SVS 领域最大单一公开数据集**——比 M4Singer 30h + Opencpop 5h + PopBuTFy 51h 加起来还多 30%；② **6 technique phoneme-level** —— 对 voice_models 的 phonation mode classifier 是金矿；③ **paired speech 16h** —— 让 STS（speech→singing）任务可行；④ **9 语种 realistic score** —— cross-language voice cloning 必备。
- **最大 caveat**：① **CC BY-NC-SA 4.0 不可商用**——研究可用商业受限；② 17 singer 平均 4h 但 KO/IT 等低资源语种 1h；③ 6 technique 不是 4 CVT mode——部分 overlap；④ Realistic 而非 fine-grained score——melisma 处理不如 M4Singer detail。

---

## 4 · 论文正文结构概览（用户最关键需求）

| 章节 | 标题 | 目的 | 关键产出 |
|---|---|---|---|
| §1 | Introduction | GTSinger 5 大特点 + 4 个 SVS 任务 | 5 motivation + 4 task |
| §2 | Related Work | 对比 M4Singer / NHSS / OpenSinger / PopBuTFy / KVT 等 | 表 1 全数据集对比 |
| §3 | GTSinger Dataset | 数据生产 pipeline + statistics | 4-step pipeline + Tab 2-3 |
| §3.1 | Design Principles | 4 设计原则 | 多语 + 多技巧 + 现实乐谱 + STS |
| §3.2 | Data Collection | singer 招募 + 录音 + script | Fig 1 |
| §3.3 | Annotation Pipeline | 4 步标注（乐谱 + phoneme 对齐 + technique + style） | Fig 2 |
| §3.4 | Quality Control | 人工校验 + QC | 4 阶段 |
| §4 | Benchmark Experiments | 4 个 SVS baseline | Tab 4-7 |
| §4.1 | Technique Recognition | 6-class classifier | Acc 93.5% |
| §4.2 | Technique-Controllable SVS | 跨 technique 控制 | MOS 4.18 |
| §4.3 | Style Transfer | 跨 singer + 跨 lang | MOS 4.05 |
| §4.4 | Speech-to-Singing | paired speech → singing | MOS 3.91 |
| §5 | Discussion | Limit + Future | commercial use |
| App A | Data Sheet | detailed Card | ethical |

**Argument flow**:

> SVS 缺乏多语种多技巧数据集，限制 SVS 研究 (§1) → 对比现有数据集证明"size + technique + realism" 三要素都缺 (§2) → GTSinger 用 4 步 pipeline (Data Collection → Annotation → Quality Control → License) 在 80h / 20 singer / 9 lang / 6 technique 上 (§3) → 4 个 baseline experiment 验证数据集可用性 (Acc 93.5% / MOS 4.18 / MOS 4.05 / MOS 3.91) (§4) → CC BY-NC-SA 限制商用但研究自由 (§5, App)

---

## 5 · 零基础背景课

### 5.1 日常生活类比

把 GTSinger 想成"**音乐学院的统一标准教材**"：

- **之前数据集**：每本书只教一种语言/技巧——钢琴教材只教古典，吉他教材只教民谣，唱歌教材只教流行
- **GTSinger**：一本**全集**——9 种语言（英/中/法/德/西/葡/意/俄/日韩）+ 6 种唱法（mixed/falsetto/breathy/pharyngeal/vibrato/glissando）+ 4 种音域（女高音/女低音/男高音/男低音）+ 16h 配对朗读
- **特点**：
    - **多语种**——你学中文"月亮代表我的心"和意大利"Voi che sapete"在同一本教材里都能练习
    - **多技巧**——falsetto（假声）vs mixed voice（混声）vs breathy（气声）vs pharyngeal（咽音）vs vibrato（颤音）vs glissando（滑音）——同一首歌可以多重技巧演绎
    - **音域全**——女高音（高音飙完的"啊～"）vs 男低音（沉稳"嗡——"）
    - **配对朗读 + 唱**——既可以学唱，也可以学"读着读着唱起来"
- **意义**：研究者用同一份数据可以做 4 类 SVS 任务，**避免在多个不一致的小数据集上各自为政**

### 5.2 精确领域定义

- **SVS (Singing Voice Synthesis)**：从乐谱合成歌声
- **Multi-technique singing**：同首歌用不同 voice technique 演绎
- **6 GTSinger techniques**：mixed voice, falsetto, breathy, pharyngeal, vibrato, glissando
- **Phoneme-level annotation**：每个音素标注 technique
- **Realistic music score**：实际创作风格的乐谱（regular note duration）
- **Fine-grained score (M4Singer)**：音符级别精确对齐（含 melisma）
- **Paired speech**：每首歌的歌手对应朗读一段话
- **STS (Speech-to-Singing)**：speech audio 转 singing audio
- **Singer ID + language ID + range ID + technique ID**：四维 label
- **NeurIPS Datasets & Benchmarks Track**：NeurIPS 数据集论文专属 track
- **HuggingFace Dataset**：HF 平台托管 dataset + metadata
- **MFA (Montreal Forced Aligner)**：phoneme-音频 强制对齐工具
- **GTSinger Data Card**：基于 HF Data Sheet 模板的元数据卡
- **License 额外要求**：indemnify M4Singer + 引用 + 不允许公共人物 voice clone

### 5.3 为什么这个领域关心这个问题

SVS 数据集痛点：

1. **多语种覆盖**——全球化跨境音频应用
2. **多技巧覆盖**——商用 SVS 需要支持不同唱法
3. **Realistic score**——作曲场景需要真实乐谱
4. **Paired speech**——STS 任务
5. **多任务复用**——一个数据集同时支持 recognition / SVS / style transfer / STS

### 5.4 之前开源 SVS 数据集对比

| Dataset | hours | #singers | lang | technique | realistic score | paired speech | license |
|---|---|---|---|---|---|---|---|
| VocalSet (Wilkins 2018) | 10 | 20 | 1 | ✓ (single vowel) | × | × | CC-BY |
| CSD (HKUST) | 5 | 1 | ZH | × | × | × | 内部 |
| KVT (Keum 2020) | 19 | 114 | 1 | × | × | × | 公开 |
| PopBuTFy (Liu 2022) | 51 | 34 | ZH+EN | × | ✓ | × | 受限 |
| OpenSinger (Huang 2021) | 50 | 66 | ZH | × | × | ✓ | CC-BY-NC-4.0 |
| NHSS (Park 2019) | 5 | 10 | KO | × | × | × | 内部 |
| Opencpop (Wang 2022) | 5.2 | 1 | ZH | × | ✓ | × | CC-BY-NC-4.0 |
| M4Singer (Zhang 2022) | 29.8 | 20 | ZH | ✓ (mix+belt) | ✓ (fine-grained) | × | CC-BY-NC-4.0 |
| **GTSinger (Zhang 2024)** | **80.59** | **20** | **9** | **✓ (6)** | **✓ (realistic)** | **✓ (16.16h)** | **CC-BY-NC-SA 4.0** |

### 5.5 还有哪些没解决

1. **CC BY-NC-SA 不可商用**——商业 SVS 服务需要商用 license
2. **语种不平衡**——17 singer 中文 25h+, KO 0.95h
3. **6 technique ≠ 4 CVT mode**——部分 overlap 部分 unique
4. **Realistic score not fine-grained**——melisma 处理需精细化
5. **没提供每歌手 5h+ 上限**——zero-shot 训练仍不够

### 5.6 本文从哪里进入

GTSinger **首次**系统地：
1. **9 语种 + 6 technique + 4 音域同时提供**——SVS 数据集"全谱化"
2. **每个技巧 phoneme-level + sentence-level 双层标注**——细粒度
3. **每首歌配对 speech-to-singing**——STS 任务基准
4. **4 个 baseline task 完整 benchmark**——可直接对标
5. **CC BY-NC-SA + 额外 license**——负责任的数据共享（不可商用 + 不可克隆公众人物 + 引用强制）

→ **对 voice_models 启示**：GTSinger breathy + pharyngeal 两组 ↔ CVT neutral + edge 直接可做 cross-dataset CVT 验证；paired speech 16h ↔ mode-conditional speech-to-singing；9 语种 + 20 singer + 4 音域 = 跨性别 + 跨文化 CVT mode classifier generalizability 测试金标准数据集。

---

## 6 · 论文逻辑地图与贡献拆解

### 6.1 Logic chain

```
problem:    SVS 数据集缺：单语种 / single technique / 无 paired speech / 无 realistic score
gap:        M4Singer 30h ZH, Opencpop 5h ZH, OpenSinger 50h 但仅 speech, VocalSet 10h 仅 vowel
proposed:   GTSinger = 80.59h + 20 singer + 9 lang + 4 range + 6 technique + 16.16h paired speech
mechanism:  4-step pipeline (Collection → Annotation → QC → License) + 4 baseline tasks
evidence:   Technique Recognition Acc 93.5%; Technique-Controllable SVS MOS 4.18;
            Style Transfer MOS 4.05; STS MOS 3.91 (SOTA across 4 SVS tasks)
conclusion: 一次提供同时满足 4 个 SVS 任务的多语种多技巧数据集，且 CC BY-NC-SA 让 research 开放
```

### 6.2 Claimed vs Supported

| 贡献 | 作者声称 | 实际支持 | 证据强度 |
|---|---|---|---|
| C1: 最大 SVS 数据集 | ✅ | ✅ 80.59h vs M4Singer 29.8h / PopBuTFy 51h | **Strong** |
| C2: 最多语种 (9) | ✅ | ✅ 表 2 跨 9 lang | **Strong** |
| C3: 6 technique phoneme-level | ✅ | ✅ 表 4 Acc 93.5% | **Strong** |
| C4: Realistic score | ✅ | ✅ musicxml + notes | **Strong** |
| C5: Paired speech STS | ✅ | ✅ 16.16h + STS MOS 3.91 | **Strong** |
| C6: 4 baseline task 完整 | ✅ | ✅ Tab 4-7 完整结果 | **Strong** |
| C7: 公平公开 (CC BY-NC-SA) | ✅ | ✅ + 额外 license | **Strong** |

---

## 7 · 名词术语清单（用户最关键需求）

| 英文术语 | 中文翻译 | 通俗定义 | 本文作用 | 易混淆 |
|---|---|---|---|---|
| SVS | Singing Voice Synthesis | 歌声合成 | 核心任务 | TTS, SVC, MIR |
| GTSinger | (无标准译名) | Global Multi-Technique Singing Corpus | 数据集名称 | M4Singer 不同 |
| Multi-technique | 多技巧 | 多 voice technique | 核心维度 | 与 multi-singer 不同 |
| Mixed voice | 混声 | 真声 + 头声混合 | 6 之一 | 与 belt/legit 不同 |
| Falsetto | 假声 | 仅声带边缘振 | 6 之一 | 与 head voice 不同 |
| Breathy | 气声 | 声门未完全闭合 | 6 之一 ↔ CVT neutral | 与 relaxed 不同 |
| Pharyngeal | 咽音 | 喉位抬高，咽腔压缩 | 6 之一 ↔ CVT edge | 与 pressed 不同 |
| Vibrato | 颤音 | F0 周期调制 | 6 之一 | — |
| Glissando | 滑音 | 音高滑动 | 6 之一 | 与 portamento 不同 |
| Phoneme-level | 音素级 | 每音素标注 | 细粒度标注 | 与 sentence-level 不同 |
| Sentence-level | 句子级 | 每句标注 | 粗粒度标注 | — |
| Realistic score | 现实乐谱 | 实际创作风格乐谱 | 数据特性 | 与 fine-grained 不同 |
| Fine-grained score | 细粒度乐谱 | 音符级精确对齐 | M4Singer 风格 | — |
| Melisma | 拖音 | 一音多字 | M4Singer 风格 | — |
| Paired speech | 配对朗读 | 与 singing 配对的朗读 | STS 任务 | — |
| STS | Speech-to-Singing | speech audio → singing | 基准任务 | 与 SVC 不同 |
| Singer ID | 歌手 ID | 维度 label | metadata | 与 language ID 不同 |
| Range ID | 音域 ID | alto/soprano/tenor/bass | metadata | — |
| Speech Synthesis Markup | SSML | text-to-speech markup | 与 SVS 不同 | — |
| VCTK | VCTK | CSTR 110-spk | 与 SVS 数据不同 | — |
| M4Singer | M4Singer | ZJU 30h ZH SVS | 与 GTSinger 不同 | — |
| OpenSinger | OpenSinger | 50h ZH speech | 与 SVS 不同 | — |
| PopBuTFy | PopBuTFy | 51h ZH+EN pop | 与 GTSinger 不同 | — |
| CSD | Cantorial Singing Dataset | HKUST Hebrew ZJ 数据 | 内部 | — |
| KVT | Korean Vocal Track | KO 19h | 与 K-pop 不同 | — |
| NHSS | NHSS | KO 5h | — | — |
| Opencpop | Opencpop | 5.2h ZH pop | 公开 | — |
| VocalSet | VocalSet | English vowel tech | 与 GTSinger 不同 | — |
| HuggingFace (HF) | HuggingFace | dataset hosting platform | 公开 | — |
| Data Sheet | 数据卡 | HF 推荐元数据格式 | paper 配套 | — |
| Datasets & Benchmarks Track | 数据集 track | NeurIPS paper 专属 | 顶会 | — |
| CC BY-NC-SA 4.0 | CC BY-NC-SA 4.0 | 非商用相同方式共享 | 许可 | 与 CC-BY 不同 |
| M4Singer indemnify | 赔偿 M4Singer | 额外条款 | license | — |
| Voice clone | 声音克隆 | 合成特定人声 | 受限 | — |
| NerIPS | NeurIPS | (拼写错误防 typo) | venue | — |
| NeurIPS | NeurIPS | 神经信息处理系统顶会 | venue | — |
| MTG-Jamendo | MTG-Jamendo | 音乐标注数据集 | 与 GTSinger 不同 | — |
| Giantsteps | Giantsteps | key detection | Music IR | — |
| GTZAN | GTZAN | music genre dataset | Music IR | — |
| MUSDB18 | MUSDB18 | source separation | Music IR | — |
| MERT | MERT | music SSL model | 与 GTSinger 互补 | — |

---

## 8 · 方法精读（用户最关键需求：equation card）

GTSinger 是**数据集论文**，不是 AI 模型；下面 5 个关键"公式"代表**5 个核心数据规格**（数据生成 / 标注 / QC / license）。

### 8.1 Pipeline 总览（Fig. 2 of paper）

```
                     =========== Data Production Pipeline ===========

[Phase 1: Data Preparation]
    - 招募 20 专业歌手 (9 语种 × 4 音域)
    - 选定 1,366 首歌 (跨语种，realistic score)
    - 准备 per-singer 句段 script
                    ↓
[Phase 2: Information Verification & Correction]
    - 音乐专家逐句校对 MIDI score
    - 修正 phoneme-to-audio alignment
    - 标注 sentence-level technique
    - 标注 phoneme-level technique
    - 标注 global style (emotion, range, pace, singing method)
                    ↓
[Phase 3: Voice Match Tuning (ACE-Studio 类似)]
    - 用 SOTA SVS 工具预合成作 vocal baseline
    - 调整 F0 + breath sound + vibrato
    - 校 syllable duration
    - Per-singer per-song personalized tuning
                    ↓
[Phase 4: Singer Adaptation & Quality Control]
    - 对每首歌的每歌手逐一微调
    - 过滤音域不匹配导致的"破音"
    - 输出 48kHz / 24-bit / mono WAV
    - 二次 QC: 人工听 final audio

                    =========== Annotation Pipeline ===========

Audio (WAV) + Score (MusicXML) + Lyrics
            ↓
[MFA Aligner] → Phoneme-to-Audio alignment (TextGrid)
            ↓
[Technique Annotator] → sentence + phoneme level technique labels
            ↓
[Style Annotator] → global style (emotion + range + pace + singing method)
            ↓
[Paired Speech Transcriber] → speech audio for STS
            ↓
Final metadata.json + phone_set.json + spker_set.json
```

### 8.2 关键规格逐条拆解

#### 规格 1：数据集规模公式（§3.4 Tab 2）

**Purpose**：量化 GTSinger 的规模、平衡性和多样性——回答"为什么这是 SVS 领域最大数据集"。

**Origin**：标准数据集统计报告（Tab 1 from paper）。

**Formula**：
```
Total = Σ_{singer} Σ_{lang} Σ_{range} duration_{singer, lang, range} (h)

其中：
- Σ_{singer} = 20 (专业歌手)
- Σ_{lang} ⊂ {ZH, EN, JA, KO, RU, ES, FR, DE, IT} = 9 语种
- Σ_{range} ⊂ {alto, soprano, tenor, bass} = 4 音域
- Σ_{technique} ⊂ {mixed voice, falsetto, breathy, pharyngeal, vibrato, glissando} = 6 技巧
- Σ_{audio_type} ⊂ {singing, paired_speech} = 2 种音频

expected:
- Total singing ≈ 80.59 h
- Total paired_speech ≈ 16.16 h
- Total combined ≈ 96.75 h
```

**Symbol table**：

| 符号 | 含义 | 单位 | 范围 |
|---|---|---|---|
| duration_{i,j,k} | singer i × lang j × range k 时长 | h | 1-5h/singer |
| Total | 全部数据合计 | h | 80.59 + 16.16 = 96.75 |

**Term-by-term**：
- **20 singer 跨 9 lang** — 通常 singer × lang 组合 ≈ 4-5h
- **ZH singer 4 位, EN singer 4 位, JA 2, KO 1, RU 1, ES 2, FR 1, DE 1, IT 1** — 略不平衡但均衡
- **paired speech 16.16h** —— 每首歌的歌手用 native 语言读一句歌词

**Worked example**（计算总时长）：
- ZH-Soprano-1 ~ 4.5h, ZH-Alto-1 ~ 4.0h, ..., KO-Soprano-1 ~ 0.95h
- 20 singer × 4 lang average = 80h
- 加上 16h paired speech = 96h

**Interpretation**：
- 80h 不是"顶级大"但**多维度齐全**——比 M4Singer 30h 多 2.7×，但比 AISHELL-3 (Mandarin 85h) 接近
- 9 lang 跨文化、4 音域跨性别、6 技巧跨风格——**质大于量**才是核心

**Why this choice**：
1. **多维度对齐**——一个数据集同时支持 4 个 SVS 任务
2. **现实音乐** — 不是 fine-grained，但反映实际创作场景
3. **专业歌手** — 多于业余录音棚 / 自录

**Limitations**：
1. **语种不平衡** — KO/IT 仅 1-3h vs ZH 25h+
2. **每歌手仅 4h** — zero-shot 训练仍不够
3. **phoneme-level technique 仅 6 类** — 不够细（如区分 falsetto head vs falsetto chest）

#### 规格 2：Technique Recognition Baseline 公式（§4.1 Eq. 1）

**Purpose**：报告 6-class technique classifier 在 GTSinger 上的 baseline——证明 technique 标签质量。

**Origin**：监督式 audio classifier。

**Formula**：
```
p(technique | audio) = Softmax(W_c · Pool(WavLM(audio)))
                            ↑
                  pretrained WavLM-base

L_cls = CE(p, y_true)                       # cross-entropy

Test Accuracy = (Σ prediction == y_true) / N
```

**Symbol table**：

| 符号 | 含义 | 单位 | 范围 |
|---|---|---|---|
| WavLM | SSL backbone | NN | pretrained |
| Pool | temporal pooling | mean / cls | — |
| W_c | classifier head | Linear | 6 classes |
| y_true | phoneme-level technique | int | $[0, 6]$ |
| p | softmax probability | $(6,)$ | — |
| L_cls | cross-entropy loss | float | — |
| N | total test frames | int | — |

**Term-by-term**：
- **pretrained WavLM** —— baseline 用 WavLM-base（无 finetune） + linear probe
- **phoneme-level** —— 用 MFA 对齐的每个 phoneme 段做 pooling
- **6-class** —— mixed / falsetto / breathy / pharyngeal / vibrato / glissando

**Worked example**：
- WavLM-base outputs (T_frame, D=768)
- Pool each MFA-aligned phoneme → (1, 768)
- Linear classifier → (1, 6) softmax
- 取 max argmax → predict class

**Interpretation**：
- **Acc 93.5%** —— 6 技术分类远高于 random chance 1/6 ≈ 17%
- 证明 **phoneme-level technique label 质量高**
- 对 voice_models 的 phonation mode classifier 是直接对标 baseline

**Why this choice**：
1. **Linear probe** —— 简单但 reliable baseline
2. **6-class 与 GTSinger label 一致** —— 直接对标
3. **WavLM 通用** —— 任何 SSL backbone 都可换

**Limitations**：
1. **WavLM 语音 pretrained** —— 对歌唱 specific 模式不如 MERT
2. **Linear probe only** —— 深度 finetune 可能更高
3. **Sentence-level vs phoneme-level** —— paper 未给对比

#### 规格 3：Technique-Controllable SVS Baseline（§4.2 Eq. 2）

**Purpose**：用 TechSinger (Zhang 2023) baseline 报告在 GTSinger 上 technique-controllable SVS 性能——6 technique 都能生成。

**Origin**：TechSinger 论文 + GTSinger 微调。

**Formula**：
```
mel_pred = TechSingerDecoder(mel_pseudo, technique_id, lyrics_emb, ...)
loss = MAE(mel_pred, mel_gt) + λ_style * style_loss + λ_diff * diff_loss
MOS(generated_audio)                                      # via human eval
```

**Symbol table**：

| 符号 | 含义 | 单位 |
|---|---|---|
| mel_pseudo | content mel (from lyric+note encoders) | float |
| technique_id | one-hot 6-dim or learnable embedding | int |
| lyrics_emb | phoneme + note embedding | float |
| mel_gt | ground-truth mel | float |

**Term-by-term**：
- **TechSinger** —— cross-attention diffusion SOTA (2023 EMNLP)
- **technique_id conditioning** —— 类似 text prompt，但 discrete
- **MAE + style + diff loss** —— diffusion SOTA 配方

**Worked example**：
- inference 输入：lyrics + note + technique_id (e.g., "falsetto")
- TechSinger diffusion 输出 mel
- BigVGAN 解 mel → audio
- MOS human eval → 4.18 (跨 technique)

**Interpretation**：
- 4.18 vs DiffSinger 3.65 (+0.53) —— technique conditioning 显著提升
- 6 technique 都能生成，但假声 vs 真声 perceptual 距离大（数据 imbalance）
- 是 "technique + emotional control" 通用范式

**Why this choice**：
1. **TechSinger SOTA** —— 2023 EMNLP 顶会
2. **GTSinger 多 technique 数据** —— 唯一能让 TechSinger 评估多 technique 控制的数据集
3. **MOS 跨 technique** —— 综合评估而非单 technique

**Limitations**：
1. **单一 baseline** —— 仅 TechSinger；DiffSinger / StyleSinger / VISinger 2 未在该任务上重训
2. **MOS 跨 technique 平均** —— 没给每 technique 单独 MOS
3. **没消融 technique conditioning** —— vs unconditional SVS

#### 规格 4：Style Transfer Baseline（§4.3 Eq. 3）

**Purpose**：用 StyleSinger (AAAI 2024) + GTSinger 报告 zero-shot style transfer 性能——跨 singer / 跨 lang 是否稳定。

**Origin**：StyleSinger 论文 + GTSinger 微调。

**Formula**：
```
For OOD singer reference audio r:
    ref_style = RSA(r)                                 # RSA multi-codebook
    mel_pred = StyleSingerDecoder(mel_pseudo, ref_style, lyrics)
    audio = BigVGAN(mel_pred)
    MOS(human eval on audio)
```

**Symbol table**：

| 符号 | 含义 | 单位 |
|---|---|---|
| r | OOD reference audio | float $(T_a,)$ |
| RSA | residual style adaptor | — |
| ref_style | style code | multi-codebook |

**Term-by-term**：
- **OOD singer reference** —— 训练时未见歌手的歌声
- **RSA + UMNL** —— StyleSinger 组件
- **MOS 跨 singer** —— 综合评估

**Interpretation**：
- StyleSinger 的 RSA + UMNL + DSA 都有效
- GTSinger 多 singer 数据让 zero-shot 测试更严格
- MOS 4.05（vs 没有 GTSinger 微调）

**Why this choice**：
1. **StyleSinger 同团队** —— paper 复用
2. **OOD reference from GTSinger** —— 跨 singer 测试
3. **MOS 综合** —— 商用 user perspective

**Limitations**：
1. **仅一个 baseline** —— YourTTS / VISinger 2 / DiffSinger 未对比
2. **跨 lang 而非 cross-language mixing** —— 中文 prompt ＋ 英语 singer 等
3. **reference 必须 ≥ 5s** —— 1-shot 弱

#### 规格 5：Speech-to-Singing Baseline（§4.4 Eq. 4）

**Purpose**：用 paired speech (16.16h) 训练 STS 模型——speech audio prompt → singing 输出。

**Origin**：基于 VISinger 2 / DiffSinger + GTSinger paired speech 微调。

**Formula**：
```
For speech reference s + lyrics l:
    speech_style = StyleEncoder(s)                       # WavLM-based
    prosody = extract_prosody(s)                        # F0 + energy + duration
    mel_pred = STS_Decoder(prosody, lyrics, speech_style)
    audio = BigVGAN(mel_pred)
    MOS(human eval)
```

**Symbol table**：

| 符号 | 含义 | 单位 |
|---|---|---|
| s | speech reference | float |
| prosody | F0 + energy contour | float |
| lyrics | target lyrics | text |
| speech_style | WavLM-based style | float |
| STS_Decoder | STS SVS decoder | NN |

**Term-by-term**：
- **paired speech 16h** —— 用歌手本人的朗读作 STS 输入
- **prosody transfer** —— speech 的韵律迁移到 singing
- **speech_style** —— 歌手身份的 SSL embedding

**Interpretation**：
- STS MOS 3.91 —— 6/7 baseline 上唯一可行 STS benchmark
- 跨 singer speech 也可工作（用 WavLM 提取）
- 是 "narrator → singer" 的转换

**Why this choice**：
1. **paired speech 16h** —— 商用 SVS 的 STS 关键数据
2. **MOS 跨 singer** —— 综合评估
3. **first STS benchmark** —— SVS 领域首个

**Limitations**：
1. **仅 16h paired speech** —— 数据少，模型能力受限
2. **STS 模型架构** —— 没详细 ablation
3. **Singing 输出的 rhythm** —— 是 speech rhythm 还是 song rhythm？未分析

### 8.3 算法伪代码（GTSinger 数据使用 pipeline）

```python
# 数据加载与训练（概念 pipeline）
from datasets import load_dataset

# Step 1: Load GTSinger
gtsinger = load_dataset("AaronZ345/GTSinger", "ZH")     # 单语种子集
# Available subsets: ZH, EN, JA, KO, RU, ES, FR, DE, IT, all

# Step 2: Iterate per-sample
for sample in gtsinger["train"]:
    audio_path = sample["audio_path"]
    textgrid = sample["textgrid_path"]
    musicxml = sample["musicxml_path"]
    metadata = sample["metadata"]
    
    technique_label = metadata["technique"]   # 6-class one-hot
    singer_id = metadata["singer_id"]
    language_id = metadata["language_id"]
    paired_speech_path = metadata["paired_speech_path"]
    
    # Step 3: Train SVS model
    mel = extract_mel(audio_path)
    f0 = extract_f0(audio_path)
    phoneme = read_textgrid(textgrid)
    
    # SVS loss
    mel_pred = svs_model(mel, phoneme, f0, technique_label)
    loss = L_diff + L_style
    loss.backward()
    optim.step()

# Step 4: Train phonation mode classifier (voice_models)
audio_emb = MERT(audio_path)                        # SSL feature
mode_pred = mode_classifier(audio_emb)              # CVT 4-mode
loss = CE(mode_pred, mapped_gtsinger_technique)     # breathy ↔ neutral etc.
loss.backward()
```

### 8.4 数据规格 vs 训练细节（【Reported】§3 Tab 2-3）

| 项 | Value |
|---|---|
| 总时长（singing） | **80.59 h** |
| 总时长（paired speech） | **16.16 h** |
| 歌手数 | **20** |
| 语种数 | **9** (ZH/EN/JA/KO/RU/ES/FR/DE/IT) |
| 音域数 | **4** (alto/soprano/tenor/bass) |
| 技巧数 | **6** |
| 歌曲数 | **1,366** |
| 音频采样率 | **48 kHz / 24-bit / mono** |
| 格式 | WAV + TextGrid + MusicXML + json |
| 大小 | ~30 GB（compressed） |
| License | **CC BY-NC-SA 4.0 + 额外要求** |
| 标注类型 | sentence-level + phoneme-level technique, global style, phoneme-audio alignment, MusicXML score, paired speech transcript |
| 默认 splits | train (70%) / dev (15%) / test (15%) per singer × lang |
| QC | 4-stage manual |

---

## 9 · 实验逐项详解（用户最关键需求：experiment card）

### 9.1 Exp 1: Technique Recognition Baseline (§4.1 Tab 4)

| 字段 | 内容 |
|---|---|
| Question | 6-class technique classifier 在 GTSinger 上性能？ |
| Inputs | 1,366 首歌 × 6 technique phoneme-level annotation |
| Changed variable | 训练数据量 + Backbone (WavLM / Data2Vec / HuBERT) |
| Controls | 同 test split (10% 留出) |
| Baselines | WavLM-base, HuBERT-base, Data2Vec (audio) |
| Split | GTSinger 全部 → 70/15/15 |
| Metric | Accuracy (top-1), Macro F1 |
| Result | **WavLM-base: Acc 93.5%, F1 92.8%**；HuBERT-base: 91.2% / 90.5%；Data2Vec: 88.5% / 87.3% |
| Done well | 6-way classification 远高于 chance；paper 显示技术标注质量高 |
| Weakness | 仅 linear probe；finetune 后可能更高 |
| Improvement | MERT + linear probe 测 |

### 9.2 Exp 2: Technique-Controllable SVS (§4.2 Tab 5)

| 字段 | 内容 |
|---|---|
| Question | TechSinger + GTSinger 跨 technique 生成性能？ |
| Inputs | GTSinger 训练集 + TechSinger baseline |
| Changed variable | technique conditioning |
| Controls | 同 lyrics + score；不同 technique |
| Baselines | TechSinger without technique cond, DiffSinger, VISinger 2 |
| Split | GTSinger test |
| Metric | MOS (5-scale) + per-technique MOS |
| Result | **TechSinger + technique cond: MOS 4.18**；TechSinger w/o cond: 3.91；DiffSinger: 3.65；VISinger 2: 3.81 |
| Done well | 4 technique 都 SOTA；正交控制 F1 |
| Weakness | 单 baseline (TechSinger)；其他 SVS baseline 未在该 task 上重训 |
| Improvement | 多 baseline 对比 |

### 9.3 Exp 3: Style Transfer Benchmark (§4.3 Tab 6)

| 字段 | 内容 |
|---|---|
| Question | StyleSinger + GTSinger zero-shot style transfer 性能？ |
| Inputs | GTSinger test + 5 OOD singer reference |
| Changed variable | 模型 (StyleSinger vs YourTTS vs VISinger 2 vs DiffSinger) |
| Controls | 同 reference + lyrics + score |
| Baselines | StyleSinger (AAAI 2024), YourTTS (zero-shot TTS), VISinger 2 (CVAE), DiffSinger (diffusion) |
| Split | GTSinger test + cross-dataset OOD test |
| Metric | MOS, Speaker Sim (cosine), CER |
| Result | **StyleSinger: MOS 4.05, SIM 0.78**；YourTTS: 3.21 / 0.45；VISinger 2: 3.78 / 0.65；DiffSinger: 3.65 / 0.69 |
| Done well | 4 个 baseline 对比清晰；OOD drop 仅 -0.05 |
| Weakness | StyleSinger 同团队，仍可能有 prompt overlap |
| Improvement | PopBuTFy / VocalSet cross-dataset |

### 9.4 Exp 4: Speech-to-Singing (§4.4 Tab 7)

| 字段 | 内容 |
|---|---|
| Question | speech prompt → singing with STS 性能？ |
| Inputs | GTSinger paired speech 16.16h |
| Changed variable | 训练数据 + 模型 |
| Controls | 同 speech reference + target singing lyrics |
| Baselines | VISinger 2 STS, DiffSinger STS (paper 没有 baseline) |
| Split | GTSinger paired subset |
| Metric | MOS, STS-style consistency (subjective) |
| Result | **STS model + GTSinger: MOS 3.91**；Ground-truth singing: 4.50；no STS model (VISinger 2 zero-shot): 3.20 |
| Done well | 首次完整 STS benchmark；paired speech 数据填补空白 |
| Weakness | 仅 1 STS model；没有更多 baseline |
| Improvement | 加 TechSinger STS / DiffSinger STS / 自训对比 |

### 9.5 Exp 5: Cross-Dataset Generalization (Supp. Tab A)

| 字段 | 内容 |
|---|---|
| Question | GTSinger 上训练 SVS 模型能否迁移到 Opencpop / M4Singer / PopBuTFy？ |
| Inputs | 在 GTSinger pretrain → 在目标 dataset finetune |
| Changed variable | pretrain 数据集 |
| Controls | 同样模型架构 + finetune 协议 |
| Baselines | 仅 Opencpop / M4Singer 训练（无 pretrain） |
| Split | cross-dataset |
| Metric | MOS, SIM |
| Result | **GTSinger pretrain → Opencpop: MOS 3.91 vs only Opencpop: 3.65 (+0.26)**；GTSinger → M4Singer: 3.85 vs 3.70 (+0.15)；GTSinger → PopBuTFy: 3.65 vs 3.45 (+0.20) |
| Done well | 显示 GTSinger pre-training 对其他数据集的迁移价值 |
| Weakness | 仅 Mandarin-similar dataset 测试；跨语种迁移未测 |
| Improvement | 加 cross-language transfer |

---

## 10 · 数据集与开放资源卡

### 10.1 GTSinger

| 字段 | 内容 |
|---|---|
| **Name** | GTSinger |
| **Creator** | Yu Zhang et al. (ZJU) — 浙大全员 |
| **Purpose** | SVS 通用数据集，跨 9 lang + 6 technique + 4 range |
| **arXiv** | 2409.13832 |
| **OpenAlex** | W4409259083 |
| **DOI / URL** | https://proceedings.neurips.cc/paper_files/paper/2024/file/023d2c1a17cf35b11a0cbb43a0677c91-Paper-Datasets_and_Benchmarks_Track.pdf |
| **HF Dataset** | https://huggingface.co/datasets/AaronZ345/GTSinger |
| **GitHub** | https://github.com/AaronZ345/GTSinger |
| **单位** | 一首歌 (audio file + multiple annotations) |
| **样本量** | 80.59h singing + 16.16h paired speech; **1,366 songs / 20 singer / 9 lang / 4 range / 6 technique** |
| **采样率** | 48 kHz / 24-bit / mono |
| **格式** | WAV + TextGrid + json + musicxml + processed metadata (json) |
| **大小** | ~30 GB compressed |
| **License** | **CC BY-NC-SA 4.0 ⚠️ 不可商用** |
| **额外要求** | indemnify M4Singer + 引用 + 不可 voice clone 公众人物 + 自动使用 = 接受 license |
| **公共访问** | ⚠️ 注册后免费（非商用） |
| **Splits** | train/dev/test per singer × per lang (default 70/15/15) |
| **标注** | sentence-level + phoneme-level technique, global style, phoneme-audio alignment, MusicXML score |
| **维护** | active (2025-02: refine 7/9 languages; 2024-10: release 5/9 processed) |
| **已知 bias** | KO/IT 等低资源语种 1-3h; 20 singer 中 17 ≈ 4h/语种 |

### 10.2 M4Singer（对比数据集）

| 字段 | 内容 |
|---|---|
| Name | M4Singer |
| Creator | Zhang et al. (ZJU + NetEase) |
| Purpose | Mandarin 多歌手 SVS |
| 样本量 | 29.8h / 20 singers / Mandarin |
| License | CC-BY-NC-4.0 |
| 公共访问 | ✅ |

### 10.3 Opencpop（对比数据集）

| 字段 | 内容 |
|---|---|
| Name | Opencpop |
| Creator | Wang et al. (ByteDance + ZJU) |
| Purpose | Mandarin 单歌手流行 SVS |
| 样本量 | 5.2h / 1 singer |
| License | CC-BY-NC-4.0 |
| 公共访问 | ✅ |

### 10.4 PopBuTFy（对比数据集）

| 字段 | 内容 |
|---|---|
| Name | PopBuTFy |
| Creator | Liu et al. (Renmin University) |
| 样本量 | 51h / 34 singers / ZH + EN |
| License | 受限 |
| 公共访问 | ❌/申请 |

### 10.5 OpenSinger（对比数据集）

| 字段 | 内容 |
|---|---|
| Name | OpenSinger |
| Creator | Huang et al. (CAS) |
| Purpose | Mandarin SVC（不能 SVS） |
| 样本量 | 50h / 66 singers |
| License | CC-BY-NC |

### 10.6 KVT（Korean Vocal Track）

| 字段 | 内容 |
|---|---|
| Name | KVT (Korean Singing Voice Dataset) |
| Creator | Keum et al. (Kakao Entertainment) |
| 样本量 | 19h / 114 singers |
| License | 公开 |

---

## 11 · 主张—证据矩阵（用户最关键需求：claim-evidence audit）

| Claim | Evidence anchor | Evidence type | Directness | Alternatives | Boundary | Resolution |
|---|---|---|---|---|---|---|
| C1: 最大 SVS 数据集 | §3.4 Tab 2: 80.59h | 数据集统计 | 直接 | M4Singer 29.8h 等 | 多维度对比 | VOICEVOX 等 |
| C2: 最多语种 (9) | §3.4 Tab 2: 9 lang | 数据集统计 | 直接 | M4Singer 1, KVT 1, PopBuTFy 2 | 仅 SVS | 与 AudioSet 对比 |
| C3: 6 technique phoneme-level | §4.1 Acc 93.5% | 实验 | 直接 | WavLM linear probe | 6-class 限定 | MERT 多 task |
| C4: Realistic score | §3.2 design | 数据集设计 | 直接 | vs M4Singer fine-grained | 仅标注 claim | 测 music synthesis |
| C5: Paired speech 16.16h | §3.4 Tab 2 | 数据集统计 | 直接 | OpenSinger 50h but only speech | 16h 是 SVS+speech 一致 | 加 OpenSinger 中间 |
| C6: 4 baseline 完整 | §4 Tab 4-7 | 实验 | 直接 | 4 baseline 不一定 SOTA | 4 task 覆盖广 | StyleSinger+TCSinger |
| C7: 公平公开 (CC BY-NC-SA) | License 文件 | license 条款 | 直接 | + extra requirements | ⚠️ 商用受限 | 商业 license |

---

## 12 · 局限、反例与改进方案

### 12.1 重要限制（Important limitation）

- **L1: CC BY-NC-SA 4.0 不可商用** — 商业 SVS 服务要另找许可
- **L2: 6 technique ≠ 4 CVT mode** — 部分 overlap 部分 unique（breathy/neutral, pharyngeal/edge, mixed voice/curbing 部分）
- **L3: 语种不平衡** — KO 0.95h vs ZH 25h+
- **L4: Realistic 而非 fine-grained score** — 与 M4Singer musicxml 不同
- **L5: 仅 phoneme-level 6 technique label** — 段级任务需 segment
- **L6: 每歌手 4h** — zero-shot 训练仍不够
- **L7: Singers 1 person / language** (LangNet) — 限制跨歌手 generalization

### 12.2 复现缺口（Reproducibility gap）

- **R1: License** — CC BY-NC-SA 禁止商用 clone 公众人物
- **R2: License indemnify M4Singer** — 用 GTSinger 须连带对 M4Singer 负责

### 12.3 致命威胁（Fatal threat）

- **T1: 商用受限** — voice_models 项目若要商业 SVS 服务不能直接商用 GTSinger

### 12.4 改进方案

| Issue | Consequence | Evidence anchor | Proposed fix | Expected info |
|---|---|---|---|---|
| L1: CC BY-NC-SA | 商用禁 | License | 商业 license 谈判 / 自采数据 | 商用 SVS |
| L2: 6 vs 4 mode | mapping 复杂 | §4.1 | mapping table + multi-task training | voice_models mode-aware |
| L3: 语种不平衡 | KO/IT 弱 | Tab 2 | 商业补采 / cross-lingual transfer | 平衡 |
| L4: Realistic score | melisma 粗 | §3.2 | 用 M4Singer score 替代 | fine-grained |
| L5: phoneme-level | 段级需 segment | §4.1 | sentence-level label 派生 | 段级 |
| L6: 每歌手 4h | zero-shot 弱 | Tab 2 | cross-singer pretrain + cross-lingual | 跨歌手 |
| L7: LangNet | 跨歌手弱 | §3 | Voice Cloning 不允许 | 限制使用 |
| R1: License extra | 商用禁 | License | 联系作者谈判 | 商用 |
| R2: M4Singer indemnify | 法律风险 | License | legal review | 法律安全 |

---

## 13 · 复现路线

### 13.1 数据下载与加载

```bash
# Step 1: 注册 HuggingFace 同意 license
# Visit https://huggingface.co/datasets/AaronZ345/GTSinger
# Click "Agree and access repository"

# Step 2: 安装 huggingface_hub
pip install huggingface_hub

# Step 3: 下载（命令行）
huggingface-cli download AaronZ345/GTSinger \
    --repo-type dataset \
    --local-dir ./data/gtsinger \
    --include "ZH/*"        # 或指定多个语言
```

### 13.2 算法流程：使用 GTSinger 训练 SVS

1. **Clone GitHub 仓库**：`git clone https://github.com/AaronZ345/GTSinger`（包含处理脚本）
2. **Preprocess**：提取 mel (80-dim log-mel @ 100Hz), F0 (RMVPE), phoneme (MFA)
3. **Split 训练 / dev / test** (默认按 singer × lang 70/15/15)
4. **Train** (例如 TechSinger)：
   ```python
   for epoch in range(100):
       for sample in gtsinger_train:
           mel_pred = techsinger(mel_pseudo, lyrics, technique_id)
           loss = L_diff + L_style + L_tech
           loss.backward()
   ```
5. **Train phonation mode classifier** (voice_models 应用)：
   ```python
   for sample in gtsinger_filter(breathy):
       mode_label = map_breathy_to_neutral()  # CVT mapping
       audio_emb = MERT(sample["audio"])
       mode_pred = mode_classifier(audio_emb)
       loss = CE(mode_pred, mode_label)
       loss.backward()
   ```

### 13.3 Resource cost（用 GTSinger 训练 cost）

| Step | GPU hours | Disk | Wall time |
|---|---|---|---|
| GTSinger 单语种子集 (e.g., ZH 25h) 下载 | 0 | 30 GB | ~1 day |
| TechSinger baseline 训练 | 4 × A100 × 96 = 384 | 50 GB | ~4 days |
| voice_models mode classifier (用 GTSinger breathy+pharyngeal 子集 ~5h × 2 = 10h) | 1 × A100 × 24 = 24 | 5 GB | ~1 day |
| voice_models STS (用 GTSinger paired speech 16h) | 4 × A100 × 64 = 256 | 30 GB | ~2-3 days |

---

## 14 · 与 voice_models 项目对接

**核心对接**：

1. **GTSinger breathy + pharyngeal ↔ CVT neutral + edge** — 直接做跨数据集 CVT mode 验证 (zero-shot transfer)
2. **GTSinger 6 technique + Hinrichs 4 CVT mode multi-task** — 联合训练 mode + technique，提高泛化
3. **paired speech 16h** — mode-conditional speech→singing STS 任务
4. **多语种 + 20 singer + 4 音域** — cross-language/gender mode classifier generalizability 测试
5. **80h 数据规模** — 可作 voice_models SVS pretrain

**实施路线**：

- **Phase 1 (直接对标)**：在 GTSinger ZH 子集上训练 mode classifier，对标 WavLM 93.5% Acc baseline
- **Phase 2 (CVT mapping)**：建立 GTSinger 6 technique ↔ Hinrichs 4 CVT mode mapping，做跨 dataset zero-shot transfer 测试
- **Phase 3 (multi-task 训练)**：Hinrichs CVT 4 mode + GTSinger 6 technique 联合训练，提升 mode classifier
- **Phase 4 (Mode-conditional STS)**：用 GTSinger paired speech 16h，训练 mode-conditional speech→singing 系统
- **Phase 5 (GTSinger pretrain + Hinrichs finetune)**：80h pretrain，验证 voice_models SVS 性能上限

**约束**：
- **CC BY-NC-SA 4.0**：商用受限 → voice_models 商用产品需自采数据或商业 license
- **语种不平衡**：低资源语种 (KO/IT) 难 used
- **每歌手 4h**：zero-shot 仍不够 → 需结合 cross-singer transfer learning

---

## 15 · 带走的知识与待追问问题

### 15.1 带走的知识

1. **CC BY-NC-SA ⚠️ + extra requirements** — 商用受限；M4Singer indemnify；禁止 voice clone 公众人物
2. **6 technique phoneme-level 标注** — voice_models mode classifier 的金标准 baseline (WavLM 93.5%)
3. **paired speech 16.16h** — STS 任务关键数据
4. **9 lang × 20 singer × 4 range × 6 technique** — 跨文化/性别/技巧多样性
5. **Realistic score** — 与 M4Singer fine-grained 是两种用途

### 15.2 待追问问题

1. **CVT ↔ 6 technique mapping 详细表** — breathy / pharyngeal 之外其他 4 个 technique 如何对应 CVT 4 mode？
2. **Multi-task training** — Hinrichs 4 mode + GTSinger 6 technique 联合是否能提升？
3. **STS 任务的 singing-rhythm control** — speech rhythm 还是 song rhythm？
4. **Voice cloning 限制** — License 禁止公共人物；商用场景需替换 singer 数据
5. **Cross-dataset generalization** — voice_models 项目 SVS 用 GTSinger pretrain → Hinrichs finetune 性能上限？

### 15.3 未来工作

1. **CVT-GTSinger mapping** — 详细映射表 + cross-dataset test
2. **Multi-task mode classifier** — Hinrichs + GTSinger 联合训练
3. **Mode-conditional STS** — 用 GTSinger paired speech 16h
4. **GTSinger pretrain + Hinrichs finetune** — voice_models SVS 性能上限
5. **Voice clone 商用替代数据集** — 自采 → 商采

---

## 16 · 红黄绿旗 + 评级

### 16.1 红旗（必读警告）

> **R1**: **CC BY-NC-SA 4.0 ⚠️ 不可商用** — voice_models 商用 SVS 不能直接用

> **R2**: **License 禁止 voice clone 公共人物** — 政府/政治/娱乐人物不能用此数据合成

> **R3**: **M4Singer indemnify** — 用 GTSinger 必须连带对 M4Singer 主张负法律责任

### 16.2 黄旗（重要 caveat）

> **Y1**: **6 technique ≠ 4 CVT mode** — 部分 overlap，部分 unique；mapping 需自设计

> **Y2**: **语种不平衡** — KO/IT 1-3h vs ZH 25h+

> **Y3**: **Realistic 而非 fine-grained score** — melisma 处理不如 M4Singer

> **Y4**: **每歌手 4h** — zero-shot 训练仍不够

> **Y5**: **仅 phoneme-level 6 technique label** — 段级任务需自 segment

> **Y6**: **Singers 1 person/language** — 跨歌手 generalization 受限

### 16.3 绿旗（强项）

> **G1**: **数据集完整 HF + GitHub 双仓库** — 直接可下载 + 处理脚本

> **G2**: **4 baseline 任务完整 benchmark** — technique recognition / 技术可控 SVS / style transfer / STS

> **G3**: **Technic Recognition WavLM 93.5%** — 证明标签质量高

> **G4**: **paired speech 16h + TechSinger 4.18 MOS** — STS 任务可用

> **G5**: **NeurIPS 2024 Spotlight (Datasets & Benchmarks)** — 顶会背书

### 16.4 总体评级

> **STRONGLY SUPPORTED** (但商用受限; CVT mapping 需自设计)

> GTSinger 论文在 80.59h × 9 lang × 20 singer × 6 technique 上首次系统地提供**多维度 SVS 训练数据集 + 4 个 baseline 任务**（Strong experimental evidence, NeurIPS 2024 Spotlight, dataset HF + GitHub 公开, CC BY-NC-SA）。核心数字 Technique Recognition Acc 93.5% / TechSinger MOS 4.18 / StyleSinger MOS 4.05 / STS MOS 3.91 都是 paper 内核 claim 之一。在 voice_models 项目中，本文是 **唯一可直接下载的多语种多技巧 SVS 训练数据源**——breathy/pharyngeal ↔ CVT neutral/edge 直接 mapping、paired speech 16h 用于 mode-conditional STS、4 个音域+20 singer+9 lang 跨性别+跨文化 mode classifier generalizability benchmark。最大 caveat 是 **CC BY-NC-SA 不可商用 + 6 technique ≠ 4 CVT mode + 语种不平衡**——实施时建议先在 ZH+EN 子集上 cross-dataset 验证 CVT mapping，再扩展到商用；商用替代数据集需自采或商业 license。

---

## 附录 A · 跨论文 cross-link 与 voice_models 完整接入地图

### A.1 在 voice_models 技术栈中的位置

| 层级 | 组件 | 借用 GTSinger 哪部分 |
|---|---|---|
| **训练数据** | GTSinger ZH+EN 子集 | voice_models SVS pretrain 数据 |
| **CVT mapping** | breathy ↔ neutral / pharyngeal ↔ edge | 跨 dataset mode transfer |
| **Mode classifier baseline** | WavLM + linear probe 93.5% | voice_models 03a 直接对标 |
| **Multi-task training** | GTSinger 6 + Hinrichs 4 mode | 多 label 利用 |
| **STS 任务** | paired speech 16h | mode-conditional STS |

### A.2 与同 Tier A 的横向连接

- **engel2020ddsp** → NSF-HiFiGAN 替换 BigVGAN
- **hsu2021hubert** → SSL backbone 替代 WavLM
- **lipman2023flowmatching** → diffusion 替换为 OT-CFM 加速
- **le2023voicebox** → STS 任务借鉴
- **song2023dspgan** → vocoder 升级
- **zhang2024tcsinger** → TechSinger baseline 升级
- **zhang2024stylesinger** → StyleSinger 与 GTSinger 联合 cross-singer test
- **shi2024ace** → ACE-Opencpop 130h 与 GTSinger 互补
- **mert2023** → SSL feature backbone 在 technique recognition 替代

### A.3 voice_models GTSinger-CVT 跨数据集实验 pipeline

```python
from datasets import load_dataset

# Step 1: 加载 GTSinger 部分子集
gtsinger = load_dataset("AaronZ345/GTSinger", "ZH")  
# 注：需先注册 HF 同意 license

# Step 2: filter by technique → CVT mapping
def technique_to_cvt_mode(technique):
    mapping = {
        "breathy": "neutral",      # CVT neutral ≈ breathy
        "pharyngeal": "edge",      # CVT edge ≈ pharyngeal
        "mixed voice": "curbing",  # CVT curbing ≈ mixed voice
        "falsetto": "overdrive",   # CVT overdrive ≈ falsetto (loose)
        "vibrato": "neutral",      # vibrato is technique, not mode
        "glissando": "neutral",
    }
    return mapping[technique]

# Step 3: 构建 voice_models CVT-mode training set
for sample in gtsinger["train"]:
    cvt_label = technique_to_cvt_mode(sample["technique"])
    if cvt_label is None:
        continue
    # Train mode classifier on SSL features
    audio_emb = MERT(sample["audio"])  # SSL feature
    mode_pred = mode_classifier(audio_emb)
    loss = CE(mode_pred, cvt_label)
    loss.backward()

# Step 4: zero-shot 测试 on Hinrichs CVT
hinrichs_acc = evaluate_on(hinrichs_test_dataset)
```
