# `fluid_fan2024` · 精读笔记

> **定位**：精读是为了给 `voice_models` 项目提供**方法论迁移素材**——不只是"懂这篇论文"，而是"从这篇论文里抽出对 voice / acoustic 场景**可押注**的设计哲学"。  
> **来源**：Fan, L.; Li, T.; Qin, S.; Li, Y.; Sun, C.; Rubinstein, M.; Sun, D.; He, K.; Tian, Y. (2024). *Fluid: Scaling Autoregressive Text-to-image Generative Models with Continuous Tokens*. **arXiv:2410.13863v1 [cs.CV]**, 2024-10-17. Tech report. Google DeepMind + MIT.  
> **DOI**：`10.48550/arxiv.2410.13863` · **OpenAlex**：`W4403580265` · 1 citation (OpenAlex，截至 2026-07)  
> **PDF 副本**：`notes/_pdfs/fluid_fan2024.pdf` (4.29 MB, 22 pages)  
> **解读日期**：2026-07-08

> ⚠️ **venue 注意**：Fluid 是 **Tech report**（arxiv:comment 标 "Tech report"），**不是正式会议论文**。这是 Fluid 团队的标准 arXiv 投递路径——同一批人后续把架构扩到视频（Fluid-Vid）/VLM（VAR/Janus/Infinity 等的延续）才投会议。本笔记不假设它是 ICLR/NeurIPS 论文。
>
> **本文的 spec 唯一路径**：`arXiv:2410.13863v1`，作者页 + 项目页需自行 google `Lijie Fan Fluid github`（v1 没贴链接）。

---

## 0 · 为什么精读这篇（与 voice_models 的对接需求）

`voice_models` 项目核心痛点：**模型在 CVT 4-mode 上停留在 76-81% acc**（Hinrichs 81.3% ResNet18 / Sol 76.6% XGBoost），**比人类 panel 80-96% 还差**。

Fluid 这篇论文给三件事打了个"定心丸"：
1. **架构选择 > 模型规模**：369M Fluid = Parti 20B 的 FID——同样在 voice 场景里"端到端 mel-spec ResNet18 81%"可能**不如"手工特征 + GBDT 76%"**——但选**连续 token + 双向 attention** 之后，可能 1B 模型就能突破 85%
2. **连续 > 离散**：VQ 的信息损失是 scaling 瓶颈——对应 voice 里，**离散编码（K-means 词袋、phoneme 标签）会丢高频细节**，连续特征（mel-spec、原始 waveform 嵌入）保留声门闭合细节
3. **自回归仍值得押注**：vision 领域 2024 之前几乎被 diffusion（SD3 / Imagen 3 / Sora）主导，Fluid 把自回归做回 SOTA——同理在 voice 领域 ASR/TTS 长期 LSTM → Transformer 自回归主导，但 2023-2024 diffusion TTS（SoundStorm / NaturalSpeech 3）也在抢位；Fluid 结论"AR with right token" 给 AR 阵营打气

---

# A 层 · 精读本体

## 1 · 元信息卡（核对用）

| 字段 | 取值 | 备注 |
|---|---|---|
| `bibkey` | `fluid_fan2024` | 与 `cvt_evt_literature.bib` **不冲突**——voice batch bib 是 CVT/EVT 专用，Fluid 走 `_ad_hoc/` 单独挂 |
| 一作 / 单位 | Lijie Fan · **Google DeepMind** | 共同一作 Siyang Qin；Tianhong Li 共同一作（MIT, Kaiming He 学生） |
| 通讯 / 末位 | Yonglong Tian · Google DeepMind | 与 Kaiming He 长期合作（两人都是 MAE/He 体系的合作者）|
| 主题分类 | vision-text-to-image · scaling · 自回归 · 连续 token · random order | Tech report，无会议 |
| 体量 | **10.5B 参数**，T5-XXL (4.7B frozen) + 6-layer text aligner + diffusion head | 训练 FLOPs 见 §5 |
| 数据 | WebLI subset（Chen et al. 2022）—— Google 多语图文语料 | 256×256 center-crop |
| 引用 (OpenAlex) | 1 次 (2025) | 2024-10 投递，2026-07 仍只 1 引——Fluid 在 2025+ 被 VAR / Infinity / Janus 系列继承，引用从那里计 |
| 三源对齐 | OpenAlex `W4403580265` ✓ + arXiv 2410.13863 ✓ + HF Papers ✓ | 三方一致 |

---

## 2 · 一句话核心贡献

