# Humphrey, Reddy, Seetharaman, Kumar, Bittner, Demetriou, Gulati, Jansson, Jehan, Lehner, Kruspe & Yang (2019) — *An Introduction to Signal Processing for Singing-Voice Analysis*

> Bibkey: `humphrey2019singing_analysis`  
> Type: Tier-A core (综述/tutorial)  ·  Status: ✅ NOTE COMPLETE  ·  Last updated: 2026-07-09

---

## 0. Meta-info & Source

| Field | Value |
|---|---|
| **Authors** | Eric J. Humphrey¹, Sravana Reddy², Prem Seetharaman³, Aparna Kumar¹, Rachel M. Bittner⁴, Andrew Demetriou⁵, Sankalp Gulati⁶, Andreas Jansson⁷, Tristan Jehan¹, Bernhard Lehner⁸, Anna Kruspe⁹, Luwei Yang¹⁰ |
| **Affiliations** | ¹ Spotify, ² Dartmouth, ³ Northwestern, ⁴ UC Irvine, ⁵ TU Delft, ⁶ UPF Barcelona, ⁷ Spotify, ⁸ JKU Linz, ⁹ DLR, ¹⁰ Alibaba |
| **Title** | *An Introduction to Signal Processing for Singing-Voice Analysis: High Notes in the Effort to Automate the Understanding of Vocals in Music* |
| **Journal** | IEEE Signal Processing Magazine, Jan 2019 (Special Issue on Music SP) |
| **DOI** | `10.1109/MSP.2018.2875133` (OpenAlex `W2906098386`) |
| **PDF source** | `https://interactiveaudiolab.github.io/assets/papers/humphrey_spm19.pdf` (作者公开) |
| **Code tutorial** | `https://github.com/spotify/ieee-spm-vocals-tutorial` (Apache 2.0) |
| **IEEE Xplore** | https://ieeexplore.ieee.org/document/8588417 |
| **Key Words** | singing voice · signal processing · music information retrieval · tutorial |

> ⚠ **性质**：这是 IEEE SPM 的**入门综述/tutorial**，不是新研究。**Spotify + Northwestern + NYU + UPF** 团队的系统性 singing analysis 入门。从物理声学到 VAD → 技巧分类 → 歌手 ID → 旋律估计 → 歌词识别。

---

## 1. Core Contribution (TL;DR)

> 一篇**全谱**的歌唱信号处理入门教程，覆盖三大范畴：① **Vocalization**（一般发声：VAD / 技巧分类 / 歌手 ID）② **Vocal music**（音乐上下文：音准 / 旋律估计 / 流派）③ **Sung lyrics**（语言：语言识别 / 歌词对齐 / 歌词转写）。

**对 voice_models 的价值**：
- 是你做 CVT 任务的**全景图**——VAD、technique、singer ID 三件套 + 旋律 + 歌词
- 给出**3 个推荐入门任务**（VAD, singer ID, SLID）→ 对应你应该做但可能没做的基线
- **Proutskova 2013 + VocalSet** 在综述里被列为关键数据集 → 你的 `notes/_md/` 都已转好
- 提供大量**开源数据集 + 工具**清单（Jamendo, MedleyDB, FMA, DAMP, OpenMIC-2018, AudioSet）

---

## 2. 物理 / 生理基础（Section 2 "Fundamentals of singing"）

### 2.1 源-滤波理论（Source-Filter Theory）

- **源（source）**：声门振动（voiced，周期性）或湍流（unvoiced）
  - 基频 f0 由声带振动频率决定 → 决定**音高**
  - 谐波 = f0 的整数倍
  - 高频衰减 ≈ -12 dB/octave
- **滤波（filter）**：声道共鸣器（vocal tract）
  - 共振峰（formants）= 滤波器的共振频率
  - 决定**音色** + 元音
- **关键假设**：source 与 filter **独立可分** → 可以分别估计（这就是 LPC / MFCC 的理论基础）

### 2.2 物理模型 vs 频谱模型

