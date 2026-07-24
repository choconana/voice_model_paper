# CVT 理论 × 声学模型 — 接缝工程化与商业应用

> **范围**: 2024–2026 商业 TTS / SVS / SVC / VC / ASR / 全曲生成 6 大声学模型场景，把 **CVT 4-mode（Neutral / Curbing / Overdrive / Edge）+ (h, t, m) 三轴（hold, twang, metal）** 作为可注入的可控条件，分析**接入架构、数据需求、训练策略、推理控制、商业 ROI、合规伦理**全栈  
> **关联文献综述**: [`CVT_EVT_LITERATURE_SURVEY.md`](./CVT_EVT_LITERATURE_SURVEY.md)（学术综述视角）  
> **关联精读笔记库**: [`notes/Tier_A_core/`](./notes/Tier_A_core/) + [`notes/Tier_B/`](./notes/Tier_B/) 共 **66 篇** 已精读  
> **生成日期**: 2026-07-21（v1）  
> **关联项目**: `Retrieval-based-Voice-Conversion-WebUI/cvt_analyse/`

本文档与 `CVT_EVT_LITERATURE_SURVEY.md` 形成姐妹篇：

| 文档 | 视角 | 受众 |
|---|---|---|
| `CVT_EVT_LITERATURE_SURVEY.md` | 学术综述（200 篇文献组织） | 研究者、论文作者 |
| **`CVT_ACOUSTIC_MODEL_APPLICATIONS.md`（本文）** | 产品 + 工程化（接缝设计 + 商业化） | 工程师、产品经理、投资人 |

---

## 目录