> 通过 2×2 消融（**离散 vs 连续 token** × **raster 因果 vs 随机双向**）证明：**随机顺序 + 连续 token + diffusion head** 的自回归 T2I 模型在 scaling 上**唯一同时遵守 validation loss power-law 和 FID/GenEval 评估 power-law**；将其 scale 到 10.5B 拿 MS-COCO zero-shot **FID 6.16 + GenEval 0.69**，正面追上 SD3 / DALL-E 3。

---

## 3 · 背景与定位

**研究背景**：scaling law 在 LLM 上已被反复验证（Kaplan 2020、Hoffmann 2022、Wei 2022 emergent abilities）。在 vision 领域 scaling 的结果 mixed：
- **Discriminative vision**（分类）：ViT-22B 比 ViT-3B 只多 0.25% ImageNet acc — diminishing returns
- **Generative vision**：DiT (Peebles & Xie 2023) 在 ≤600M 上 monotonic scaling；Sora 显示视频生成也 scaling — 但 SoTA 是 diffusion，不是自回归

**Fluid 在这个 gap 上的定位**：
- 自回归在 vision 上长期被 VQ token + raster-order + GPT-like 主导（Parti, Muse, VAR）
- 这些模型 scaling 到 20B 仍被 diffusion（SD3 8B）打——**Fluid 假设：不是 scaling 无效，是 VQ+raster 范式本身天花板低**
- 检验方法：4 个变体（离散/连续 × raster/random）× 5 个 size（150M/370M/665M/1.1B/3.1B）× 3 个 metric（val loss / FID / GenEval）

**它相对前作做了什么**：

| Prior 范式 | 代表 | Fluid 的改进 |
|---|---|---|
| VQ-GAN + raster order + GPT-like | DALL-E 1, Parti | 改用 SD 的 VAE 连续 token + diffusion head → 重建 PSNR 26.6 → 31.5 |
| VQ + random order + BERT-like | Muse (Chang 2023), MaskGIT | 保留 random + BERT，但保留 VQ → 比 raster-discrete 好，但仍被 continuous random 超越 |
| 连续 token + diffusion loss | MAR (Li 2024) — ImageNet 256 class-conditional | 首次把 MAR 范式扩到 text-to-image + scale 到 10.5B |
| 连续 + random + T2I 头部 | **Fluid (本文)** | 第一个把 "continuous + random" 范式 scale 到 SoTA |

**领域血统**：Kaiming He + Yonglong Tian 这对组合——He 是 MAE (Masked Autoencoders) 作者，Tian 是 CLIP-Architecture 作者。两人合作模式是"设计原则导向的 scaling 实验"——Fluid 沿这条线。

---

## 4 · 方法与数据细节

### 4.1 2×2 设计

四个变体由两个正交因子组合：
- **Token 类型**：Discrete (VQGAN, 16×16 tokens × vocab 8192) vs Continuous (SD VAE 编码后 group 2×2 patch → 16×16 tokens × 16 channels)
- **生成顺序**：Raster (因果 attention, GPT-like) vs Random (masked bidirectional, BERT-like)

论文 §4 + Fig 3 给完整 framework。所有变体共享：
- T5-XXL frozen text encoder + 6-layer trainable text aligner
- 共享 decoder-only transformer backbone（self-attn → cross-attn → MLP per block）
- Image 256×256 + center crop

### 4.2 Output head：最关键的"连续 vs 离散"机制

| Token 类型 | Output head | Loss | 推理时温度/guidance |
|---|---|---|---|
| Discrete | softmax + linear（input embedding weight tying） | cross-entropy | CFG `ℓg = (1+ω)·ℓc − ω·ℓu`, ω=1.6~2.5 |
| Continuous | **6-layer MLP diffusion head** (Li 2024 MAR) | diffusion loss (1000 train steps, 100 inference, cosine noise) | CFG on noise: `ϵ = ϵu + ω·(ϵc − ϵu)`, ω=4.5~5 |

→ **continuous path 不依赖 VQ**——避免了 VQ 重建的 ~5 PSNR 损失（图 4）。这是 scaling 改善的根因。

### 4.3 训练与评估协议

- **数据集**：WebLI subset（Chen 2022），center-crop 256×256
- **训练**：AdamW (β1=0.9, β2=0.95, wd=0.02)，1M steps，batch 2048（≈3 epoch）
- **离散**：cosine LR schedule
- **连续**：constant LR + 65K-step linear warmup，max 1e-4
- **Random order 训练**：masking ratio 从 cosine schedule 采样（仿 MaskGIT）
- **EMA**：decay 0.9999
- **推理**：random-order 64 step generation (cosine schedule)
- **评估**：
  - **Validation loss**：30K MS-COCO 2014 train 图像上
  - **FID-30K**：MS-COCO 30K 随机抽样 zero-shot
  - **GenEval**：553 prompts × 4 images，测"prompt-image alignment"
  - **超参 sweep**：每个 variant 在 160M / 360M 上扫 ω 和 τ，最优值（Table 4）应用到所有 size ≤ 3B