| 类型 | 方法 | 代表 |
|---|---|---|
| **物理模型** | source-filter 显式建模 | LPC（线性预测系数） |
| **频谱模型** | 正弦建模、MFCC | sinusoidal modeling, MFCC |

### 2.3 MFCC（综述必讲）

- 两步：mel 滤波 → DCT → 倒谱系数
- 30–120 半重叠三角滤波器（mel scale = 心理声学）
- 高阶 DCT 系数丢弃 → 低通谱包络
- 仍是**歌唱/语音音色分析的标准特征**

### 2.4 Fluctogram（歌唱专用时频表示）

- 设计目标：编码 f0 + 谐波的**时序演化**
- 计算：对数尺度频谱的下一帧互相关 → 时频图
- **用于 VAD** + 歌手 ID

### 2.5 录音音乐 ≠ 孤立人声

> "the motivation for these models is based on the assumption that the signal of interest contains only a single voice recorded in isolation."

现实 = x[t] = Σ αₙ[t] * f(xₙ[t] | φₙ[t])（多轨混合 + 效果链 + 动态处理）

→ 三种策略：
1. **只在纯人声段做分析**（限，但简单）
2. **先做源分离**（singing-voice separation）
3. **直接建模含噪声的输入**（MFCC/LPC 在 lead vocal 占主导时仍可用）

---

## 3. 应用范畴：3 大类

### 3.1 Vocalization（一般发声）

#### VAD（Vocal Activity Detection）

- 二分类：每秒级 / 整曲级
- 传统路线：手工特征（fluctogram + Δ-MFCC）+ LSTM → 当前 SOTA
- 深度路线：端到端 DNN（与特征工程路线相当，data augmentation 后略优）
- **关键挑战**：数据集组合敏感、跨域迁移难

#### Technique Classification（技巧分类）

> "Machine perception of vocal technique, a burgeoning area of research in singing-voice analysis"

- **Proutskova 数据集**（4 phonation: breathy/pressed/flow/neutral）→ 65% 4-way 准确率
- **VocalSet**（10 技巧: vibrato/straight/breathy/vocal fry/lip trill/trill/trillo/inhaled/belt/spoken）→ 0.676 precision, 0.619 recall（CNN baseline）
- 北京戏曲：学校传承 → 不同歌唱风格（学术研究）

#### Singer Identification（歌手识别）

- 任务：识别一首歌的演唱者
- 传统路线：MFCC/GMM/SVM
- 深度路线：CNN 表征 + 嵌入空间
- 关键观察：**1:1 歌手-艺人映射** + 大规模多轨数据 → 数据易得
- 限制：**长时上下文需要**（不能只看短段）

### 3.2 Vocal Music（音乐上下文）

#### Intonation（音准）

- 西方 12-TET, A4=440 Hz
- 印度艺术音乐（Hindustani / Carnatic）使用 just intonation → 频率分辨率需更高
- Raˉga 识别需要 pitch histogram shape

#### Melody Estimation（旋律估计）

- 任务：从录音中提取 (time, pitch) 时间序列
- 三类方法：
  1. **Salience**（基于谐波假设）
  2. **Source separation**（先分离再 pitch tracking）
  3. **Machine learning**（分类到半音级别）
- 应用：query-by-humming, 索引, 结构分析

#### Genre（流派）

- 金属子流派：极端 vocal effects
- 印度艺术音乐：raˉga 识别
- Rap：节奏 vs 旋律 → 11 个感知特征 → 91% rap/singing 分类
- **f0 统计**作为歌唱风格代理

### 3.3 Sung Lyrics（歌词）

#### 4 个语言维度

Phonemes, Prosody, Vocabulary, Grammar

- 歌唱的独特挑战：
  - 音高范围广（女声 > 1000 Hz vs 165–200 Hz 语音）
  - 韵律为旋律服务
  - 中文/粤语等声调语言中音高也承载语义

#### Language Identification (SLID)

- 25 种语言 / 25000 音乐视频 / 44.7% 准确率（音频）+ 47.8% 准确率（音频+视觉）

#### Audio-Lyrics Alignment