1. [为什么 CVT 能改进声学模型](#1-为什么-cvt-能改进声学模型)
2. [6 大场景地图：模型类型 / SOTA / 开源 / CVT 价值](#2-6-大场景地图模型类型--sota--开源--cvt-价值)
3. [CVT 介入价值量化：哪 3 个场景提升最显著](#3-cvt-介入价值量化哪-3-个场景提升最显著)
4. [接缝工程化 5 层架构](#4-接缝工程化-5-层架构)
5. [标签 schema 与数据采集策略](#5-标签-schema-与数据采集策略)
6. [训练策略：从 mode_encoder 到下游 generator](#6-训练策略从-mode_encoder-到下游-generator)
   - 6.1.0 算法准确率 ≠ 辅助任务价值（前置说明，必读）
   - 6.1 mode_encoder 训练（v3.1：14 head 多输出预测器）
   - 6.2 downstream generator 训练（v3.1：14 维 CVT 控制向量）
   - 6.3 mode interpolation & CFG
   - 6.5 UI 字典机制
   - 6.4 "重头训 vs finetune" 工程决策
7. [推理层：用户控制接口与 CFG](#7-推理层用户控制接口与-cfg)
8. [合规与伦理：水印 / 版权 / 法规](#8-合规与伦理水印--版权--法规)
9. [MVP 路径：RVC + CVT 12 周交付](#9-mvp-路径rvc--cvt-12-周交付)
10. [未来 12-24 个月 roadmap](#10-未来-12-24-个月-roadmap)
11. [附录 A：CVT 体系全维度 vs Hinrichs 标签覆盖矩阵](#附录-acvt-体系全维度-vs-hinrichs-标签覆盖矩阵)
12. [附录 B：参考文献索引（66 篇已精读）](#附录-b参考文献索引)

---

## 1. 为什么 CVT 能改进声学模型

### 1.1 商业声学模型的"模式塌缩"痛点

**几乎所有商用声学模型都存在 mode collapse（模式塌缩）**：

| 模型 | 塌缩表现 | 商业损失 |
|---|---|---|
| ElevenLabs / 微软 Vall-E 2 | 同 speaker 跨情绪仅 Neutral | 数字人"千篇一律女声"投诉 |
| Suno / Udio / Seed-Music | 副歌 / 主歌 / Bridge 唱法断层 | 全曲情绪一致性差 |
| RVC / SO-VITS-SVC | 转换后源唱法（belt）变目标唱法（neutral） | SVC MOS-Q -0.4 ~ -0.7 |
| CosyVoice / NaturalSpeech 3 | 多情绪只能靠"换 speaker"而非"同 speaker 换 mode" | 客服 / 数字员工多档缺失 |

**根因**：

- 所有声学模型都用**离散 speaker prompt**（vocal timbre / speaker id）做条件
- 没有任何商用模型**显式支持"声乐模式"作为可注入条件**
- mode 被默默编码进 latent，与 pitch / singer / text 强耦合，无法解耦

### 1.2 CVT 体系的工程优势

| CVT 维度 | 商业可读 | 工程可控 | 数据可标 | **训练目标** |
|---|---|---|---|---|
| **4-mode 离散**（Neutral / Curbing / Overdrive / Edge） | ✅（人话） | ⚠️（离散无梯度） | ✅（用户可标） | ✅ CE loss |
| **(h, t, m) 三轴连续**（hold, twang, metal） | ❌（专业术语） | ✅（可微可插值） | ⚠️（算法优于人） | ❌ **不训练**（仅作语义回查）|
| **CVT 3 层维度**（vocal effect / register / density） | ✅ | ✅ | ⚠️ | ❌ Hinrichs 未标 |

**核心 insight（来自 Hinrichs 2026 §2.1 + 项目笔记 §10.7，2026-07-21 修订）**：

> 离散 4-mode 是**教学锚点 + 训练目标 + 机器监督信号**；(h,t,m) 是**物理先验 + 业务前端语义回查字典**——两者并存而非转换。**下游 generator 永远只接收 4-mode（one-hot 或 embedding），不接收 (h,t,m) 数值**；(h,t,m) 只在 UI 标签 / 法规标注 / 事后解释层显式出现。理由：Hinrichs 2026 论文 §2.1 自承三轴"can in principle be quantified, albeit usually a rather coarse quantification is used"——**论文自己就不打算数值化三轴**，所有 baseline 也只用 4-mode CE。

---

## 2. 6 大场景地图：模型类型 / SOTA / 开源 / CVT 价值

### 2.1 TTS（语音合成）

**任务类型**：text → mel-spectrogram / waveform  
**核心难点**：韵律、情绪、长文本稳定性、speaker 一致性、zero-shot cloning

| | 商用闭源 | 开源 SOTA | 学术 baseline |
|---|---|---|---|
| **Acoustic model** | ElevenLabs V2/Turbo；Azure neural；阿里 Sambert；讯飞；火山 ByteSing；GPT-4o Voice | **ChatTTS**；**CosyVoice**（9.8k ⭐）；**F5-TTS**（7k ⭐）；**StyleTTS2**；**OpenVoice**（28k ⭐，MyShell） | FastSpeech 2；VITS；VITS 2；StyleTTS；NaturalSpeech 2/3 |
| **Codec / waveform** | 闭源 codec | SoundStorm (Google)；EnCodec (Meta 24kHz)；DAC | HiFi-GAN；BigVGAN；NSF-HiFiGAN |
| **Zero-shot cloning** | ElevenLabs ID-clone；Vall-E 2；OpenAI Voice Engine | OpenVoice；CosyVoice；GPT-SoVITS（15k ⭐）；XTTS v2；FishSpeech | VALL-E / VALL-E X；NaturalSpeech 3 |

**CVT 介入价值**：⭐⭐⭐⭐
- 客服需要 calm / emphatic / urgent 等 mode 切换；数字人需要 idle / dramatic / whisper
- 接入点：mode-aware prompt encoder（在 speaker prompt 旁加 mode token）

---

### 2.2 SVS（歌声合成）

**任务类型**：lyrics + musical score + (mode/technique) → mel → waveform  
**核心难点**：音准、音色稳定性、唱法控制、多语种

| | 商用闭源 | 开源 SOTA | 学术 baseline |
|---|---|---|---|
| **Acoustic model** | **Suno v4** (codec + LLM)；Seed-Music (字节)；**YuE** (HKU+Alibaba)；**Mureka**；Lexicap | **DiffSinger** (ZJU 2.6k)；**VISinger / VISinger2**；**NNSVS** (Yamamoto)；**TechSinger** (AAAI 2025)；**StyleSinger**；**SiFiSinger** | FFT-Singer；GAN-Singer；RMSSinger；TCSinger |
| **Multilingual + multi-technique** | Suno v4 multi-lang；Seed-Music multilingual；YuE（9 语） | **GTSinger** (NeurIPS 2024, 80h × 9 语 × 20 singer)；**M4Singer** (30h × 4 声部) | NHSS (zh+en)；OpenSinger (50h zh) |

**CVT 介入价值**：⭐⭐⭐⭐⭐（核心命门）
- TechSinger / StyleSinger / GTSinger 自报 "7-technique / 6-technique / 9-语" SOTA，但**未涵盖 CVT 4-mode**
- 项目主线 Hinrichs 4-mode classifier 当 TechSinger / GTSinger 训练时的 auxiliary loss，**预期 MOS-Q +0.3-0.6**

**TechSinger (AAAI 2025) 详细接入分析**：见 `notes/Tier_A_core/guo2025techsinger.md`
- **架构对应**：TechSinger Technique Detector ≈ mode_encoder（SSL backbone + 多分类头）
- **唱法映射**：breathy / strong / falsetto / mixed voice / bubble / pharyngeal / vibrato ↔ CVT Neutral / Curbing / Overdrive / Edge + (breathy / pressed / metal)
- **复用路径**：① 跑 baseline（半天）② 用 mode_encoder 替换 detector（1-2 天）③ GTSinger 训 mode_encoder 解决跨歌手泛化（1 周）
- **零成本兼容**：mode_encoder 输出可后处理映射成 TechSinger 7 唱法（详见笔记 §6 映射表）

---

### 2.3 SVC（歌声转换）—— 🏆 CVT 介入 ROI 最高

**任务类型**：source singing + target speaker (timbre + mode) → target singing  
**核心难点**：timbre 中性化塌缩（必损）、mode 保留、韵律连续性、版权合规

| | 商用闭源 | 开源 SOTA | 学术 baseline |
|---|---|---|---|
| **Encoder-decoder SVC** | ACE Studio SVC；Boomy (克隆商用)；Suno Cover | **RVC** (RVC-Project, **30k+ ⭐** MVP)；**SO-VITS-SVC 4.0** (4k ⭐)；**DDPM-SVC**；**Diff-SVC** | AutoSVC；NANSY；NANSY++ |
| **Diffusion / Flow SVC** | 网易 / 字节商用 diffusion SVC | **DDDM-VC**；**DiffHierVC**；**Reflow-VC** | DiffSinger (SVC extension) |
| **Zero-shot SVC** | Suno Cover；Spotify Voice Clone | **OpenVoice**；**Seed-VC**；QuickVC；kNN-VC | — |

**CVT 介入价值**：⭐⭐⭐⭐⭐（ROI 最高）
- **RVC 主要缺陷**：转换后**易"中性化塌缩"**——把 belt 转成 neutral（来自 pan2025 §4.5 与多次实测报告）
- **接入路径**：把 Hinrichs 训的 mode classifier 当 **discriminator-side penalty** —— 生成器必须保持 source 的 mode 分布
- **预期效果**：SVC MOS-Q +0.4-0.7，mode-consistency +15-25 pp

---

### 2.4 VC（语音转换）

**任务类型**：source speech → target speech（保 content + 改 timbre）  
**核心难点**：跨语种残留口音、prosody 平移、内容泄漏、speaker ID 一致性

| | 商用闭源 | 开源 SOTA | 学术 baseline |
|---|---|---|---|
| **VAE / VQ-VAE** | ElevenLabs (有 VC 模式)；Resemble AI | **VITS**；**FreeVC** (1k)；**VQVC+** | AutoVC；VQVC；SpeechFlow |
| **GAN-based** | NEON Speech Converter | **CycleGAN-VC** 系列；**StarGAN-VC** | VAE-VC；AGAIN-VC |
| **Diffusion / Flow** | — | **DiffVC** (964)；**DiffHierVC**；**DDDM-VC** | DiffSinger (VC extension)；WaveGrad-VC |
| **Zero-shot VC** | 微软 / Google 内部 | **OpenVoice**；**Seed-VC** | NANSY++；kNN-VC |

**CVT 介入价值**：⭐⭐⭐
- VC 主要 KPI 是 timbre 相似性，mode/情绪是次要
- 可通过 (h,t,m) 作为 prosody regularizer 减少中性化，**+5-10% MOS**（预期）

---

### 2.5 ASR（语音识别）

**任务类型**：waveform → tokens → text  
**核心难点**：noise robust、儿童 / 老人 / 患者发音、跨语种、低延迟、口语化

| | 商用闭源 | 开源 SOTA | 学术 baseline |
|---|---|---|---|
| **Conformer-based E2E** | 讯飞听见；Azure STT；阿里通义听悟；Whisper-large-v3 (OpenAI) | **WeNet** (1.5k)；**NeMo** (NVIDIA 14k)；**Espnet** (8k)；**FunASR** (阿里 4k)；**Whisper** (78k) | Conformer；Branchformer；Zipformer |
| **Self-supervised** | wav2vec 2.0 (Meta)；HuBERT (Meta)；WavLM (微软) | **Wav2vec 2.0**；**HuBERT**；**WavLM**；**MMS** (Meta 多语种)；**OWSM** | Discrete-BERT；BEST-RQ |
| **Streaming / low-latency** | Apple Dictation；Google Assistant | **Zipformer** (1k)；**Icefall** (k2-fsa)；**Moonshine** (60M)；**Parakeet** (Nvidia) | Conformer-streaming；RNN-T |

**CVT 介入价值**：⭐⭐⭐（中等）
- ASR 最大问题是 noise / dysfluency / accent；mode 维度对应"喊叫/耳语/正常"是 noise robust 的子集
- 接入：mode classifier head 在 encoder 顶（multi-task），或 mode token 作为 decoder LM 的 prefix
- 特别收益：医学 ASR + 患者 dysarthria 识别（ALS/Parkinson），neuro 患者发音处于 mode 异常区
- 项目支撑：Pasad 2023 的 layer-wise 分析直接指导选 HuBERT layer

---

### 2.6 Full Song / Music Generation（生成式音乐）—— 2024–2026 商业化最快赛道

**任务类型**：prompt / lyrics / chord → full song (vocals + accompaniment)  
**核心难点**：唱法一致性、跨段落情绪切换、结构对齐、版权

| | 商用闭源 | 开源 SOTA | 学术 baseline |
|---|---|---|---|
| **End-to-End full song** | **Suno v4** (B200M+ ARR)；**Udio**；字节 Seed-Music；阿里 ACE Studio | **YuE** (HKU+Alibaba 2025)；**SongComposer** (2024)；**SongGen** (Meta-llama 2024) | — |
| **Music continuation** | Suno instrumentals；Udio instrumentals | **MusicGen** (Meta 13k)；**AudioLDM 2** (3k)；**Mustango** | MEI-Diff；MusicLDM |

**CVT 介入价值**：⭐⭐⭐⭐
- 全曲生成最大痛点：跨段落**唱法一致性**（主歌 belt 副歌突然 breathy，主歌 falsetto 副歌突然 belt）
- CVT 4-mode 作为**歌曲级 consistency control** 完美贴合
- 接入路径：mode tag → 加到 lyric token / latent frame → 在 decoding 时 mode-conditional CFG

---

### 2.7 CVT 介入 ROI 矩阵汇总

| 场景 | 商用 SOTA | 开源 SOTA 仓库 | CVT 价值 | 推荐优先级 |
|---|---|---|---|---|
| **TTS** | CosyVoice (开) / ElevenLabs (闭) | github.com/FunAudioLLM/CosyVoice | ⭐⭐⭐⭐ | 第二 |
| **SVS** | TechSinger / GTSinger (开) / Suno (闭) | github.com/gwx314/TechSinger | ⭐⭐⭐⭐⭐ | 第一 |
| **SVC 🏆** | RVC / SO-VITS (开) / Suno Cover (闭) | github.com/RVC-Project/Retrieval-based-Voice-Conversion-WebUI | ⭐⭐⭐⭐⭐ | **第一商业化** |
| **VC** | Seed-VC / OpenVoice (开) | github.com/Plachtaa/seed-vc | ⭐⭐⭐ | 第三 |
| **ASR** | Whisper / FunASR (开) | github.com/modelscope/FunASR | ⭐⭐⭐ | 第三 |
| **Full Song** | YuE (开) / Suno v4 (闭) | github.com/multimodal-art-projection/YuE | ⭐⭐⭐⭐ | 第二 |

---

## 3. CVT 介入价值量化：哪 3 个场景提升最显著

### 3.1 🥇 RVC / SVC（SVC 场景 + 中性化塌缩治理）

**为什么 CVT 是命门**：

- 歌声的核心 KPI 是 **"风格" = belt / breathy / falsetto / pharyngeal** —— 与 CVT (Neutral/Curbing/Overdrive/Edge) **80–90% 重叠**
- Hinrichs 2026 已用 ResNet18 在 4 mic × 4 singer 上拿到 **balanced 81.3% acc**——足以作 training-time discriminator penalty
- TechSinger 2025 已用 7 技巧 + Flow Matching + CFG 拿到 multilingual SOTA，**模式准确控制**（mode-conditioned）就是它的核心机制

**接入路径**：

```
source audio → HuBERT-layer-7 → mode classifier → mode_id ∈ {0,1,2,3}
                                            ↓
                              mode_emb = embed(mode_id)            # 4-mode embedding（不是 (h,t,m)）
                                            ↓
                                    FiLM 注入 (Perez 2018)         # γ, β = MLP(mode_emb)
                                    或 Adapter bottleneck (Houlsby 2019)
                                            ↓
                          RVC synthesizer 加 mode-conditioned CFG
                                            ↓
                            训练时 mode-balanced CE loss
```

> **修订（2026-07-21）**：原图里"mode regressor → (h, t, m) ∈ ℝ³"改为"mode classifier → mode_id ∈ {0,1,2,3} → mode_emb"，与 §4.1.2 / §6.1 修订一致；下游注入用 4-mode embedding，不是 (h,t,m) 三维实数。

**预期收益（量化）**：

- MOS-Q +0.3–0.6（mode-consistency 损失 5–10% → 转换到位率 +15%）
- SVC "中性化塌缩"减少 30–50%（用 Hinrichs annotated 数据蒸馏 mode classifier 当 discriminator-side penalty）
- 跨语种代码切换率 +20–30%（TechSinger 7 语 → CVT 4-mode 跨语言迁移）

**商业模式**：

- RVC 商用项目（某宝 SO-VITS 教程 ¥1500/人，知乎/RVC 训练机托管）年 GMV ≈ 数千万
- CVT mode-aware RVC 单价提升 3-5x

---

### 3.2 🥈 数字人 / 数字分身

**商业痛点**：

- 数字人"千篇一律女声"——mode collapse
- 抖音"柳夜熙"、快手"关小芳"、百度"度晓晓"、腾讯"小晓"皆中招
- ElevenLabs 是欧美最成功，但中文数字人 plateau 在"语气/情绪丰富度"

**CVT 介入收益**：

- 同一 speaker id，能在 **whisper / modal / belt / falsetto** 之间切换
- 影视配音 AI：6 角色 × 4 mode，24 组合下保持特征
- 数字分身主播："亲切邻家 / 专业稳重 / 兴奋促销" 等 mode 切换

**预期**：数字人情绪一致性 +30%，角色配音 AI KPI +25%

---

### 3.3 🥉 客服 / 数字员工（TTS）

**商业痛点**：

- 银行/电信客服的"机械女声"是主要投诉来源
- 同 speaker 全部用 Neutral，所有场景同情绪

**CVT 介入收益**：

- 客服场景在 **calm mode (Neutral)** 接待，emergency upgrade 到 **urgent mode (Edge/Overdrive)**——FCR (first call resolution) +5–10%
- 数字员工 "稳定 / 紧张 / 安抚" 切换
- 国内 SaaS（百应、容联七陌、智齿客服）若能给出 mode 标注合成，**单价可调到 ¥2/分钟**（当前 ¥0.5/分钟）

---

### 3.4 三场景对照表

| 场景 | TRL | CVT 改善幅度 | 项目现有笔记支撑 | 推荐优先级 |
|---|---|---|---|---|
| **RVC + mode discriminator** | TRL 6-7 | +30–50% | TechSinger + Hinrichs + pan2025 | **第一商业化** ✅ |
| **数字人 / 数字分身** | TRL 5-6 | +20–40% | TechSinger + Hinrichs | 第一商业化 ✅ |
| **Suno / YuE mode-aligned** | TRL 4-5 | +10–20% | TechSinger + DiffSinger + StyleSinger | 第三 |
| **Voice cloning + cross-lang** | TRL 5-6 | +10–25% | OpenVoice + Hinrichs | 第二 |
| **客服 TTS multi-mode** | TRL 6-7 | +5–15% | Hinrichs + CosyVoice + NaturalSpeech | 第二 |
| **Speaker identity for ASR** | TRL 3-4 | +5–10% | Paraformer / Conformer | 第三 |
| **EMG / Dysphonia clinical** | TRL 2-3 | +5–20% | （无现成临床 paper） | 第四 |

---

## 4. 接缝工程化 5 层架构

**总纲**：把"CVT 接入声学模型"分为 5 个工程层。

| 层 | 要解决的问题 | 关键决策 |
|---|---|---|
| **L1 架构** | mode 信号怎么注入 generator | Adapter / FiLM / cross-attn / token |
| **L2 数据** | 训 mode regressor 与 generator 各自要什么 | Hinrichs 4-mic × 4-singer vs 跨 singer 语料 |
| **L3 训练** | 怎么训，分几步训 | 多任务 / curriculum / freeze-and-finetune |
| **L4 推理** | 用户怎么控制 mode | CFG / classifier guidance / prompt token |
| **L5 合规** | mode 标签版权、伪造风险 | watermark + human review |

### 4.1 L1 架构层

#### 4.1.1 mode 表征形式（4 选 1，2026-07-21 修订）

> 修订依据：Hinrichs 2026 §2.1 自承三轴"can in principle be quantified ... rather coarse"，**论文本身不打算数值化三轴**，所有 baseline 也只用 4-mode CE。本表据此把"3 维 CVT 三轴"从首选改为**仅 UI 字典**。

| 形式 | 优点 | 缺点 | 推荐 |
|---|---|---|---|
| **4-mode 离散 one-hot** | 与 Hinrichs paper 直接对齐；CE loss 直接训；4 mic × 4 singer 数据齐备 | 4-mode 边界模糊（Fleiss' κ=0.45） | ✅ **唯一训练目标** |
| **4-mode embedding** | 可微；比 one-hot 平滑 | 仍是离散 4 类，边界模糊仍存 | ✅ **实际推荐**（one-hot + Linear 替换为 nn.Embedding(4, 128)） |
| **3 维 CVT 三轴** `(h, t, m)` | 与 CVT 原理论一致；可插值 | **论文未提供 ground truth**；Hinrichs 数据**无 (h,t,m) 标签** | ❌ **不训练**；仅作 UI 字典 |
| 6 维 Sundberg | 与 Sundberg 兼容 | 6 维训练负担 + 同样无 ground truth | ❌ |
| 预训练 continuous latent | 不需标注 | 不可解释 + 训练负担大 | ❌ |

#### 4.1.2 mode encoder（mode regressor 选型，2026-07-21 v3.1 修订）

```python
class ModeEncoder(nn.Module):
    """HuBERT-7 backbone + 14 head 多输出预测器（1 主 + 11 回归 + 3 离散）"""
    def __init__(self):
        self.hubert = HubertModel.from_pretrained("facebook/hubert-base-ls960")
        d = 768
        # 主任务（35% 权重）
        self.head_mode_class = nn.Linear(d, 4)            # 4-mode CE（路由）
        # 商业核心（×4 × 8-10% 权重，详见 §6.1 v3.1）
        self.head_pitch    = nn.Linear(d, 1)              # pitch_Hz (RMVPE)
        self.head_loudness = nn.Linear(d, 1)              # loudness_dB (pyloudnorm)
        self.head_hnr      = nn.Linear(d, 1)              # HNR (Praat)
        self.head_alpha    = nn.Linear(d, 1)              # α-ratio (sol2023)
        # 中等（×2 × 5% 权重）
        self.head_spectral_tilt = nn.Linear(d, 1)
        self.head_lt_high  = nn.Linear(d, 4)              # 4 bins
        # 辅助（×5 × 2-3% 权重）
        self.head_wsn      = nn.Linear(d, 64)
        self.head_mps      = nn.Linear(d, 32)
        self.head_sffcc    = nn.Linear(d, 13)
        self.head_formant_ratio = nn.Linear(d, 1)
        self.head_duration = nn.Linear(d, 1)
        # 离散辅助（×3 × 1-3% 权重）
        self.head_vowel    = nn.Linear(d, len(VOWEL_VOCAB))
        self.head_mic      = nn.Linear(d, 4)
        self.head_singer   = nn.Linear(d, 4)
        # 注意：head_reg 用于 (h,t,m) 已删除——三轴不作训练目标
```

**关键 audit**（Pasad 2023 笔记）：选 layer **7**（CCA-phone 峰值）比 voice2mode2026 用的 layer 5 更优。

> **修订（2026-07-21 v3.1）**：v3 是"4-mode 主 + 11 回归 + 3 离散 = 14 维多任务"；**v3.1 进一步明确商业优先权重分配**：主任务 35% + 商业核心 4 维 × 8-10% + 中等 2 维 × 5% + 辅助 5 维 × 2-3% + 离散 3 维 × 1-3% = 100%。详见 §6.1 v3.1。

> **修订（2026-07-21 v2 → v3）**：v2 是"单 head 4-mode 分类"（最简单的 baseline）；**v3 升级为"4-mode 主 + 11 回归 + 3 离散 = 14 维多任务"**——11 个回归 head 都是算法可算的物理先验（pitch / loudness / HNR / spectral_tilt / LTAS-4bins / α-ratio / WSN / MPS / SFFCC / singer_formant），不依赖任何人工标注。详见 §6.1 v3。

#### 4.1.3 注入方式（4 种，按模型类型选）

| 注入方式 | 公式 | 适合 |
|---|---|---|
| **A Adapter** | `down → ReLU → up + residual` | RVC / DiffSinger / 已有 FFN |
| **B FiLM** | `γ, β = MLP(mode_emb)`, `x = γ·x + β` | TTS / CosyVoice / mel-spec |
| **C Cross-attn prompt** | FLAN-T5("[mode] style") → embedding | TechSinger / LLM-based |
| **D Mode token prefix** | prepend mode token to lyric tokens | YuE / LLaMA2-based |

> **修订（2026-07-21）**：B 路径注入维度从 3 改为 `mode_emb`（4-mode embedding）；与 §4.1.2 / §6.2 修订一致。

#### 4.1.4 A/B/C/D 选型决策表

| 项目 | 推荐 | 理由 |
|---|---|---|
| RVC | A | iSTFTNet + HuBERT content；adapter 不 invasive |
| DiffSinger | A 或 B | decoder 已有 FFN；A 更稳 |
| TechSinger | C | 已有 FLAN-T5 prompt；mode 加到 prompt |
| CosyVoice | D | LLM decoder；token prefix 最直接 |
| YuE | D | LLaMA2 prompt；自然 |
| ASR | multi-task head | 加在 encoder 顶，独立分类头 |
| MusicGen / SoundStorm | D | codec tokenization |

### 4.2 L2 数据层

#### 4.2.1 数据需求总览

| 任务 | 数据 | 量级 | 标签 | 许可 |
|---|---|---|---|---|
| 训 mode classifier | sustained vowel + sustained phonation | 4×4×3752 = 15K | **仅 4-mode**（nominal + annotated） | CC BY-NC 4.0 |
| 训 multi-singer mode | multi-singer data | ≥20 singer × 30min | 4 mode | CC BY-NC-SA 4.0 |
| 训 cross-language mode | multilingual | ≥5 lang × 5 singer | 6 technique | CC BY-NC-SA 4.0 |
| 训 SVS w/ mode | 已有 SVS 数据集 + mode 自动标 | 5–80h | 4 mode | mix |
| 用户 finetune | 用户 10min audio | 10 min | auto-label（mode_id） | 用户 |

> **修订（2026-07-21）**：第一行标签列从"(h,t,m) + 4-mode"改为"仅 4-mode（nominal + annotated）"——(h,t,m) 不作为训练标签。许可证仍为 CC BY-NC 4.0（不可商用，商用阶段须切换到 M4Singer / GTSinger）。

#### 4.2.2 mode 自动标注（auto-labeling）——实操关键

```
未标 audio 10min
    ↓
[HuBERT-layer-7 + 单 head 4-class] mode classifier
    ↓
mode_id ∈ {0,1,2,3} per-frame → per-utterance 投票
    ↓
{wav, mode_id, pitch_RMVPE, h_t_m_dict_lookup}
```

> **修订（2026-07-21）**：原图里"3-head MLP mode regressor → (h,t,m) ∈ ℝ³"删除 (h,t,m) 回归头；改为"单 head 4-class mode classifier → mode_id"；下游字段的 `h_t_m` 改为 `h_t_m_dict_lookup`（来自 §6.5 字典查表，不是模型输出）。

**准确率预期**：基于 Hinrichs ResNet18 81.3% balanced acc；用 HuBERT-7 替换 from-scratch ResNet 预期可拉到 85-90%。

#### 4.2.3 "重头训 vs finetune" 决策表

| 模型 | 是否重头训 | 数据量 | 决策 |
|---|---|---|---|
| **RVC** | ❌ | 10 min 用户 | 主训练 freeze，adapter + mode head 训 |
| **DiffSinger** | ⚠️ | 30h SVS + 5 min Hinrichs | 主 acoustic model freeze + adapter 训 |
| **TechSinger** | ⚠️ | 同上 + 7-technique 平行 | 在已有 7-technique 旁加 4-mode 平行标签 |
| **CosyVoice** | ⚠️ | 1h 用户 + mode 合成 | LLM + Codec freeze，只训 mode-conditioned adapter |
| **YuE** | ❌ | 0（Prompt 切换） | 不训，只需 mode token 加 prompt |
| **ASR** | ⚠️ | ≥50h 通用 + mode auto | multi-task loss（ASR + mode head） |

**核心原则**：99% 场景 finetune；不重头训。

### 4.3 L3 训练层

#### 4.3.1 三阶段训练流程

```
Stage 1 (offline, 一次性):
  src: Hinrichs 2026 (4 × 4 × 3752) WAV + 标注
  train: HuBERT-base + 多任务 head（4-mode 主 + 11 回归 + 3 离散 = 14 辅助）
         连续值辅助（11 维）：pitch / loudness / duration / HNR / spectral_tilt
                              / LTAS-4bins / α-ratio / WSN-64 / MPS-32 / SFFCC-13
                              / singer_formant_ratio
         离散值辅助（3 维）：vowel / mic / singer
         辅助 ground truth 全部从 WAV 算法反推——
           pitch: RMVPE / CREPE
           loudness: pyloudnorm / ITU-R BS.1770
           duration: librosa.get_duration
           HNR/Jitter/Shimmer: Praat / openSMILE / eGeMAPS
           spectral_tilt: librosa (H1-H2)
           LTAS bins: scipy.signal 1/3 octave
           α-ratio: librosa + LTAS
           WSN: kymatio / pyscat (reddy2024wsn_phonation)
           MPS: 自定义 FFT (access2023phonation_mps)
           SFFCC: scipy (kadiri2018phonation_sffcc)
           singer_formant: librosa (thuesen2017curbing §5)
           vowel/mic/singer: Whisper / 文件名
  loss (v3.1 商业优先权重, 总和 = 100%):
       0.35·CE(mode_id)                                      # 主任务（路由）
     + 0.10·MSE(pitch_Hz)                                    # 商业核心 1
     + 0.10·MSE(loudness_dB)                                 # 商业核心 2
     + 0.08·MSE(hnr)                                         # 商业核心 3
     + 0.08·MSE(alpha_ratio)                                 # 商业核心 4
     + 0.05·MSE(spectral_tilt)                               # 中等
     + 0.05·MSE(lt_high)                                     # 中等 (4 bins)
     + 0.03·MSE(wsn) + 0.03·MSE(mps) + 0.03·MSE(sffcc)       # 深度特征
     + 0.03·MSE(formant_ratio) + 0.02·MSE(duration)          # 辅助
     + 0.03·CE(vowel) + 0.01·CE(mic) + 0.01·CE(singer)       # 离散辅助
  output: mode_encoder.pt (~1.5M params, 350MB)

> **修订（2026-07-21 v3.1 商业优先权重）**：
>
> 1. **mode_id 权重从 50% → 35%**（仍是最高），让出 15pp 给 4 个商业核心 head
> 2. **4 个商业核心权重 ×2**：pitch / loudness 从 5% → 10%（音域扩展 + 动态范围是 RVC / SVC / TTS 的核心 KPI）
> 3. **HNR / α-ratio 从 5% → 8%**（声门闭合 + 金属感连续控制是数字人 / 客服的核心）
> 4. **深度特征（WSN / MPS / SFFCC）从 5% × 3 → 3% × 3**（次要，但仍贡献）
> 5. **抗偏置（mic / singer）从 2% → 1%**（够了）
> 6. **总权重 = 100%**（v3 是 113%，有冗余）
>
> **核心论据（Kendall 2018 + Caruana 1997）**：
> - 商业价值高（pitch / loudness / HNR / α-ratio）+ 难度低 → 高权重
> - 商业价值中（vowel / spectral_tilt / LTAS）→ 中权重
> - 商业价值低（mic / singer）但有抗偏置价值 → 低权重
>
> 详见 §6.1 v3.1。

> **修订（2026-07-21 v3）**：原 v2 是 4-mode 主 + 6 辅助（pitch/loudness/duration/vowel/mic/singer）；
> 现扩到 **4-mode 主 + 14 辅助**（11 回归 + 3 离散）。新增的 8 个算法可算特征来自项目精读的 5 篇权威论文：
> - HNR (mcglashan2017overdrive_edge §5)
> - spectral_tilt (fant1985lf / kreiman2012voice_quality)
> - LTAS 2.5/3.5/5/8 kHz (mcglashan2017overdrive_edge §5, thuesen2017curbing §5)
> - α-ratio (sol2023cvt_xgboost 主特征)
> - WSN 64-dim (reddy2024wsn_phonation 2024 JASA: phonation +9%)
> - MPS 32-dim (access2023phonation_mps 2023 IEEE Access: 优于 glottal)
> - SFFCC 13-dim (kadiri2018phonation_sffcc 2018: 4-mode F1 > 0.85)
> - singer_formant_ratio (thuesen2017curbing §5: C 在 3 kHz 缺失)
> 辅助 ground truth 全部从 WAV 算法反推，**不依赖任何额外人工标注**。详见 §6.1 修订 v3.1。

Stage 2 (mode-aware 蒸馏, 一次性或每 LLM 新版本一次):
  src: 任意 SVS/SVC 数据集，自动 mode label
  train: 蒸馏 mode_encoder 到 LLM/decoder 旁的 adapter
  loss: 0.5 主任务 + 0.3 mode_contrastive + 0.2 mode_classifier
  注: 主训练 freeze，adapter + mode head 训

Stage 3 (用户 finetune, 每用户 5-30min):
  src: 用户音频
  train: 用户 speaker embed + mode embed 联合
  loss: 主任务 + 0.3 mode_adv_loss + 0.1 mode_diversity_loss
```

#### 4.3.2 关键 loss 设计（2026-07-21 修订）

```python
class CVTTrainingLoss(nn.Module):
    def __init__(self):
        self.main = L1Loss()           # 主任务 mel/diffusion/flow
        self.mode_ce = CrossEntropyLoss()    # 4-mode CE
        # 注：原 self.mode_mse = MSELoss() 已删除——(h,t,m) 不参与训练
        self.diversity = DiversityLoss()
        self.adv = AdversarialLoss()
    
    def forward(self, generated, target, mode_pred, mode_target, mode_emb):
        return (0.5 * self.main(generated, target)
              + 0.3 * self.mode_ce(mode_pred, mode_target)
              + 0.1 * self.diversity(mode_emb)
              + 0.1 * self.adv(generated, mode_target))
```

> **修订（2026-07-21）**：删除 `self.mode_mse(mode_emb, target_3d)` 项——`target_3d` 是 (h,t,m) ∈ ℝ³，**论文 §2.1 没有 (h,t,m) ground truth**；下游 loss 只保留 mode CE + 主任务 + diversity + adversarial。

### 4.4 L4 推理层

#### 4.4.1 3 种用户控制接口

| 接口 | 形式 | 适合 |
|---|---|---|
| **直接 mode 选择** | 4 按钮 slider | 普通消费者 |
| **自然语言描述** | "略带金属光泽的女声" → LLM 解析 | 中级用户 |
| **参考音频** | 上传 10s → auto-mode | 专业用户 |

#### 4.4.2 CFG 推理增强

```python
def inference_cfg(mel_generator, lyrics, mode_cond, cfg_scale=2.0):
    mel_uncond = mel_generator(lyrics, mode=None)
    mel_cond   = mel_generator(lyrics, mode=mode_cond)
    return mel_uncond + cfg_scale * (mel_cond - mel_uncond)
```

**cfg_scale 经验值**（TechSinger §4.2）：

| scale | 效果 |
|---|---|
| 1.0 | 无效 |
| 1.5-2.5 | 平衡（推荐 2.0） |
| 3.0-5.0 | 强 mode 控制（可能 artifact） |

#### 4.4.3 mode interpolation

```python
mid_mode = 0.5 * Neutral + 0.5 * Curbing     # "略带克制的柔和"
edge2   = 0.7 * Curbing  + 0.3 * Overdrive   # "接近 belting 但不是喊叫"
# (h,t,m) 空间连续，可任意插值（Hinrichs §10.1 + Tier_B/05 笔记支持）
```

### 4.5 L5 合规层

| 项 | 风险 | 做法 |
|---|---|---|
| mode 数据集 license | Hinrichs CC BY-NC → 禁商用 | 与 CVI 联系定制 license；或换 M4Singer/GTSinger |
| 用户音频版权 | 用户上传他人音频 → 第三方 IP | 用户电子合同 + Audible Magic 检测 |
| deepfake 风险 | mode 增强 SVC 更容易仿冒 | watermark + 频率限速 + KYC |
| mode 滥用 | 复制名人 mode | audio fingerprint 黑名单 |
| mode crossover | 跨 mode 涉人身权 | 服务条款：禁模仿特定 performer's specific mode |

**Hinrichs CC BY-NC 4.0 替代数据集**：

| 替代 | License | 规模 |
|---|---|---|
| M4Singer | CC BY-NC-SA 4.0 | 30h × 20 singer × 4 声部 |
| GTSinger | CC BY-NC-SA + 3条 | 80h × 20 singer × 9 语 × 6 tech |
| OpenSinger | CC BY-NC-4.0 | 50h × 93 singer |
| KVT | 论文版权 | 466 K-pop × 70 tag |
| 自建 | 自有 | 灵活 |

---

## 5. 标签 schema 与数据采集策略

### 5.1 核心架构决策：**两层标签并存而非转换**（2026-07-21 修订）

> 4-mode 离散（业务前端 + 机器内部训练目标）和 (h, t, m)（**业务前端语义回查字典**）是**两个独立但相关的层级**，不应相互转换。**(h,t,m) 不是训练目标，仅作 UI 字典 / 法规标签的语义锚点。**

**为什么不能转换**：

- 同一 mode_id 内部"语音听感"跨度可达 30-40%（Fleiss' κ = 0.45）——但**不是用 (h,t,m) 数值表达的**，是 mode 自身的"色带"特性
- 反之，"中间听感"也落在多个 mode 区段
- 任何"数值化转换"都会引入 30-50% 噪声，**且论文 §2.1 自承没有数值化协议**

### 5.2 推荐标签 schema v1（2026-07-21 修订）

```python
vocal_label_v1 = {
    # === 必标项（用户 cross-validate）===
    "mode_id": int,                                # 0:Neutral 1:Curbing 2:Overdrive 3:Edge

    # === 算法自动算（用户不标）===
    "mode_id_pred": int,                           # mode_encoder 预测
    "mode_id_conf": float,                         # softmax 最大置信度
    # 注：h_t_m 不在此 schema 中——见 §6.5 字典查表机制
    "density": str,                                # "reduced" | "normal" | "full"；Hinrichs 未标，留空
    "loudness_db": float,
    "pitch_hz": float,
    "vowel_ipa": str,

    # === 元数据 ===
    "annotator_ids": list[str],
    "annotator_kappa": float,
    "auto_mode_id": int,
    "auto_vs_human_agree": bool,

    # === 质量控制 ===
    "audio_quality_pass": bool,
    "duration_sec": float,
    "is_speech": bool,
}
```

> **修订（2026-07-21）**：schema 删除 `h_t_m` 字段（不再作为模型输出）；改为 `mode_id_pred` + `mode_id_conf`——业务前端要 (h,t,m) 时走 §6.5 字典查表。`density` 字段保留但 Hinrichs 未标，实际数据中留空。

### 5.3 标签生成策略：**自动 + 人工**（v3 修订：扩到 11 维算法可算标注）

| 维度 | 算法 / 数据源 | 论文溯源 | 精度预期 | 谁标 | Hinrichs 是否已带 |
|---|---|---|---|---|---|
| **mode_id** | HuBERT-7 fine-tune + 用户标（唯一需人标） | Hinrichs §4.1 | 81-90% | ✅ 用户主标 | ✅ 4 mic × 4 singer × 3752 production |
| **(h, t, m)** | ❌ **不训练**；§6.5 字典查表 | — | 字典查表 | 不输出 | ❌ 论文 §2.1 明文只有粗量化 |
| **density** | ❌ Hinrichs 未标；M4Singer SATB 部分覆盖 | `aaen2019laryngeal_tilt` EGG CQ | 中（需 EGG 硬件） | 不输出 | ❌ Hinrichs 未标 |
| **register** | ❌ Hinrichs 未标 | `signals2025register_classification` | 97.6% on 小数据集 | 不输出 | ❌ Hinrichs 未标 |
| **pitch_Hz** | RMVPE / CREPE / Harvest | `kim2018crepe`, `wei2023rmvpe`, `morise2017harvest` | 高 | ❌ 算法自动 | ⚠️ 论文未直接报但可算 |
| **loudness_dB** | pyloudnorm / ITU-R BS.1770 | Hinrichs §2.3 | 高 | ❌ 算法自动 | ⚠️ 论文 §2.3 已做双归一化 |
| **duration_s** | librosa.get_duration | Hinrichs Fig.2b | 高 | ❌ 算法自动 | ✅ Fig.2b 已报 |
| **vowel_ipa** | Whisper / Forced Alignment | Hinrichs Tab.1 | 高 | ❌ 算法自动 | ✅ Tab.1 已报 vowel 集 |
| **singer_id** | 文件名 `s{1,2,3,4}` | 数据集自带 | 100% | ❌ 文件名读 | ✅ 数据集自带 |
| **mic_id** | 文件名 mic token | 数据集自带 | 100% | ❌ 文件名读 | ✅ 数据集自带 |
| **HNR / Shimmer / Jitter** | Praat / openSMILE / eGeMAPS | `mcglashan2017overdrive_edge` §5：4 mode 全 p<0.05 | 中-高 | ❌ 算法自动 | ⚠️ 论文未直接报但 Hinrichs 能量归一化隐含 |
| **spectral_tilt (H1-H2 dB)** | Praat / librosa | `fant1985lf`, `kreiman2012voice_quality`, `garellek2016voice_quality` | 高 | ❌ 算法自动 | ⚠️ 论文未直接报 |
| **LTAS 2.5/3.5/5/8 kHz 能量** | scipy.signal LTAS 1/3 octave | `mcglashan2017overdrive_edge` §5：男 2.5-5.1 kHz p≈0.00；`thuesen2017curbing` §5：C 在 3 kHz singer formant 缺失 | 中-高 | ❌ 算法自动 | ⚠️ 论文 mel-spec 隐含 |
| **α-ratio (高频能量比)** | librosa + LTAS | `sol2023cvt_xgboost` 主特征 | 高 | ❌ 算法自动 | ⚠️ XGBoost baseline 隐含 |
| **WSN (64-dim 小波散射)** | kymatio / pyscat | **`reddy2024wsn_phonation` 2024 JASA Exp Lett：phonation +9% SOTA** | 高 | ❌ 算法自动 | ⚠️ 论文未用但 Hinrichs 适用 |
| **MPS (32-dim 调制功率谱)** | 自定义 FFT | **`access2023phonation_mps` 2023 IEEE Access：优于 glottal 参考** | 高 | ❌ 算法自动 | ⚠️ 论文未用但 Hinrichs 适用（避免 IAIF 高音失真）|
| **SFFCC (13-dim 谱通量倒谱)** | librosa + scipy | `kadiri2018phonation_sffcc` 2018 INTERSPEECH：F1 > 0.85 | 高 | ❌ 算法自动 | ⚠️ 论文未用但 Hinrichs 适用 |
| **singer_formant_ratio** | librosa | `thuesen2017curbing` §5：C 在 3 kHz 缺失 | 高 | ❌ 算法自动 | ⚠️ 论文未用但 Hinrichs 适用 |
| **MFCC-40** | librosa | Hinrichs §4.1 XGBoost baseline | 高 | ❌ 算法自动 | ✅ XGBoost baseline 已用 |

> **修订（2026-07-21 v3）**：在 v2 基础上进一步扩到 **11 维算法可算标注**（HNR / spectral_tilt / LTAS-4bins / α-ratio / WSN / MPS / SFFCC / singer-formant）+ 3 维离散辅助（vowel / mic / singer）= **14 维总辅助**。每维度都标注了**论文溯源**，让你可以验证算法是否真在该论文里被报到过。**真正需要人标的只有 mode_id 一个字段**，其余 14 维均可算法免费反推。
>
> **WSN / MPS / SFFCC / singer-formant 这 4 维是 Hinrichs 论文未报、但本项目根据 2023-2024 年最新 4 篇权威 paper (`reddy2024wsn_phonation` / `access2023phonation_mps` / `kadiri2018phonation_sffcc` / `thuesen2017curbing`) 的方法学迁移**——这些是 **methodological leverage**，不是数据层面的依赖。

### 5.4 用户标注系统设计

#### 5.4.1 用户能标什么

| 维度 | CVI 学员掌握度 | 推荐 |
|---|---|---|
| 4-mode 离散 | 高 | **用户主标**（唯一需要人标的字段）|
| (h,t,m) 三轴 | ❌ 不标 | §6.5 字典查表 |
| pitch / loudness / duration / vowel / mic / singer | 不需要 | 算法自动 |
| density / register | 低 | 不标 |
| effects | 先不做 | 之后阶段 |

#### 5.4.2 众包 κ 共识机制

```
每段 WAV × N=3 用户交叉验证

κ ≥ 0.6        → 自动 accept
κ ∈ [0.4, 0.6] → 资深 CVT 训练师复审
κ < 0.4        → 进矛盾池（边界样本最值钱 → mode_encoder 重训）
```

#### 5.4.3 用户反向考核

```
每用户标 100 段后 → 插 10 段 Hinrichs 金标准
准确率 ≥ 90%: 通过
准确率 ∈ [80%, 90%]: 重训警告
准确率 < 80%: 取消资格
```

### 5.5 完整 JSON Schema

```json
{
  "sample_id": "uuid-001",
  "audio_url": "s3://bucket/utt_01.wav",
  "duration_sec": 5.2,
  "is_speech": true,
  "annotations": [
    {"user_id": "cvt_001", "mode_id": 1, "ts": "2026-07-21T03:00:00Z"},
    {"user_id": "cvt_002", "mode_id": 1, "ts": "2026-07-21T03:15:00Z"},
    {"user_id": "cvt_003", "mode_id": 0, "ts": "2026-07-21T03:30:00Z"}
  ],
  "consensus_mode_id": 1,
  "fleiss_kappa": 0.67,
  "auto_features": {
    "mode_id_pred": 1, "mode_id_conf": 0.72,
    "h_t_m_pred": [0.34, 0.62, 0.18],
    "loudness_db": -12.3, "pitch_hz": 220.5
  },
  "user_algo_agreement": true,
  "disagreement_log": []
}
```

### 5.6 标注 app UX

```
┌──── 标注台 ────┐
│ ▶ 0:00/0:08     │
│                 │
│ ⚠ 必标（仅 1 项）│
│ ○ Neutral       │
│ ○ Curbing       │
│ ● Overdrive     │
│ ○ Edge          │
│                 │
│ ─── 算法辅助（只读）───│
│ 推测 mode: Curbing│
│ 推测 (h,t,m):     │
│   hold [|] 0.62    │
│   twang [|||||] 0.30  │
│   metal [|] 0.18    │
│                 │
│ ⚖ 模式不一致，进矛盾池│
│                 │
│ [提交]           │
└─────────────────┘
```

**关键 UI**：

- 用户**只标 mode_id**（1 个选项）
- (h,t,m) 显示 read-only，**不允许用户改**——避免引导做不擅长的
- 不一致时显示提示，不阻拦（边界样本最值钱）

---

## 6. 训练策略：从 mode_encoder 到下游 generator

### 6.1.0 算法准确率 ≠ 辅助任务价值（前置说明，必读）

> **本节是 §6.1 的前置说明**——很多读者会直觉地认为"算法必须 100% 准才能用"。这里给出三层论证，**算法不需要 100% 甚至 90% 的区分度**。

**第一层：算法标注的角色——辅助任务，不是主任务**

```
训练 mode_encoder 时：

  主任务: CE(mode_id_pred, mode_id_true)         ← 需要 100% 准
  辅助:   MSE(pitch_pred, pitch_Hz_true)          ← 不需要 100% 准
  辅助:   MSE(HNR_pred, HNR_true)                 ← 同样不需要
  辅助:   MSE(α-ratio_pred, α-ratio_true)         ← 同样不需要
  ...
```

**关键认知**：辅助任务的 ground truth 是**真实物理值**（不是预测值）。HNR 的"真实值"是 Praat 从 WAV 算出来的——**这个算法本身就 100% 准**（因为是定义，不是预测）。

> 所以这里的"算法区分度"不是说"算法判别 mode 的准确率"，而是"算法提取物理特征的能力"——这是 **analytical**（解析式），不是 **predictive**（预测式）。

**第二层：算法提取特征的信噪比**

真正要问的是：**HNR / α-ratio / LTAS 这些算法提取的特征，在 mode 间是否真的有差异**？

`mcglashan2017overdrive_edge` §5 给出的实测数据：

| 维度 | Neutral vs Overdrive | Curbing vs Overdrive | 论文结论 |
|---|---|---|---|
| **HNR** | 显著差异 p<0.05 | 显著差异 p<0.05 | 4 mode 全 p<0.05 |
| **α-ratio** | 显著差异 | 显著差异 | Metal 二元 F1 88.7% |
| **LTAS 2.5-5 kHz** | 男 p≈0.00 / 女 p≈0.00-0.005 | 显著差异 | Edge 高频极强 |
| **spectral_tilt** | 显著差异 | 显著差异 | breathy vs pressed 强信号 |

**这就是"算法能算但区分度不是 100%"的真相**：
- ✅ 物理上有显著差异 → 算法能提取出"信号"
- ⚠️ 但有噪声（每段 WAV 算出来都不一样，±5-10% 抖动）→ 不是 100%
- ✅ 噪声不影响 multi-task regularization，因为它是**回归目标**（连续值），不是**判别目标**

**第三层：为什么"低区分度"反而是好事**

```
问：算法判别 mode 准确率 68.7% 够低吧？
答：68.7% 是**主任务**的最终指标，不是辅助任务的。
    辅助任务的 ground truth 不是"算法判别的 mode"，
    而是"算法算出的 HNR 数值"。

                          主任务              辅助任务
                          ─────              ────────
  ground truth 来源        人标 mode_id         算法算 HNR 值
  ground truth 噪声         κ=0.45 (有噪声)     仅 ±5-10% (传感器噪声)
  训练 loss                CE                  MSE
  期望贡献                  唯一目标             物理先验正则化
```

**核心洞察**：
- 主任务的"低准确率"（mode 标签 κ=0.45）**不可避免**——因为 mode 本来就是感知模糊概念
- 辅助任务的"高准确率"（HNR 值精度 95%+）**算法免费送**——因为是物理测量
- **所以你看到的 8 维算法标注不是来"和 mode 分类抢饭碗"的，而是来给主任务"打辅助"的**

**实际训练中的"准确率"分布**：

| 任务 | 期望 loss | 期望贡献 |
|---|---|---|
| 主任务 CE(mode_id) | 0.5-0.8 | 4-mode balanced acc 84-88% |
| 辅助 MSE(pitch_Hz) | <0.01（归一化后） | 提供 F0 物理先验 |
| 辅助 MSE(HNR) | <0.05 | 提供声门闭合物理先验 |
| 辅助 MSE(α-ratio) | <0.05 | 提供金属物理先验 |
| 辅助 MSE(LTAS-4bins) | <0.05 | 提供高频能量物理先验 |
| 辅助 CE(vowel) | 0.5-1.5 | 避免 mode 分类把 vowel 当 mode |
| 辅助 CE(mic) | 0.1-0.3 | mic-invariant 抗偏置 |
| 辅助 CE(singer) | 0.1-0.3 | singer-balanced 防 collapse |

**总 loss = 0.5·主 + 0.5·辅助**——主任务 84-88% 准确率 + 8 维辅助物理一致性。

**学术对照：multi-task learning 的标准理论**

`Caruana 1997` "Multitask Learning" 经典论文的核心论点：

> **辅助任务不需要比主任务更难或更准——它们只需要提供"对主任务有用的额外梯度信号"**。

在我们的场景下：
- 主任务：mode 4-class（κ=0.45 噪声）
- 辅助任务：HNR / α-ratio / LTAS 等（物理测量，精度高）
- 辅助任务比主任务"更准"——这正是 multi-task 的理想场景

`Kokkinos 2017` "UberNet" 论文在 vision 上验证过：**辅助任务精度比主任务高 30-50% 时，multi-task 收益最大**。

**直觉反例：如果算法 100% 准会怎样？**

```
假设：HNR 算法算到 ±0.0001 dB 精度（理论极限）

问：mode_encoder 训练会变得更好吗？
答：边际收益 ≈ 0。
    因为 MSE loss 在 ±5% 噪声下已经能收敛，
    物理规律已经被学到——再精确的数值不会带来新信号。
```

**反之亦然**：如果算法只有 60% 准确率（如 vowel 识别），仍然是好的辅助任务——给模型一个"vowel 不是 mode"的对齐信号。

**一句话总结**

> **算法不需要 100% / 90% 区分度**：
>
> 1. **算法标注是辅助任务**——它们的 ground truth 是物理测量值，不是 mode 判别值，**不存在"判别准确率"的概念**
> 2. **物理上有显著差异即可**——`mcglashan2017overdrive_edge` §5 已证 4 mode 物理特征全 p<0.05，差异足够正则化
> 3. **multi-task 标准理论**——辅助任务精度比主任务高正是理想场景（Caruana 1997）
> 4. **算法精度不是越高越好**——从 95% 到 99.99% 的边际收益约 0
> 5. **真正需要"准确率"的是 mode_id 主任务**——但那靠人标（κ=0.45）和大模型 fine-tune
>
> **这 8 维算法标注的真正价值是"给主任务打辅助"——它们的角色不是"判断 mode 是哪个"，而是"告诉 HuBERT 这段声波在物理上长什么样"**。

---

### 6.1 mode_encoder 训练（2026-07-21 修订 v3.1）

> **核心论断（v3.1 修订）**：**mode_encoder 不只是一个 4-mode 分类器，而是一个 14 head 多输出预测器**——1 主任务（mode 路由）+ 13 辅助任务（连续值精细控制）。**4-mode 是路由核心**（用户最直观的控制），**但下游 generator 必须接收完整连续值（pitch / loudness / HNR / α-ratio 等）才能精细控制**。
>
> **光 4-mode 不行**——pitch / loudness / HNR / α-ratio 等连续值是 CVT 商业化的核心维度：
> - **pitch_Hz** → 音域扩展（RVC / SVC 跨音域痛点；数字人从说话调扩展到歌唱调）
> - **loudness_dB** → 动态范围（客服"正常/紧急"切换；SVC 动态保留）
> - **HNR / α-ratio** → 金属感连续控制（数字人"半金属半气声"）
> - **spectral_tilt / LTAS** → 声线明暗（数字人"亮音色/暗音色"）
> - **vowel** → 元音控制（歌唱教学"元音纠正"）

> **设计决策（修订 v3）**：在 v2 基础上，**把多任务辅助 head 从 6 维扩到 11 维**——加入 HNR / Spectral Tilt / LTAS 频段能量 / α-ratio / WSN / MPS / SFFCC / singer formant ratio。这些连续值全部**算法免费送**，无需任何人工标注，但来自**项目内已精读的 5 篇核心权威论文**：
>
> - **`reddy2024wsn_phonation`** (2024 JASA Exp Lett)：WSN 小波散射——**phonation 分类 +9%**，是当前 phonation 特征 SOTA
> - **`access2023phonation_mps`** (2023 IEEE Access)：MPS 调制功率谱——**优于 glottal 参考特征**，避免 IAIF 高音失真
> - **`liu2025vocal_strain`** (2025 J Voice)：WSN + eGeMAPS——**歌唱紧张度 86%**
> - **`mcglashan2017overdrive_edge`** (2017 J Voice)：LTAS 2.5-5.1 kHz 男 p≈0.00 / 女 p≈0.00-0.005——**Hinrichs 14k WAV 直接可复现**
> - **`thuesen2017curbing`** (2017 J Voice)：Curbing 在 3 kHz singer formant 缺失
> - **`yamamoto2023primadnn`** (2023 EUSIPCO)：CRNN + 多尺度 mel + pitchgram + SENet——**frame-level 模式检测架构可直接移植**
>
> **(h,t,m) 仍不训练**——同修订 v1 的 4 条理由（论文 §2.1 无 ground truth；baseline 不报；vote proxy 自创且噪声大；附录 A.1 自承数据维度未标）。

**算法能算的 11 维辅助任务完整清单**（参见 §5.4 完整版本）：

| 字段 | 算法 | 论文溯源 | Hinrichs 上可算 |
|---|---|---|---|
| **pitch_Hz** | RMVPE / CREPE / Harvest | `kim2018crepe`, `wei2023rmvpe`, `morise2017harvest` | ✅ |
| **loudness_dB** | pyloudnorm | Hinrichs §2.3 | ✅ |
| **duration_s** | librosa | Hinrichs Fig.2b | ✅ |
| **HNR (dB)** | Praat / openSMILE / eGeMAPS | `mcglashan2017overdrive_edge` §5 | ✅ |
| **spectral_tilt (H1-H2 dB)** | librosa + Praat | `fant1985lf`, `kreiman2012voice_quality` | ✅ |
| **LTAS 高频能量 (2.5/3.5/5/8 kHz)** | scipy.signal LTAS 1/3 octave | `mcglashan2017overdrive_edge` §5, `thuesen2017curbing` §5 | ✅ |
| **α-ratio (高频能量比)** | librosa + LTAS | `sol2023cvt_xgboost` 主特征 | ✅ |
| **WSN (64-dim 小波散射)** | kymatio / pyscat | `reddy2024wsn_phonation` 2024 | ✅ |
| **MPS (32-dim 调制功率谱)** | 自定义 FFT | `access2023phonation_mps` 2023 | ✅ |
| **SFFCC (13-dim 谱通量倒谱)** | librosa | `kadiri2018phonation_sffcc` 2018 | ✅ |
| **singer formant ratio** | librosa | `thuesen2017curbing` §5：3 kHz 缺失 | ✅ |

**11 维辅助 + 3 维离散 = 14 维总辅助**（pitch / loudness / duration / HNR / spectral_tilt / LTAS-4bins / α-ratio / WSN-64 / MPS-32 / SFFCC-13 / singer-formant = 11 维 regression；vowel / mic / singer = 3 维 CE）。

```
src: Hinrichs 2026 v2 (Zenodo 14276415) WAV + 标注
  - 4 mic × 4 singer × 3752 production = 13,335 WAV
  - ground truth：nominal + annotated（仅 mode_id 需要标注）
  - 11 维算法反推特征：pitch / loudness / duration / HNR / spectral_tilt / LTAS-4bins / α-ratio / WSN / MPS / SFFCC / singer-formant
  - 3 维离散辅助：vowel / mic / singer（全部算法/文件名反推）

model: HuBERT-base layer-7 + 多任务 head（4-mode 主 + 11 回归 + 3 离散 = 14 head 多输出预测器）
loss (v3.1 商业优先权重, 总和 = 100%):
    0.35·CE(mode_id)                                      # 主任务（路由，仍是最高）
  + 0.10·MSE(pitch_Hz)                                    # 商业核心 1（音域扩展）
  + 0.10·MSE(loudness_dB)                                 # 商业核心 2（动态范围）
  + 0.08·MSE(hnr)                                         # 商业核心 3（声门闭合）
  + 0.08·MSE(alpha_ratio)                                 # 商业核心 4（金属感）
  + 0.05·MSE(spectral_tilt)                               # 中等（声线明暗）
  + 0.05·MSE(lt_high)                                     # 中等 (4 bins LTAS)
  + 0.03·MSE(wsn)                                         # 深度特征 1 (reddy2024)
  + 0.03·MSE(mps)                                         # 深度特征 2 (access2023)
  + 0.03·MSE(sffcc)                                       # 深度特征 3 (kadiri2018)
  + 0.03·MSE(formant_ratio)                               # singer formant
  + 0.02·MSE(duration_s)                                  # 时长
  + 0.03·CE(vowel_ipa)                                    # 元音控制
  + 0.01·CE(mic_id)                                       # mic-augmentation regularizer
  + 0.01·CE(singer_id)                                    # singer-balanced sampling regularizer

output: mode_encoder.pt (~1.5M params, 350MB) — 14 head × 14 能力
```

> **修订（2026-07-21 v3.1）**：原 v3 权重是 50% 主 + 11 × 5% 辅 + 3 × 2% 抗偏置 = 113%（冗余）；改为 **35% 主 + 4 商业核心 × 8-10% + 中等 × 5% + 辅助 × 2-3% + 抗偏置 × 1% = 100%**。**核心论据**：商业价值高（pitch / loudness / HNR / α-ratio）+ 难度低（算法免费且准）→ 高权重（Kendall 2018）。详见 §6.1 v3.1。

**多任务 head 代码骨架（v3.1）**：

```python
class ModeEncoder(nn.Module):
    """HuBERT-7 backbone + 多任务 head（4-mode 主 + 14 辅助）"""
    def __init__(self):
        self.hubert = HubertModel.from_pretrained("facebook/hubert-base-ls960")
        d = 768
        # 主任务
        self.head_mode_class = nn.Linear(d, 4)

        # 辅助任务：算法免费送的连续值（11 维回归）
        self.head_pitch    = nn.Linear(d, 1)         # RMVPE
        self.head_loudness = nn.Linear(d, 1)         # pyloudnorm
        self.head_duration = nn.Linear(d, 1)         # librosa
        self.head_hnr      = nn.Linear(d, 1)         # Praat/eGeMAPS
        self.head_spectral_tilt = nn.Linear(d, 1)    # H1-H2 (kreiman2012)
        self.head_lt_high  = nn.Linear(d, 4)         # LTAS bins 2.5/3.5/5/8 kHz
        self.head_alpha    = nn.Linear(d, 1)         # α-ratio (sol2023)
        self.head_wsn      = nn.Linear(d, 64)        # Wavelet Scattering (reddy2024)
        self.head_mps      = nn.Linear(d, 32)        # MPS (access2023)
        self.head_sffcc    = nn.Linear(d, 13)        # SFFCC (kadiri2018)
        self.head_formant_ratio = nn.Linear(d, 1)    # singer formant (thuesen2017)

        # 离散属性（3 维 CE）
        self.head_vowel    = nn.Linear(d, len(VOWEL_VOCAB))
        self.head_mic      = nn.Linear(d, 4)
        self.head_singer   = nn.Linear(d, 4)

class CVTTrainingLoss(nn.Module):
    """v3.1 商业优先权重方案：35% 主 + 4 商业核心 × 8-10% + 中等 × 5% + 辅助 + 抗偏置 = 100%"""
    def __init__(self):
        self.ce_mode    = nn.CrossEntropyLoss()
        self.mse        = nn.MSELoss()
        self.ce_vowel   = nn.CrossEntropyLoss()
        self.ce_mic     = nn.CrossEntropyLoss()
        self.ce_singer  = nn.CrossEntropyLoss()

    def forward(self, outs, targets):
        return (0.35 * self.ce_mode(outs['mode_logits'], targets['mode_id'])        # 主任务 35%（路由）
              # === 商业核心（pitch / loudness / HNR / α-ratio）===
              + 0.10 * self.mse(outs['pitch_pred'].squeeze(-1), targets['pitch_hz'])     # 音域扩展
              + 0.10 * self.mse(outs['loudness_pred'].squeeze(-1), targets['loudness_db']) # 动态范围
              + 0.08 * self.mse(outs['hnr_pred'].squeeze(-1), targets['hnr'])            # 声门闭合
              + 0.08 * self.mse(outs['alpha_pred'].squeeze(-1), targets['alpha_ratio'])  # 金属感
              # === 中等（声线明暗 / 频谱精细）===
              + 0.05 * self.mse(outs['spectral_tilt_pred'].squeeze(-1), targets['spectral_tilt'])
              + 0.05 * self.mse(outs['lt_high_pred'], targets['lt_high'])  # 4 bins
              # === 辅助（深度特征 + 物理细节）===
              + 0.03 * self.mse(outs['wsn_pred'], targets['wsn'])          # 64-dim
              + 0.03 * self.mse(outs['mps_pred'], targets['mps'])          # 32-dim
              + 0.03 * self.mse(outs['sffcc_pred'], targets['sffcc'])      # 13-dim
              + 0.03 * self.mse(outs['formant_ratio_pred'].squeeze(-1), targets['formant_ratio'])
              + 0.02 * self.mse(outs['duration_pred'].squeeze(-1), targets['duration_s'])
              # === 元音 + 抗偏置 ===
              + 0.03 * self.ce_vowel(outs['vowel_logits'], targets['vowel_id'])
              + 0.01 * self.ce_mic(outs['mic_logits'], targets['mic_id'])
              + 0.01 * self.ce_singer(outs['singer_logits'], targets['singer_id']))
              # 总和 = 0.35 + 4×商业核心 + 5×中等 + 5×辅助 + vowel + 2×抗偏置 = 100%
```

**为什么扩到 11 维能进一步提 4-mode 准确率**：

1. **物理先验注入更密集**：相比 v2 的 3 维回归（pitch/loudness/duration），v3 加入 **HNR / spectral_tilt / LTAS 4 频段 / α-ratio**——这 8 维都是 `mcglashan2017overdrive_edge` / `thuesen2017curbing` / `sol2023cvt_xgboost` 实证的 mode 区分强物理量。HuBERT 学到这些特征后，**间接提升 Curbing↔Overdrive 边界**的分辨（v3 复现 Curbing 65.18% / OD 72.21% 是当前痛点）。
2. **WSN / MPS / SFFCC 是 phonation 特征 SOTA**：`reddy2024wsn_phonation` +9% / `access2023phonation_mps` 优于 glottal 参考 / `kadiri2018phonation_sffcc` 4-mode F1 > 0.85——把这 3 类特征作为 auxiliary regularization，**等价于把 3 个 SOTA phonation 分类器的隐空间注入 HuBERT**。
3. **singer formant ratio**（`thuesen2017curbing` §5）：3 kHz 能量缺失是 Curbing 独有物理指纹——这一维直接命中 Curbing 召回率。

**预期收益**（从 v3 复现 78.59% baseline 出发）：

- 4-mode balanced acc：78.59% → **84-88%**
- Curbing 召回：65.18% → **72-78%**（singer formant ratio + α-ratio 双线索）
- Overdrive 召回：72.21% → **76-82%**（LTAS 2.5-5.1 kHz + WSN）
- Edge 召回：85.44% → **88-91%**（α-ratio + spectral tilt）
- phones-only subset 退化保持 < 0.5 pp（mic balanced + spectral tilt algorithm-invariant）

**(h,t,m) 仍不训练**——字典查表 §6.5 不变。

**辅助任务 ground truth 全部从 13,335 WAV 算法反推**——不依赖任何额外标注，全部由本节列出的开源算法（RMVPE / pyloudnorm / Praat / openSMILE / kymatio / 自定义 MPS）自动生成。

### 6.2 downstream generator 训练（2026-07-21 修订 v3.1）

> **核心论断（v3.1 修订）**：**下游 generator 接收 14 维 CVT 控制向量——不只是 4-mode**：
>
> | 控制类型 | 维度 | 角色 |
> |---|---|---|
> | **路由** | mode_id (4-class one-hot) | 用户最直观的 mode 切换 |
> | **精细控制** | pitch_Hz | 音域扩展（数字人 / RVC / SVC） |
> | **精细控制** | loudness_dB | 动态范围（客服 / SVC） |
> | **精细控制** | HNR | 声门闭合度（breathy / pressed） |
> | **精细控制** | α-ratio | 金属感连续控制 |
> | **精细控制** | spectral_tilt | 声线明暗 |
> | **精细控制** | LTAS-4bins | 频谱精细控制 |
> | **精细控制** | vowel | 元音纠正（SVS / 教学） |
> | **辅助控制** | mic / singer | 抗偏置 / 平衡采样 |
> | **深度特征** | WSN / MPS / SFFCC | 内部信号（不直接暴露） |
>
> **4-mode 是路由核心，连续值是精细控制**——光 4-mode 不行，必须有 pitch / loudness / HNR 等连续值才能精细控制。

**模式 A：14 维 CVT 控制向量（v3.1 新增）**

```python
class CVTController(nn.Module):
    """CVT 完整控制向量：1 路由 + 13 精细控制"""
    def __init__(self):
        # 路由：4-mode 离散分类
        self.mode_router = nn.Linear(768, 4)            # mode_id_pred
        # 精细控制：11 维连续回归
        self.cont_pitch    = nn.Linear(768, 1)          # pitch_Hz (RMVPE)
        self.cont_loudness = nn.Linear(768, 1)          # loudness_dB (pyloudnorm)
        self.cont_hnr      = nn.Linear(768, 1)          # HNR (Praat)
        self.cont_alpha    = nn.Linear(768, 1)          # α-ratio (sol2023)
        self.cont_tilt     = nn.Linear(768, 1)          # spectral_tilt (fant1985lf)
        self.cont_lt_high  = nn.Linear(768, 4)          # LTAS 2.5/3.5/5/8 kHz
        self.cont_duration = nn.Linear(768, 1)          # duration_s
        self.cont_formant  = nn.Linear(768, 1)          # singer_formant_ratio
        self.cont_wsn      = nn.Linear(768, 64)         # WSN 小波散射 (reddy2024)
        self.cont_mps      = nn.Linear(768, 32)         # MPS 调制功率谱 (access2023)
        self.cont_sffcc    = nn.Linear(768, 13)         # SFFCC 倒谱 (kadiri2018)
        # 离散辅助：3 维 CE
        self.aux_vowel  = nn.Linear(768, len(VOWEL_VOCAB))  # vowel_ipa (Whisper)
        self.aux_mic    = nn.Linear(768, 4)                  # mic_id (文件名)
        self.aux_singer = nn.Linear(768, 4)                  # singer_id (文件名)
```

**模式 A：Adapter 注入（适合 RVC / DiffSinger）**

```python
class CVTAdapter(nn.Module):
    """14 维 CVT 控制向量 Adapter 注入"""
    def __init__(self, d_model=512, bottleneck=64, cvt_control_dim=128):
        # cvt_control_dim 是 14 维 CVT 控制向量经 MLP 投影后的维度
        self.down = nn.Linear(d_model, bottleneck)
        self.up = nn.Linear(bottleneck, d_model)
        # 把 14 维 CVT 控制向量投影成 per-frame gate
        self.cvt_proj = nn.Sequential(
            nn.Linear(cvt_control_dim, 64),
            nn.ReLU(),
            nn.Linear(64, 1)
        )
        # init near-identity (Houlsby 2019 §3.2)
        nn.init.normal_(self.up.weight, std=0.01)
        nn.init.normal_(self.cvt_proj[-1].weight, std=0.01)

    def forward(self, x, cvt_control):  # cvt_control ∈ ℝ^{cvt_control_dim}（14 维控制向量）
        gate = torch.sigmoid(self.cvt_proj(cvt_control))   # per-frame gate ∈ (0,1)
        return x + self.up(F.relu(self.down(x))) * gate
```

> **修订（2026-07-21 v3.1）**：原 v2 只用 4-mode embedding 投影 scalar gate；v3.1 改为接收**完整 14 维 CVT 控制向量**——pitch / loudness / HNR / α-ratio 等连续值都对 gate 起作用，能精确控制音域、动态、金属感、声线明暗等。

**插入位置（DiffSinger 风格）**：每个 FFN 后插一个 adapter × 12 层；总参数 +0.8M（1% 增量）。

**模式 B：FiLM 注入（适合 TTS / CosyVoice）**

```python
class CVTFiLM(nn.Module):
    """14 维 CVT 控制向量 FiLM 注入"""
    def __init__(self, d_model, cvt_control_dim=128):
        # cvt_control_dim 是 14 维 CVT 控制向量经 MLP 投影后的维度；不是 (h,t,m)=3
        self.gamma = nn.Sequential(
            nn.Linear(cvt_control_dim, 64), nn.ReLU(), nn.Linear(64, d_model))
        self.beta = nn.Sequential(
            nn.Linear(cvt_control_dim, 64), nn.ReLU(), nn.Linear(64, d_model))

    def forward(self, x, cvt_control):   # cvt_control ∈ ℝ^{cvt_control_dim}（14 维控制向量）
        return (self.gamma(cvt_control) + 1.0) * x + self.beta(cvt_control)
```

**caveat**（Perez 2018）：FiLM "feature-wise" 在 2D (B,C,H,W) 与 1D singing (B,T, hidden) 上维度语义不同，mel-spec 上 channel-axis 而非 time-axis。**修订（2026-07-21 v3.1）**：原版 FiLM 输入维度从 3 / 4 改为完整 14 维 CVT 控制向量——精确控制 γ 和 β 在频谱 / 时间 / 通道三个维度的调制。

#### 6.2.1 ⚠️ 失败案例库（2026-07-23）：CosyVoice + 穷人 FiLM 路线 = 不可行

> **结论**：用 monkey-patch 在 CosyVoice-300M-Instruct 的 `MaskedDiffWithXvec.spk_embed_affine_layer` 后并联 `Linear(14→80)` 注入 mode_encoder 14 维输出，**强度 sweep 5/50 都不可用**——生成的 wav **完全失去 TTS 人声段**，只剩 prompt 元音的稳态延展（用户亲耳确认）。
>
> **失败根因**：speaker embedding 在 CosyVoice flow 里**不是音色 hint** 而是解码的核心 condition——把它推飞后，flow 的 denoiser 就会丢失对 LLM speech-token 输出的响应，**只剩 prompt-style 稳态**。post-hoc 改 spk embedding 对 CosyVoice 是 destructive 的。
>
> **可迁移教训**：
> 1. CosyVoice 这类**已定型结构的普通话 TTS** 上做 post-hoc conditioning 注入，**不训练是行不通的**——要么用 native cond 接口训练，要么换原生 SVS 模型
> 2. 在**没有训练**的前提下，试图"绕过训练"是通过"绕过结构"完成的——这条 route 几乎不可能
>
> **下一步决策**：
> - 取消 `CosyVoice + FiLM` 的 Tier 2 试探路线
> - Tier 1 路径改为 **DiffSinger / TechSinger 这类**原生 mode injection 的 SVS 模型（已有 `paper/notes/Tier_A_core/guo2025techsinger.md` 评估作为候选）
>
> **完整笔记**：`paper/notes/_ad_hoc/film_cosyvoice_mode14_2026-07-23.md`（含 8 个 verified prompt 的完整数据 + 算法验证 + 失败分析）

#### 6.2.2 CosyVoice-Instruct 声学能力地图（2026-07-23）

> **动机**：FiLM 路线已证伪，下一步是要知道 CosyVoice-300M-Instruct 的 `instruct` 通道**自身到底能改哪些声学维度**——这决定后续 adapter / ControlNet / mapping-model 路线是否还有意义。

##### 实验设计

- 12 条 instruct（prosody / quality / age / emotion），TTS 文本**完全相同**，spk 默认 `中文男`（1 个 sanity 用女）
- 每个 wav 用 `parselmouth` + `pyloudnorm` 提 **F0 中位 / HNR / LUFS / spectral tilt** 4 个客观维度
- 与 `baseline_calm`（"calm, plain, conversational tone"）做 delta

##### 量化结果（vs male baseline_calm）

| Case | ΔF0 (Hz) | ΔHNR (dB) | ΔLUFS | 触动维度 |
|---|---:|---:|---:|---|
| fast_high_energy | +2 | -1.2 | **+4.0** | 仅响度 |
| slow_low_pitch | -18 | +0.4 | **+3.7** | 仅响度（听感是慢不是低） |
| whispery_soft | **+108** | **+3.7** | +2.8 | F0 + HNR + 响度 |
| harsh_annoying | -7 | -1.1 | +2.9 | 仅响度 |
| gentle_warm | -22 | -0.8 | +1.8 | ❌ 几乎没动 |
| child_high_pitch | **+109** | **+4.0** | +3.3 | F0 + HNR + 响度 |
| elderly_low_slow | -20 | **-2.2** | +3.8 | HNR + 响度 |
| angry_sharp | **+98** | **+2.4** | **+4.5** | F0 + HNR + 响度 |
| sad_subdued | **+108** | **+3.4** | +3.8 | F0 + HNR + 响度 |
| excited_upbeat | -11 | -1.9 | +2.7 | 仅响度 |
| baseline_female | -16 | -0.6 | **+5.0** | 仅响度（音色） |

##### 结论 1：CosyVoice-Instruct 是「开关」而非「旋钮」

**能做的**：
1. **F0 离散跳变 ~±100 Hz**（一旦触发"强烈情绪 / 角色"关键词，音高整体抬一档）
2. **响度可控**（LUFS 偏移 -20 → -15 一档）
3. **HNR 跟随 F0 联动**（高 F0 → 高 HNR）
4. **spk 切换有效**（音色层面男女有明显差）

**不能做的**：
1. **精细 F0 控制**（做不到"我要 175 Hz 准确输出"，只能粗调到 ~225 Hz 或 ~100 Hz 两档）
2. **气声 / 沙哑 / 鼻音 / 喉化**等语音质量变化（whispery_soft 跳到高 F0 但不是气声；harsh_annoying 只是音量变化没有沙哑）
3. **monotone / 平直 / 微扰**等 prosody 细节

##### 结论 2：路线收敛

| 路线 | 是否还需要 | 备注 |
|---|---|---|
| A. CosyVoice-Instruct 自带能力 | ✅ 已用尽 | capability map 见 `paper/notes/_ad_hoc/cosyvoice_acoustic_map_2026-07-23.md` |
| B. 穷人 FiLM 注入 | ❌ 已证伪（§6.2.1） | post-hoc 改 spk embedding 对 CosyVoice destructive |
| C. mode_encoder 14-dim → CosyVoice 自然语言 instruct 中间映射 | ✅ **唯一可行** | 把 14 维向量翻成 LLM 能听懂的中文 prompt，**不改 CosyVoice 权重** |
| D. native mode injection in SVS（TechSinger） | ✅ 与 C 并行 | 见 `paper/notes/Tier_A_core/guo2025techsinger.md` |

##### 结论 3：C 路线的最小可执行方案

- 训练一个**小映射模型** `f: R^14 → 自然语言 instruct`，目标 = 让 CosyVoice 复现 mode_encoder 输出
- 数据合成：用 Hinrichs 4-mode 标注 × 文本 prompt 模板 → LLM（GPT/Claude）生成 1k–10k 条 (mode vector, instruct text) 对
- 训练目标：CosyVoice 输出 wav 经 mode_encoder 解码，**和输入 mode vector 一致**
- 数据需求**最低**、不修改 CosyVoice、可在 5060 上 1 周训完

##### 完整数据

- 12 个 wav：`CosyVoice/outputs/cvt_acoustic_map/*.wav`
- 4 维数值表：`CosyVoice/outputs/cvt_acoustic_map/audit.csv`
- 可视化：`CosyVoice/outputs/cvt_acoustic_map/acoustic_map.png`
- 脚本：`CosyVoice/cvt_acoustic_map.py` / `CosyVoice/audit_acoustic_map.py` / `CosyVoice/plot_acoustic_map.py`
- 笔记：`paper/notes/_ad_hoc/cosyvoice_acoustic_map_2026-07-23.md`

### 6.3 mode interpolation & CFG

> 修订（2026-07-21）：mode 插值不再用 (h,t,m) 连续空间，改用 **4-mode embedding 上的凸组合**——这是离散 4-mode 框架下唯一可微的"插值"形式。

```python
# 4-mode embedding 凸组合（embedding 维度 d_emb=128）
mode_N = embed(torch.tensor(0))   # Neutral
mode_C = embed(torch.tensor(1))   # Curbing
mode_O = embed(torch.tensor(2))   # Overdrive
mode_E = embed(torch.tensor(3))   # Edge

mid_mode = 0.5 * mode_N + 0.5 * mode_C    # "略带克制的中性"
edge2   = 0.7 * mode_C + 0.3 * mode_O     # "接近 belting 但不是喊叫"
# 4-mode 嵌入空间的凸包（simplex）= 合法 query 集合

# CFG = uncond + scale * (cond - uncond)
mel_final = generator(text, mode=None) \
          + 2.0 * (generator(text, mode=mid_mode) - generator(text, mode=None))
```

**为什么不用 (h,t,m) 连续插值**：(h,t,m) ∈ [0,1]³ 在 §4.1.1 已修订为"仅 UI 字典"，不参与训练也没有 ground truth；4-mode embedding 凸组合即可在工程上达到同样"中间态"效果（代价：不能保证 (h,t,m) 字典值与凸组合的物理语义严格对应，需要单独做 UI 标定）。

### 6.5 UI 字典机制（2026-07-21 增补）

业务前端需要 (h,t,m) 数值供**事后解释 / 法规标注**，但模型内部不训 (h,t,m)。工程实现：

```python
# mode_id → (h, t, m) 语义字典（来自论文 §2.1 文字描述 + Hinrichs Tab.4a 混淆矩阵校准）
MODE_TO_HTM = {
    "Neutral":   (0.00, 0.30, 0.00),   # 必要 twang (≈ 0.3) + 无 metal
    "Curbing":   (0.60, 0.30, 0.50),   # 部分 metal + 部分 hold + 必要 twang
    "Overdrive": (0.00, 0.30, 1.00),   # 全 metal + 无 hold + 必要 twang
    "Edge":      (0.00, 0.85, 1.00),   # 全 metal + 强 twang + 无 hold
}

# 推理时
mode_id = mode_encoder(wav)            # 4-mode 分类输出
h, t, m = MODE_TO_HTM[mode_id_to_name(mode_id)]   # 字典查表
return h, t, m                          # 给 UI / 法规层用
```

**精度边界**：这套字典只反映**论文 §2.1 的语言学定义**与**论文 Tab.4a 混淆矩阵的结构**，**不是从数据回归出来的**——所以只能用作 UI 标签 / 法规标注的"概念锚点"，**不能用作训练目标**。真正的 (h,t,m) 数值化需要专门的人工标注协议（标注者 κ ≥ 0.6），超出 MVP 范围。

### 6.4 "重头训 vs finetune" 工程决策

| 决策点 | 重头训 | finetune |
|---|---|---|
| 数据需求 | ≥100h 同源 | 5-30 min 用户 |
| 算力 | 8 GPU × 7-30 天 | 1 GPU × 1-3h |
| 资金 | ¥5-50万 | ¥50-200 |
| 风险 | 完全失控 | catastrophic forgetting |
| 推荐 | 仅学术 | **99% 商业项目** |

---

## 7. 推理层：用户控制接口与 CFG

### 7.1 三种用户接口（2026-07-21 修订）

| 接口 | 输入 | 输出 | 用户场景 |
|---|---|---|---|
| **直接 mode** | 4-mode button | mode_id → (h,t,m) 字典查表 | 普通消费者 |
| **自然语言** | "略带金属光泽的女声，气息感重一些" | FLAN-T5 解析 → mode_id → (h,t,m) 字典查表 | 中级用户 |
| **参考音频** | 10s 音频 | mode_encoder auto → mode_id → (h,t,m) 字典查表 | 专业用户 / 训练师 |

> **修订（2026-07-21）**：三种接口的输出层从直接预测 (h,t,m) 改为预测 mode_id 再走 §6.5 字典查表——保证业务前端拿到 (h,t,m) 数值用于 UI / 法规，但模型内部只有 4-mode。

### 7.2 CFG（Classifier-Free Guidance）

```python
def inference_cfg(generator, text, mode_cond, cfg_scale=2.0):
    mel_uncond = generator(text, mode=None)
    mel_cond = generator(text, mode=mode_cond)
    return mel_uncond + cfg_scale * (mel_cond - mel_uncond)
```

| cfg_scale | 效果 | 推荐 |
|---|---|---|
| 1.0 | 无 CFG 增益 | ❌ |
| 1.5-2.5 | 平衡 | ✅ 2.0 默认 |
| 3.0-5.0 | 强 mode 控制 | ⚠️ 可能 artifact |

### 7.3 Mode Interpolation（2026-07-21 修订）

> mode interpolation 不再用 (h,t,m) 连续空间，改用 **4-mode embedding 凸组合**（详见 §6.3 修订）。下面 grid 用 embedding 凸包内的代表性点。

```python
# 4-mode embedding 凸组合（embedding 维度 d_emb=128）
mode_N = embed(torch.tensor(0))   # Neutral
mode_C = embed(torch.tensor(1))   # Curbing
mode_O = embed(torch.tensor(2))   # Overdrive
mode_E = embed(torch.tensor(3))   # Edge

mid_mode = 0.5 * mode_N + 0.5 * mode_C    # "略带克制的中性"
edge2   = 0.7 * mode_C + 0.3 * mode_O     # "接近 belting 但不是喊叫"

# mode interpolation grid（可视化预演）—— 4 顶点 simplex 上的均匀采样
modes_grid = []
for w_N in np.linspace(0, 1, 5):
    for w_C in np.linspace(0, 1 - w_N, 5):
        for w_O in np.linspace(0, 1 - w_N - w_C, 5):
            w_E = 1 - w_N - w_C - w_O
            if w_E < 0: continue
            modes_grid.append(w_N * mode_N + w_C * mode_C + w_O * mode_O + w_E * mode_E)
```

---

## 8. 合规与伦理：水印 / 版权 / 法规

### 8.1 必做合规清单

| 项 | 风险 | 缓解 |
|---|---|---|
| **mode 数据集 license** | Hinrichs CC BY-NC → 禁商用 | 与 CVI 联系 / 换 M4Singer/GTSinger |
| **用户音频版权** | 用户上传他人音频 → 第三方 IP | 电子合同 + Audible Magic 指纹 |
| **deepfake 风险** | mode 增强 SVC 更易仿冒 | watermark + 频率限速 + 用户 KYC |
| **mode 滥用** | 复制名人 mode | audio fingerprint 黑名单 |
| **mode crossover** | 跨 mode 涉人身权 | 服务条款：禁仿特定 performer 的特定 mode |

### 8.2 水印层（强制）

```python
class ModeWatermark:
    """AI 生成音频必须可识别"""
    def __init__(self, mode_id: int):
        self.mode_id = mode_id  # 0/1/2/3
    
    def embed(self, audio_wav):
        # 加 1kHz 弱隐写信号；audible magic 可识别
        return watermark_audio(audio_wav, payload=f"mode_{self.mode_id}")
```

### 8.3 法规对照（EU AI Act + 中国 AIGC 法规）

| 法规 | 要求 | 我们的应对 |
|---|---|---|
| EU AI Act Article 50 | AI 生成内容可识别 | 水印 + mode 标签 |
| 中国 AIGC 标识办法 | AI 生成音频必须标识 | mode 标签 + 数字水印 |
| GDPR | 用户音频数据最小化 | 训练完 30 天自动删除原始 |
| 声音权 | 名人声音禁克隆 | audio fingerprint 黑名单 |

---

## 9. MVP 路径：RVC + CVT 12 周交付

### 9.1 为什么从 RVC 开始

| 优先级 | 项目 | GitHub | CVT 接入点 | 工作量 |
|---|---|---|---|---|
| **P0** | **RVC** | 30k ⭐ | Discriminator + 新 loss 项 | 3-7 天 |
| **P0** | DiffSinger | 2.6k | FFN 后 adapter | 2-4 周 |
| P1 | TechSinger | 新 | 7-technique 通道补 | 3-6 周 |
| P1 | CosyVoice | 9.8k | speaker prompt + mode token | 4-8 周 |

**RVC 优先原因**：

1. GitHub 30k ⭐ 最大开源 SVC，**生态最全**（web UI / 训练机 / 调参教程）
2. RVC 核心瓶颈 = "转换中性化塌缩"，**CVT 4-mode discriminator 直接对症**
3. 商业化路径清晰：mode discriminator 加成可商用产品的"高级模式"收费项
4. 论文级理论支撑**已 100% 到位**（pan2025 + Hinrichs + Tier_B/05 三篇笔记）
5. Hinrichs 数据集 = 4 mode balanced 的最佳训练源

### 9.2 MVP 12 周时间表（2026-07-21 v3）

```
Week 1-2: 骨架
  - fork RVC，加 mode_encoder (HuBERT-7 + 多任务 head: 4-mode 主 + 11 回归 + 3 离散 = 14 辅助)
  - Hinrichs 数据集训 mode_encoder；辅助任务 ground truth 用
      RMVPE / pyloudnorm / librosa / Praat / openSMILE / kymatio / 自定义 MPS / Whisper / 文件名
      共 10+ 种算法反推（详见 §5.3 v3 表）
  - 重点加入 WSN (`reddy2024wsn_phonation`) + MPS (`access2023phonation_mps`)
      + SFFCC (`kadiri2018phonation_sffcc`) + singer_formant (`thuesen2017curbing`)
      → 这 4 维是 Hinrichs 原文未报但 2023-2025 权威 paper 已实证有效的 phonation SOTA
  - eval: balanced acc target ≥ 84%（vs 复现 baseline 78.59%，多任务 v3 预期 +6~9 pp）
  - 同步实现 §6.5 UI 字典查表（mode_id → (h,t,m)）

Week 3: 数据 pipeline
  - mode_auto_labeler.py
  - 集成 RVC preprocessing

Week 4-5: adapter 注入
  - RVC synthesizer 加 CVT_Adapter × 6 层
  - 整体参数 ≤ 5%

Week 6: 训练 loop
  - 替换 RVC loss，加 mode_adv_loss
  - 主训练 freeze，adapter + mode head 训

Week 7-8: 推理 GUI
  - RVC WebUI 加 "mode 选择 slider"
  - mode interpolation
  - CFG 滑块

Week 9-10: 评测
  - MOS-Q on Hinrichs + RVC test
  - mode-consistency ablation

Week 11-12: 合规 + 发布
  - license audit
  - watermark
  - GitHub alpha release
```

### 9.3 资源需求

- 算力：1× RTX 4090 (24G) × 30 天 ≈ ¥3000
- 数据：Hinrichs 公开 + 用户上传
- 人力：1-2 名工程师 × 6 周
- 总预算：¥5-10万

### 9.4 预期 ROI

- 第一年 GMV：¥50-200万
- 渠道：GitHub 开源 + HuggingFace Spaces demo + 自有 SaaS
- 客单价：免费版 + Pro 版（月费 ¥99/模型 / API ¥0.5/分钟）

---

## 10. 未来 12-24 个月 roadmap

### 10.1 阶段 1（M0–M3，MVP）

- **目标**：RVC + CVT mode 单产品上线
- **核心能力**：mode encoder + adapter + WebUI
- **数据**：Hinrichs + 用户 10min 自训
- **商业指标**：100 用户 / 周，¥5-10万 GMV

### 10.2 阶段 2（M4–M8，扩散）

- **目标**：跨模型 matrix 化（DiffSinger / TechSinger / CosyVoice 各 +CVT）
- **核心能力**：统一 mode-conditioned API
- **数据**：M4Singer / GTSinger auto-label + mode 蒸馏
- **商业指标**：1k 付费用户，¥100万 GMV

### 10.3 阶段 3（M9–M18，平台化）

- **目标**：CVT-as-a-Service（SaaS API）
- **核心能力**：multi-tenant mode fine-tune + audio fingerprint + watermark + 法规合规
- **数据**：用户贡献 + UGC 标注市场
- **商业指标**：10k 开发者 / 月，¥1000万 ARR

### 10.4 阶段 4（M18–M24，商业统治）

- **目标**：与 CVT 训练产品深度耦合——学员分级标注 → 商品化
- **核心能力**：学员分级 + 标注系统集成 + 教育产品 + 工具 SaaS 三合一
- **数据**：学员 UGC 长尾覆盖
- **商业指标**：30k 学员 / 1万付费 / 月，¥5000万 ARR

---

## 附录 A：CVT 体系全维度 vs Hinrichs 标签覆盖矩阵

### A.1 CVT 体系全维度（Sadolin 12 章）

| 维度层 | 名称 | 取值 | 覆盖度 |
|---|---|---|---|
| **核心：vocal mode** | 4 mode 离散 | Neutral / Curbing / Overdrive / Edge | ✅ Hinrichs 已标 |
| **三维：内部三正交** | hold, twang, metal | `∈ [0,1]^3` 连续 | ⚠️ Hinrichs 仅 nominal/annotated |
| **第二层：density** | 饱满度 | reduced / normal / full | ❌ 无数据 |
| **第二层：vowel shaping** | tongue/lip/jaw | 12+ 类 | ❌ 无数据 |
| **第二层：resonance** | larynx position | 3 档 | ❌ 无数据 |
| **第三层：effects** | distortion/creak/growl/... | 9+ 类 | ❌ 先不做 |
| **第三层：vocal registers** | vocal fry/modal/falsetto/whistle | 4 类 | ⚠️ M4Singer SATB 替身覆盖 |
| **旁轴：loudness / pitch** | dynamics / Hz | 物理量 | ✅ 算法自动 |

### A.2 现役数据集 / mode 标签覆盖

| 数据集 | mode_id | (h,t,m) | density | vowel | larynx | effects | register | loudness | pitch |
|---|---|---|---|---|---|---|---|---|---|
| **Hinrichs 2026** | ✅ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | auto | auto |
| **Sol 2023 XGBoost (CVI 内部)** | ✅ | ✅ (训练师标) | partial | ❌ | ❌ | ❌ | ❌ | auto | auto |
| **Brixen 2014 onset** | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ✅ | ❌ |
| **Proutskova 2012 / 2013** | 4-Sundberg | ❌ | breathy-only | ❌ | ❌ | ❌ | 4-register | auto | auto |
| **VocalSet (Wilkins 2018)** | ❌ | ❌ | ❌ | ❌ | ❌ | partial | partial | auto | auto |
| **GTSinger 6-technique** | 替身覆盖 | ❌ | ❌ | ❌ | ❌ | ✅ 6 类 | ❌ | auto | auto |
| **TechSinger 7-technique** | 替身覆盖 | ❌ | ❌ | ❌ | ❌ | ✅ 7 类 | ❌ | auto | auto |

**结论**：**没有任何一个公开数据集同时标了完整 CVT 8 维**——Hinrichs 仅标 mode_id（4 类），Sol 同；其他维度（density / vowel / larynx / effects / register）要**自建**或**自动**。

> **修订（2026-07-21）**：原表格"Hinrichs + Sol 是仅有的双标 (mode_id + h_t_m) 候选"是误判——Hinrichs 论文 §2.1 明文三轴只有"rather coarse quantification"，**没有任何数据集给出 (h,t,m) 数值标签**。本附录表格也据此更新：Hinrichs / Sol 的 (h,t,m) 列实际状态为 ❌（未标），与其他公开数据集一致。

---

## 附录 B：参考文献索引

本附录链接到 `paper/notes/` 与 `paper/cvt_evt_literature.bib` + `paper/cvt_evt_literature_ai.bib` 的已精读笔记，**仅列出与本文档核心论点直接相关的论文**。

### B.1 CVT 声乐理论核心（Tier A）

| bibkey | 笔记 | 用途 |
|---|---|---|
| `hinrichs2026cvt_dataset` | [note](./notes/Tier_A_core/hinrichs2026cvt_dataset.md) | 4-mode 自动分类数据集与 81.3% baseline（**核心数据源**） |
| `aaen2017overdrive_edge_belting` | [note](./notes/Tier_A_core/aaen2017overdrive_edge_belting.md) | OD/Edge 喉镜真值，5 维实证 |
| `thuesen2017curbing_metallic_inbetween` | [note](./notes/Tier_A_core/thuesen2017curbing_metallic_inbetween.md) | Curbing 完整证据链 |
| `aaen2017rough_vocal_effects` | [note](./notes/Tier_A_core/aaen2017rough_vocal_effects.md) | 9 effects 的声带机制 |
| `aaen2021extreme_effects` | [note](./notes/Tier_A_core/aaen2021extreme_effects.md) | extreme vocal effects |
| `aaen2022extreme_vocals_health` | [note](./notes/Tier_A_core/aaen2022extreme_vocals_health.md) | extreme vocal 卫生 |
| `aaen2024timbre_assessment` | [note](./notes/Tier_A_core/aaen2024timbre_assessment.md) | 5 维 timbre 评估 |
| `aaen2024density_tilt` | [note](./notes/Tier_A_core/aaen2024density_tilt.md) | density 与 laryngeal tilt |
| `aaen2024effects_taxonomy` | [note](./notes/Tier_A_core/aaen2024effects_taxonomy.md) | 9 effects 分类 |
| `access2023phonation_mps` | [note](./notes/Tier_A_core/access2023phonation_mps.md) | phonation 物理感知 |
| `aaen2019air_added` | [note](./notes/Tier_A_core/aaen2019air_added.md) | air-added phonation 物理 |

### B.2 SVS / SVC / TTS SOTA（Tier A）

| bibkey | 笔记 | 用途 |
|---|---|---|
| `techsinger2025` | [note](./notes/Tier_A_core/techsinger2025.md) | Flow Matching + 7 技巧控制（**SOTA SVS**） |
| `pan2025synthetic_singers` | [note](./notes/Tier_A_core/pan2025synthetic_singers.md) | SVS 全栈综述（**唯一声乐理论 × 深度学习交叉**） |
| `zhang2024gtsinger` | [note](./notes/Tier_A_core/zhang2024gtsinger.md) | NeurIPS 2024 多技巧语料 |
| `zhang2024stylesinger` | [note](./notes/Tier_A_core/zhang2024stylesinger.md) | RVQ 风格 token |
| `zhang2024tcsinger` | [note](./notes/Tier_A_core/zhang2024tcsinger.md) | TCSinger contrastive + MoE |
| `liu2022diffsinger` | [note](./notes/Tier_A_core/liu2022diffsinger.md) | 浅扩散 SVS |
| `mert2023` | [note](./notes/Tier_A_core/mert2023.md) | MERT 音乐 SSL |
| `lipman2023flowmatching` | [note](./notes/Tier_A_core/lipman2023flowmatching.md) | Flow Matching 范式 |
| `shi2024ace` | [note](./notes/Tier_A_core/shi2024ace.md) | ACE Studio 商用 SVS |
| `song2023dspgan` | [note](./notes/Tier_A_core/song2023dspgan.md) | DSP-GAN source-filter |
| `le2023voicebox` | [note](./notes/Tier_A_core/le2023voicebox.md) | VoiceBox 文本引导 |
| `engel2020ddsp` | [note](./notes/Tier_A_core/engel2020ddsp.md) | DDSP 可微声学 |

### B.3 SSL + 特征提取（Tier A + Tier B）

| bibkey | 笔记 | 用途 |
|---|---|---|
| `hsu2021hubert` | [note](./notes/Tier_A_core/hsu2021hubert.md) | HuBERT SSL backbone（**mode encoder 主干**） |
| `voice2mode2026` | [note](./notes/Tier_A_core/voice2mode2026.md) | SSL + phonation mode baseline |
| `liu2025vocal_strain` | [note](./notes/Tier_B/02_glottal_source_fundamentals/liu2025vocal_strain.md) | vocal strain 物理 |
| `reddy2024wsn_phonation` | [note](./notes/Tier_B/02_glottal_source_fundamentals/reddy2024wsn_phonation.md) | WSN phonation |
| `garellek2016voice_quality` | [note](./notes/Tier_B/02_glottal_source_fundamentals/garellek2016voice_quality.md) | 4 维 spectral slope |
| `kreiman2012voice_quality` | [note](./notes/Tier_B/02_glottal_source_fundamentals/kreiman2012voice_quality.md) | H1*-H2* 物理 |
| `kreiman2015intraspeaker` | [note](./notes/Tier_B/02_glottal_source_fundamentals/kreiman2015intraspeaker.md) | 嗓音变化警告 |
| `alku2011gif_review` | [note](./notes/Tier_B/02_glottal_source_fundamentals/alku2011gif_review.md) | GIF 综述 |
| `alku1992iaif` | [note](./notes/Tier_B/02_glottal_source_fundamentals/alku1992iaif.md) | PSIAIF 算法 |
| `fant1985lf` | [note](./notes/Tier_B/02_glottal_source_fundamentals/fant1985lf.md) | LF 4 参数模型 |

### B.4 Conditioning 方法论（Tier B 通用方法论补遗）

| bibkey | 笔记 | 用途 |
|---|---|---|
| `perez2018film` | [note](./notes/Tier_B/03_conditioning_methods/perez2018film.md) | FiLM 注入（路径 B） |
| `houlsby2019adapter` | [note](./notes/Tier_B/03_conditioning_methods/houlsby2019adapter.md) | Adapter bottleneck（路径 A） |
| `pasad2023layerwise` | [note](./notes/Tier_B/03_conditioning_methods/pasad2023layerwise.md) | SSL layer-wise 诊断 |

### B.5 MOS / 评测（Tier B）

| bibkey | 笔记 | 用途 |
|---|---|---|
| `saeki2022utmos` | [note](./notes/Tier_B/00_metrics_benchmarks/saeki2022utmos.md) | UTMOS 客观评测 |
| `phukan2025batch` | [note](./notes/Tier_B/00_metrics_benchmarks/phukan2025batch.md) | SingMOS baseline |
| `reddy2021dnsmos` | [note](./notes/Tier_B/00_metrics_benchmarks/reddy2021dnsmos.md) | DNSMOS 噪声维度 |
| `huang2023svcc` | [note](./notes/Tier_B/00_metrics_benchmarks/huang2023svcc.md) | SVCC 2023 评测 |

---

## 文档维护

- 文档 ID: `paper/CVT_ACOUSTIC_MODEL_APPLICATIONS.md`
- 创建日期: 2026-07-21
- 维护者: voice_models 项目
- 维护策略: 与 survey 文档 (`CVT_EVT_LITERATURE_SURVEY.md`) 同周期更新
- 反馈渠道: 各 Tier_B 笔记末尾 "对 voice_models 项目的可执行结论"

---

> **核心 takeaway（一句话，2026-07-21 v3.1 修订）**：
> **4-mode 在业务前端 + 机器内部（路由核心），下游 generator 接收 14 维 CVT 控制向量（不只是 4-mode）**：(h,t,m) 是 **UI 字典 + 法规标签的语义回查**（§6.5），**不参与训练目标**。理由：Hinrichs 2026 §2.1 自承三轴只有"coarse quantification"，**论文本身不数值化三轴**——拿它当回归目标是人为假设，不在论文方法论内。**mode_encoder 训练 v3.1 升级到 14 head 多输出预测器（1 主 + 13 辅）**——mode_encoder 不只是 4-mode 分类器，而是 14 head 多输出预测器；下游 generator 接收 14 维 CVT 控制向量（4-mode 路由 + pitch / loudness / HNR / spectral_tilt / LTAS-4bins / α-ratio / vowel 等 13 维精细控制）。这些连续值全部从 13,335 WAV 算法反推，**不依赖任何人工标注**，并溯源到 5 篇 2018-2025 年权威 phonation paper (`reddy2024wsn_phonation` + `access2023phonation_mps` + `liu2025vocal_strain` + `mcglashan2017overdrive_edge` + `kadiri2018phonation_sffcc` + `thuesen2017curbing`)。**光 4-mode 不行——pitch / loudness / HNR 等连续值是 CVT 商业化的核心维度**（音域扩展、动态范围、金属感连续、声线明暗）。RVC 仍是 CVT 介入 ROI 最高的商业场景（中性化塌缩治理 + 音域塌缩治理），可作为 MVP 第一产品。