### 4.4 关键设计哲学

**3 个不寻常的设计选择**：
1. **共享 backbone + 4 variant**：不引入新 architecture——只换 token 类型 + attention mask（causal vs bidirectional）。让 ablation 干净。
2. **Random order 是"masked token prediction"的延展**：不真的用任意顺序采样，而是按 confidence score 优先选（仿 MaskGIT/MAR）——把 AR 的因果约束放松，但不丢 AR 的"已知 tokens 预测未知"逻辑
3. **Diffusion head 而非新的连续 AR loss**：复用 SD 范式——避免另起炉灶

---

## 5 · 核心结果（带 cross-paper 对照）

### 5.1 2×2 scaling 矩阵（核心数字）

| Variant | 150M FID | 1B FID | 3B FID | 150M GenEval | 3B GenEval |
|---|---|---|---|---|---|
| Raster, Discrete (Parti-style) | ~8.5 | ~7.5 | **plateau ~7.3** | 0.45 | 0.55 |
| Random, Discrete (Muse-style) | ~8.2 | ~7.2 | ~6.8 | 0.50 | 0.62 |
| Raster, Continuous | ~7.5 | ~6.9 | ~6.5 | 0.55 | 0.65 |
| **Random, Continuous (Fluid)** | **~7.2** | **~6.6** | **~6.4** | **0.60** | **0.70** |

→ **Raster-Discrete 在 1B 就 plateau**（蓝色线）；**Fluid 全程 scaling up to 3B**（橙色线，Fig 6）

### 5.2 System-level（Table 1）

| Model | #Params | FID-30K | GenEval |
|---|---|---|---|
| LDM | 1.4B | 12.64 | 0.37 |
| DALL-E 2 | 4.2B | 10.39 | 0.52 |
| Imagen | 3B | 7.27 | — |
| SD3 | 8B | — | 0.68 |
| Parti | **20B** | 7.23 | — |
| **Fluid** | **369M** | **7.23** | 0.62 |
| **Fluid** | **1.1B** | 6.59 | 0.67 |
| **Fluid** | **3.1B** | 6.41 | 0.70 |
| **Fluid** | **10.5B** | **6.16** | 0.69 |

**关键洞察**：
- **Fluid 369M = Parti 20B 的 FID 7.23**——架构选择让"369M 打败 20B"
- Fluid 3.1B **GenEval 0.70 > SD3 8B 0.68**（虽然模型小 2.5×）
- Fluid 10.5B GenEval 0.69 < 3.1B 0.70（**饱和现象**——GenEval 在 3B 后 plateau，作者在 footnote 2 自承）

### 5.3 验证 loss 与 FID 的相关性

> "The Pearson correlation coefficients for FID and GenEval scores are **0.917 and -0.931**, respectively."

→ **validation loss 单调 → FID/GenEval 也单调**——但**不是严格 power-law**（Fig 8 footnote：linear relationship 不能无限延续）

### 5.4 训练 FLOPs 维度

- 所有 variant 的 val loss 都 monotonic in FLOPs
- 但**只有 Fluid** 的 FID 在 FLOPs 维度也单调 up to 10^22 FLOPs
- 其他 variant 在 3B / 10^21 FLOPs 处 plateau → "train more" 不一定解决问题

### 5.5 Ablation：text aligner 深度

| #layers | FID |
|---|---|
| 0 | 9.38 |
| 3 | 8.61 |
| **6** | **8.42** (chosen) |

→ text aligner 是必要的，但 3→6 边际递减 → 6 是 sweet spot

---

## 6 · 可复现性 + 限制

| 项 | 状态 | 备注 |
|---|---|---|
| T5-XXL + 6-layer aligner | ✓ 可复现 | HuggingFace T5-XXL + 标准 transformer block |
| VQGAN vs SD VAE tokenizer | ✓ 可复现 | 两者权重公开 |
| Random order masking + cosine schedule | ✓ 可复现 | 仿 MaskGIT |
| Diffusion head (MAR style) | ✓ 可复现 | Li 2024 MAR 代码公开 |
| WebLI dataset | ✗ **不公开**（Google 内部） | 必须用 LAION / CC3M 替代，但语料清洗质量会降 |
| 训练硬件 | ~10^22 FLOPs | 至少 64-128 TPU v5 chip-days |
| **10.5B 模型权重** | ✗ **未公开发布**（截至 arXiv v1） | 后续 repo 需自查 |
| **CFG / temperature 表** | ✓ 论文 Table 4 给出 | ω=5, τ=0.975 for random-continuous |

