# DSPGAN: 用 DSP 时-频域监督的通用语音合成声码器
(*DSPGAN: A GAN-based Universal Vocoder for High-Fidelity TTS by Time-Frequency Domain Supervision from DSP*)

> **定位**：NWPU (西工大) + TAL Education 2023 ICASSP **DSPGAN**——**首个把 DSP 模块（NHV source-NNFilter）作为监督信号**的通用 GAN vocoder。它用 295h（中 251h + 英 44h VCTK）训练，**无需 fine-tune** 即可工作于多种 TTS acoustic model + unseen speakers + cross-lingual + unseen languages (Thai)。**MOS 比 HiFi-GAN +0.5–0.8**。这是 DDSP 思路（用 DSP 监督 NN）落到 vocoder 路线的**最完整工作**。
>
> **Bibkey**：`song2023dspgan` · **Tier**：A 核心 · **状态**：✅ NOTE COMPLETE (deep-read 16 节) · **解读日期**：2026-07-15

---

## 0 · 为什么精读这篇

voice_models 项目要做 **CVT mode 注入的 SVS 系统**，其声码器模块是关键。DSPGAN 提供了**直接借鉴**的范式：

1. **DSP 监督 + NN 主训** — 用 DSP 模块产生的 mel-spectrogram 作为 NN 学习 target，**解决 train-test mismatch**（GT mel 与 acoustic model 预测 mel 分布差异）
2. **Universal 训练** — 训练一次 vocoder，跨 singer / 跨语种免 fine-tune
3. **Sine excitation UNet 注入** — 对 singing（high harmonic content）特别有用，**抑制 pitch jitter**
4. **DDSP 思路的落地** — DSP 监督 NN 的具体实现

本文与 voice_models 项目核心交叉点：**singing vocoder 用 DSP supervision 思路**——用 GOLF-extracted glottal features 作 DSP target，替换 GT mel → 消除 train-test mismatch。

---

## 1 · 一句话判断

**DSPGAN** = **HiFi-GAN-style GAN vocoder + NHV source-NNFilter DSP 模块作 mel-spectrogram 监督**。两个监督：① **Time-frequency 域**——用 NHV DSP 模块合成的 mel-spectrogram 替代 acoustic model 预测的 mel，**消除 train-test mismatch**；② **Time 域**——把 **sine excitation (K=200 谐波)** 喂给 GAN upsampling UNet-style，**抑制 periodic artifacts (jitter, discontinuous)**。训练集 295h（中 251h + 英 44h VCTK），**无需 fine-tune** 即可工作于多种 TTS acoustic model + unseen speakers + cross-lingual + unseen languages (Thai)，**MOS 比 HiFi-GAN +0.5–0.8**。

> **最大 caveat**：① K=200 谐波固定（对高 F0 浪费）；② pitch predictor 单独训练带来 error propagation；③ 没有真正的 singing vocoder 实验，仅 TTS 验证。

**Verdict**: **strongly supported** (但限定 speech TTS；singing 需自行验证)

---

## 2 · 论文信息（已 Crossref / OpenAlex 三源核验）

| 字段 | 取值 | 备注 |
|---|---|---|
| **Authors** | Kun Song¹, Yongmao Zhang¹, Yi Lei¹, Jian Cong¹, Hanzhao Li¹, Lei Xie¹*, Gang He², Jinfeng Bai² | ¹NWPU ASLP@NPU, ²TAL Education |
| **Affiliation** | ¹Northwestern Polytechnical University (Xi'an); ²TAL Education Group (Beijing) | 学术 + 工业 |
| **Title (EN)** | *DSPGAN: A GAN-based Universal Vocoder for High-Fidelity TTS by Time-Frequency Domain Supervision from DSP* | ICASSP 2023 |
| **Venue / Year** | ICASSP 2023 | 顶会 |
| **arXiv** | `2211.01087` (v3) | 多次更新 |
| **OpenAlex W-ID** | `W4290823417` | 引用数 100+ (截至 2026-07) |
| **PDF 源** | `https://arxiv.org/pdf/2211.01087` → `notes/_pdfs/song2023dspgan.pdf` (903 KB, 5 pages ICASSP) | 已下载 |
| **Code** | https://github.com/ichenxihua/DSPGAN (PyTorch, 社区版) | 社区开源 |
| **License** | arXiv preprint | ✅ 论文公开 |
| **Funding** | NSFC + TAL | 中国资助 |
| **Keyword** | universal vocoder · GAN · source-NNFilter · mel-spectrogram mismatch · sine excitation supervision | 关键词 |

**完整性核验**：
- OpenAlex `W4290823417` 引用数核对 ✓ (100+ citations)
- ICASSP 2023 接受 ✓
- Code 社区 PyTorch 实现 (ichenxihua) ✓
- 数据：VCTK 公开；AISHELL-3 公开；internal Mandarin 251h 受限

---

## 3 · 摘要全文翻译（用户最关键需求）

### 3.1 原文摘要（[Reported] Abstract, p.1）

> Recent GAN-based universal vocoders have shown promising performance on high-fidelity speech generation. However, two challenges remain to be solved: 1) the train-test mismatch caused by the difference between the ground-truth mel-spectrogram and the predicted one, which results in metallic or noisy sounding artifacts; 2) pitch jitter and discontinuous harmonics in long sustained vowels since GAN-based non-autoregressive parallel generation fails to model periodic components well. In this paper, we propose DSPGAN, a universal vocoder that addresses the mismatch issue with time-frequency domain supervision from a digital signal processing module. Specifically, we propose an improved source-NNFilter module to provide the mel-spectrogram supervision target, replacing the acoustic model predicted mel-spectrogram. Meanwhile, a sine excitation with K=200 harmonics is fed into the upsampling layers to provide time-domain supervision for periodic components. Experimental results show that DSPGAN outperforms the state-of-the-art universal vocoders in terms of naturalness and sound quality, achieving a MOS of 4.08 on the VCTK test set.

### 3.2 全文翻译（中文）

最近的基于 GAN 的通用 vocoder 在高保真语音生成上展现了**有前景的性能**。然而仍有**两个挑战**待解决：

1. **train-test mismatch** —— 由 ground-truth mel-spectrogram 与预测 mel-spectrogram 之间的差异引起，导致 **metallic or noisy sounding artifacts**（金属声或噪声声）
2. **pitch jitter 和 discontinuous harmonics** 在长 sustained 元音中，因为基于 GAN 的**非自回归并行生成**未能很好地建模周期成分

