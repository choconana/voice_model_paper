# Tier_B 精读笔记索引

> **范围**：Tier B 声学/评测/数据/技巧检测 论文笔记（与 `cvt_evt_literature.bib` 中的 Tier A 补遗 + `cvt_evt_literature_ai.bib` Tier B 子集对应）。
> **总数**：23 篇（精读日期 2026-07-21，新增 3 篇 conditioning 方法论通用方法：Perez 2018 FiLM / Houlsby 2019 Adapter / Pasad 2023 SSL layer-wise）。
> **与综述对齐**：`../CVT_EVT_LITERATURE_SURVEY.md` §16.6-§16.9 + §19 BibTeX 章节。

## 子目录结构

| 子目录 | 综述小节 | 篇数 | 内容定位 |
|---|---|---|---|
| `00_metrics_benchmarks/` | §16.9 Z 评测/基准 | 4 | **MOS / 评测基准** — UTMOS/DNSMOS/BATCH/SVCC |
| `01_feature_extraction_toolkit/` | §19.M 声学分析工具 | 5 | **特征提取 / F0 / Vocoder** — eGeMAPS/openSMILE/WORLD/Harvest/CREPE |
| `02_glottal_source_fundamentals/` | §19.L 源滤波经典 | 6 | **声门源物理基础** — GIF/IAIF/LF/Kreiman 系列/Garellek 模型 |
| `03_singing_technique_detection/` | §19.G VocalSet ML | 1 | **歌唱技巧自动检测** — PrimaDNN' (J-POP 9 技巧) |
| `04_singing_datasets/` | §19.F Datasets | 4 | **歌唱数据集** — OpenSinger/PopCS-NSVB/NHSS/KVT |
| `05_conditioning_methods/` | §19.Y 新增 (conditioning 方法论) | 3 | **通用 conditioning 方法论** — FiLM 注入 / Adapter bottleneck / SSL layer-wise 诊断 (用于 CVT mode 注入 TechSinger / DiffSinger / HuBERT) |

## 一图流：`voice_models` 项目对接

```
                        ┌─────────────────────────────────────────┐
                        │     你 voice_models CVT mode 分类系统    │
                        └─────────────────────────────────────────┘
                                            │
        ┌───────────────────────┬───────────┼───────────┬─────────────────┐
        │                       │           │           │                 │
[01] Feature           [02] Glottal      [03] Singing    [00] Metrics    [04] Datasets
   Extraction             Source            Technique        & Benchmarks  (训练数据)
   Toolkit                Fundamentals      Detection
        │                       │           │           │                 │
   eGeMAPS 88              GIF review      PrimaDNN'    UTMOS / DNSMOS    OpenSinger 50h
   openSMILE               PSIAIF/IAIF     COSIAN 9     BATCH (SingMOS)   PopCS 5.9h
   WORLD / Harvest         LF 4-params     J-POP 9tech  SVCC 2023 (SVC)   NSVB 50.8h
   CREPE F0               Kreiman H1-H2                  MOS 4.45-4.67     NHSS 4.8h
                          Garellek 4-slope                                KVT 466 songs
```

## 各子目录详细索引

### `00_metrics_benchmarks/` — MOS / SingMOS / SVC 评测 (4 篇)

| bibkey | 年 | 任务 | 应用 |
|---|---|---|---|
| `saeki2022utmos` | 2022 | MOS 预测 | TTS/SVC 客观评测 baseline |
| `reddy2021dnsmos` | 2021 | NI-SQA (P.835) | 噪声抑制 multi-dim |
| `phukan2025batch` | 2025 | SingMOS + BDD 融合 | **歌声合成质量 baseline** |
| `huang2023svcc` | 2023 | SVC 评测 | 首个 SVC challenge |

### `01_feature_extraction_toolkit/` — F0/Vocoder/特征工具 (5 篇)

| bibkey | 年 | 类别 | 用法 |
|---|---|---|---|
| `eyben2016egemaps` | 2016 | 特征集 (88维) | eGeMAPS 88 维 baseline |
| `eyben2010opensmile` | 2010 | 工具 (C++) | openSMILE 6000+ cites |
| `morise2016world` | 2016 | Vocoder | WORLD 1112 cites, SVS 标配 |
| `morise2017harvest` | 2017 | F0 算法 | Harvest EGG SOTA |
| `kim2018crepe` | 2018 | F0 CNN | CREPE singing F0 SOTA |

### `02_glottal_source_fundamentals/` — 声门源物理 (6 篇)

| bibkey | 年 | 贡献 |
|---|---|---|
| `alku2011gif_review` | 2011 | GIF 综述, 5 估计算法 + 5 参数化 |
| `alku1992iaif` | 1992 | PSIAIF 算法 419 cites |
| `fant1985lf` | 1985 | LF 4 参数模型 748 cites |
| `kreiman2012voice_quality` | 2012 | OQ+skew+F0 → H1*-H2* 74% |
| `kreiman2015intraspeaker` | 2015 | 嗓音变化警告 (interspeech 2015) |
| `garellek2016voice_quality` | 2016 | 4 维 spectral slope 模型 |

### `03_singing_technique_detection/` — 技巧检测 (1 篇)

| bibkey | 年 | 贡献 |
|---|---|---|
| `yamamoto2023primadnn` | 2023 | PrimaDNN' CRNN + SENet + Instance Norm, macro-F 44.9% (J-POP 9 技巧) |

### `04_singing_datasets/` — 歌唱数据集 (4 篇)