- 强制对齐（Viterbi over HMM）
- 工具：CMU Sphinx, HTK, Kaldi, Montreal Forced Aligner
- 挑战：歌唱 ≠ 语音，HMM 需适应

#### Lyrics Transcription

- 两步：声学模型 + 语言模型
- 早期 WER 36-97%，现代 ≈ 70-80% PER
- 利用 chorus 重复 + ROVER 算法

---

## 4. 入门指南（Section "Getting started"）

### 4.1 推荐 3 个入门任务

| 任务 | 难度 | 数据 | 评估 |
|---|---|---|---|
| **VAD** | 低（二分类） | Jamendo, MedleyDB, OpenMIC-2018, AudioSet | precision, recall, F-score |
| **Singer ID** | 中（多类） | FMA (1k+ artist with 20+ recordings), DAMP (350 amateur singers) | top-K accuracy |
| **SLID** | 中（多语言） | FMA 多语标签 | 多类 accuracy |

### 4.2 推荐数据集（综合）

| 数据集 | 规模 | 用途 |
|---|---|---|
| **Jamendo** | 多版本 | VAD（老牌） |
| **MedleyDB** | 多轨 | source separation + VAD |
| **OpenMIC-2018** | 多标签 | instrument + vocal detection |
| **AudioSet** | 632 类音频事件 | 多任务弱标签 |
| **FMA** | 100k 录音 / 16k 艺术家 | singer ID + 流派 + 歌词 |
| **DAMP** | 35k 独唱 / 350 业余歌手 | singer ID, 弱对齐 |
| **Proutskova** | 763 段 | 4 phonation mode |
| **VocalSet** | 10.1h / 20 歌手 / 17 技巧 | 技巧分类 + 歌手 ID |

---

## 5. 挑战与机会（Section "Challenges"）

| 挑战 | 现状 |
|---|---|
| **主观评估** | 缺乏标准化的 listening test 协议 |
| **大规模数据** | 缺 ImageNet 级别的歌唱数据 |
| **业余歌手** | 远多于专业；分析难；卡拉 OK 应用需求 |
| **实时性** | VAD / 技巧分类 / singer ID 都需要流式推理 |

---

## 6. Reproducibility & Limitations

### 6.1 优势

- **教程代码公开**（spotify/ieee-spm-vocals-tutorial）
- **覆盖三大范畴**（Vocalization, Vocal Music, Sung Lyrics）
- **跨机构合作**（Spotify 工业 + 学术）
- **完整数据集 + 工具清单**

### 6.2 局限

| 限制 | 影响 |
|---|---|
| **2018-12 发表**（已 7 年） | SSL / MERT 等新方法未涵盖 |
| **教程性质** | 无新实验 |
| **聚焦商业音乐** | 古典 / 民族音乐覆盖少 |
| **未涵盖生成任务**（SVS, SVC） | 与你的 voice_models 重叠 |
| **未涵盖 SSL baseline** | voice2mode 2026 已显示 SSL SOTA |

---

## 7. Experimental Deconstruction (P1–P6)

### P1 — 论文是否作了 baseline 比较？
✗ 综述，无新实验。

### P2 — 数据集是否公开？
✓ 推荐的所有数据集都已公开（Jamendo, FMA, VocalSet, DAMP, etc.）

### P3 — 是否有代码 / pipeline？
✓ spotify/ieee-spm-vocals-tutorial（Apache 2.0）

### P4 — 关键 insight 是不是过度声称？
✓ 中性、平衡。承认 SSL 革命，但分类任务仍是开放问题。

### P5 — 与你 voice_models 的连接点？
- **3 入门任务**：VAD / Singer ID / SLID → 你**没做 SLID**（语言识别）；VAD 和 Singer ID 可加 baseline
- **3 大范畴**对你有直接借鉴：你的 CVT 任务 = Vocalization 中的 Technique Classification 子任务
- **数据集清单**可补你 Hinrichs / Proutskova 之外的训练/测试数据
- **推荐深度模型路线**：CNN baseline + SSL 升级

