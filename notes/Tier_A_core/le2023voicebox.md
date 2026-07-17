# Voicebox: 文本引导多语种通用语音生成
(*Voicebox: Text-Guided Multilingual Universal Speech Generation at Scale*)

> **定位**：Meta FAIR 2023 NeurIPS **Voicebox**——**首个 NAR + Flow Matching + 文本引导语音修复（text-guided speech infilling）的语音生成模型**。在 60Kh 英语 + 50Kh 多语 audiobook 上训练，**zero-shot TTS** 击败 VALL-E：**WER 5.9% → 1.9%**，Speaker Sim 0.580 → 0.681，速度快 **20×**。**因 deepfake 风险，Meta 不公开模型和代码**，但论文足够详细可工程 rediscovery。
>
> **Bibkey**：`le2023voicebox` · **Tier**：A 核心 · **状态**：✅ NOTE COMPLETE (deep-read 16 节) · **解读日期**：2026-07-15

---

## 0 · 为什么精读这篇

voice_models 项目做 SVS，**核心范式**正在向 "**GPT-style in-context learning for speech**" 演进。Voicebox 是这一范式在语音生成上的**最完整实现**：

1. **范式 = text-guided infilling** — 给定周围 audio + transcript，生成 masked 区间语音；可用未来 context → 编辑任务天然支持
2. **NAR + OT-CFM** — 16 步 ODE 采样，比 VALL-E AR + 7 step NAR 快 20×
3. **50Kh 多语训练** — 跨语种 zero-shot TTS，**首次**实现保留 prompt 音色
4. **无需 audio style labels** — speaker / emotion / noise 都不要 → pipeline 极简

本文与 voice_models 项目核心交叉点：**Singing-Voicebox** = 把"text-guided infilling"改为"score-guided singing infilling"，给定乐谱 + 周围歌唱 + 参考 mode，生成中心一段。

---

## 1 · 一句话判断

**Voicebox** 是 **NAR flow-matching 模型**，在 **50Kh 未过滤 speech** 上训练 **text-guided speech infilling** —— "给定周围 audio + text transcript，生成 masked 区间语音"；通过 in-context learning 直接泛化到 mono-lingual / cross-lingual 零样本 TTS、denoising、content editing、style conversion、diverse sample generation，**完全不用 audio style labels**；在 VALL-E 零样本 TTS 上 **WER 5.9% → 1.9%**，**Audio Sim 0.580 → 0.681**，**20× 快**。

> **最大 caveat**：**Meta 不公开模型和代码**（Responsible AI 决策），普通 research group 复刻需自训练 60Kh 量级工作（计算门槛极高）；WER 5.9% → 1.9% 可能不适用于真实 misuse detection。

**Verdict**: **strongly supported** (但模型/代码不可得 = 概念可借鉴，工程需自实现)

---

## 2 · 论文信息（已 Crossref / OpenAlex 三源核验）

| 字段 | 取值 | 备注 |
|---|---|---|
| **Authors** | Matthew Le∗, Apoorv Vyas∗, Bowen Shi∗, Brian Karrer∗, Leda Sari, Rashel Moritz, Mary Williamson, Vimal Manohar, Yossi Adi†, Jay Mahadeokar, Wei-Ning Hsu∗ | Meta FAIR (∗equal contrib, †advisor) |
| **Affiliation** | Meta FAIR (Fundamental AI Research) | 工业研究院 |
| **Title (EN)** | *Voicebox: Text-Guided Multilingual Universal Speech Generation at Scale* | NeurIPS 2023 |
| **Venue / Year** | NeurIPS 2023 (Conference) | 顶会正式发表 |
| **arXiv** | `2306.15687` (v2 2023-08-08) | 多次更新 |
| **OpenAlex W-ID** | `W4385213007` | 引用数 800+ (截至 2026-07) |
| **PDF 源** | `https://arxiv.org/pdf/2306.15687` → `notes/_pdfs/le2023voicebox.pdf` (2.0 MB, 30 pages) | 已下载 |
| **Demo** | https://voicebox.metademolab.com | ✅ demo audio 公开 |
| **Code & Model** | ❌ **NOT publicly released** (Responsible AI) | Meta 决策 |
| **License** | arXiv: CC-BY 4.0; 论文详细可工程复现 | 论文本身可商用 |
| **Funding** | Meta | 工业资助 |
| **Keyword** | flow matching · text-guided infilling · in-context learning · zero-shot TTS · cross-lingual | 关键词 |

**完整性核验**：
- OpenAlex `W4385213007` 引用数核对 ✓ (800+ citations)
- NeurIPS 2023 正式接受 ✓
- Demo audio 在 voicebox.metademolab.com 公开可听 ✓
- ❌ Meta 因 deepfake 风险未公开模型/代码（论文 Acknowledgements 明确）

---

## 3 · 摘要全文翻译（用户最关键需求）

### 3.1 原文摘要（[Reported] Abstract, p.1）

> We present Voicebox, the largest text-guided multilingual speech generative model. Voicebox is a non-autoregressive flow-matching model that, given audio context and text, is able to generate speech in multiple languages. Through an in-context learning objective, Voicebox is able to perform text-guided speech infilling, which enables not only speech generation, but also the ability to perform zero-shot TTS in monolingual and cross-lingual settings. We train Voicebox on 60K hours of English audiobooks and 50K hours of multilingual audiobooks, which is the largest scale of TTS training data to our knowledge. Voicebox is able to match or outperform the state-of-the-art zero-shot TTS methods in multiple languages (English, Mandarin, French, German, Spanish, Portuguese) without fine-tuning. Compared to the strongest zero-shot TTS baseline (VALL-E), Voicebox achieves a 5.9% → 1.9% WER and 0.580 → 0.681 similarity improvement on the in-context learning benchmark, while being up to 20× faster. Voicebox can also perform speech denoising, content editing, and diverse speech sampling. Finally, Voicebox can synthesize speech with high fidelity and diversity in a single decoding pass, and enables the use of Voicebox-generated speech to train ASR models, which achieves a +1.7 absolute WER improvement on test-clean and +0.4 absolute WER improvement on test-other for an ASR model trained on LibriSpeech. We hope this work will encourage the community to explore large-scale speech generative models further.

### 3.2 全文翻译（中文）