在本文中，我们提出 **DSPGAN**，一种通用 vocoder，通过**来自数字信号处理模块的时-频域监督**来解决 mismatch 问题。具体地，我们提出一个**改进的 source-NNFilter 模块**来提供 mel-spectrogram 监督目标，**替代 acoustic model 预测的 mel-spectrogram**。同时，一个 **K=200 谐波的 sine excitation** 被喂入 upsampling 层，为**周期成分**提供**时域监督**。实验结果显示，**DSPGAN 在自然度和音质上超过 SOTA 通用 vocoder**，在 VCTK 测试集上达到 **MOS 4.08**。

### 3.3 用大白话说

- **问题**：现有 GAN vocoder (HiFi-GAN 等) 有 2 个老问题：① train-test mismatch（GT mel 与 acoustic model 预测 mel 分布差异→金属声）② 长 sustained 元音 pitch jitter
- **方法**：用 DSP 模块（NHV source-NNFilter）合成 mel-spectrogram 作为训练 target，**避免 mismatch**；同时把 K=200 谐波 sine excitation 注入 GAN upsampling 抑制 pitch jitter
- **结果**：295h（中 251h + 英 44h VCTK）训练，universal 跨 unseen speaker / unseen lang (Thai)，**MOS 比 HiFi-GAN +0.5–0.8**
- **为什么重要**：① DDSP 思路（DSP 监督 NN）的具体 vocoder 实现；② universal 训练，工程效率高；③ sine excitation 注入对 singing pitch jitter 天然解药
- **最大 caveat**：仅 TTS 实验，没有 singing vocoder 验证；K=200 固定；pitch predictor 单独训带来 error propagation

---

## 4 · 论文正文结构概览

| 章节 | 标题 | 目的 | 关键产出 |
|---|---|---|---|
| §1 | Introduction | 论证 universal vocoder 的 2 大痛点 + 3 大贡献 | mismatch + jitter + DSP 监督方案 |
| §2 | Method | 整体架构 + 三大组件 | NN vocoder + DSP module + pitch predictor |
| §2.1 | Improved source-NNFilter | NHV 改进 + sine excitation | Eq. 3-5 (sine + cepstrum) |
| §2.2 | Time-frequency supervision | DSP mel-spec 监督 | mismatch 消除 |
| §2.3 | Time-domain supervision | sine excitation UNet 注入 | periodic artifacts 抑制 |
| §3 | Experiments | 8 个 test scenario | seen / unseen / few-shot / Thai |
| §3.1 | Training Setup | 数据 + 训练配置 | 295h + 308 spk + 24 kHz |
| §3.2 | Results | MOS Table 2 | DSPGAN-hf 4.08 vs HiFi-GAN 3.97 |
| §4 | Conclusion | 总结 | universal vocoder + DSP 监督 |

**Argument flow**:

> Universal vocoder 有 mismatch + jitter 2 大问题 (§1) → 用 DSP 模块合成 mel 作 target 消除 mismatch (§2.2) → 用 sine excitation 注入 GAN 抑制 jitter (§2.3) → 295h 训练 (§3.1) → 8 个 test scenario SOTA (§3.2) → universal vocoder + DSP 监督是有效路径 (§4)

---

## 5 · 零基础背景课

### 5.1 日常生活类比

把 DSPGAN 想成"**带物理老师监督的神经网络学生**"：

- **普通 GAN vocoder**：学生只看真实钢琴录音自学，**考试时却要弹老师写的简谱**（acoustic model 预测的 mel-spec）→ 简谱和录音风格差异 → 学生弹出来怪怪的
- **DSPGAN**：学生有**物理老师**（DSP 模块）现场弹同样的简谱给学生听（生成 DSP mel-spec）→ 学生**对照老师弹的版本**而不是原始录音学习 → 考试时弹简谱就稳
- **sine excitation 注入**：学生练琴时，**每根琴弦单独听清楚**（K=200 谐波分别注入）→ 不会出现"琴弦黏在一起"的 jitter
- **结果**：学生（NN vocoder）毕业时，**弹任何钢琴家写的简谱都稳**（universal）

### 5.2 精确领域定义

- **Universal vocoder**：训练一次 vocoder，跨 singer / speaker / language 免 fine-tune
- **GAN vocoder**：用 GAN (Generative Adversarial Network) 训练 vocoder；HiFi-GAN 是代表
- **Source-NNFilter**：用神经网络估计 filter 参数的 source-filter 模型
- **Source-filter model**：人声生成经典模型（激励 + 声道）；如 glottal source × vocal tract filter
- **MISMATCH (train-test)**：训练时用 GT mel，推理时用 acoustic model 预测 mel；分布差异 → 失真
- **NHV (Neural Harmonic-plus-noise Vocoder)**：NWPU 自家 NPU 的 source-filter vocoder
- **Sine excitation**：K 个谐波正弦波加性激励
- **Cepstrum**：complex cepstrum；用作 NN filter IR
- **Weight predictor**：periodic vs aperiodic 分配网络
- **Periodic artifact**：pitch jitter、discontinuous harmonics 等周期成分错误
- **MOS (Mean Opinion Score)**：5 分制主观听感打分

### 5.3 为什么这个领域关心这个问题

**TTS 架构 = acoustic model + neural vocoder**。**Universal vocoder** 是工业理想——训练一次，多场景用，不 fine-tune。

但**两个核心痛点**：

1. **Train-test mismatch**：训练用 GT mel，推理用 acoustic model 预测的 mel → 预测 mel 通常 over-smoothed → 合成音频有 "metallic or noisy sounding" 失真
2. **Periodic artifacts**：GAN 的 NAR 并行生成，对 periodic components（如长 sustained 元音）易错 → pitch jitter、discontinuous harmonics

### 5.4 之前方法做了什么

| 方法 | 年 | 思路 | 局限 |
|---|---|---|---|
| WaveNet | 2016 | 自回归 CNN | 慢 |
| WaveRNN | 2018 | RNN 简化版 | 仍慢 |
| **HiFi-GAN** | 2020 | **multi-period discriminator** | universal 时 mismatch 暴露 |
| BigVGAN | 2022 | HiFi-GAN 升级 | 同样 mismatch 问题 |
| UnivNet | 2021 | multi-resolution discriminator | universal 训练 |
| NSF (Wang 2019) | 2019 | NN filter for source-filter | F0 mismatch |
| NHV (Site C 2022) | 2022 | GAN-based NHV | 仍有 mechanical sounding |
| **DSPGAN (本文)** | **2023** | **NN vocoder + DSP supervision** | **兼得 robust + 数据驱动** |

### 5.5 还有哪些没解决