### P6 — 如果重写这篇综述，会怎么补？
1. **加 SSL 革命**：HuBERT, wav2vec2, MERT, MusicFM（详见 §8 Tier-1b）
2. **加 SVS / SVC 章节**：你的 voice_models 直接相关（详见 §8 Tier-1c）
3. **加 CVT / 教学法标签**：voice2mode, Aaen, Hinrichs
4. **加多模态**：视频、歌词、midi 联合
5. **加 modern SOTA 基准**：MUSDB18, MIR-1K, etc.

---

## 8. Glossary (3-tier)

### Tier-1 — 核心术语

| 术语 | 定义 |
|---|---|
| **Source-filter theory** | 源-滤波理论：声门振动 × 声道滤波 |
| **VAD** | Vocal Activity Detection（人声活动检测） |
| **SLID** | Singing Language Identification（歌唱语言识别） |
| **f0** | 基频（fundamental frequency） |
| **Formant** | 共振峰（声道共振频率） |
| **LPC** | Linear Predictive Coefficients（线性预测系数） |
| **MFCC** | Mel-Frequency Cepstral Coefficients（梅尔频率倒谱系数） |
| **Fluctogram** | 歌唱专用时频表示（f0 + 谐波时变） |

### Tier-1b — SSL 自监督表征（综述未涵盖，2019 后革命）

| 术语 | 定义 |
|---|---|
| **SSL** | Self-Supervised Learning（自监督学习）：无需人工标签，从数据自身构造 pretext task 学表征 |
| **HuBERT** | Hidden-Unit BERT（2021, Hsu et al., TASLP）：CNN + Transformer，先 k-means 聚类得到离散 label，再用 BERT 掩码预测；语音/歌声通用表征 |
| **wav2vec 2.0** | Baevski 2020：对比学习 + 量化模块 + Transformer；SSL 早期范式 |
| **WavLM** | Microsoft 2022 (Chen et al.)：HuBERT + 去噪预训练目标；paralinguistic 任务更强 |
| **MERT** | Music Encoder with Regularized Transformation（2023）：音乐/歌声专用 SSL；含 110M / 330M 多个规模 |
| **MusicFM** | 2024 新一代音乐基础模型（Yu et al.）：类 HuBERT 但专为音乐设计 |
| **ContentVec** | Qian 2022：HuBERT + 说话人解耦；RVC/So-VITS 默认 encoder |
| **SSL 早期层优势** | voice2mode 2026 实证：Sundberg 4 phonation 上早期层 ~95.7% > 晚期层（晚期偏 ASR 语义） |
| **你的 voice_models 价值** | HuBERT / MERT 早期层 embedding → 轻量头（SVM/LR）= 替代 45 维手工特征 |

### Tier-1c — 合成 / 转换模型（综述未涵盖，工程 SOTA）

| 术语 | 定义 |
|---|---|
| **SVS** | Singing Voice Synthesis（歌唱合成）：输入乐谱 + 歌词 → 输出歌声 |
| **SVC** | Singing Voice Conversion（歌声转换）：输入歌声 + 目标歌手 → 输出新歌手歌声 |
| **TTS** | Text-to-Speech（语音合成）：输入文本 → 输出语音（非歌唱） |
| **VC** | Voice Conversion（语音转换）：输入语音 + 目标说话人 → 输出新说话人语音 |
| **Vocoder** | 声码器：mel-spectrogram → 波形（HiFi-GAN, BigVGAN, NSF-HiFiGAN）|
| **DDSP** | Differentiable Digital Signal Processing（可微数字信号处理）：神经网络输出 DSP 参数 → 可微合成；interpretable |
| **Flow Matching** | 2022+ 生成范式：学习 noise → data 的 ODE 路径；比 diffusion 快 + 比 GAN 稳定 |
| **Diffusion** | 扩散模型：DDPM / score-based；SVS 应用如 DiffSinger |
| **GAN** | 生成对抗网络；声码器主流（HiFi-GAN）|
| **Neural Codec** | 神经编解码器（EnCodec, SoundStream）：音频 → 离散 token → 音频；为 VALL-E / SpeechTokenizer 提供 token 化基础 |
| **RVC** | Retrieval-based Voice Conversion：HuBERT + FAISS 检索 + VITS；工程主流 SVC 工具 |
| **So-VITS** | Soft-VC + VITS 集成；RVC 的同类工具 |
| **你的 voice_models 价值** | ① SVS 用 flow matching（TechSinger 范式）作 mode 条件合成 ② SVC 借 VITS + mode embedding ③ vocoder 用 BigVGAN/HiFi-GAN |