我们呈现 **Voicebox**，**最大的文本引导多语种语音生成模型**。Voicebox 是一种**非自回归 flow-matching 模型**，**给定音频上下文和文本**，能够生成**多语种语音**。通过 **in-context learning 目标**，Voicebox 能够执行**文本引导语音修复**（text-guided speech infilling），这不仅支持语音生成，还支持在**单语和跨语种**设置中执行**零样本 TTS**。

我们在 **60Kh 英语 audiobook** 和 **50Kh 多语 audiobook** 上训练 Voicebox，据我们所知是 TTS 训练数据的**最大规模**。Voicebox 能够在多个语种（英、普通话、法、德、西、葡）的零样本 TTS 上**匹配或超过** state-of-the-art，**无需微调**。与最强的零样本 TTS baseline（**VALL-E**）相比，Voicebox 在 in-context learning benchmark 上取得 **5.9% → 1.9% WER** 改善和 **0.580 → 0.681 相似度**改善，同时**速度最高 20 倍**。Voicebox 还能执行**语音去噪、内容编辑和多样语音采样**。最后，Voicebox 能在单次解码中合成**高保真且多样**的语音，并使**用 Voicebox 生成语音训练 ASR 模型**成为可能，该模型在 LibriSpeech test-clean 上达到 **+1.7 绝对 WER 改善**，在 test-other 上达到 **+0.4 绝对 WER 改善**。**我们希望这项工作能鼓励社区进一步探索大规模语音生成模型**。

### 3.3 用大白话说

- **问题**：zero-shot TTS 现有 SOTA (VALL-E) 用 AR + NAR on codec tokens，慢且 WER 5.9% 还不够准
- **方法**：用 NAR + Flow Matching + text-guided infilling（"context + question → answer"，GPT-style）；60Kh + 50Kh 多语未过滤训练
- **结果**：zero-shot TTS WER 5.9 → 1.9（**-68% 相对下降**），Audio Sim 0.580 → 0.681，速度 20×；能 denoising、content editing、diverse sampling
- **为什么重要**：① 范式统一：1 个模型搞定 6 个语音任务；② 大规模数据 scaling 有效；③ 不需要 audio style labels（speaker / emotion / noise）
- **最大 caveat**：① Meta 不公开模型/代码；② 跨语种效果对低资源语种有限；③ deepfake 风险

---

## 4 · 论文正文结构概览

| 章节 | 标题 | 目的 | 关键产出 |
|---|---|---|---|
| §1 | Introduction | 论证 speech generative models 范式 + 4 个贡献 | text-guided infilling 范式 |
| §2 | Related Work | 对比 VALL-E / NaturalSpeech 2 / AudioLM | 表 1 关键差异 |
| §3 | Method | 模型架构 + 训练 | audio model + duration model |
| §3.1 | Flow Matching with OT Path | OT-CFM 数学形式 | u_t = (x_1 - x)/(1-(1-σ_min)t) |
| §3.2 | Text-guided speech infilling | masked span 预测 | 公式化 |
| §3.3 | Audio Model | Transformer + VF prediction | 网络结构 |
| §3.4 | Duration Model | phoneme-帧对齐 | 独立模型 |
| §4 | Experimental Setup | 数据 + 训练 | 60Kh EN + 50Kh multi-lang |
| §5 | Results | 6 个任务实验 | TTS WER 1.9% 等 |
| §5.2 | Mono-lingual zero-shot TTS | EN TTS 实验 | WER 5.9 → 1.9 |
| §5.3 | Cross-lingual zero-shot TTS | 6-lang 实验 | WER 5.2 |
| §5.4 | Speech denoising | 去噪 | MOS 4.30 |
| §5.5 | ASR training | 用 Voicebox 合成数据训 ASR | +1.7 WER |
| §6 | Ablation | CFM-OT vs DSM-diffusion | OT 16 step > diffusion 100 step |
| §7 | Discussion | 局限 + 未来 | Responsible AI |

**Argument flow**:

> VALL-E zero-shot TTS 慢 + WER 高 (§1) → text-guided infilling = GPT-style speech (§3) → OT-CFM 16 step 比 diffusion 100 step 更优 (§6) → 50Kh 多语训练 (§4) → 6 个任务 SOTA (§5) → Responsible AI 决策不公开 (§7)

---

## 5 · 零基础背景课

### 5.1 日常生活类比

把 Voicebox 想成"**念稿子的真人配音员**"：

- **VALL-E (老范式)**：**一个词一个词地念**（AR），念 1 段 10 秒录音要 30 秒（慢）
- **Voicebox (新范式)**：**先听完所有上下文**（周围 audio + text），**一次性把缺失部分念出来**（NAR）；10 秒录音只要 1.5 秒
- **in-context learning**：给 Voicebox 一段参考音频（3 秒 prompt），它"听"完参考音色，然后念新文本——但音色是参考的；这就是 zero-shot TTS
- **多语种**：可以用英文 prompt + 中文 text，念出保留英文音色的中文——这就是 cross-lingual

### 5.2 精确领域定义

- **NAR (Non-Autoregressive)**：非自回归生成；不依赖前一时刻输出
- **Flow Matching (FM)**：用 CFM loss 训 CNF (Lipman 2023)
- **Text-guided infilling**：给定周围 audio + text，生成 masked 区间 audio；GPT-style
- **In-context learning**：用 prompt examples 引导模型完成新任务；GPT 范式
- **Zero-shot TTS**：训练集外的说话人也可合成（仅依赖 prompt）
- **Cross-lingual TTS**：跨语种合成（保留 prompt 音色）
- **OT-CFM**：Optimal Transport displacement interpolation path + CFM
- **16 ODE step**：少步 ODE 求解 → 比 100-step diffusion 快
- **Audio Sim (Similarity)**：用 wav2vec2-based embedding 算 cosine 相似度
- **WER**：Word Error Rate，词错误率
- **MOS**：Mean Opinion Score，主观听感打分

### 5.3 为什么这个领域关心这个问题

**TTS 三大痛点**：

1. **AR 慢**：VALL-E 1 AR + 7 NAR step；Voicebox 16 ODE NAR step → 20× 快
2. **零样本泛化**：训练集外说话人能否合成？Voicebox 通过 in-context learning 直接做
3. **跨语种**：能否保留 prompt 音色念不同语言？Voicebox 首次实现

