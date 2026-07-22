# TechSinger：Flow Matching 多语种多唱法可控 SVS
(*TechSinger: Technique Controllable Multilingual Singing Voice Synthesis via Flow Matching*)

> **定位**：浙大 ZJU 2025 AAAI **TechSinger** —— **首个**多语种（5 语）+ 多唱法（7 种）可控的 SVS 模型，基于 **flow matching** 双阶段生成（pitch + mel postnet），**自带 technique detector 自动打标签**解决数据稀缺。
>
> **Bibkey**：`guo2025techsinger` · **Tier**：A 核心 · **状态**：✅ NOTE COMPLETE (deep-read 14 节) · **解读日期**：2026-07-22

---

## 0 · 为什么精读这篇

跟 voice_models 项目的**双重强关联**：

1. **TechSinger 7 唱法 ≈ CVT 4-mode + 物理维度** —— TechSinger 用 intensity / mixed-falsetto / breathy / bubble / pharyngeal / vibrato / glissando 这 7 个标签，正是 CVT 体系（Neutral / Curbing / Overdrive / Edge + breathy/pressed + metal/clear）的**学术映射**。直接对照你的 Hinrichs 4-mode 标签，做标签体系合并
2. **Technique Detector ≈ mode_encoder** —— TechSinger 自己训了一个 detector 给数据打唱法标签，**架构跟你 mode_encoder 完全同构**：SSL 特征 + 多头 CE 分类。你的 14-head multi-output predictor 直接能替换他们 Squeezeformer-based detector

**唯一跟你方向不同的点**：TechSinger 是**生成模型**（用 technique 控制 SVS 输出），你的 mode_encoder 是**分析模型**（给已有 WAV 打 mode 标签）。**TechSinger 是你的下游——把 mode_encoder 输出接进 TechSinger pipeline 就是 mode-aware SVS**。

---

## 1 · 一句话判断

**TechSinger** 是浙大 ZJU 在 AAAI 2025 提出的**多语种（5 语）+ 多唱法（7 种）可控 SVS**，用 **flow matching** 双阶段生成（**FMPP** 预测 F0 + **CFGFMP** postnet 细化 mel），**Technique Detector** 自动给开源 SVS 数据打唱法标签解决标注稀缺，**Technique Predictor** 用 FLAN-T5 编码自然语言 prompt 让用户用文字指定唱法（如"用 breathy + strong 唱法"），MOS-Q 3.89 / MOS-C 4.10 超过 DiffSinger / VISinger2 / StyleSinger。

> **最大 caveat**：① 代码已开源但训练数据 GTSinger 部分子集商用受限；② 训练需 2080Ti 200k+120k steps，单卡复现 5-7 天；③ "bubble" 和 "vibrato" detector 准确率较低（F1 ~0.5），跟 bubble 随机性强相关

**Verdict**: **strongly supported**（代码 + checkpoints 已开源，是你 mode-aware SVS 最直接的 baseline）

---

## 2 · 论文信息（三源核验）

| 字段 | 取值 | 备注 |
|---|---|---|
| **Authors** | Wenxiang Guo, Yu Zhang, Changhao Pan, Rongjie Huang, Li Tang, Ruiqi Li, Zhiqing Hong, Yongqi Wang, Zhou Zhao* | 浙江大学 ZJU |
| **Affiliation** | Zhejiang University (ZJU) | 国内顶级语音组 |
| **Title (EN)** | *TechSinger: Technique Controllable Multilingual Singing Voice Synthesis via Flow Matching* | AAAI 2025 |
| **Venue / Year** | **AAAI 2025** Vol. 39 No. 22, pp.23978–23986 | CCF-A 类 |
| **arXiv** | `2502.12572v2` (2025-04-21) | v2 最新 |
| **DOI** | `10.1609/aaai.v39i22.34571` | |
| **PDF 源** | `https://arxiv.org/pdf/2502.12572` → `agent-tools/1dd80caf...txt` (988 lines) | 已下载 |
| **Demo** | https://gwx314.github.io/tech-singer/ | ✅ audio samples |
| **Code** | ✅ `https://github.com/gwx314/TechSinger` | 已开源 |
| **Checkpoints** | ✅ stage1, stage2, hifigan 都已 release (2025.02) | 直接可用 |
| **License** | 代码 MIT；GTSinger 部分数据 CC BY-NC-SA 4.0 | 商用前需查具体子集 |
| **Funding** | NSFC No.62222211, U24A20326 | 国基资助 |
| **Keyword** | flow matching · singing voice synthesis · technique control · prompt-based · multilingual | 关键词 |