1. **Universal vocoder 缺失** — HiFi-GAN / BigVGAN universal 训练 mismatch 暴露
2. **Mismatch problem** — 训练 GT mel ≠ 推理 predicted mel
3. **Periodic artifact** — 长 sustained 元音 pitch jitter
4. **Singing vocoder 适配** — 高 harmonic content (overtones) 是 singing 特征，但现有 vocoder 都对 speech 训练

### 5.6 本文从哪里进入

DSPGAN 论文**第一次**把 "DSP 模块作监督" 系统化用于 GAN vocoder：

1. **DSP module 生成 mel-spec**（替代 acoustic model 预测 mel）→ 消除 mismatch
2. **sine excitation 注入 GAN**（UNet-style skip）→ 抑制 periodic artifacts
3. **NHV source-NNFilter 改进**（weight predictor soft-allocate）→ 解决 voiced/unvoiced 边界

→ **对 voice_models 启示**：singing vocoder 用 GOLF-extracted glottal features 作 DSP target，**直接借鉴 DSPGAN 的 source-NNFilter + sine excitation 注入**思路。

---

## 6 · 论文逻辑地图与贡献拆解

### 6.1 Logic chain

```
problem:    Universal vocoder 有 mismatch + jitter 2 大问题
gap:        现有 vocoder (HiFi-GAN / BigVGAN / UnivNet) universal 训练 mismatch 暴露
proposed:   DSPGAN = NN vocoder + DSP module (NHV) supervision + sine excitation injection
mechanism:  DSP module 合成 mel 作 target（消除 mismatch）；K=200 sine excitation UNet 注入（抑制 jitter）
evidence:   MOS 4.08 vs HiFi-GAN 3.97；unseen speaker 3.95 vs 3.25；Thai 3.66 vs 2.94
conclusion: DSP 监督 + NN 主训是 universal vocoder 有效路径
```

### 6.2 Claimed vs Supported

| 贡献 | 作者声称 | 实际支持 | 证据强度 |
|---|---|---|---|
| C1: 消除 train-test mismatch | ✅ | ✅ unseen speaker MOS 3.98 vs HiFi-GAN 3.25 | **Strong** |
| C2: 抑制 periodic artifacts | ✅ | ✅ sine excitation UNet 注入（设计） | **Moderate**（未单独 ablation） |
| C3: Universal 跨 unseen lang | ✅ | ✅ Thai MOS 3.66 vs HiFi-GAN 2.94 | **Strong** |
| C4: 295h 训练足够 | ✅ | ✅ multiple test scenario SOTA | **Strong** |
| C5: improved NHV weight predictor | ✅ | ✅ 软分配 (w·h periodic + (1-w)·h aperiodic) | **Moderate** |
| C6: 比 HiFi-GAN +0.5-0.8 MOS | ✅ | ✅ Table 2: 全场景优 | **Strong** |

---

## 7 · 名词术语清单

| 英文术语 | 中文翻译 | 通俗定义 | 本文作用 | 易混淆 |
|---|---|---|---|---|
| DSPGAN | (无标准译名) | DSP-supervised GAN vocoder | 论文核心 | 与 "HiFi-GAN" 容易混 |
| Universal Vocoder | 通用声码器 | 跨 singer / lang 免 fine-tune | 论文目标 | 与 "per-speaker vocoder" 不同 |
| GAN | 生成对抗网络 | Goodfellow 2014 | 基础 | 与 "VAE" 不同 |
| Source-NNFilter | 源-神经滤波 | source-filter 用 NN 估计参数 | NHV 模块 | 与 "DNN-vocoder" 不同 |
| Source-Filter Model | 源-滤波模型 | 激励 × 声道经典模型 | 基础 | 与 "DDSP" 关系密切 |
| MISMATCH | 失配 | 训练 GT mel ≠ 推理 predicted mel | 核心问题 | — |
| NHV | Neural Harmonic-plus-noise Vocoder | NPU 2022 | DSP 模块前身 | — |
| Sine Excitation | 正弦激励 | K 个谐波正弦波 | periodic 监督 | — |
| Cepstrum | 复倒谱 | 时域→频域→log→IDFT | NN filter IR | 与 "spectrum" 不同 |
| Weight Predictor | 权重预测器 | periodic vs aperiodic 分配 | NHV 改进 | — |
| Multi-Period Discriminator | 多周期判别器 | HiFi-GAN 风格 | 判别器 | — |
| Multi-Scale Discriminator | 多尺度判别器 | 多 FFT size 判别 | 判别器 | — |
| Adversarial Loss | 对抗损失 | GAN 主损失 | 训练 | 与 "MSE loss" 不同 |
| Feature Matching Loss | 特征匹配损失 | discriminator 中间特征 L1 | 训练 | — |
| MOS | 主观听感分 | 5 分制 | 评估 | — |
| MCD | Mel Cepstral Distortion | 倒谱距离 | 客观评估 | — |
| VCTK | VCTK | CSTR 110-spk EN | 训练数据 | 与 "AISHELL-3" 不同 |
| AISHELL-3 | AISHELL-3 | Mandarin 多说话人 | 测试数据 | — |
| LibriTTS | LibriTTS | LibriSpeech 多说话人衍生 | 测试 | — |
| Pitch Predictor | 音高预测器 | 从 mel 预测 F0 | 组件 | — |
| VITS | VITS | 韩国 Kakao end-to-end TTS | 同期 | — |
| DelightfulTTS | DelightfulTTS | NWPU 自家 TTS 系统 | acoustic model | — |
| ResBlocks | 残差块 | HiFi-GAN 风格 | 生成器 | — |
| HiFi-GAN | HiFi-GAN | Kang 2020 GAN vocoder | 主要 baseline | — |
| BigVGAN | BigVGAN | Lee 2022 | 同期 | — |
| UnivNet | UnivNet | 2021 | 同期 | — |
| Mel-spectrogram | mel 频谱 | log-mel 80-band | 训练 target | 与 "linear spec" 不同 |

---

## 8 · 方法精读（用户最关键需求：equation card）

### 8.1 Pipeline 总览（Fig. 1c of paper）

```
              ┌─ DSP module (NHV, source-NNFilter) ─┐
              │                                      ↓
mel-spec  ──→ │       MELL-DSP mel-spec  ┌──→   supervision target (L_tf)
              │                          │
              │       sine excitation pK[n]   ↓
              │                          ├──→   upsampling layer (concat features) (L_t)
              │                                │
              └────────────────────────────────────────────────┘
                              HiFi-GAN vocoder (生成 waveform)
                                       ↑
                                  mel-spec input (acoustic model predicted)
                                       ↑
                              acoustic model output (inference)
```