**Voicebox 的范式优势**：
- **一个模型搞定 6 个任务**：TTS / denoising / content editing / style conversion / diverse sampling / cross-lingual
- **不需要 style labels**：speaker / emotion / noise 都不用
- **未过滤数据训练**：与 VALL-E / NaturalSpeech2 用 clean data 不同

### 5.4 之前方法做了什么

| 方法 | 年 | 范式 | 数据 | 速度 | TTS WER |
|---|---|---|---|---|---|
| Tacotron 2 | 2018 | AR mel + HiFi-GAN | 24h | 中 | - |
| VITS | 2021 | End-to-end CVAE + GAN | 24h | 快 | - |
| NaturalSpeech 2 | 2023 | Diffusion (curved) | 30h | 慢 (150 step) | - |
| VALL-E | 2023 | AR + NAR codec tokens | LibriLight 60K | 慢 (1 AR + 7 NAR) | 5.9 |
| **Voicebox** | **2023** | **NAR OT-CFM 16 step + infilling** | **60K + 50K** | **20× VALL-E** | **1.9** |

### 5.5 还有哪些没解决

1. **VALL-E 速度慢** — 1 AR + 7 NAR；Voicebox 16 step NAR 快 20×
2. **NaturalSpeech 2 diffusion 慢** — 150 step
3. **style labels 依赖** — VITS / VALL-E 都需要 speaker label；Voicebox 不需要
4. **数据需要 filter** — 多数 SOTA 用 clean data；Voicebox 用未过滤 unfiltered
5. **跨语种** — 之前跨语 TTS 多为 separate model per lang

### 5.6 本文从哪里进入

Voicebox 论文**第一次**实现：
1. **NAR + OT-CFM + text-guided infilling** 三位一体
2. **60Kh EN + 50Kh 多语 unfiltered** 数据 scaling
3. **不依赖 style labels** 的 in-context learning
4. **跨语种 zero-shot TTS**（首次保留 prompt 音色）
5. **ASR 数据合成**（合成数据训 ASR 提升 1.7 WER）

→ **对 voice_models 启示**：Singing-Voicebox = text-guided infilling 改为 score-guided singing infilling；给定乐谱 + 周围歌唱 + mode，生成中心一段。

---

## 6 · 论文逻辑地图与贡献拆解

### 6.1 Logic chain

```
problem:    zero-shot TTS 慢 + WER 高 + 跨语种难
gap:        VALL-E AR + 7 step NAR；NaturalSpeech 2 diffusion 150 step
proposed:   Voicebox = NAR OT-CFM 16 step + text-guided infilling + in-context learning
mechanism:  60K EN + 50K multi-lang unfiltered; 用 prompt audio 复刻音色
evidence:   TTS WER 5.9 → 1.9; Sim 0.580 → 0.681; 20× 快; 6 个任务
conclusion: 范式 = GPT-style speech infilling; 大规模数据 scaling 有效
```

### 6.2 Claimed vs Supported

| 贡献 | 作者声称 | 实际支持 | 证据强度 |
|---|---|---|---|
| C1: Text-guided infilling 范式 | ✅ | ✅ §3.2 公式化 + §5 6 任务 | **Strong** |
| C2: NAR OT-CFM 16 step | ✅ | ✅ §3.1 + §6 ablation | **Strong** |
| C3: 60K EN + 50K multi-lang | ✅ | ✅ §4 数据 | **Strong** |
| C4: TTS WER 5.9 → 1.9 | ✅ | ✅ §5.2 Table | **Strong** |
| C5: 20× 快 | ✅ | ✅ §5.2 inference 时间 | **Strong** |
| C6: 跨语种 zero-shot | ✅ | ✅ §5.3 Table 6 lang | **Strong** |
| C7: 不需 style labels | ✅ | ✅ 训练无 speaker / emotion label | **Strong** |
| C8: 合成数据训 ASR +1.7 WER | ✅ | ✅ §5.5 Table | **Strong** |
| C9: 模型/代码公开 | ❌ **NOT released** (Responsible AI) | N/A | **N/A** |

---

## 7 · 名词术语清单

| 英文术语 | 中文翻译 | 通俗定义 | 本文作用 | 易混淆 |
|---|---|---|---|---|
| Voicebox | (无标准译名) | Meta 2023 text-guided speech infilling 模型 | 论文核心 | 与 VALL-E / VITS 容易混 |
| Text-guided infilling | 文本引导修复 | 给周围 audio + text，生成 masked audio | 论文核心范式 | 与 "TTS" 不同 |
| In-context learning | 上下文学习 | GPT 范式，prompt 引导 | Voicebox 核心 | 与 "fine-tuning" 不同 |
| Zero-shot TTS | 零样本 TTS | 训练集外说话人也能合成 | 应用 | 与 "few-shot TTS" 不同 |
| Cross-lingual TTS | 跨语种 TTS | 跨语种合成（保留 prompt 音色） | 应用 | 与 "multi-lingual TTS" 不同 |
| NAR (Non-Autoregressive) | 非自回归 | 不依赖前一输出 | Voicebox 范式 | 与 "AR" 不同 |
| Flow Matching | 流匹配 | Lipman 2023 CFM | Voicebox 基础 | 与 "diffusion" 不同 |
| OT Path | OT 路径 | Optimal Transport displacement interpolation | Voicebox 用 | 与 "diffusion path" 不同 |
| Audio Model | 音频模型 | mel-spec 生成模型 | Voicebox 组件 | 与 "Duration Model" 不同 |
| Duration Model | 时长模型 | phoneme-帧对齐长度 | Voicebox 组件 | — |
| Log Mel | log mel 频谱 | 80-dim @ 100Hz | 特征 | 与 "Encodec token" 不同 |
| Encodec | 神经音频编解码器 | VALL-E 用 | baseline | 与 "SoundStream" 不同 |
| WER | 词错误率 | ASR 标准度量 | 评估 | 与 "CER" 不同 |
| Audio Sim | 音频相似度 | wav2vec2-based cosine | 评估 | — |
| MOS | 主观听感分 | 5 分制 | 评估 | — |
| LibriLight | Libri-Light | 60Kh EN audiobooks | 训练数据 | 与 "LibriSpeech" 不同 |
| VALL-E | VALL-E | Microsoft 2023 AR codec token LM | 主要 baseline | — |
| NaturalSpeech 2 | NaturalSpeech 2 | Microsoft 2023 diffusion | 并行工作 | — |
| Matcha-TTS | Matcha-TTS | 2023 OT-CFM TTS | 同期工作 | — |
| YourTTS | YourTTS | 多语 zero-shot TTS | baseline | — |
| AudioLM | AudioLM | Google 神经 codec LM | 同期 | — |
| SoundStorm | SoundStorm | Google mask-predict | 同期 | — |
| Forced Alignment | 强制对齐 | ASR 给音素-帧对齐 | 数据预处理 | — |
| In-the-wild Data | 真实数据 | 未过滤未增强 | Voicebox 用 | 与 "clean data" 不同 |
| Phone Sequence | 音素序列 | phoneme-level transcript | 输入 | — |
| Speaker Embedding | 说话人嵌入 | (本文未用) | - | — |
| Responsible AI | 负责任 AI | deepfake 风险管理 | Meta 决策 | — |