| bibkey | 年 | 规模 | 任务 |
|---|---|---|---|
| `huang2021opensinger` | 2021 | 50h / 93 singer 中文 | + Multi-Singer vocoder |
| `liu2022popcs_nsvb` | 2022 | PopCS 5.9h + PopBuTFy 50.8h | DiffSinger + NeuralSVB |
| `sharma2021nhss` | 2021 | 100 曲 / 10 singer / 7h 双语 | **speech-singing 平行** |
| `lee2020kvt` | 2020 | 466 K-pop / 6787 seg / 70 tag | vocal tag auto-annotation |

## 跨类别关键交叉点

- **`voice_models` 论文必备 baseline**：
  - eGeMAPS 88 维 vs 你 45 维手工
  - CREPE / Harvest F0 对比
  - WORLD vocoder (vs NSF-HiFiGAN 现代 vocoder)
  - UTMOS MOS 评测 vs BATCH SingMOS

- **核心警告（来自 02_glottal_source/）**：
  - `kreiman2015intraspeaker` → 必须 speaker-normalize
  - `kreiman2012voice_quality` → H1*-H2* speaker-dependent
  - `garellek2016voice_quality` → 2kHz-5kHz 维度感知不独立

- **数据扩展优先级**（你 Hinrichs 4 mic × 4 singer → 多 singer）：
  - OpenSinger 50h 中文 (multi-singer) → 跨语种迁移
  - KVT 466 曲 K-pop 70 tag → 技巧扩展
  - NHSS 7h 双语 → speech-singing 跨域

- **模型架构参考**（你 CVT mode 分类）：
  - `yamamoto2023primadnn` → CRNN + SENet + IN + multi-scale + pitchgram
  - `banch_2025batch` → BDD 融合多种 PTM (SingMOS 思路)

## 与综述章节对应

- 综述 §19 E (Register)：见 Tier_A 笔记
- 综述 §19 F (Datasets)：本目录 `04_singing_datasets/`
- 综述 §19 G (VocalSet ML)：本目录 `03_singing_technique_detection/`
- 综述 §19 H (SSL)：— (AI 库 tier B，未精读)
- 综述 §19 L (源滤波经典)：本目录 `02_glottal_source_fundamentals/`
- 综述 §19 M (声学分析工具)：本目录 `01_feature_extraction_toolkit/`
- 综述 §19 V (评测/基准)：本目录 `00_metrics_benchmarks/`

### `05_conditioning_methods/` — CVT 接入通用方法论 (3 篇, 2026-07-21 新增)

> **目的**：为 `voice_models` 项目把 CVT 4-mode（hold, twang, metal）接入 TTS / ASR / TechSinger / DiffSinger 等声学模型，提供**通用方法论依据**——FiLM 注入 / Adapter bottleneck / SSL layer-wise 诊断这三条机制已被 Tier_A 笔记 `hinrichs2026cvt_dataset.md §10/§11` 与 `techsinger2025.md §0/§4.2` 中"路径 A: Adapter 注入"与"FiLM 连续注入"两条建议所预设，本目录完成 theory support。

| bibkey | 年 | 类别 | 与 voice_models 项目的接口 |
|---|---|---|---|
| `perez2018film` | 2018 | FiLM (AAAI) | `γ,β = f((h,t,m))` 注入 CNN/Transformer 通道级 affine；CBN 在 1D singing frame 上的"feature-wise"语义需重审（笔记 §1 caveat ②） |
| `houlsby2019adapter` | 2019 | Adapter (ICML) | (h,t,m) → bottleneck-down → nonlinearity → up-project + residual；插入 TechSinger cross-attn + FFN 之后、DiffSinger FFN 之后；建议 size 64（Houlsby Table 1） |
| `pasad2023layerwise` | 2023 | SSL layer-wise (ICASSP) | PWCCA 工具为 HuBERT / WavLM / MERT 各层在 voice_models CVT mode 上的"哪一层最优"提供工程选层依据；建议扩展到 singing domain（Pasad 全评测 LibriSpeech） |

**对 voice_models 项目的统一接口**：

```
audio → HuBERT-layer-N → mode regressor → (h,t,m) ∈ ℝ³
                                          ↓
                                  [FiLM 注入] (Perez 2018)
                                  或 [Adapter bottleneck] (Houlsby 2019)
                                          ↓
                          [TechSinger / DiffSinger decoder]
```

引用本目录时，建议同时引用三篇 + Hinrichs 2026 §10.1 + TechSinger 2025 §4.2，形成"SSL 选层 + FiLM/Adapter 注入 + 连续 mode 表征"的完整 conditioning 三件套。

## 后续待精读（AI 库 Tier B，未在本目录）

如果你继续审 voice_models 项目的 AI/SOTA 视角，需精读：

- §19 H (SSL)：`humphrey2019singing_analysis`, `mert2023`, `pssqa2024`, `codecmos2025`
- §19 W (工具链)：`sovits_svc2023`, `wei2023rmvpe`, `liu2024seedvc`, `qin2023openvoice`
- §19 X–Y (大模型/扩散VC)：`shen2023naturalspeech2`, `ren2025reflowvc`, `choi2023diffhiervc`, `choi2024dddmvc` 等
- §19 AA–AB (分析合成/扩展)：`song2023dspgan`, `choi2021nansy`, `choi2022nansypp`

> 这些均在 `cvt_evt_literature_ai.bib` 中，可考虑新建 `Tier_B_ai/` 子目录精读。

---

## 文档维护

- 创建日期：2026-07-13
- 维护者：voice_models 项目本身
- 笔记模板：每篇 5 段（meta-card / 一句话贡献 / 全文精读 / 实验解构 P1-P6 / 名词术语）