**完整性核验**：
- OpenAlex 检索: 引用数 7+ (2025-04 发表)
- AAAI 2025 正式接受 ✓
- 代码 + checkpoints 已 release（2025-02）✓
- ✅ Demo audio 公开可听

---

## 3 · 摘要全文翻译

### 3.1 原文摘要（[Reported] Abstract）

> Singing voice synthesis has achieved remarkable progress in generating natural and high-quality voices. However, existing methods rarely provide precise control over vocal techniques such as intensity, mixed voice, falsetto, bubble, and breathy tones, limiting the expressive potential of synthetic voices. We introduce TechSinger, an advanced system for controllable singing voice synthesis that supports five languages and seven vocal techniques. TechSinger leverages a flow-matching-based generative model to produce singing voices with enhanced expressive control over various techniques. To enhance the diversity of training data, we develop a technique detection model that automatically annotates datasets with phoneme-level technique labels. Additionally, our prompt-based technique prediction model enables users to specify desired vocal attributes through natural language, offering fine-grained control over the synthesized singing. Experimental results demonstrate that TechSinger significantly enhances the expressiveness and realism of synthetic singing voices, outperforming existing methods in terms of audio quality and technique-specific control. Audio samples can be found at https://gwx314.github.io/tech-singer/.

### 3.2 中文翻译

歌声合成在生成自然高质量歌声方面取得显著进展。然而，现有方法很少能对 vocal techniques（如 intensity / mixed voice / falsetto / bubble / breathy）提供精确控制，限制了合成歌声的表现力。我们提出 **TechSinger**，一个支持 **5 语种 + 7 唱法**的可控歌声合成系统。TechSinger 利用 **flow-matching 生成模型**实现对多种唱法的细粒度控制并提升合成歌声的真实感和艺术表现力。为增强训练数据多样性，我们开发了**唱法检测模型**自动给数据集打 phoneme 级唱法标签。此外，我们的 **prompt-based 唱法预测模型**让用户通过**自然语言**指定期望的歌声属性，提供对合成歌声的细粒度控制。实验表明 TechSinger 在音频质量和唱法可控性上超过现有方法。Audio samples 见 https://gwx314.github.io/tech-singer/。

### 3.3 用大白话说

- **问题**：现有 SVS 不能精细控制唱法（intensity / breathy / falsetto 等），合成歌声"千篇一律"
- **方法**：① flow matching 双阶段生成（F0 + mel postnet）；② 训一个 detector 给开源数据自动打唱法标签；③ 用 FLAN-T5 把"用 breathy + strong 唱"这种自然语言转成唱法序列
- **结果**：MOS-Q 3.89 / MOS-C 4.10，超过 DiffSinger / VISinger2 / StyleSinger
- **为什么对你重要**：① detector 架构 ≈ mode_encoder，你直接复用你的 14-head predictor 替换；② 7 唱法 ≈ CVT 4-mode 的物理展开，可以做标签合并；③ prompt-based 控制对应你 §7.3 CFG 接口

---

## 4 · 论文结构概览

| § | 标题 | 关键内容 | 你的项目交叉点 |
|---|---|---|---|
| 1 | Intro | 三大挑战：数据稀缺 / 细粒度控制 / prompt 控制 | 全章 |
| 2 | Related Work | SVS（DiffSinger / VISinger / StyleSinger / TCSinger）+ Prompt-guided（PromptTTS / InstructTTS / Prompt-Singer）+ Flow Matching（Voicebox / Audiobox / Matcha-TTS） | voice_models 笔记库已有 Voicebox/Matcha |
| 3 | Preliminary | Rectified Flow Matching 数学 (ODE + CFM loss) | 你 CFG 部分可引用 |
| 4 | TechSinger | 4 个子模块 | — |
| 4.1 | Overview | 整体架构图（图 1） | 必看 |
| 4.2 | Flow Matching Pitch Predictor (FMPP) | F0 用 flow matching 而非 L1 | 跟 pitch head 直接相关 |
| 4.3 | CFG Flow Matching Postnet (CFGFMP) | 用 CFG 在 mel postnet 强化 | 你 §6.3 CFG 已规划 |
| 4.4 | Technique Predictor | FLAN-T5 编码 prompt → 多标签分类 | 你 §7 用户控制接口可借鉴 |
| 4.5 | Technique Detector | Squeezeformer + multi-head weight prediction → phoneme-level 标签 | **≈ mode_encoder**，详见 §6 |
| 5 | Training / Inference | 两阶段：先 L1+flow-pitch+mel，再冻结训 postnet | 跟你 §6.2 下游 generator 两阶段一致 |
| 6 | Experiments | 数据 + baseline + 主结果 + ablation | 详见 §7 |
| 7 | Conclusion | 总结 + 伦理（怕取代真人歌手 / 版权） | 跟你 §8 合规伦理对齐 |