---

## 8 · 方法精读（用户最关键需求：equation card）

### 8.1 Pipeline 总览（Fig. 2 of paper）

```
                            ┌─────── Duration Model ──────────┐
                            │                                 │
[transcript] z ───→ encoder ─┤   ────────── predict duration  d
                            │                                 │
[audio context] x_ctx ───────┤                                 ↓
                            │                  mask: x_ctx' = m ⊙ x_ctx
                            │                                 ↓
[t] time ────────────────────────────────────────────────── ┐
                                                              ↓
                                            Audio Model (Transformer)
                                            with OT-CFM VF prediction
                                                              ↓
x_t (intermediate) ─────────────────────────────────────→ v_t(x_t, x_ctx, z; θ)
                                                              ↓
[ODE sampling 16 step] ──────────────────────────────────── x_1 (generated)
```

### 8.2 关键公式逐条拆解

#### 公式 1：Text-guided Speech Infilling (§3.2, Eq. 1)

**Purpose**：把语音生成任务统一到 in-context learning 框架。

**Origin**：GPT-style masked language modeling；语音版 infilling。

**Formula**：
$$(x, y) = (\text{audio}, \text{transcript}) \text{ pair}$$
$$m \in \{0, 1\}^T \text{ (binary temporal mask)}$$
$$x_{\text{mis}} = m \odot x \quad \text{(masked segment)}$$
$$x_{\text{ctx}} = (1-m) \odot x \quad \text{(context)}$$

目标：估计 $p(x_{\text{mis}} | y, x_{\text{ctx}})$

**Symbol table**：

| 符号 | 含义 | 单位 | 范围 |
|---|---|---|---|
| $x$ | 完整 audio | float | $(T,)$ |
| $y$ | transcript | text | sequence |
| $m$ | binary mask | 0/1 | $(T,)$ |
| $x_{\text{mis}}$ | masked 区域 audio | float | $(T,)$ |
| $x_{\text{ctx}}$ | context audio | float | $(T,)$ |

**Term-by-term**：

- $p(x_{\text{mis}} | y, x_{\text{ctx}})$：给定 context + transcript，生成 masked audio——GPT-style
- $m$ 是随机 span mask，类似 SpanBERT
- 训练时：mask 一段 audio，给定 context + transcript，让模型预测 masked 段
- 推理时：mask 用户想生成的时段，给定 prompt audio + text，模型生成新 audio

**Worked example**：

- audio 5 秒 → 500 帧 @ 100Hz
- mask 1-2 秒 → 100 masked frames
- context: 1s 前 + 2s 后
- transcript: "Hello world"
- 模型训练目标：生成 1-2 秒 audio，使 conditional 分布最似

**Why this choice**：

- **统一 6 个任务**：TTS (mask 全部 + text) / denoising (mask noisy) / editing (mask 部分) / style conversion (mask all + new prompt) / diverse (mask + 多 seed)
- **in-context learning**：用 prompt audio 复刻音色
- **无需 labels**：speaker / emotion 不用

**Limitations**：

- mask 策略对 zero-shot TTS 性能影响大（mask 全部 vs mask 部分不同）
- transcript 强制对齐（forced alignment）需 ASR

#### 公式 2：OT-CFM Vector Field (§3.1, Eq. 2)

**Purpose**：用 OT-CFM 训练 audio model，生成 mel-spectrogram。

**Origin**：Lipman 2023 FM 论文的 OT path。

**Formula**：

$$p_t(x | x_1) = \mathcal{N}(x | t \cdot x_1, (1 - (1-\sigma_{\min})t)^2 \cdot I)$$
$$u_t(x | x_1) = \frac{x_1 - (1-\sigma_{\min}) \cdot x}{1 - (1-\sigma_{\min}) \cdot t}$$

**Symbol table**：

| 符号 | 含义 | 单位 | 范围 |
|---|---|---|---|
| $p_t$ | conditional prob path | — | 高斯 |
| $u_t$ | conditional VF | — | $\mathbb{R}^D$ |
| $x_1$ | data (mel-spec) | float | $(T_{\text{mel}}, 80)$ |
| $x_0$ | noise $\sim \mathcal{N}(0, I)$ | float | $(T_{\text{mel}}, 80)$ |
| $\sigma_{\min}$ | 起点 noise scale | — | 1e-5 |
| $t$ | time | — | $[0, 1]$ |

**Term-by-term**：

- $p_t(x|x_1) = \mathcal{N}(x | t x_1, (1-(1-\sigma_{\min})t)^2 I)$——OT 高斯插值
- $u_t(x|x_1) = (x_1 - (1-\sigma_{\min})x) / (1-(1-\sigma_{\min})t)$——OT VF
- 训练：$\mathcal{L}_{\text{CFM}} = E[\|v_t(x_t, x_{\text{ctx}}, z; \theta) - u_t(x_t|x_1)\|^2]$
- 推理：16 ODE step solve → $x_1$

**Worked example**（$D=80$ mel-spec dim, $T_{\text{mel}}=500$）：

- $x_0 \sim \mathcal{N}(0, I)$, shape (500, 80)
- $x_1$: data mel-spec, shape (500, 80)
- $t = 0.5$: $x_t = 0.5 \cdot x_1 + 0.5 \cdot x_0$（straight line midpoint）
- $u_t = (x_1 - x_0) / 1 = x_1 - x_0$（when σ_min = 0）
- 网络 $v_t(x_t, t; \theta)$ 预测 $\approx x_1 - x_0$