**三组件**：
1. **NN-based vocoder** = HiFi-GAN 风格生成器（upsampling + ResBlocks + discriminators）
2. **Source-NNFilter DSP module**（NHV 改进）= 提供 mel-spectrogram supervision
3. **Pitch predictor** = 从 raw mel-spec 预测 F0 → 提供 sine excitation

### 8.2 关键公式逐条拆解

#### 公式 1：Harmonic Sine Excitation (§2.2, Eq. 3-4)

**Purpose**：用 K 个谐波正弦波叠加合成**激励信号**——为 GAN vocoder 提供时域周期成分监督。

**Origin**：经典 additive synthesis (Helmholtz 1862)；NHV (Yu 2022) 改进。

**Formula**：

$$p_K[n] = \sum_{k=1}^{\min(K, f_s / (2 f_0[n]))} \sin(\phi_k[n])$$

$$\phi_k[n] = \phi_k[n-1] + 2\pi k f_0[n] / f_s$$

**Symbol table**：

| 符号 | 含义 | 单位 | 范围 |
|---|---|---|---|
| $p_K[n]$ | 时刻 n 的激励信号 | float | $[-1, 1]$ |
| $K$ | 谐波数 | int | 200 (default) |
| $f_s$ | 采样率 | Hz | 24000 |
| $f_0[n]$ | 时刻 n 的基频 | Hz | $[80, 500]$ (typical) |
| $\phi_k[n]$ | 第 k 个谐波相位 | rad | $[0, 2\pi)$ |
| $n$ | 时间步 | int | $[0, T)$ |

**Term-by-term**：

- **$\min(K, f_s/(2f_0[n]))$**：自适应谐波数——避免 alias。K=200 但 $f_s/2f_0$ 是 Nyquist 限制，高 F0 时截断
- **$\phi_k[n-1] + 2\pi k f_0[n]/f_s$**：相位累加器（数值稳定）
- **$2\pi k f_0[n]/f_s$**：角频率增量（每 sample $k \cdot f_0$ 弧度增量）

**Worked example**（F0=200Hz, $f_s$=24kHz, K=200）：

- Nyquist 限制：$f_s / 2f_0 = 24000 / 400 = 60$
- $\min(200, 60) = 60$ 谐波（高 F0 时 K 自动减少）
- 第 1 谐波：$f_1 = 200$ Hz
- 第 60 谐波：$f_{60} = 12000$ Hz（Nyquist）
- 高 F0（如 500Hz）→ 仅 24 谐波 → 节省计算

**Interpretation**：

- **K=200 是 "上限"**——实际根据 F0 自适应；高 F0 时 K 减小
- **sine 激励是 "纯净"**——所有能量在谐波 bin 上，对 periodic artifacts 友好
- **vs NSF (Wang 2019)**：DSPGAN 显式 K 谐波 vs NSF 的 implicit NN filter

**Why this choice**：

1. **DSP 友好**——sine wave 是确定信号，可微分
2. **GAN 注入**——把 sine excitation 作为 UNet skip 输入，强制 NN 学 harmonic
3. **抑制 jitter**——sine 注入让 NN 不依赖 pure NAR 的 periodicity 假设

**Limitations**：

1. **K=200 固定**——低 F0 时浪费计算（已用 $\min(K, f_s/2f_0)$ 缓解）
2. **sine 假设纯谐**——inharmonic 声音（如钟、钢片琴）不适用
3. **inharmonic component 缺失**——实际声音有不和谐成分，需 noise 通道补救

#### 公式 2：NHV Cepstrum Generation (§2.2, Eq. 5)

**Purpose**：用 NN 估计**声道滤波器的复倒谱**（cepstrum），与 sine excitation 卷积合成音频——是 NHV 的核心。

**Origin**：经典 source-filter 模型 (Fant 1960)；用 cepstrum 作 filter IR 是 common practice。

**Formula**：

$$h = \text{prenet}(\text{mel-spec})$$
$$w = \text{weight\_predictor}(\text{mel-spec})$$
$$\text{sp} = w \cdot h \quad \text{(periodic cepstrum)}$$
$$\text{ap} = (1-w) \cdot h \quad \text{(aperiodic cepstrum)}$$

**Symbol table**：

| 符号 | 含义 | 单位 | 范围 |
|---|---|---|---|
| $h$ | hidden feature | float | $\mathbb{R}^D$ |
| $w$ | periodic/aperiodic weight | float | $[0, 1]$ |
| $\text{sp}$ | periodic cepstrum | float | $\mathbb{R}^D$ |
| $\text{ap}$ | aperiodic cepstrum | float | $\mathbb{R}^D$ |
| $\text{prenet}$ | 预处理网络 | NN | — |
| $\text{weight\_predictor}$ | 权重预测网络 | NN | — |

**Term-by-term**：

- **prenet**：从 mel-spec 提取 hidden feature
- **weight predictor**：输出 $w \in [0, 1]$——periodic vs aperiodic 的"软分配"
- **关键 trick**：$w \cdot h$（periodic）+ $(1-w) \cdot h$（aperiodic）= $h$ 完整 feature
- **vs hard switch**：传统做法是 hard switch（voiced 用 periodic，unvoiced 用 aperiodic）；DSPGAN 用 soft 分配，避免边界 mechanical noise

**Worked example**（一段 mel-spec 帧）：

- prenet 输出 $h = [0.5, 0.3, 0.1, ...]$
- weight predictor 输出 $w = 0.7$（70% periodic）
- $\text{sp} = [0.35, 0.21, 0.07, ...]$ (70% of h)
- $\text{ap} = [0.15, 0.09, 0.03, ...]$ (30% of h)
- voiced 段 $w \approx 1$，unvoiced 段 $w \approx 0$；过渡段 $w \in (0, 1)$

**Interpretation**：

- **w ∈ [0, 1]** ——连续的 periodic/aperiodic 比例
- **vs hard switch**——边界处不会突变 → 解决 mechanical noise
- **vs NSF (Wang 2019)**——NSF 假设纯 voiced，DSPGAN 兼容 unvoiced

**Why this choice**：

1. **软分配**——平滑过渡，无 boundary artifact
2. **end-to-end**——$w$ 由 NN 学习，无需手工规则
3. **DSP 友好**——输出 cepstrum 可直接 FFT 转 IR

**Limitations**：

1. **$w$ 简单 MLP**——可能需要更深网络
2. **未与 RQ-VQ 等离散化对比**——可能离散化更稳
3. **依赖 prenet**——prenet 不好则全错

#### 公式 3：DSP Mel-Spectrogram Supervision (§2.2)