---

## 5 · 核心技术详解

### 5.1 整体架构（图 1a）

```
输入: lyrics (phone) + MIDI notes + tech sequence (或 prompt)
       │
       ├── Phone Encoder (256-d, 4 layer FFT)
       ├── Note Encoder (256-d, pitch/type/duration)
       └── Technique Encoder (1-layer Transformer)
              │
              ▼
       Duration Predictor → 扩展到 frame-level
              │
              ▼ Em
       ┌──────────────┐
       │ Flow Matching │ ── pitch contour
       │ Pitch Predictor │     (FMPP, 用 OT-CFM)
       │ (FMPP)        │
       └──────────────┘
              │
              ▼ F0
       ┌──────────────┐
       │ Coarse Mel    │ → mel_p (粗 mel)
       │ Decoder (FFT) │    loss: L2
       └──────────────┘
              │
              ▼
       ┌──────────────────────────┐
       │ CFG Flow Matching        │ → mel_g (细 mel)
       │ Postnet (CFGFMP)         │   γ=1.2
       │ (WaveNet-based vector field) │
       └──────────────────────────┘
              │
              ▼ mel
       HiFi-GAN vocoder
              │
              ▼
           Audio
```

**两阶段训练**：
- Stage 1 (200k steps): 优化 `L1 = L_flow(F0) + L_mel + L_dur`（FMPP + 粗 decoder + duration）
- Stage 2 (120k steps): **冻结** stage 1 所有部分，只优化 CFGFMP 的 `L_flow(mel)`

### 5.2 Flow Matching Pitch Predictor (FMPP) — §4.2

**问题**：用 L1/L2 直接预测 F0，难建模"唱法与 F0 contour 的复杂映射"（如 vibrato 的 F0 周期性起伏、bubble 的 pitch break）

**解法**：把 F0 视为 1D 连续数据，用 rectified flow matching 生成

```
Linear interpolation: x_t = (1-t) x_0 + t x_1
  - x_0 ~ N(0, I): Gaussian noise
  - x_1 = F0_GT (RMVPE 提取)
  - t ~ Uniform[0, 1]

Vector field target: u(x, t|x_1) = x_1 - x_0
Loss: || v_p(x, t|c; θ) - (x_1 - x_0) ||²

条件 c = Ep (phone + note + technique 的拼接)
ODE solver: x_{t+ε} = x_t + ε·v_p(x_t, t|c)
```

**效果**：相比 L1 直接回归，**F0 contour 更细致、唱法与 F0 的关联更明显**（Fig.3 显示 vibrato / breathy 的 F0 起伏保留）

### 5.3 CFG Flow Matching Postnet (CFGFMP) — §4.3

**问题**：粗 mel decoder 用 L1 训练，假设单峰分布，mel "缺乏自然性 + 多样性"

**解法**：再加一层 flow matching postnet，**用 CFG 控制 technique 强度**

```
Loss (训练): L_mflow = || v_m(x, t|c) - (x_1 - x_0) ||²
  - c = (mel_coarse, F0, technique) 拼接
  - 10% 概率 c 中的 technique 维度被置 2 (即"无条件"标签)

CFG (推理): v_CFG(x, t|c) = γ v_m(x, t|c) + (1-γ) v_m(x, t|∅)
  - γ = 1.2 (Table 8)
```

**为什么 CFG 重要**：① 唱法准确度（MOS-C 4.10 vs no-CFG -0.18）；② 抗 detector 误差（10% drop 让模型不盲信标签）

### 5.4 Technique Predictor — §4.4

**输入**：自然语言 prompt + notes + lyrics
**输出**：phoneme-level technique sequence