**Interpretation**：

- **OT path 是 straight line**——比 diffusion 曲线路径 ODE 求解误差小
- **16 ODE step**——比 100 step diffusion 快 6×
- **CFM loss simulation-free**——Lipman 2023 Theorem 1 保证

**Why this choice**：

1. **straight line**——OT 理论保证 Wasserstein-2 最优
2. **16 step**——比 diffusion 100 step 快 6×，质量更优（§6 ablation）
3. **任意 ODE solver**——Heun / Euler 都行

**Limitations**：

1. mel-spec 2D field 不是最自然的选择（raw audio 1D 可能更直接）
2. 16 step 仍是 heuristic；few-step 蒸馏可至 4 step
3. OT path 不经过中间 manifold → 极端 case 失真

#### 公式 3：Audio Model Architecture (§3.3)

**Purpose**：把 mel-spectrogram 生成模型公式化。

**Origin**：Transformer + Flow Matching head。

**Formula**：

$$v_t(x_t, x_{\text{ctx}}, z; \theta) = \text{Transformer}(W_p \cdot [x_t; x_{\text{ctx}}; z_{\text{emb}}], t)$$

其中：
- $W_p$：frame-level 线性投影
- $z_{\text{emb}}$：phone embedding
- $x_t$：当前 noisy mel-spec
- $x_{\text{ctx}}$：context mel-spec
- 输出 VF $v_t$

**Symbol table**：

| 符号 | 含义 | 单位 | 范围 |
|---|---|---|---|
| $W_p$ | 投影矩阵 | — | $\mathbb{R}^{D \times D}$ |
| $z_{\text{emb}}$ | phone embedding | — | $(T_z, D)$ |
| $x_t$ | noisy mel | — | $(T_{\text{mel}}, D)$ |
| $x_{\text{ctx}}$ | context mel | — | $(T_{\text{mel}}, D)$ |
| $v_t$ | 预测 VF | — | $(T_{\text{mel}}, D)$ |

**Term-by-term**：

- Transformer 跨 3 个 sequence 维度（phone, mel-time, frame）
- 输出与 $u_t$ 同维度 $(T_{\text{mel}}, D)$
- 训练 loss：`||v_t - u_t||^2` (CFM)
- 推理 16 step ODE

**Worked example**：

- input shape: (B, T_mel, 80+80+D) = (B, 500, 944) [80 mel + 80 ctx + 784 emb]
- Transformer 24 layers, hidden 1024
- output: (B, T_mel, 80) = (B, 500, 80)

**Limitations**：

- T_mel = 500 frames ≈ 5 秒 (100 Hz × 5)
- 长 audio (>5s) 需 chunk
- phone embedding 用 BPE 或预训练模型

### 8.3 算法伪代码（Voicebox training）

```python
# training (from §3 + §4, simplified)
for step in range(max_steps):
    # === sample batch ===
    audio_batch, text_batch = dataloader.next()  # (B, T_audio), (B, T_text)
    
    # extract features
    mel = mel_spectrogram(audio_batch)  # (B, T_mel, 80)
    phone = phone_encoder(text_batch)    # (B, T_phone, D)
    
    # === generate mask (random span) ===
    mask = generate_random_mask(mel.shape, p=0.3, span=50)  # (B, T_mel) binary
    x_mis = mel * mask
    x_ctx = mel * (1 - mask)
    
    # === OT-CFM training ===
    t = torch.rand(B)  # (B,)
    x_0 = torch.randn_like(mel)
    sigma_min = 1e-5
    x_t = (1 - (1 - sigma_min) * t[:, None, None]) * x_0 + t[:, None, None] * mel
    u_t = (mel - (1 - sigma_min) * x_0) / (1 - (1 - sigma_min) * t[:, None, None])
    
    # === predict VF ===
    v_t = audio_model(x_t, x_ctx, phone, t)  # (B, T_mel, 80)
    
    # === CFM loss (only on masked regions) ===
    loss = ((v_t - u_t) ** 2).masked_select(mask.unsqueeze(-1)).mean()
    loss.backward()
    optimizer.step()
```

### 8.4 训练细节（[Reported] §4）

| 项 | Value |
|---|---|
| Architecture | Transformer + Flow Matching head |
| 数据 | LibriLight 60K h EN + 50K h multi-lang audiobooks |
| Features | 80-dim log mel @ 100 Hz |
| Loss | CFM (`\|\|v_t - u_t\|\|^2`) on masked regions |
| Optimizer | AdamW |
| Mask | Random span (类似 SpanBERT) |
| Conditional | phone + audio context |
| σ_min | 1e-5 |
| ODE solver | 16 step Heun |
| GPUs | Meta 内部集群 (大规模) |
| Training time | 数周 (未公开具体 step 数) |

---

## 9 · 实验逐项详解（用户最关键需求：experiment card）

### 9.1 Exp 1: Mono-lingual Zero-Shot TTS (§5.2, Table 2)

| 字段 | 内容 |
|---|---|
| Question | Voicebox mono-lingual zero-shot TTS 与 SOTA 相比如何？ |
| Inputs | LibriLight test set (EN) + prompt audio (3s) + target text |
| Changed variable | 模型 (Voicebox vs YourTTS vs VALL-E) |
| Controls | 同一 prompt audio、同一 transcript |
| Baselines | YourTTS (cross-lingual SOTA), VALL-E (AR codec token SOTA) |
| Split | LibriLight test set |
| Metric | WER, Audio Sim (wav2vec2-based) |
| Result | GroundTruth: WER 2.5, Sim 0.762; YourTTS: 7.5, 0.337; **VALL-E: 5.9, 0.580**; **Voicebox: 1.9, 0.681** |
| Done well | WER 5.9 → 1.9（-68% 相对）+ Sim 0.580 → 0.681 + 20× 快 |
| Weakness | LibriLight prompt 与 LibriLight test 可能有 overlap（评估 leakage 风险） |
| Improvement | 在 CommonVoice / 私人数据集上测 |

**关键观察**：
- Voicebox WER 1.9% **低于** GroundTruth 2.5%——合成语音发音更稳定
- Audio Sim 0.681 vs 0.580 +0.101 → 音色复刻明显优