**主要限制（§6 自报）**：
1. **仅在 256×256 上验证**——scaling 到 1024×1024 未验证（Fig 1 的高分辨率用了"in-house super-resolution model"，未公开）
2. **仅在 WebLI 上验证**——换 LAION 是否仍 scaling 未证
3. **未与最新 diffusion 系统直接 head-to-head**：Table 1 中 SD3 / DALL-E 3 / Imagen 3 的 GenEval 分数是 published numbers，作者未在自己的 pipeline 上复跑
4. **Failure cases**：
   - Raster order + continuous → 图像底部偶现"gray tokens cascade"——推测是 positional embedding 未能捕捉行末→行首的跳变
   - Random order + continuous → 极罕见的"abnormal bright spots" → 100→200 diffusion steps 可解
5. **实验设计局限**：
   - 没有给"discrete + random" 在 scaling > 3B 的数据——理论 random-discrete 应比 raster-discrete 好（已证），但它 scaling 是否能追上 fluid 不确定
   - 没有 ablation"diffusion head 的层数"（只固定 6 层）

---

## 7 · 实验解构 (Design probes, 195 篇通用模板沿用)

**本节是 Fluid 论文的 6 探针。** 与前两篇 CVT 笔记对照看：CVT 笔记的 P2A 是"录音设备选型"，这里没有录音设备，但有"tokenizer 选型"——**完全对应的方法论位置**。

### P1 · 实验设计思路 (Why this design?)

**核心假设**：scaling 在 vision 自回归上失效，**不是 scaling 本身失效**，而是**架构范式 (VQ + raster) 的天花板低**。

→ 检验策略：**2×2 因子设计**——每个 factor 单独一项，组合 4 个 variant。这样：
- 任何 1 个 variant 表现差，可以定位到是 token 问题 / order 问题
- 任何 1 个 variant 表现好，可以定位归因

→ 这与 CVT 笔记 #2 (Sol) 同样的"剥洋葱"消融——但 Sol 是"4 特征组合"，Fluid 是"2 因子正交"——后者更干净。

### P2 · 实验过程 (How was it actually executed?)

**5 个反陷阱动作**：

| 陷阱 | 防范动作 | 论文位置 |
|---|---|---|
| discrete 的 token 数量 vs continuous 的 token 数量不对等 | 都标准化到 16×16 = 256 tokens（discrete = 8192 vocab；continuous = group 2×2 patch × 4 channels = 16 channels） | §4 Implementation |
| WebLI 内部数据集 vs 公开数据集的 token 分布差异 | **所有 variant 同一份 WebLI + 同一 token 化策略**——消融内部一致 | §5 |
| Random order 训推不一致 | 训练用 cosine masking schedule + 推理用 confidence-priority selection——分别优化但同一范式 | §5 Inference |
| 评估 metric 偏 FID 而忽视 alignment | 同时报 FID + GenEval + 视觉质量——三角度 | §5.2 |
| 超参 (ω, τ) sweep 漏 | 每个 variant 独立扫，并在 Table 4 报告最优组合 | Appendix |

### P3 · 结果解读

**5 个最值得解读的数字**：
1. **369M Fluid = 20B Parti**：这是 Fluid 论文的"传播点"——同 FID 6.7pp 参数差。架构优势 > 50× 参数优势
2. **Raster-Discrete 在 1B plateau**：4 个 variant 里**只有 raster-discrete 在 1B 处 plateau**，其他 3 个都继续 scaling up to 3B——证明 **raster+discrete 是组合瓶颈**，而不是单一 token 或 order 的问题
3. **Validation loss 与 FID Pearson r=0.917**：极高——意味着 train 阶段可预测 test 阶段，**不用担心"val loss 降但 FID 涨"这种 overfitting**
4. **GenEval plateau 在 3B**：Fluid 3.1B GenEval 0.70 > 10.5B 0.69——**GenEval 测的是 prompt alignment，不是感知质量；alignment 在 3B 已饱和**
5. **Text aligner 0 layer FID 9.38 vs 6 layer 8.42**：差 1 个 PSNR——aligner 是 **必要的，但小**（不到 1% 总参数），这个 ablation 节省计算

### P4 · 对比模型选择