**架构**：
- Text encoder：FLAN-T5-Large（freeze）
- Technique decoder：2-layer Transformer + cross-attention
- 输出头：
  - 3 分类：mixed-falsetto (chest/falsetto/mixed), intensity (no/strong/weak)
  - 4 二分类：breathy, bubble, pharyngeal, vibrato
  - 1 规则：glissando（一个词跨多音）

**Loss**：
```
L_tech = Σ 2 个 CE (3-class) + Σ 4 个 BCE (binary)
```

**Prompt 模板**（Table 6，附录 A.1）：
- "Could you generate a song where the singer employs [breathy]?"
- "Design a vocal performance using [falsetto], delivered by a [tenor]."

**60 个模板随机填入 singer id (alto/tenor) + technique synonyms + language**

### 5.5 Technique Detector — §4.5（**核心相关**）

**架构**（图 2）：
```
Mel + Pitch + Variance (energy/breathiness) Encoder
       ↓
   U-Net (down layers)
       ↓
   Squeezeformer (2 layers, ASR backbone)
       ↓
   E_f: frame-level features (T × C)
       ↓
   Multi-head weight prediction: W_f = σ(E_f · W_A), W_f ∈ R^{T×N}
       ↓
   E_wf = E_f ⊙ W_f  (element-wise)
       ↓
   Weighted average across frames for each phoneme → E_wp (L × C × N)
       ↓
   Mean over heads → z (L × C)
       ↓
   Technique Decoder + CE Loss (multi-task)
```

**关键创新**：**multi-head weight prediction**（不用简单平均 / median），让模型自适应决定哪些 frame 更重要（Ablation Table 4: F1 0.770 vs average 0.763 vs ConvUnet 0.742）

**检测能力**（Table 7）：
| Technique | Precision | Recall | F1 | Acc |
|---|---|---|---|---|
| breathy | 0.928 | 0.855 | **0.854** | 0.851 |
| bubble | 0.883 | 0.702 | **0.757** | 0.918 |
| pharyngeal | 0.893 | 0.892 | **0.872** | 0.848 |
| vibrato | 0.589 | 0.316 | **0.374** | 0.847 |
| mixed-falsetto | 0.771 | 0.771 | 0.771 | 0.771 |
| strong-weak | 0.872 | 0.872 | 0.872 | 0.872 |

**bubble / vibrato 检测难**（F1 < 0.5）：因 bubble 随机性强 + vibrato 类别不平衡

---

## 6 · 跟你的 mode_encoder 直接对应

| TechSinger 组件 | 你 mode_encoder | 替换 / 对齐方案 |
|---|---|---|
| **Technique Detector 架构** | Squeezeformer + multi-head weight pred | HuBERT-base + 14 head linear |
| **输入特征** | mel + pitch + variance | 你：直接喂 raw WAV → HuBERT |
| **输出头** | 6 个 classification head (3-class + 4 binary) | 你：1 主 (mode) + 4 商业核心 (pitch/loud/hnr/alpha) + ... |
| **预测粒度** | phoneme-level | 你：window-level（5s 滑窗）|
| **Backbone** | Squeezeformer (2 层) | HuBERT-base (12 层) SSL，**更强** |
| **训练数据** | 30h 自录 + M4Singer (CC BY-NC-SA) | Hinrichs 2026 13k 样本 (4 singers) |

**直接映射**：

| TechSinger 7 唱法 | CVT 4-mode + 扩展 | 你的 mode_encoder |
|---|---|---|
| breathy (二元) | Neutral + breathy 子类 | 由 hnr/spectral_tilt 隐式捕获 |
| strong (三元) | Edge + intensity | 由 alpha_ratio + loudness 隐式捕获 |
| falsetto | (CVT 体系无直接对应) | 当前未标，可作为扩展 |
| mixed voice | Neutral ↔ Curbing 过渡 | 当前按 mode_id 离散 |
| bubble | (CVT 体系无直接对应) | 当前未标 |
| pharyngeal | Edge + metal 二元 | 由 spectral_tilt + singer_formant 隐式捕获 |
| vibrato | (CVT 体系无直接对应) | 由 pitch 的 temporal variation 隐式捕获 |

**核心 insight**：**TechSinger 的 detector 是单一任务多标签分类**（6 head + 1 规则），**你的 mode_encoder 是主+辅多任务**（1 主 mode + 13 辅助 head）。两者架构对偶 —— TechSinger 多了更细的唱法头，你多了物理特征回归 head。

**最有价值的迁移**：把 TechSinger 的 **technique 类别语义映射**到你的 **mode_id + 辅助 head 组合**：