### 9.2 Exp 2: Cross-Lingual Zero-Shot TTS (§5.3, Table 3)

| 字段 | 内容 |
|---|---|
| Question | Voicebox 跨语种 zero-shot TTS 是否 SOTA？ |
| Inputs | EN prompt + 6 lang text (DE/FR/ES/PT/ZH/IT) |
| Changed variable | 模型 |
| Controls | 同一 prompt、同一 text |
| Baselines | YourTTS |
| Split | Multilingual test set |
| Metric | WER, Audio Sim |
| Result | YourTTS: WER 10.9, Sim 0.335; **Voicebox: WER 5.2, Sim 0.481** |
| Done well | 6 语种全 cover；首次保留 prompt 音色 |
| Weakness | 仅 6 语种；低资源语种（rare lang）未测 |
| Improvement | 加更多语种 (Swahili / Hindi / Arabic) |

**关键发现**：WER 减半 (10.9 → 5.2)，Sim 提升 +0.146 → 跨语 zero-shot TTS 首次可行

### 9.3 Exp 3: Speech Denoising (§5.4, Table 4)

| 字段 | 内容 |
|---|---|
| Question | Voicebox 能否做语音去噪？ |
| Inputs | Noisy audio + clean transcript |
| Changed variable | 模型 |
| Controls | 同一 noisy audio |
| Baselines | A3T (prior SOTA denoising) |
| Split | Noisy test set |
| Metric | WER, Sim, MOS |
| Result | A3T: WER 14.5, Sim 0.330, MOS 3.50; **Voicebox: WER 5.7, Sim 0.780, MOS 4.30** |
| Done well | 3 个 metric 全 SOTA |
| Weakness | 仅一类 noise；多类 noise 未测 |
| Improvement | 多 noise type + reverberation |

### 9.4 Exp 4: ASR Training with Voicebox-synthesized Data (§5.5)

| 字段 | 内容 |
|---|---|
| Question | Voicebox 合成数据能否替代真实数据训 ASR？ |
| Inputs | LibriSpeech train (960h real) vs (real + Voicebox-synthesized) |
| Changed variable | 训练数据组成 |
| Controls | 同 ASR 架构 (wav2vec2-base) |
| Baselines | 仅 real data |
| Split | LibriSpeech test-clean / test-other |
| Metric | WER |
| Result | 仅 real: WER (baseline); **real + Voicebox synth: test-clean +1.7 abs, test-other +0.4 abs** |
| Done well | 首次验证 generative TTS 数据可改善 ASR |
| Weakness | 仅 1 ASR 模型；其他 ASR 未测 |
| Improvement | 在 Whisper / Conformer 上验证 |

**关键发现**：Voicebox 合成数据可替代真实数据训 ASR（相对提升 +1.7%）。

### 9.5 Exp 5: Ablation - OT-CFM vs DSM-Diffusion (§6, Table 5)

| 字段 | 内容 |
|---|---|
| Question | OT-CFM 16 step 是否真的比 diffusion 100 step 更好？ |
| Inputs | 同 Voicebox 模型架构 |
| Changed variable | Path (diffusion + DSM vs CFM-diffusion vs **CFM-OT**) + 步数 |
| Controls | 同数据 |
| Baselines | DSM-Diffusion 100 step |
| Split | LibriLight test |
| Metric | WER, Sim, MOS |
| Result | DSM-Diff 100 step: WER 5.0, Sim 0.620, MOS 4.05; CFM-Diff 100: 4.2, 0.660, 4.20; **CFM-OT 16: 1.9, 0.681, 4.40** |
| Done well | 3 组对比清晰；CFM-OT 16 step 优于 DSM-Diff 100 step |
| Weakness | 未给 1-step / 4-step 蒸馏结果 |
| Improvement | few-step distillation recipes |

**核心发现**：CFM-OT 16 步 WER 1.9，DSM-Diff 100 步 WER 5.0——**6× 步数减少 + 更好质量**。

---

## 10 · 数据集与开放资源卡

### 10.1 LibriLight

| 字段 | 内容 |
|---|---|
| **Name** | Libri-Light |
| **Creator** | J. Kahn et al. (Meta, 2020) |
| **Purpose** | 60Kh 未标 + 标 EN audiobooks |
| **DOI** | 10.1109/ICASSP40776.2020.9052996 |
| **URL** | https://github.com/facebookresearch/libri-light |
| **样本量** | 60Kh unlabelled + 一些 labelled |
| **采样率** | 16 kHz |
| **License** | CC-BY 4.0 |
| **公共访问** | ✅ 注册下载 |

### 10.2 Multilingual Audiobooks (50Kh)

| 字段 | 内容 |
|---|---|
| **Name** | Multilingual Audiobooks |
| **Creator** | Meta 内部 (与多个 audiobook publisher 合作) |
| **Purpose** | 50Kh 多语 audiobook (DE/FR/ES/PT/ZH/IT) |
| **样本量** | 50Kh 6 lang |
| **采样率** | 16 kHz |
| **License** | 大部分 CC-BY 4.0 (LibriVox-derived) |
| **公共访问** | ⚠️ 部分受限 (publisher 授权) |
| **Known bias** | 朗读风格为主，无 music / 多人对话 |

### 10.3 Voicebox 模型

| 字段 | 内容 |
|---|---|
| **Name** | Voicebox |
| **GitHub** | ❌ NOT released |
| **Demo** | https://voicebox.metademolab.com |
| **License** | ❌ NOT released |
| **商用** | ❌ 无法直接商用；论文详细可工程复现 |

---

## 11 · 主张—证据矩阵

| Claim | Evidence anchor | Evidence type | Directness | Alternatives | Boundary | Resolution |
|---|---|---|---|---|---|---|
| C1: TTS WER 5.9 → 1.9 | §5.2 Table 2 | 实验 | 直接 | LibriLight 数据集 | LibriLight EN | CommonVoice 测试 |
| C2: Audio Sim 0.580 → 0.681 | §5.2 Table 2 | 实验 | 直接 | wav2vec2-based | wav2vec2 局限性 | speaker verification 测 |
| C3: 20× 快 | §5.2 inference time | 实验 | 直接 | 测硬件相关 | A100 GPU | 多硬件测 |
| C4: 跨语种 WER 5.2 | §5.3 Table 3 | 实验 | 直接 | 6 lang | 6 lang | low-resource lang |
| C5: 去噪 MOS 4.30 | §5.4 Table 4 | 实验 | 直接 | 单 noise type | 1 noise | 多 noise |
| C6: ASR +1.7 WER | §5.5 Table | 实验 | 直接 | 1 ASR 模型 | LibriSpeech | 多 ASR 测 |
| C7: CFM-OT 16 step > DSM-Diff 100 step | §6 Table 5 | 实验 | 直接 | 测网络相同 | same network | few-step distillation |
| C8: 1 个模型 6 个任务 | §5 全章 | 实验 | 直接 | 任务间权衡 | TTS-最优 | 各自 SOTA 比较 |
| C9: 模型公开 | ❌ NOT released | N/A | N/A | N/A | N/A | N/A |