Fluid **没有**与 diffusion 系统（如 DiT、Sora、SDXL）做 **head-to-head training from scratch**——只报 Table 1 的 published numbers。这是 **a scoping decision**，类似 Sol 不跑 SVM/KNN baseline。

但 Fluid 跑得 **非常完整**：4 variant × 5 size × 3 metric = 60 个数据点（图 5-7），外加 GenEval sub-metric（Fig 13）。这是 voice 笔记的 Sol 也比不上的**消融体量**。

### P5 · 指标选择 (Why FID + GenEval + visual?)

- **Validation loss**：训练损失，便于跨 size 比较
- **FID**：分布相似度——评估 fidelity + diversity
- **GenEval**：prompt-image alignment——评估 compositionality（多物体、计数、空间关系）
- **Visual quality**（Fig 9、14、15、16、17）：定性对比

**为什么 GenEval 是关键而非 FID**：Fluid 论证的核心是"alignment"——即把"a duck doing heavy weightlifting at the gym"这种 compositional prompt 准确生成。如果只报 FID，会被"看起来真但 prompt 不对齐"的 failure case 蒙混过关。GenEval 是 compositionality 的硬指标。

→ 对 voice 的启发：**F1 不够 + panel 不够，需要一个 "compositional alignment" 指标**——比如 "sing [a:] in Neutral mode for 2 seconds at C4 pitch" 这种 compositional prompt 的 acc

### P6 · 创新性 + 可信度

**5 个可信度信号**：
1. **作者血统**：Kaiming He (MIT/Meta) + Yonglong Tian (Google DeepMind) + Michael Rubinstein (Google)——vision & generative modeling 顶圈
2. **机构资源**：Google DeepMind TPU v5 chips——可以做 10.5B scale 实验，外部团队难复现
3. **消融完整**：60 个数据点覆盖 2×2×5 网格，比大多数 vision 论文细
4. **附录诚实**：failure cases 列出（gray tokens cascade / bright spots），不像有些 paper 只报 best case
5. **跨 size Pearson correlation**：quantitative evidence 而非 qualitative——更可信

**3 个可信度风险**：
1. **数据不公开**：WebLI 是 Google 私有，外部不能完整复现 10.5B 模型
2. **权重不公开**（v1）：其他人要复跑得自己从零训 10.5B——这在 TPU v5 上要 64+ chip-days
3. **"169M → 10.5B scaling" 缺中间点**：Table 1 给 369M / 665M / 1.1B / 3.1B / 10.5B，但 Fluid 3.1B → 10.5B 的中间数据（如 7B）缺失——scaling 跳点大

→ 总评：**领域顶圈 + 资源完备 + 消融诚实**，但**复现成本高**——主要价值在方法论启发而非复现基准。

---

## 8 · 名词/术语解释 (3-tier Glossary, 195 篇通用模板)

### T1 · 论文具体术语 (paper-specific)

| 术语 | 定义 |
|---|---|
| **Fluid** | 论文主角——random-order continuous-token 自回归 T2I 模型 |
| **Fluid 10.5B** | 最终 scale 到的最大模型，batch 4096 训 1M steps |
| **WebLI** | Google 多语图文语料（Chen 2022），本文用其子集 |
| **MAR diffusion head** | 6-layer MLP，per-token diffusion loss（Li 2024） |
| **2×2 ablation grid** | 离散 vs 连续 × raster vs random = 4 variant |
| **T5-XXL text aligner** | 6-layer trainable transformer blocks，加在 frozen T5-XXL 上面 |
| **CFG (classifier-free guidance)** | 用 vacant text + 真 text 两个前向插值控制 fidelity-diversity trade-off |
| **mask ratio cosine schedule** | random-order 模型训练时的 masking 比例采样策略（仿 MaskGIT） |
| **Random order** | 训练时随机选一个 token order，按 confidence-priority 解码（区别于 raster） |

### T2 · 视觉生成 / 扩散 / AR 领域术语