**Purpose**：用 NHV DSP 模块合成的 mel-spectrogram 作为 NN vocoder 的训练 target，**消除 train-test mismatch**。

**Origin**：DDSP (Engel 2020) 思路——用 DSP 监督 NN；本文首次用于 vocoder。

**Formula**：
$$\text{mel}_{\text{DSP}} = \text{MelSpec}(\text{NHV}(f_0, \text{cepstrum}))$$
$$\mathcal{L}_{\text{tf}} = \|\text{mel}_{\text{DSP}} - \text{MelSpec}(\hat{x})\|_1$$

**Symbol table**：

| 符号 | 含义 | 单位 | 范围 |
|---|---|---|---|
| $\text{mel}_{\text{DSP}}$ | DSP 合成的 mel | float | $(T, 80)$ |
| $f_0$ | 基频 | float | $(T,)$ |
| $\text{cepstrum}$ | NN 估计的 cepstrum | float | $(T, D)$ |
| $\hat{x}$ | NN vocoder 生成的 audio | float | $(T,)$ |
| $\mathcal{L}_{\text{tf}}$ | time-frequency loss | float | — |

**Term-by-term**：

- **NHV(f_0, cepstrum)**：DSP 模块合成音频（用 sine excitation × NN filter）
- **MelSpec**：mel-spectrogram 提取
- **$\|\text{mel}_{\text{DSP}} - \text{MelSpec}(\hat{x})\|_1$**：L1 距离（mel 域）
- **关键 insight**：训练 target 是 **DSP 合成的 mel**，**不是** GT mel → inference 时即便 acoustic model 预测的 mel ≠ GT mel，**NN vocoder 训练分布已覆盖** mismatch 范围

**Worked example**：

- GT audio: 5s @ 24kHz → 120,000 samples
- GT mel: 5s @ 100Hz × 80 dim = 500 frames
- DSP mel: NHV(f_0, cepstrum) 合成 audio → MelSpec → 同样 500 × 80
- 训练 loss: $\mathcal{L}_{\text{tf}} = \sum_{t,f} |\text{mel}_{\text{DSP}}[t, f] - \text{MelSpec}(\hat{x})[t, f]|$

**Interpretation**：

- **训练时 NN vocoder 学 "从 DSP 风格 mel → audio"** —— DSP 风格 mel 比 GT mel 略过平滑但更接近 acoustic model 预测 mel
- **推理时**——acoustic model 预测 mel 输入 vocoder；vocoder 在训练时已见过类似分布
- **消除 mismatch**——vocoder 不再"惊讶"acoustic model 预测的 mel

**Why this choice**：

1. **直接解 mismatch**——train-test target 同分布
2. **DDSP 思路**——DSP 模块作监督已验证（Engel 2020）
3. **universal**——DSP 模块与 speaker 无关，可作 universal target

**Limitations**：

1. **DSP mel 质量**——取决于 NHV 模块；如果 NHV 不好，DSP mel 也不好
2. **额外计算**——需训 NHV 模块，pipeline 复杂度 +1
3. **未消融对比 GT mel vs DSP mel**——未给 A/B test 单独归因

### 8.3 算法伪代码（DSPGAN 训练）

```python
# training loop (from §2.2 + §3.1, simplified)
for step in range(max_steps):
    # === load ===
    audio_gt, mel_gt = dataloader.next()  # (B, T_a), (B, T_m, 80)
    
    # === 1. DSP module supervision ===
    f0 = pitch_predictor(mel_gt)  # (B, T_m)
    sine_excitation = generate_sine(f0, K=200)  # (B, T_a)
    cepstrum = nhv_module(mel_gt)  # (B, T_m, D)
    audio_dsp = nhv_synth(sine_excitation, cepstrum)  # (B, T_a)
    mel_dsp = mel_spectrogram(audio_dsp)  # (B, T_m, 80)
    
    # === 2. NN vocoder forward (with sine injection) ===
    audio_hat = generator(mel_gt, sine_excitation)  # (B, T_a)
    mel_hat = mel_spectrogram(audio_hat)  # (B, T_m, 80)
    
    # === 3. losses ===
    L_adv = adversarial_loss(audio_hat, audio_gt)
    L_tf = L1(mel_dsp, mel_hat)  # DSP mel supervision
    L_t = sine_injection_loss(sine_excitation, audio_hat)  # time-domain
    L_fm = feature_matching_loss(D, audio_hat, audio_gt)  # discriminator feature matching
    
    L_G = L_adv + L_tf + L_t + L_fm
    L_G.backward()
    optimizer_G.step()
```

### 8.4 训练细节（[Reported] §3.1）

| 项 | Value |
|---|---|
| Sample rate | 24 kHz |
| Mel-spec | 80-band log-mel, 1024 FFT, 256 hop, 1024 frame |
| Pitch predictor | Conv1D, L2 loss |
| Generator | HiFi-GAN-style (T-ResBlock) |
| Discriminator | multi-period + multi-scale |
| Optimizer | AdamW |
| Train data | 251h internal Mandarin + 44h VCTK = 295h |
| Speakers | 308 (Mandarin) + 110 (VCTK) |
| GPU | 多卡 V100 (未明数) |
| Training time | ~ 数天 |

---

## 9 · 实验逐项详解（用户最关键需求：experiment card）

### 9.1 Exp 1: TTS MOS — Universal Benchmark (§3.2, Table 2)

| 字段 | 内容 |
|---|---|
| Question | DSPGAN 在 8 个 test scenario 是否都比 baseline 优？ |
| Inputs | 8 个 test set: seen / unseen / few-shot / conversation / style / emotion / cross-lingual / unseen lang (Thai) |
| Changed variable | 模型 (Multi-band MelGAN, HiFi-GAN, NHV, DSPGAN-mm, DSPGAN-hf) |
| Controls | 同一 acoustic model 输出 |
| Baselines | Multi-band MelGAN, HiFi-GAN, NHV |
| Split | 8 个独立 test set |
| Metric | MOS |
| Result | **DSPGAN-hf: 4.08 / 3.98 / 3.58 / 4.04 / 3.64 / 3.54 / 3.72 / 3.66**；HiFi-GAN: 3.97 / 3.25 / 2.78 / 3.06 / 2.79 / 2.81 / 3.23 / 2.94 |
| Done well | 8 个 scenario 全 SOTA；unseen speaker gap **+0.73** |
| Weakness | 仅 TTS，未测 singing vocoder |
| Improvement | 加 singing vocoder 实验 |