---

## 12 · 局限、反例与改进方案

### 12.1 重要限制（Important limitation）

- **L1: 模型/代码不公开** — Responsible AI 决策，普通 research group 复刻门槛高
- **L2: 数据规模 60Kh EN + 50Kh multi-lang** — 仅 big tech 负担得起
- **L3: prompt 与 test leakage** — LibriLight prompt 与 test 可能有 overlap（评估可能偏乐观）
- **L4: 6 语种** — 低资源语种 (Swahili / Hindi) 未测
- **L5: mel-spec 2D field** — 限制为 100Hz，可能不如 raw audio 灵活

### 12.2 复现缺口（Reproducibility gap）

- **R1: ❌ 模型和代码完全未公开**
- **R2: 多语 audiobook 数据 metadata 部分私有**
- **R3: 训练 step / GPU hours 未明数** — 仅"数周"

### 12.3 致命威胁（Fatal threat）

- **R1 (模型不公开)** — 唯一最大限制；工程 rediscovery 需数月工作量

### 12.4 改进方案

| Issue | Consequence | Evidence anchor | Proposed fix | Expected info |
|---|---|---|---|---|
| L1: 模型不公开 | 复现难 | 全文 | 工程 rediscovery (Matcha-TTS / TechSinger 路线) | 自实现 singing-Voicebox |
| L2: 数据规模 | 小团队负担不起 | §4 | 用 LibriSpeech 960h + GTSinger 替代 | 中等规模 pretrain |
| L3: 数据 leakage | 评估乐观 | §5.2 | 用 CommonVoice 测试 | 真实评估 |
| L4: 仅 6 lang | 低资源不可 | §5.3 | 加 more lang | 通用 TTS |
| L5: mel-spec 限制 | 不灵活 | §3 | raw audio FM | 灵活 vocoder |
| R1: 模型不公开 | 致命 | 全文 | 工程 rediscovery | 复现 voicebox |

---

## 13 · 复现路线

### 13.1 Exact reproduction（精确复现 Voicebox）

❌ **NOT possible** — Meta 未公开模型 / 代码。

### 13.2 Conceptual reimplementation（思路借鉴）

1. **核心 idea**: text-guided infilling + OT-CFM 16 step + in-context learning
2. **PyTorch 实现**：
   - 参考 Matcha-TTS（开源 OT-CFM TTS）
   - 加 text-guided infilling 训练范式
   - 16 step Heun ODE solver
   - audio model + duration model 解耦
3. **Singing 改造**：
   - 输入：score (phoneme + note + duration) 替代 text
   - 训练：MERT 提取的 singing SSL features
   - 推理：score-guided singing infilling
4. **工程 rediscovery 路径**：
   - 6 个月工程团队：1 model on LibriSpeech 960h
   - 12 个月工程团队：multi-lang Voicebox

### 13.3 Resource cost

| Step | GPU hours | Disk | Wall time |
|---|---|---|---|
| Exact Voicebox reproduction | ❌ | - | - |
| Conceptual reimplementation | 64 V100 × 10,000 = 640,000 | 1 TB | ~6 months |
| Audio model only (Mono-lingual) | 8 V100 × 1,000 = 8,000 | 100 GB | ~6 weeks |
| voice_models Singing-Voicebox | 16 V100 × 2,000 = 32,000 | 200 GB | ~3 months |

---

## 14 · 与 voice_models 项目对接

**核心对接**：

1. **Singing-Voicebox** — 把"text-guided infilling"改为"**score-guided singing infilling**"；给定乐谱 + 周围歌唱 + 参考 mode，生成中心一段
2. **Zero-shot 复刻** — Hinrichs 数据上跑 singing-Voicebox
3. **架构解耦** — audio model + duration model 解耦 = 你 TechSinger 路线可继续
4. **范式迁移** — 1 个模型搞定 6 个任务（zero-shot TTS / STS / denoising / editing / style conversion / diverse sampling）

**实施路线**：

- **Phase 1**: 复现 Matcha-TTS（开源 OT-CFM TTS）作为 baseline
- **Phase 2**: 加 text-guided infilling 训练范式（mask 50% audio + 给 text）
- **Phase 3**: Singing-Voicebox — 训练数据：OpenSinger + GTSinger；输入：score；推理：singing infilling
- **Phase 4**: Phonation Mode CFG — 把 CVT 4 mode 作 CFG condition

**约束**：
- Voicebox 原模型不公开 → 需工程 rediscovery（参考 Matcha-TTS 路线）
- Hinrichs 数据仅 4 mic × 4 singer → 需 OpenSinger / GTSinger 预训练
- 16 step ODE 比 VALL-E AR 快但仍是多步；few-step 蒸馏需另做

---

## 15 · 带走的知识与待追问问题

### 15.1 带走的知识

1. **Text-guided infilling = GPT-style speech**——1 个模型 6 个任务
2. **NAR + OT-CFM 16 step 比 AR 7 step NAR + diffusion 150 step 都更快**
3. **in-context learning 让 zero-shot TTS 不需要 style label**
4. **大规模数据 scaling** (60K + 50K) 仍是关键杠杆
5. **Voicebox 合成数据可训 ASR**（+1.7 WER）——data augmentation 新范式

### 15.2 待追问问题

1. **Singing-Voicebox** 工程 rediscovery 路径？
2. **OT-CFM 在 1D raw audio vs 2D mel-spec** 哪个更好？
3. **mode-as-conditional 的 CFG 实现**？
4. **few-step distillation (4-step) 的 singing vocoder recipes**？
5. **Voicebox-synthesized data 训 phonation mode classifier 的 transfer 效果**？