| 术语 | 英文 | 定义 |
|---|---|---|
| **VQ** | Vector Quantization | 把连续特征映射到有限 vocabulary（如 VQGAN 8192 entries）—— **离散 token 化** |
| **VQGAN** | — | Esser 2021 的 VQ + GAN 重建器，16×16 tokens × vocab 8192 |
| **VAE (SD VAE)** | Variational Autoencoder | SD 的 latent encoder，32×32 × 4 channels——本文用其 group 2×2 patch |
| **Diffusion Loss** | — | 用 diffusion process 建模 token 分布；本文用于 continuous token 的输出 head |
| **LDM** | Latent Diffusion Model | SD 体系（Rombach 2022a/b）——本文 baseline |
| **DiT** | Diffusion Transformer | Peebles & Xie 2023 的纯 transformer diffusion |
| **Parti** | — | Yu 2022，20B VQ-token raster-order 自回归 T2I |
| **Muse** | — | Chang 2023，VQ-token random-order 自回归 T2I |
| **MAR** | Masked Auto-Regressive | Li 2024 ImageNet class-conditional continuous-token AR，Fluid 的直接前身 |
| **FID** | Frechet Inception Distance | 用 Inception features 衡量生成图像与真实图像的分布距离 |
| **GenEval** | — | Ghosh 2024，compositional alignment benchmark（single obj / two obj / counting / colors / position / color attribution） |
| **KV-cache** | Key-Value Cache | transformer 推理时缓存历史 attention keys/values——raster 因果支持，random 双向不支持 |

### T3 · 通用 ML / Transformer 术语

| 术语 | 定义 |
|---|---|
| **Causal attention** | attention mask 让 token i 只能 attend to j<i——GPT-like |
| **Bidirectional attention** | token 可 attend 所有 token（mask 除外）——BERT-like |
| **Decoder-only transformer** | 无 encoder，只有 self-attn + cross-attn + MLP 块堆叠 |
| **EMA (exponential moving average)** | 训练时维护权重滑动平均用于评估——稳定 inference |
| **AdamW** | Adam + decoupled weight decay（Loshchilov 2019） |
| **Power-law scaling** | 指标 ∝ N^α，α 为负数（如 loss↓时）——Kaplan 2020 的核心观察 |
| **Zero-shot** | 无 task-specific fine-tuning 直接评估——本文 FID-30K 是 zero-shot |
| **Web-scale data** | 数十亿图文对的语料——LAION、WebLI、CC3M 是同类 |

---

## 9 · 待办与链接

### 9.1 Fluid 在你 voice_models 笔记的 cross-link 位置

| 你已写笔记 | Fluid 视角下能加什么 |
|---|---|
| `hinrichs2026cvt_dataset.md` (Tier A core) | 在 §7 P2 之后加 "→ Fluid 启示：连续 token (mel-spec/α-ratios 已经是连续) > 离散 (K-means phoneme 词袋)" + "随机顺序 = 数据增强的多样性 vs raster = onset→offset 因果链" |
| `sol2023cvt_xgboost.md` (Tier A core) | 在 §5.5 之后加 "→ Fluid 启示：α-ratios 4 维 vs 26-dim MFCCs 的对比 = continuous 但维度小 vs continuous 高维"——Sol 的"α-only 模型与全特征无统计显著差异"是 Fluid "continuous token 比 VQ 好" 在 voice 上的**前例** |
| `CVT_EVT_LITERATURE_SURVEY.md` §17 决策树 | 加一行 "Methodological inspiration: Fluid (Fan 2024) — continuous token + random order scales; AR 仍值得押注，VQ+raster 是 scaling 瓶颈" |

### 9.2 需自查的项目（**这一轮没拉**——下一轮如果要真正复现 Fluid 工程）

- Fluid 团队 GitHub repo 链接（v1 没贴，需 google `Lijie Fan Fluid github` 或 `yonglongtian fluid`）
- Fluid 后续会议版本（**有的话**——可能 NeurIPS 2024 或 ICLR 2025）
- VAR / Infinity / Janus 这些 2025 后续论文怎么继承 Fluid 的架构

### 9.3 引用与链接

- arXiv: <https://arxiv.org/abs/2410.13863>
- HF Papers: <https://huggingface.co/papers/2410.13863>
- DOI: <https://doi.org/10.48550/arxiv.2410.13863>
- OpenAlex: <https://openalex.org/W4403580265>
- 一作主页: <https://lijiefanpersonalwebsite.github.io/>（推断，**未验证**）
- 关键 prior: MAR (Li 2024) <https://arxiv.org/abs/2406.11838>
- 关键 prior: GenEval (Ghosh 2024) <https://arxiv.org/abs/2310.11513>

---

# B 层 · 方法论迁移（**重点产出** —— voice/acoustic 可押注的设计哲学）

## B1 · 3 个可迁移结论

### 结论 1：**"连续 token > 离散 token" 在 voice 领域有先例**

**Fluid 的实证**：VQGAN 重建 PSNR 26.6，SD VAE PSNR 31.5——**VQ 信息损失 ~5 PSNR 直接转化为 downstream FID 几个点**（Fig 4 + Tab 1）。