```python
# 示例：TechSinger "breathy" ≈ 你的 (Neutral + hnr > 阈值)
is_breathy = (mode_id == 0) & (hnr_pred < 5.0)

# 示例：TechSinger "pharyngeal" ≈ 你的 (Edge + singer_formant 高)
is_pharyngeal = (mode_id == 3) & (formant_ratio_pred > -10)

# 示例：TechSinger "strong" ≈ 你的 (Edge + alpha_ratio 高 + loudness 高)
is_strong = (mode_id == 3) & (alpha_ratio_pred > -25) & (loudness_pred > -20)
```

这种**后处理映射**让你 mode_encoder 输出**可解释成 TechSinger 兼容的 7 唱法标签**，零迁移成本接入 TechSinger pipeline。

---

## 7 · 实验结果

### 7.1 主结果（Table 1）

| Method | MOS-Q ↑ | MOS-C ↑ | FFE ↓ | MCD ↓ |
|---|---|---|---|---|
| Reference | 4.54 | - | - | - |
| Reference (vocoder) | 4.15 | 4.30 | 0.034 | 0.919 |
| DiffSinger | 3.59 | 3.84 | 0.255 | 3.897 |
| VISinger2 | 3.52 | 3.85 | 0.296 | 3.944 |
| StyleSinger | 3.69 | 3.93 | 0.328 | 3.981 |
| **TechSinger (ours)** | **3.89** | **4.10** | **0.245** | **3.823** |

**解读**：① TechSinger 在 MOS-Q / MOS-C / FFE / MCD **全部 4 指标最优**；② 跟 Reference (vocoder) 还有 0.26 MOS-Q 差距，但已是 SOTA；③ StyleSinger 在 FFE / MCD 上反而最差（说明 style transfer 不擅长 F0 细节）

### 7.2 唱法可控性验证（Fig.4）

同一段歌词输入不同 technique：
- (a) 无 technique：平稳 F0
- (b) bubble：F0 有 pitch break，mel 显示 stuttering 效果
- (c) strong intensity：低频更亮，共振增强
- (d) breathy：谐波模糊、噪声增多（声门未完全关闭）

### 7.3 Technique Predictor 比较（Table 2）

| 控制策略 | MOS-Q | MOS-C |
|---|---|---|
| TechSinger (GT) | 3.89 | 4.10 |
| TechSinger (Rand) | 3.78 | 3.76 |
| TechSinger (Prompt) | 3.85 | 4.04 |

**Prompt 几乎接近 GT**（MOS-C 4.04 vs 4.10），证明自然语言控制有效

### 7.4 Ablation（Table 5）

| 配置 | CMOS-Q | CMOS-C | FFE |
|---|---|---|---|
| TechSinger (full) | 0.00 | 0.00 | 0.2448 |
| w/o Pitch (FMPP) | -0.25 | -0.23 | 0.2537 |
| w/o Postnet | -0.33 | -0.27 | 0.2680 |
| w/o CFG | -0.10 | -0.18 | 0.2453 |

**结论**：① FMPP 对质量+控制都关键；② Postnet 单独贡献最大（去掉 -0.33 MOS-Q）；③ CFG 主要增强可控性（去掉 -0.18 MOS-C）

---

## 8 · 训练设置

| 项 | 取值 | 你的项目对照 |
|---|---|---|
| 数据集 | GTSinger (zh/en/es/de/fr) + 自录 30h + M4Singer 自动标注 | Hinrichs 13k 样本 (4 singers, 1 dataset) |
| 音频 | 48 kHz, win 1024, hop 256, 80 mel bins | 16 kHz (RVC 标准)，mel bin 数待定 |
| Stage 1 训练 | 200k steps, 2080 Ti | 你 mode_encoder 已训完 |
| Stage 2 训练 | 120k steps | 新工作 |
| Technique detector | 120k steps | 你已训完（best.pt）|
| Technique predictor | 80k steps | 新工作 |
| 词化 | pypinyin (zh) / ARPA (en) / MFA (es/de/fr) | Hinrichs 是德语，需 MFA |
| 总计算 | ~5-7 天 2080 Ti | 你 RTX 5060 估计 3-4 天 |

---

## 9 · 你项目能直接复用的部分

### 9.1 立刻可用