### Tier-2 — 方法术语

| 术语 | 定义 |
|---|---|
| **LSTM** | Long Short-Term Memory（长短期记忆网络） |
| **HMM** | Hidden Markov Model（隐马尔可夫模型） |
| **GMM** | Gaussian Mixture Model（高斯混合模型） |
| **SVM** | Support Vector Machine（支持向量机） |
| **ROVER** | Recognizer Output Voting Error Reduction |
| **MIDI** | Musical Instrument Digital Interface |
| **TET** | Twelve-tone Equal Temperament（十二平均律） |
| **Raˉga** | 印度音乐旋律框架 |
| **Viterbi** | 动态规划算法（HMM 解码） |

### Tier-3 — 物理 / 音乐

| 术语 | 定义 |
|---|---|
| **Phonation** | 发声（声门振动） |
| **Vocal tract** | 声道 |
| **Glottis** | 声门 |
| **Harmonic series** | 谐波序列 |
| **dB/octave** | 分贝/倍频程（高频衰减斜率） |
| **Just intonation** | 纯律（五度相生律） |
| **Carnatic** | 南印度古典音乐 |
| **Hindustani** | 北印度古典音乐 |

---

## 9. Pending Tasks & Cross-Links

### 9.1 直接相关 (Tier-A 内部)

- **`proutskova2013phonation_detection.md`** — 综述提到的 4 phonation 数据集（65% 4-way）
- **`wilkins2018vocalset.md`** — 综述提到的 10.1h / 20 歌手 / 17 技巧数据集
- **`voice2mode2026.md`** — 综述未涵盖；2026 的 SSL 革命
- **`sol2023cvt_xgboost.md`** — Sol 的 CVT 4 mode 任务 = Vocalization 的 Technique Classification
- **`hinrichs2026cvt_dataset.md`** — 同样 CVT 4 mode，但用 SSL + XGBoost

### 9.2 间接相关 (跨方法)

- **`aaen2021deconstructing_timbre.md`** — 综述未涵盖；CVT 标签体系基础
- **`techsinger2025.md`** — 综述未涵盖；SVS / SVC 任务

### 9.3 给 voice_models 的具体动作

1. **加 SLID baseline**：用 FMA 多语标签训练语言分类器 → 增加产品化功能
2. **加 VAD pipeline**：用 Jamendo 训练 → 在 Hinrichs / Proutskova 数据上作前置 filter
3. **数据集广度**：用 FMA / DAMP 扩大训练数据
4. **关注 Singer ID 嵌入**：Spotify 大规模 embedding 学习路线可借鉴
5. **加 SVS / SVC 章节**：与 TechSinger 等对齐

---

## 10. Quick Reference Card

> **3 行总结**：① IEEE SPM 2019 singing analysis 全谱教程（Vocalization + Vocal Music + Sung Lyrics 三范畴）；② 推荐 3 个入门任务（VAD / Singer ID / SLID）+ 完整数据集清单；③ Spotify + Northwestern + NYU 联合出品，附开源 tutorial 代码。

> **对你的 voice_models**：① 提供**全景图**——你的 CVT 任务是 Technique Classification 子任务；② **3 个未做任务**：VAD（前置 filter）, Singer ID（嵌入学习）, SLID（语言识别）—— 都值得加 baseline；③ 7 年前的综述——SSL 革命后需补充（参考 voice2mode 2026）。

> **Open**：未涵盖 SSL（SOTA 已变，详见 §8 Tier-1b），未涵盖 SVS/SVC（你的核心场景，详见 §8 Tier-1c），未涵盖 CVT 教学法标签体系。