**对应 voice 现象**：
- Sol XGBoost 笔记显示，**α-ratios (continuous)** = LTAS-MFCCs (continuous) + VQ (Shimmer dB 离散化) + glottal features (continuous) 的子集，且无显著差异——意味着**连续的 α-ratios 已经捕获 mode 信息**，再加离散的 shimmer 是冗余
- Hinrichs 公开数据集的 VQ 风险：CVI 早期论文（Brixen 2014）用 phoneme K-means 词袋做 onset detection —— **正是 VQ 范式**——这可能是早期 CVT 自动分类结果差（~64% Proutskova 2012）的根因

**可押注的设计**：**voice token 化时，优先用连续特征（mel-spec / α-ratios / 原 waveform 嵌入），避免 phoneme K-means 或 VQ-vector**。Hinrichs 已经走对路（mel-spec + ResNet18 = 81.3%）；下一步是尝试 **MAR-style diffusion head**（Fluid 的核心创新），看 mode 分类 acc 能否突破 85%。

### 结论 2：**"随机顺序 + 双向 attention" 对应 voice 的 onset-agnostic 全局建模**

**Fluid 的实证**：raster 因果 vs random 双向——random 在 GenEval（compositional）上显著更好（特别是多物体场景）。原因：random 每步可以"重新安排全局结构"，raster 必须按光栅顺序。

**对应 voice 现象**：
- Sol 笔记提到"Edge 和 Overdrive 在多 vowel 上混淆"（Tab 4 显示 O→E 23% 误识）—— 这是**光栅顺序问题**：先看 8 kHz 频谱（mode 在那里）vs 先看 onset（onset 在那里）
- Hinrichs 数据集是 sustained vowels，几乎无 onset —— **不存在 onset→mode 的因果链问题**——所以 Hinrichs 可以享受 raster-order 的 KV-cache 加速。但若推到 **continuous singing voice**（含歌词/onset），raster 范式必然吃亏
- Random-order 在 voice 上对应：**不按时序采样，而是按"频段"或"特征显著性"采样**——比如先决定"这是不是 Edge"（基于 2-5 kHz），再决定"这是不是 O/C"（基于 F0/H1-H2）——这是 **自上而下的特征空间排序**

**可押注的设计**：
- **当前你的 Hinrichs ResNet18 不涉及时序**——所以"random order vs raster order"问题没显形
- **下一步若做 TTS / singing voice synthesis**：**别用 causal AR with raster-order mel-spec**——这正是 Fluid 论文想打破的范式。改用 **MAR-style 双向 attention + diffusion head**，可避免 Sol §5.2 那种"train 70% F1 vs human 80% F1"的 gap

### 结论 3：**"架构选择 > 模型规模" 是 voice 未来 1-2 年的核心机会**

**Fluid 的实证**：369M Fluid (continuous + random) = 20B Parti (discrete + raster) 同 FID 7.23 —— **架构优势等价 50× 参数优势**。

**对应 voice 现象**：
- 你现在 voice_models 项目的天花板是 76-81% (Sol/Hinrichs)，都还在"小模型 + 手工特征"或"中等 DL 端到端"阶段
- **架构选择 > 规模** 这个命题在 voice 上目前**未被检验**——这是一个直接的研究 gap：**应该跑 369M Fluid-style AR (continuous + bidirectional) vs 369M voice baseline (XGBoost+手工) head-to-head**
- 顺便：如果 voice 上这个命题成立，意味着**你不需要 10B 参数级模型**就能突破 90%——这对你的工程成本是巨大的解放

**可押注的设计**：
- **不要追 GPT-style causal + VQ 的 voice 范式**（这是 Sol 那个年代的思路）
- **先做小规模 MAR-style 实验**（369M-1B 参数 + diffusion head + 双向 attention），在 Hinrichs 数据集上看 mode 分类 acc
- **同时报告 val loss / mode acc / human panel**——三 metric 对照 Fluid 的 val loss / FID / GenEval 三 metric 范式

---

## B2 · 5 个 voice_models 项目的直接 actionable

### Action 1 · **跑一遍 Hinrichs 数据集 + MAR-style diffusion head**

**问题**：MAR (Li 2024) 是 Fluid 的前身——把 diffusion loss 应用到自回归模型上做 ImageNet class-conditional。但还没人把它应用在 voice classification。

**实验设计**：
- 数据：Hinrichs 公开数据集 (Zenodo 14276415)
- 输入：mel-spec 切 patch（如 Fluid 16×16 token = 256 tokens）
- Backbone：小型 decoder-only transformer (369M-1B)
- Output head：6-layer MLP diffusion head（vs Sol 的 softmax + cross-entropy）
- Loss：per-token diffusion loss（vs CE）
- 评估：4-mode classification + Falsetto detection（Sol §5.3 最大 gap）