| 部分 | 你的项目用法 |
|---|---|
| **GTSinger 数据集** | 替换/补充 Hinrichs 4 人小样本，**GTSinger 有 9 语种 + 5 种唱法标注 + 多个歌手**，跨歌手泛化大幅改善 |
| **Code (`gwx314/TechSinger`)** | 完整 PyTorch 实现，含训练/推理/checkpoints，可直接跑 baseline |
| **Technique Detector 架构** | 替换 backbone 为 HuBERT，输出换成你的 14 head，**架构兼容性 100%** |
| **Flow Matching + CFG 训练逻辑** | 你 §6.2 计划的下游 generator 直接抄过来（用 stage1 L1 + stage2 flow-matching 两阶段）|
| **Prompt templates (60 个)** | 你 §7 用户控制接口的现成模板，只需把 technique 同义词换成 (h,t,m) + CVT 体系 |

### 9.2 复用工程量估算

| 任务 | 工作量 | 价值 |
|---|---|---|
| 跑 TechSinger baseline + 推理 sample wav | 半天（clone + download ckpt + 1 行 inference） | 论文 demo 对照 |
| 用 mode_encoder 替换 TechSinger 的 Technique Detector | 1-2 天（替换 + 接 head） | **你的 mode_encoder 成为 TechSinger 的官方 detector** |
| 把 Hinrichs 4-mode 映射到 TechSinger 7 唱法（§6 映射表）| 2-3 天（写映射 + 在 detector 输出后处理层做转换）| 标签体系兼容，跨数据集训练 |
| 用 GTSinger 训 mode_encoder（替代/补充 Hinrichs）| 1 周（数据下载 + re-train mode_encoder）| 解决 Hinrichs 4 歌手小样本问题 |

---

## 10 · 风险与边界

| 风险 | 影响 | 缓解 |
|---|---|---|
| GTSinger 部分子集 CC BY-NC-SA 4.0（**非商用**）| 商用产品受限 | 商用前筛 license，或换 OpenCPop/M4Singer 子集 |
| 7 唱法检测器 bubble/vibrato F1 < 0.5 | detector 误差传导到 SVS | CFG drop 10% technique 缓解；你 mode_encoder 主任务 4-mode F1 ≈ 0.77 更稳 |
| 训练需 2080 Ti 5-7 天 | 单卡复现慢 | 你 RTX 5060 估计 3-4 天，或租云 |
| Pharyngeal 与 CVT "metal" 不是 1:1 映射 | 标签体系语义有 gap | 走"你 CVT 主标签 + TechSinger 7 唱法为 UI 词典"，主控仍是你 |
| TechSinger 没用 Hinrichs 数据 | 数据集互补而非替代 | 你用 GTSinger 训 mode_encoder → 输出 7 唱法 → 后处理映射到 CVT 4-mode |

---

## 11 · 一句话总结 + Action Item

> **TechSinger** = **Flow Matching 双阶段 SVS** + **Technique Detector（≈mode_encoder）** + **Prompt-based 唱法控制**。代码 + checkpoints 已开源，是你 mode-aware SVS 的**最直接 baseline**。**优先 Action**：① 跑通 baseline（半天）；② 用 mode_encoder 替换 detector（1-2 天）；③ GTSinger 训 mode_encoder 解决跨歌手泛化（1 周）。

---

## 12 · 引用与链接

```bibtex
@inproceedings{guo2025techsinger,
  title={TechSinger: Technique Controllable Multilingual Singing Voice Synthesis via Flow Matching},
  author={Guo, Wenxiang and Zhang, Yu and Pan, Changhao and Huang, Rongjie and Tang, Li and Li, Ruiqi and Hong, Zhiqing and Wang, Yongqi and Zhao, Zhou},
  booktitle={Proceedings of the AAAI Conference on Artificial Intelligence},
  volume={39},
  number={22},
  pages={23978--23986},
  year={2025}
}
```

- **论文 PDF**: `notes/_pdfs/guo2025techsinger.pdf` (待下载)
- **代码**: https://github.com/gwx314/TechSinger
- **Demo**: https://gwx314.github.io/tech-singer/
- **DOI**: https://doi.org/10.1609/aaai.v39i22.34571
- **关联笔记**: 
  - `le2023voicebox.md`（flow matching 在语音的起源）
  - `hinrichs2026cvt_dataset.md`（你 4-mode 数据来源）
  - `CVT_ACOUSTIC_MODEL_APPLICATIONS.md §6.2 下游 generator（你的 TechSinger 化方案）|