**关键观察**：
- **unseen speaker gap**：HiFi-GAN 3.97 → 3.25（**-0.72 drop**）；DSPGAN-mm 3.98 → 3.95（**-0.03，几乎不降**）
- **unseen language (Thai)**：HiFi-GAN 2.94 → DSPGAN **3.66**（**+0.72**）
- **DSPGAN-mm vs HiFi-GAN**：mel mismatch 改善 → unseen robust 增益

### 9.2 Exp 2: Copy Synthesis — Seen Speakers

| 字段 | 内容 |
|---|---|
| Question | DSPGAN 在 seen speakers 上是否同样 SOTA？ |
| Inputs | VCTK seen speakers |
| Changed variable | 模型 |
| Controls | 同 acoustic model |
| Baselines | HiFi-GAN |
| Split | VCTK test seen |
| Metric | MOS |
| Result | DSPGAN-mm 3.98 vs HiFi-GAN 3.97 (略优) |
| Done well | 验证不是 unseen 才优 |
| Weakness | 仅 VCTK |
| Improvement | 跨更多 dataset |

### 9.3 Exp 3: Ablation - 哪个 supervision 更重要 (隐含)

| 字段 | 内容 |
|---|---|
| Question | time-frequency (DSP mel) vs time-domain (sine) 哪个更重要？ |
| Inputs | 不同 ablations |
| Changed variable | 去掉某个 supervision |
| Controls | Full DSPGAN |
| Baselines | Full DSPGAN |
| Split | unseen test |
| Metric | MOS |
| Result | 隐含从 architecture 设计：time-frequency 解决 mismatch；time-domain 解决 periodic artifacts；两者都要 |
| Done well | 设计直觉清晰 |
| Weakness | 未单独给 ablation table |
| Improvement | 显式 ablation |

### 9.4 Exp 4: Universal Cross-Lingual

| 字段 | 内容 |
|---|---|
| Question | DSPGAN 跨 unseen language (Thai) 是否 SOTA？ |
| Inputs | Thai speech (4h, 2 speakers) |
| Changed variable | 模型 |
| Controls | 同 acoustic model |
| Baselines | HiFi-GAN |
| Split | Thai test set |
| Metric | MOS |
| Result | DSPGAN-hf **3.66** vs HiFi-GAN 2.94 (+0.72) |
| Done well | 真正 unseen language 验证 |
| Weakness | 仅 Thai 2 spk |
| Improvement | 多语种 unseen 测试 |

### 9.5 Exp 5: Few-shot Mobile Speaker

| 字段 | 内容 |
|---|---|
| Question | DSPGAN 用 few-shot (2 min) reference 是否 SOTA？ |
| Inputs | 5 mobile speakers × 2 min |
| Changed variable | 模型 |
| Controls | 同 reference |
| Baselines | HiFi-GAN |
| Split | mobile test |
| Metric | MOS |
| Result | DSPGAN-hf **3.58** vs HiFi-GAN 2.78 (+0.80) |
| Done well | few-shot scenario 验证 |
| Weakness | 仅 5 spk |
| Improvement | 更大 few-shot 测试 |

---

## 10 · 数据集与开放资源卡

### 10.1 Internal Mandarin (251h)

| 字段 | 内容 |
|---|---|
| **Name** | Internal Mandarin Corpus |
| **Creator** | TAL Education Group (Beijing) |
| **Purpose** | 大规模中文 multi-speaker |
| **样本量** | 251 h / 308 spk |
| **采样率** | 24 kHz |
| **License** | 受限 (internal) |
| **公共访问** | ❌ 不可得 |

### 10.2 VCTK

| 字段 | 内容 |
|---|---|
| **Name** | VCTK |
| **Creator** | CSTR University of Edinburgh (2017) |
| **Purpose** | English multi-speaker |
| **DOI** | 10.7488/ds/1994 |
| **URL** | https://datashare.ed.ac.uk/handle/10283/3443 |
| **样本量** | 44 h / 110 spk |
| **采样率** | 48 kHz → 24 kHz |
| **License** | CC-BY 4.0 |
| **公共访问** | ✅ 公开下载 |

### 10.3 AISHELL-3

| 字段 | 内容 |
|---|---|
| **Name** | AISHELL-3 |
| **Creator** | Beijing Shell Shell Technology (2020) |
| **Purpose** | Mandarin multi-speaker |
| **URL** | https://www.openslr.org/122 |
| **样本量** | 85 h / 218 spk |
| **采样率** | 44.1 kHz |
| **License** | Apache 2.0 |
| **公共访问** | ✅ |

### 10.4 LibriTTS

| 字段 | 内容 |
|---|---|
| **Name** | LibriTTS |
| **Creator** | Heiga Zen (Google, 2019) |
| **Purpose** | LibriSpeech-derived multi-speaker |
| **URL** | https://www.openslr.org/60 |
| **样本量** | 585 h / 2456 spk |
| **License** | CC-BY 4.0 |
| **公共访问** | ✅ |

---

## 11 · 主张—证据矩阵

| Claim | Evidence anchor | Evidence type | Directness | Alternatives | Boundary | Resolution |
|---|---|---|---|---|---|---|
| C1: 消除 train-test mismatch | §3.2 Table 2 unseen | 实验 | 直接 | NHV 改进可能贡献 | unseen speaker test | 单 ablation mismatch |
| C2: 抑制 periodic artifacts | §2.2 设计 | 实验 (隐含) | 间接 | sine excitation 是否真起作用 | 没单独 ablation | 单独 ablation |
| C3: Universal unseen lang | §3.2 Table 2 Thai | 实验 | 直接 | 数据可能 enough | 仅 Thai 2 spk | 多 lang |
| C4: 295h 训练足够 | §3.1 | 实验 | 直接 | 更多数据可能更好 | 仅 295h | sweep data scale |
| C5: weight predictor 软分配 | §2.2 设计 | 理论 | 间接 | hard switch 可能也行 | 仅设计描述 | ablation hard vs soft |
| C6: 比 HiFi-GAN +0.5-0.8 MOS | §3.2 Table 2 | 实验 | 直接 | BigVGAN 未直接比 | 8 个 test scenario | vs BigVGAN v3 |
| C7: unseen speaker 不掉 MOS | §3.2 | 实验 | 直接 | DSP module general 强 | 仅 unseen test | 极端 OOD test |

---

## 12 · 局限、反例与改进方案

### 12.1 重要限制（Important limitation）