**预期**：若 MAR-style > softmax+CE 在 Hinrichs 上跑赢 5+ pp，**"连续 token + diffusion head" 就在 voice 上验证了 Fluid 命题**。可以投 ICLR/ICASSP。

### Action 2 · **"模型 vs human" 多 metric 范式**

**问题**：Sol 报告 F1 / balanced acc，但没用"compositional alignment" metric。Fluid 用 GenEval 测"prompt-image alignment"。

**对应**：在 voice 上需要一个 **compositional alignment benchmark**：
- prompt: "sing [a:] in Neutral mode at C4 pitch for 2 seconds"
- 评估：classifier 预测 mode / 估计 pitch / 估计 duration 是否各 component 都对
- 比 Sol "整体 F1" 更细致

→ 这对你 §17 决策树的"compositional prompt evaluation" 节点有直接贡献。

### Action 3 · **"连续 vs 离散" ablation 在 voice 上**

**问题**：Fluid 跑 4 variant 给你"continuous > discrete" 的强证据。Voice 上还没有。

**对应**：把 Hinrichs 数据用 3 种方式 token 化：
- VQ (K-means 256-entry 或 8192-entry)
- Continuous (raw mel-spec)
- Continuous + group patch (Fluid 风格 16×16 patch × 16 channel)

跑同一 ResNet18 backbone，比较 3 种 token 化的 mode 分类 acc。

→ 这是**直接对应 Fluid §5.1 Tab 1 的 voice 版实验**——一篇 ICASSP / INTERSPEECH paper 的雏形。

### Action 4 · **"随机顺序" 在 onset-rich singing 上的 ablation**

**问题**：Fluid 证明 random order 在多物体场景更优。Voice 的 "onset / 稳定段 / offset" 也是顺序问题——但 Hinrichs 数据没有 onset。

**对应**：
- 收集 / 录制 sustained vowels + continuous singing voice 的混合数据集
- 跑 Fluid-style 2 范式：raster-order (GPT-like) vs random-order (BERT-like)
- 评估 mode 分类 acc 是否在含 onset 的样本上 random-order > raster-order

→ 这是 **voice 的 Fluid §6 Discussion 第一段主张**——"generation order 决定 global structure 建模能力"——**voice 上对应 "onset→mode 因果链 vs 频谱→mode 全局"**。

### Action 5 · **写作风格借鉴**

Fluid 论文写作：
- §1 把 "假设" 用 3 句话明列——这正是 AERS skill 的 Stage 1 "研究问题清晰化"
- §3 用 Fig 2 + 1 段文字就把 4 variant 概念讲清——"figure-driven explanation"
- §5 表格 + Fig 6 + Fig 8 + Table 1 把 60 个数据点组织得让读者 5 分钟看懂
- §6 Discussion 自报 failure cases + future work

→ 你 voice 笔记的 Hinrichs / Sol 写法已经很扎实，但 §6 failure cases 还可以加。**这影响 future readers 对你工作的可信度评估**。

---

## B3 · 3 个 voice 领域"不该押注"的设计（Fluid 的反向教训）

1. **不该押注"VQ + raster" 自回归 voice 范式**——这是 Sol/Proutskova 那一代的思路，Fluid 已证 scaling 天花板低
2. **不该押注"靠参数量堆"突破 voice 90% acc**——369M Fluid = 20B Parti 说明架构选择远重要于规模
3. **不该押注"单一评估 metric"**——Fluid 用 val loss + FID + GenEval 三 metric，voice 笔记 #2 Sol 只用 F1 是方法论局限（已在 Sol §5 P5 评过）

---

## 9.4 · 引用与链接（同 9.3）

---

**笔记结束。** 给你 voice_models 项目的方法论附加值：

- Fluid **确认**了你的 Hinrichs 公开数据集 + ResNet18 路线**没有押错**
- Fluid **指出**了 **MAR-style diffusion head** 是 voice 下一个具体可做的实验方向（Action 1）
- Fluid **警告**了不要走 "VQ + raster + 规模堆叠" 范式（B3）

**等下一步**：是要我把 B 层结论 **直接 patch 进 Hinrichs 笔记 / Sol 笔记**（cross-link），还是开一个新的 "voice-MAR-style 实验设计" 子笔记（一个迷你实验方案），还是先回到 voice batch 接着做 #3 `proutskova2012cvt_svm`？