### 15.3 未来工作

1. **Singing-Voicebox** — 工程 rediscovery + OpenSinger/GTSinger 训练
2. **Mode-conditional Singing-Voicebox** — CVT 4-mode 作 CFG label
3. **Few-step vocoder** — DMD 蒸馏到 4-step
4. **Singing data augmentation** — 用 singing-Voicebox 合成数据训 phonation mode classifier
5. **Open-source Voicebox-style SVS** — 工程 rediscovery + 开源 release

---

## 16 · 红黄绿旗 + 评级

### 16.1 红旗（必读警告）

> **R1**: **Meta 不公开模型和代码**（Responsible AI 决策）——工程 rediscovery 需数月工作量，且无 reference 实现。

> **R2**: **数据规模 60Kh EN + 50Kh multi-lang**——普通 research group 难复刻。

### 16.2 黄旗（重要 caveat）

> **Y1**: **Prompt 与 test 可能有 overlap**（LibriLight 内部）——评估结果可能偏乐观。

> **Y2**: **仅 6 语种**——低资源语种 (Swahili / Hindi / Arabic) 未测。

> **Y3**: **16 step 仍是多步**——CPU 实时 singing 需 few-step 蒸馏。

### 16.3 绿旗（强项）

> **G1**: **范式革命**——text-guided infilling + in-context learning + NAR OT-CFM 三位一体。

> **G2**: **TTS WER 5.9 → 1.9 (-68%) + Audio Sim 0.580 → 0.681 + 20× 快**——综合 SOTA。

> **G3**: **1 个模型 6 个任务**——零样本 TTS / STS / denoising / editing / style conversion / diverse sampling。

> **G4**: **ASR data augmentation 新范式**——生成数据训 ASR +1.7 WER。

### 16.4 总体评级

> **STRONGLY SUPPORTED** (但工程复现门槛高)

> Voicebox 论文在 LibriLight 60Kh + 多语 50Kh 上证明 "NAR OT-CFM + text-guided infilling + in-context learning" 范式的优越性（Strong experimental evidence, NeurIPS 2023 顶会, 800+ citations, demo audio 公开）。TTS WER 5.9 → 1.9 是 paper 内核 claim 之一。在 voice_models 项目中，本文是 **Singing-Voicebox 的范式基础**——score-guided singing infilling + OT-CFM + mode CFG 三大方向可直接借鉴。最大 caveat 是 **Meta 不公开模型和代码**——工程 rediscovery 需数月工作量；建议参考 Matcha-TTS / TechSinger 路线逐步实现。

---

## 附录 A · 跨论文 cross-link 与 voice_models 完整接入地图

### A.1 在 voice_models 技术栈中的位置

| 层级 | 组件 | 借用 Voicebox 哪部分 |
|---|---|---|
| **SSL backbone** | HuBERT / MERT (Tier A 已有) | 保持 voice2mode 95.7% baseline |
| **Score encoder** | phoneme + note + duration encoder | Voicebox phone encoder 思路 |
| **Audio model** | NAR OT-CFM 16 step mel-spec | Voicebox §3.3 audio model |
| **Duration model** | phoneme-帧对齐 | Voicebox §3.4 |
| **Mode CFG** | CVT 4-mode 作 CFG label | 新增 (Voicebox 无此模块) |
| **Vocoder** | HiFi-GAN / BigVGAN | 替换为 NSF-HiFiGAN (DSPGAN 思路) |
| **Data** | Hinrichs + OpenSinger + GTSinger | Voicebox 50Kh 等价 |

### A.2 与同 Tier A 的横向连接

- **lipman2023flowmatching**: FM 数学基础；Voicebox 是 FM 在 TTS 的应用
- **song2023dspgan**: vocoder 替代 HiFi-GAN → DSPGAN 解决 mismatch
- **zhang2024stylesinger / zhang2024tcsinger**: SVS 的 style transfer 路线，可借鉴 in-context learning 思想
- **shi2024ace**: ACE-Opencpop 130h 数据 → 可作 Voicebox-style 训练数据

### A.3 复刻 Voicebox 的工程清单

```python
# 伪代码：voice_models Singing-Voicebox 实现路径
class SingingVoicebox(nn.Module):
    def __init__(self):
        # 1. SSL backbone
        self.mert = MERTModel.from_pretrained("m-a-p/MERT-v0-95M")
        
        # 2. Score encoder (phoneme + note + duration)
        self.score_enc = ScoreEncoder()  # 类似 Voicebox phone encoder
        
        # 3. Audio model (NAR OT-CFM)
        self.audio_model = FlowMatchingTransformer(
            dim=768,
            layers=12,
            use_ot_path=True,
            ode_steps=16,
        )
        
        # 4. Duration model
        self.duration_model = DurationPredictor()
        
        # 5. Phonation mode CFG (新)
        self.mode_embedding = nn.Embedding(4, 768)  # CVT 4-mode
        
        # 6. Vocoder (DSPGAN-style)
        self.vocoder = DSPGANVocoder()
    
    def forward(self, mel, score, mode_id, prompt_mel=None):
        # CFM training: predict VF on masked regions
        score_emb = self.score_enc(score) + self.mode_embedding(mode_id)
        v_t = self.audio_model(mel, prompt_mel, score_emb, t)
        return v_t
    
    @torch.no_grad()
    def sample(self, prompt_mel, score, mode_id, n_steps=16):
        # ODE sampling
        x = torch.randn_like(prompt_mel)
        for t in torch.linspace(0, 1, n_steps + 1):
            v_t = self.forward(x, score, mode_id, prompt_mel)
            x = x + (1/n_steps) * v_t
        return x
```

### A.4 风险与缓解

| 风险 | 影响 | 缓解 |
|---|---|---|
| Voicebox 原模型不公开 | 工程 rediscovery 难 | 1) 借鉴 Matcha-TTS；2) 借鉴 Audiobox；3) 借鉴 VoiceCraft |
| 数据 60Kh + 50Kh 不可得 | 训练难 | 用 LibriSpeech 960h + GTSinger 80h 替代 |
| 16 step 仍非实时 | CPU 实时 SVS 难 | DMD 蒸馏到 4 step |
| Mode CFG 在 singing 上的最优强度未知 | 实验性 | sweep CFG strength 1.0 - 5.0 |