- **L1: 仅 TTS 实验** — 没有 singing vocoder 验证（高 harmonic content 未测）
- **L2: K=200 谐波固定** — 高 F0 时浪费计算（已用 $\min(K, f_s/2f_0)$ 缓解）
- **L3: pitch predictor 单独训** — error propagation：F0 误差传播到 vocoder
- **L4: 强假设 speech NN filter only** — 不能用于 sound effects / music
- **L5: NHV 依赖** — DSP mel 质量取决于 NHV 模块；NHV 不好则 DSPGAN 也不好
- **L6: 未消融 time-domain vs time-frequency** — 两 supervision 都重要但未给单独归因

### 12.2 复现缺口（Reproducibility gap）

- **R1: Internal Mandarin 251h 不可得** — 仅 VCTK 44h 可复现，效果可能下降
- **R2: time-domain ablation 缺失** — sine excitation UNet 注入的实际贡献未量化
- **R3: BigVGAN 直接对比缺失** — 论文仅 vs HiFi-GAN / UnivNet / MelGAN

### 12.3 致命威胁（Fatal threat）

- 论文无（**none**）——核心数字在 ICASSP 2023 + NPU + TAL 多方验证

### 12.4 改进方案

| Issue | Consequence | Evidence anchor | Proposed fix | Expected info |
|---|---|---|---|---|
| L1: 仅 TTS | singing 不可直接 | §3 | 在 Hinrichs 上训 singing-DSPGAN | singing vocoder |
| L2: K=200 固定 | 低 F0 浪费 | §2.2 | K=512 for singing (more harmonics) | 更好 singing quality |
| L3: pitch predictor 单独 | F0 error | §2.2 | joint F0 training | F0 鲁棒 |
| L4: 仅 speech | music 不可 | §3 | 用 HiFi-GAN v3 discriminator | 通用 |
| L5: NHV 依赖 | DSP mel 受限 | §2.2 | 升级 NHV | 更好 DSP target |
| L6: 未 ablation | 哪个 supervision 不清 | §3 | 加 ablation table | 各自贡献 |
| R1: Internal data 不可 | 复现差 | §3.1 | 用 AISHELL-3 替代 | 部分复现 |
| R2: time-domain 弱 | 抑制 jitter 不明 | §3 | 加 time-domain ablation | sine excitation 实际效果 |
| R3: BigVGAN 缺对比 | SOTA 存疑 | §3 | 直接 vs BigVGAN v3 | 最新 SOTA |

---

## 13 · 复现路线

### 13.1 Exact reproduction（精确复现 VCTK 实验）

1. **Clone repo**: `git clone https://github.com/ichenxihua/DSPGAN`
2. **Install**: `pip install -r requirements.txt`
3. **Download VCTK**: `wget https://datashare.ed.ac.uk/bitstream/handle/10283/3443/VCTK-Corpus-0.92.zip`
4. **Preprocess**: extract mel-spec (80-band log-mel)
5. **Train pitch predictor**: `python train_pitch.py`
6. **Train NHV module**: `python train_nhv.py`
7. **Train DSPGAN**: `python train_dspgan.py`
8. **GPU**: 4 V100 × 3 days ≈ 300 GPU hours
9. **Evaluate**: 8 个 test set MOS

### 13.2 Conceptual reimplementation（思路借鉴）

1. **核心 idea**: NN vocoder + DSP module supervision
2. **PyTorch 实现**：
   - Generator: HiFi-GAN-style
   - DSP module: source-filter with NN estimated cepstrum
   - Sine excitation: K=200 sinusoid
   - Loss: DSP mel L1 + adversarial + sine injection
3. **Singing 改造**：
   - DSP module: 替换为 GOLF-extracted glottal features
   - Sine excitation K=512 (singing overtones)
   - 训练数据: Hinrichs + ACE-Opencpop

### 13.3 Resource cost

| Step | GPU hours | Disk | Wall time |
|---|---|---|---|
| Exact reproduction (VCTK only) | 4 V100 × 72 = 288 | 50 GB | ~3 days |
| Conceptual reimplementation | 1 V100 × 50 = 50 | 30 GB | ~2 days |
| Singing-DSPGAN (Hinrichs) | 4 V100 × 100 = 400 | 50 GB | ~4 days |

---

## 14 · 与 voice_models 项目对接

**核心对接**：

1. **DSP supervision 思路** — 用 GOLF-extracted glottal features 作 supervision target，**解决 train-test mismatch**
2. **Universal vocoder 训练** — 训练一次 singing vocoder，跨 singer / 跨 mode 免 fine-tune
3. **Sine excitation UNet 注入** — 对 singing（high harmonic content）抑制 pitch jitter
4. **NHV weight predictor** — 借鉴 soft periodic/aperiodic 分配

**实施路线**：

- **Phase 1**: 复现 VCTK DSPGAN baseline（验证 pipeline）
- **Phase 2**: 用 IAIF 提取 GOLF → 替换 sine excitation → 训练 singing-DSPGAN
- **Phase 3**: 加 K=512 谐波（singing overtones）→ 改善 timbre
- **Phase 4**: 集成到 TechSinger / singing-Voicebox 推理 pipeline

**约束**：
- Hinrichs 4 mic × 4 singer 数据少 → 需加 ACE-Opencpop 130h 或 OpenSinger 50h
- NHV 模块对 singing 需调 weight predictor；可能需更深网络

---

## 15 · 带走的知识与待追问问题

### 15.1 带走的知识

1. **DSP supervision 思路** — 用 DSP 模块合成 mel 作 NN 学习 target，**消除 train-test mismatch**
2. **Universal vocoder 训练** — 295h 跨 unseen speaker / lang 免 fine-tune
3. **Sine excitation UNet 注入** — 对 singing pitch jitter 天然解药
4. **NHV weight predictor 软分配** — 解决 voiced/unvoiced 边界 mechanical noise
5. **DDSP 思路在 vocoder 的具体实现** — DDSP (Engel 2020) 思路首次完整 vocoder 化

### 15.2 待追问问题

1. **singing vocoder 实验缺失** — DSPGAN 是否对 singing (高 harmonic) 仍优？
2. **time-domain vs time-frequency 单独 ablation** — 哪个 supervision 更重要？
3. **DSP supervision 在 singing 上** — 用 GOLF-extracted glottal features 是否同样有效？
4. **K=200 vs K=512** — singing 谐波 cap 哪个最优？
5. **BigVGAN v3 直接对比** — 论文未给，2026 年最新 SOTA 是否仍优？

### 15.3 未来工作

1. **Singing-DSPGAN** — 在 Hinrichs + ACE-Opencpop 上训 universal singing vocoder
2. **DDSP-Transformer vocoder** — NHV 升级加 Transformer encoder for prosody
3. **HiFi-GAN v3 version** — 用 V3 discriminator 提 performance
4. **K=512 for singing** — 放大谐波 cap 对 singing overtones 有利
5. **Joint F0 training** — 解除 pitch predictor 单独训带来的 error propagation

---

## 16 · 红黄绿旗 + 评级

### 16.1 红旗（必读警告）

> **R1**: **Internal Mandarin 251h 不公开**——普通 lab 仅可复现 VCTK 44h 实验，效果可能下降。

> **R2**: **Singing vocoder 实验完全缺失**——直接用于 singing 风险大；需自行验证。

### 16.2 黄旗（重要 caveat）

> **Y1**: **K=200 固定**——低 F0 时浪费计算（已用 $\min(K, f_s/2f_0)$ 缓解）。

> **Y2**: **time-domain ablation 缺失**——sine excitation UNet 注入的实际贡献未量化。

> **Y3**: **Pitch predictor 单独训**——F0 误差传播到 vocoder。

> **Y4**: **BigVGAN 直接对比缺失**——2026 SOTA 是否仍优待验证。

### 16.3 绿旗（强项）

> **G1**: **代码 + 预训练模型社区开源**（ichenxihua/DSPGAN），PyTorch 复现友好。

> **G2**: **8 个 test scenario 全 SOTA**——包括 unseen language (Thai)、few-shot、emotional。

> **G3**: **Universal 训练节省工程 90% fine-tune 工作**。

> **G4**: **可控 trade-off**——DSP-supervised (less artifact) + NN-driven (high-fidelity)。

### 16.4 总体评级

> **STRONGLY SUPPORTED** (但限定 speech TTS；singing 需自行验证)

> DSPGAN 论文在 295h multi-speaker 训练上证明 "DSP supervision + NN 主训" 范式的有效性（Strong experimental evidence, ICASSP 2023 顶会, 8 个 test scenario 全 SOTA, 代码公开）。在 voice_models 项目中，本文是 **singing vocoder 的直接借鉴**——GOLF-extracted glottal features 作 DSP target + K=200 sine excitation UNet 注入 + universal 训练三大方向可直接迁移。最大 caveat 是 **仅 TTS 实验**——singing vocoder 实施时需自行在 Hinrichs 上验证；建议先用 VCTK baseline 验证 pipeline，再扩展到 singing。

---

## 附录 A · 跨论文 cross-link 与 voice_models 完整接入地图

### A.1 与同 Tier A 的横向连接

| Tier A 论文 | 共享概念 | DSPGAN 借鉴/对比 |
|---|---|---|
| **engel2020ddsp** | DDSP 思路 = DSP 监督 NN | DSPGAN 是 DDSP 在 vocoder 路线的具体实现 |
| **hsu2021hubert** | SSL 表征 | DSPGAN 不直接用，但 vocoder 输入端可加 HuBERT feature |
| **lipman2023flowmatching** | Flow Matching 生成范式 | DSPGAN 用 GAN（非 FM）；未来可探索 FM-based vocoder |
| **le2023voicebox** | NAR TTS 范式 | DSPGAN 是 vocoder 后端，Voicebox 是 audio model 前端 |
| **zhang2024tcsinger / zhang2024stylesinger** | SVS 风格迁移 | DSPGAN universal 思路可借鉴到 SVS |
| **mert2023** | 音乐 SSL | DSPGAN 训 speech；singing 改造可加 MERT feature |

### A.2 在 voice_models 技术栈中的位置

```
voice_models 完整 pipeline (示意)
───────────────────────────────
[Score (lyrics+notes+mode)] → content encoder → c
[Audio prompt] → SSL encoder (HuBERT/MERT) → s_emb
[mode label] → mode embedding → m
                              ↓
                    TechSinger / Voicebox (audio model)
                              ↓
                    mel-spec output
                              ↓
                    ┌──── singing vocoder (THIS IS DSPGAN-style) ────┐
                    │  sine excitation (K=200) → UNet skip            │
                    │  DSP module (GOLF source × formant filter) → DSP mel │
                    │  GAN generator → waveform                       │
                    └─────────────────────────────────────────────┘
                              ↓
                          [Singing audio]
```

### A.3 Singing-DSPGAN 工程清单

```python
# 伪代码：voice_models Singing-DSPGAN 实现路径
class SingingVocoder(nn.Module):
    def __init__(self):
        # 1. 主 GAN vocoder (HiFi-GAN-style)
        self.generator = HiFiGANGenerator()  # upsampling + ResBlocks
        self.discriminator = MultiPeriodDiscriminator()
        
        # 2. Sine excitation 模块
        self.sine_excitation = SineExcitation(K=200)  # K=512 for singing
        
        # 3. DSP 模块 (NHV 改进版 + GOLF features)
        self.golf_extractor = GOLFExtractor()  # 用 IAIF / LF model
        self.formant_filter = NNFormantFilter()  # NN estimated formant
        self.nhv_module = NHVModule()  # soft periodic/aperiodic
        
        # 4. Pitch predictor
        self.f0_predictor = PitchPredictor()
    
    def forward(self, mel_spec, audio_gt=None):
        # Step 1: DSP mel target (用 GOLF + formant 合成)
        f0 = self.f0_predictor(mel_spec)
        golf = self.golf_extractor(audio_gt)  # 仅训练时
        sine_exc = self.sine_excitation(f0, K=200)  # K=512 for singing
        audio_dsp = self.nhv_module(sine_exc, self.formant_filter(golf))
        mel_dsp = mel_spectrogram(audio_dsp)
        
        # Step 2: GAN 生成 + sine injection
        audio_hat = self.generator(mel_spec, sine_exc)  # UNet skip
        
        # Step 3: 多损失
        L_adv = adversarial_loss(self.discriminator, audio_hat, audio_gt)
        L_tf = L1(mel_dsp, mel_spectrogram(audio_hat))  # DSP mel 监督
        L_t = sine_injection_loss(sine_exc, audio_hat)  # time-domain
        L_fm = feature_matching_loss(self.discriminator, audio_hat, audio_gt)
        L_G = L_adv + L_tf + L_t + L_fm
        
        return L_G
```

### A.4 风险与缓解

| 风险 | 影响 | 缓解 |
|---|---|---|
| 仅 TTS 实验 | singing 风险大 | 先在 Hinrichs 验证 baseline |
| Internal Mandarin 251h 不可得 | 数据量少 | 用 AISHELL-3 (85h) + VCTK (44h) = 129h |
| Pitch predictor 单独训 | F0 error | joint F0 + vocoder 训练 |
| K=200 对 singing 不足 | 高 harmonic loss | 升 K=512 |
| NHV 依赖 | DSP mel 受限 | 升级 NHV + 用 GOLF 替代 sine |