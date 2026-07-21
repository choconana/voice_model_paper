# CVT / EVT 理论路线 × 声学模型 — 文献综述

> **范围**: 约 2012–2026，聚焦声乐理论标签（CVT/EVT/phonation/register）与声学分析、机器学习、可控合成的交叉领域  
> **BibTeX 文件**: [`cvt_evt_literature.bib`](./cvt_evt_literature.bib)（声学核心 **102** 篇）+ [`cvt_evt_literature_ai.bib`](./cvt_evt_literature_ai.bib)（AI 扩展 **96** 篇）= **198 篇**  
> **生成日期**: 2026-07-09（v8 EVT 补遗 — 加 `yanagisawa1989aryepiglottic` / `barone2019estill_acoustic` / `grillo2021gvptm_evt`；前 v7 已含 aaen2019laryngeal_tilt 等 Tier A 精读）
> **关联项目**: `Retrieval-based-Voice-Conversion-WebUI/cvt_analyse/`
>
> **关联应用文档**: [`CVT_ACOUSTIC_MODEL_APPLICATIONS.md`](./CVT_ACOUSTIC_MODEL_APPLICATIONS.md)（声学模型 × 商业化接缝工程化）

---

## 目录

1. [如何使用本文档](#1-如何使用本文档)
2. [必读核心（Top 10）](#2-必读核心top-10)
3. [文献分类索引](#3-文献分类索引)
4. [CVT 实证研究](#4-cvt-实证研究)
5. [CVT 自动分类与机器学习](#5-cvt-自动分类与机器学习)
6. [EVT（Estill Voice Training）](#6-evtestill-voice-training)
7. [发声模式 / 音质（平行理论体系）](#7-发声模式--音质平行理论体系)
8. [声区 / Register / Mix Voice](#8-声区--register--mix-voice)
9. [公开数据集](#9-公开数据集)
10. [特征工程与声门源分析](#10-特征工程与声门源分析)
11. [自监督学习 / 深度学习表征](#11-自监督学习--深度学习表征)
12. [源-滤波器 / 可微声学模型](#12-源-滤波器--可微声学模型)
13. [技巧可控合成（SVS / TTS）](#13-技巧可控合成svs--tts)
14. [声道成像 / rtMRI / 声学仿真](#14-声道成像--rtmri--声学仿真)
15. [CVT ↔ EVT ↔ 其他体系映射表](#15-cvt--evt--其他体系映射表)
16. [AI 扩展：声学理论 × 模型架构](#16-ai-扩展声学理论--模型架构)
17. [架构选型决策树](#17-架构选型决策树)
18. [研究空白与机会](#18-研究空白与机会)
19. [检索与扩展策略](#19-检索与扩展策略)

---

## 1. 如何使用本文档

| 用途 | 操作 |
|------|------|
| 导入参考文献 | 同时导入 `cvt_evt_literature.bib` + `cvt_evt_literature_ai.bib` → Zotero |
| LaTeX 引用 | `\cite{hinrichs2026cvt_dataset}` 等，key 见各节表格 |
| 按优先级阅读 | 先看 [§2 必读核心](#2-必读核心top-10)，再按研究方向跳转到对应章节 |
| 与项目对照 | 分类器见 `cvt_analyse/`；Hinrichs 数据见 `hinrichs_mixed/` |

**BibTeX 条目说明**:
- 共 **198 条**文献（声学核心 102 + AI 扩展 96），按 A–AF 分类组织
- 部分 2024–2026 预印本标注 `note = {Verify author list}`，导入后建议核对出版社页面
- 2010–2014 少量边界文献仍被 CVT 社区广泛引用，已标注 `边界文献`

---

## 2. 必读核心（Top 10）

| # | BibTeX Key | 论文 | 与你项目的关系 |
|---|------------|------|---------------|
| 1 | `hinrichs2026cvt_dataset` | Hinrichs et al., *A Dataset for Automatic Vocal Mode Classification* (EvoMUSART 2026, LNCS 16523; arXiv:2601.18339; Zenodo 14276415) | 公开 CVT 4-mode 数据集 (4 歌手×4 mic) + ResNet18 / ResNet34 / XGBoost baseline；见精读笔记 `notes/Tier_A_core/hinrichs2026cvt_dataset.md` |
| 2 | `sol2023cvt_xgboost` | Sol et al., *XGBoost Vocal Mode Classifier* (J Voice 40(1) 2024, DOI 10.1016/j.jvoice.2023.09.006, PMID 37953088) | CVI 内部 41 歌手 (13M/28F) sustained-vowel ML 分类：XGBoost + 4 类手工特征 (VQ 声质 / α-ratios / LTAS-MFCCs / Glottal)；金属二元 F1 男 92.1% / 女 87.3% / 总 88.7%；4-mode macro-F1 男 70.1% / 女 68.7% / 总 69.2%；**α-only 模型与全特征组合无统计显著差异**；33 人听觉感知 panel benchmark (metal 96.1% / mode 80.4%) | **数据不公开**；self-report GT；mic/距嘴/背景噪声未控；bib 行 169 DOI 旧 .015 错已修为 .006；详细复现清单见精读笔记 `notes/Tier_A_core/sol2023cvt_xgboost.md` |
| 3 | `aaen2021deconstructing_timbre` | Aaen et al., *Deconstructing Timbre into 5 Parameters* | **CVT 音色五维理论**: mode / metal / density / larynx size / coloring；每个维度的**生理锚点**（metal → 声带+假声带收紧 / density → 喉部倾斜+甲状腺角 / coloring → 声门上构型）；3 大教学场景（教学 / 自我评估 / 跨流派分析）；**对 voice_models 价值**：5 维框架 = 5 维特征工程的语义骨架（>45 维手工特征可按这 5 维重组）；详见 `notes/Tier_A_core/aaen2021deconstructing_timbre.md` |
| 4 | `voice2mode2026` | Ani Justus et al., *voice2mode* | **SSL 早期层 > 手工特征** (HuBERT ~95.7% on Sundberg 4 phonation)；3 SSL (HuBERT/wav2vec2/WavLM) × 2 classifier (LR/SVM) 网格；最佳层为低/中层；混淆矩阵显示 neutral vs breathy 难分；**注意：Sundberg 4-mode ≠ CVT 4-mode**，但 SSL 范式直接可迁移；详见 `notes/Tier_A_core/voice2mode2026.md` |
| 5 | `techsinger2025` | Guo et al., *TechSinger* | **Flow Matching** + 7 技巧控制 (mixed/falsetto/breathy/bubble/vibrato/pharyngeal/intensity) × 5 语 (中/英/西/德/法)；FMPP (ODE-based F0 预测) + CFGFMP (CFG 流匹配 mel 精修)；Squeezeformer technique detector + FLAN-T5 prompt predictor；**MOS-Q 3.89** vs StyleSinger 3.69；**标签≠ CVT 4-mode**，但 Squeezeformer+multi-head weight 架构可借作 CVT 帧级分类；详见 `notes/Tier_A_core/techsinger2025.md` |
| 6 | `wilkins2018vocalset` | Wilkins et al., *VocalSet* | **最大公开歌唱数据集** (10.1h, 20 歌手, 17 技巧 a cappella)；CNN baseline + augmented data (singer/technique/pitch/range 四维增强)；VTC 4-fold + singer-ID 20-fold 双任务；**技巧≠ CVT 4-mode**（含 belt/vibrato/breathy/rasp 等），但可作 CVT 跨域预训练数据；详见 `notes/Tier_A_core/wilkins2018vocalset.md` |
| 7 | `humphrey2019singing_analysis` | Humphrey et al., *Singing-Voice Analysis Tutorial* | **IEEE SPM 综述** (2019)：源-滤波器理论在歌唱的扩展；MFCC + fluctogram 框架；3 类应用（vocalization / vocal music / sung lyrics）；推荐 starter pipeline + 4 类挑战（标注/语义/同步/大规模）；**对 voice_models**：作 high-level 路线图；详见 `notes/Tier_A_core/humphrey2019singing_analysis.md` |
| 8 | `mcglashan2017overdrive_edge` | McGlashan, Aaen Thuesen & Sadolin (2017), *Overdrive/Edge as Belting Refiners* | **5 维 (audio+lar+LTAS+EGG+MDVP) 4 H 全 reject**; Edge ventricular 覆盖声带 52/72 vs OD 29/72; LTAS 男 2.5-5.1 kHz p≈0.00 + 女 2.4-3.2 kHz p≈0.00-0.005; F1 不区分 (coincide); 详见 `notes/Tier_A_core/aaen2017overdrive_edge_belting.md` |
| 9 | `thuesen2017curbing` | Aaen, McGlashan & Sadolin (2017), *Curbing—The Metallic Mode In-Between* | **CVT 4-mode 完整证据链 (与 #8 OD/Edge 配对); 同 20 歌手 cohort, 5 维 4 H 全 reject; 喉部 7/9 位点 C<OD<E 连续收紧; 假声带矩形 active (C 独有 60/72 vs OD 31 vs E 9); singer formant 缺失; SPL 88dB vs OD 102dB vs E 99dB; 详见 `notes/Tier_A_core/thuesen2017curbing_metallic_inbetween.md` |
| 10 | `leppavuori2021mri_vocal_modes` | Leppävuori et al., *Vocal Tract Dimensions in Vocal Modes (MRI)* | 4 mode 声道几何差异 |

---

## 3. 文献分类索引

| 分类 | BibTeX 前缀 / 章节 | 篇数 | 关键词 |
|------|-------------------|------|--------|
| A | CVT 生理/声学实证 | 16 | LTAS, EGG, 喉镜, MRI, 密度, 效果 |
| B | CVT 自动分类/ML | 3 | XGBoost, ResNet, dataset |
| C | EVT | 5 | Estill qualities, 喉镜, body-cover, 临床 RCT |
| D | 发声模式/音质 | 11 | phonation, breathy/pressed, twang, WSN, strain |
| E | 声区/Register | 3 | chest/mix/head, passaggio |
| F | 公开数据集 | 12 | VocalSet, Hinrichs, GTSinger, OpenCpop, OpenSinger, KVT, NHSS |
| G | VocalSet 技巧分类 | 4 | belt, DCNN, MuSA, PrimaDNN |
| H | SSL/深度学习 | 6 | HuBERT, MERT, CLAP |
| I | 源-滤波器 | 9 | glottal, LPC, FEM, IAIF, LF model |
| J | 可控合成 | 5 | GST, TechSinger, StyleSinger, VALL-E |
| K | 声道成像 | 4 | rtMRI, 共振调谐 |
| L | 术语/教材 | 4 | CVT book, Sundberg |
| M | 声学分析工具 | 9 | GIF, CREPE, WORLD, eGeMAPS, openSMILE, Harvest |
| **N–AB（AI 扩展，见 `cvt_evt_literature_ai.bib`）** | | **96** | |
| N | 声学补遗 | 6 | phonation CNN, J-POP, DDSP-SVC |
| O | 可微 DSP / 物理先验 | 6 | DDSP, source-filter, LPCNet |
| P | SSL / 音频基础模型 | 9 | HuBERT, WavLM, Whisper, CLAP, ContentVec |
| Q | 神经声码器 / 编解码 | 7 | HiFi-GAN, BigVGAN, EnCodec, DSPGAN |
| R | SVS 架构 | 11 | DiffSinger, TCSinger, StyleSinger, NNSVS |
| S | SVC / 语音转换 | 16 | VITS, So-VITS, Seed-VC, VoiceBox, NANSY |
| T | 表达性 / 生成范式 | 12 | VALL-E, DDPM, NaturalSpeech2, AudioLM |
| U | 通用 AI 架构 | 10 | Transformer, ResNet, VAE, GAN, Conformer |
| V | Tier A 综述/评测 | 3 | Synthetic Singers, SingMOS-Pro, ASA survey |
| W | Tier A 工具链 | 5 | Sinsy, Muskits, XiaoiceSing, Parallel WaveGAN |
| X | **Tier B 大模型/Token** | 5 | NaturalSpeech2, SpeechTokenizer, MusicLM, CosyVoice |
| Y | **Tier B 扩散/Flow VC** | 5 | VoiceBox, ReflowVC, FreeVC, Diff-HierVC, DDDM-VC |
| Z | **Tier B 评测/基准** | 4 | UTMOS, DNSMOS, BATCH, SVCC 2023 |
| AA | **Tier B 分析合成** | 2 | NANSY, NANSY++ |
| AB | **Tier B 扩展数据/技巧** | 3 | ACE, PopCS, PopBuTFy (NSVB) |
| **AC–AF（Tier C 边界探索，见两库）** | | **16** | |
| AC | **Tier C 纯 MIR** | 4 | 和弦, DALI 歌词, 结构, 节拍 |
| AD | **Tier C 纯 TTS** | 4 | FastSpeech2, Glow-TTS, NaturalSpeech, Transformer TTS |
| AE | **Tier C 早期 HMM-SVS** | 4 | Vocaloid, Sinsy-HMM, HTS, 谱拼接 |
| AF | **Tier C 病理嗓音** | 4 | Parkinson 语料, 音质 meta, 非线性检测, SVD 基准 |
| **合计** | | **198** | 102 + 96 |

---

## 4. CVT 实证研究

> **价值**: 定义标签含义、指导特征选择、解释分类器决策边界。  
> **方法共性**: 喉镜 (laryngostroboscopy) + EGG + LTAS + 声学参数 + 感知评估。

### 4.1 四模式核心实证

| BibTeX Key | 年份 | 核心发现 |
|------------|------|---------|
| `mcglashan2017overdrive_edge` | 2017 | **paired within-subject**: 20 歌手 (10M+10F) × 2 mode × 1 vowel [ɛ] × 1 pitch (C4/B4); **4 H 全 reject** (4 维均显著); 喉部 7 解剖位点 Edge 全 > OD (29-66/72); LTAS 男 2531-5094Hz / 女 2375-3219Hz; Shimmer/Jitter/HNR/NNE/SPL 全 p<0.05; F1 频率重合（不区分特征）；CVI funding bias 已作者自评 |
| `thuesen2017curbing` | 2017 | **paired cross-paper** vs OD/Edge: C vs OD 5/21 显著 p<0.05 + 6 接近 0.10; C vs E 5/21 显著; LTAS 2.5-3.5 kHz 跌落 (singer formant 缺失); 喉部 7/9 位点 C<OD<E 连续收紧; **larynx height 反例 C≈E (51/72 ≈ 66/72)**; **假声带矩形 active C 独有 (60/72 vs OD 31 vs E 9)**; F1 频率与 OD/E 不同 (vs OD/Edge F1 重合); vowel [I] vs OD/Edge [ɛ] 限制 cross-paper 配对; 评分 0-4 vs OD/Edge 1-4 限制直接对比 |
| `aaen2017rough_effects` | 2017/20 | Distortion/Growl/Grunt/Rattle 喉镜可识别 |
| `aaen2019laryngeal_tilt` | 2019 (online 2018) | **Laryngeal tilt** = reduced density 的物理机制：甲状软骨前倾 + 黏膜拉伸 + 中缩咽肌收缩；EGG CQ↓ + LTAS H7-H20↓ + SPL↓ 同 pitch 同 volume；N=3 探索性，但 7 零假设全 reject；推翻 "mix = CT-TA 共收缩"；详见 `notes/Tier_A_core/aaen2019laryngeal_tilt.md` |
| `aaen2019air_added` | 2019 | 加气声 (Air Added) 的 EGG+声学量化 |
| `aaen2021deconstructing_timbre` | 2021 | **音色五维分解** (CVT 理论框架升级)：mode / metal / density / larynx size / coloring；每个维度的生理锚点（metal→声带+假声带收紧 / density→甲状腺角 / coloring→声门上构型）；3 大场景（教学/自我评估/跨流派分析）；对 voice_models 价值：5 维框架 = 特征工程的语义骨架 |
| `aaen2021extreme_effects` | 2021 | 32 名专业歌手极端效果 EGG 测量 |
| `leppavuori2021mri_vocal_modes` | 2021 | **CVT 4-mode MRI 物理 GT**：N=4 训练歌手 sustained vowel 4 mode × MRI 扫描 + 音频；15 个解剖/声学测量；Edge 喉最窄 + 假声带伸入最多；Neutral 嘴开最小；Curbing 声带长度介于 OD/Edge；intermodal 声学差异 > intramodal；**对 voice_models**：首个物理几何 ground truth，可作 ML 模型的硬约束 |
| `aaen2024timbre_assessment` | 2024 | 4 种 timbre 评估模型的人类一致性对比 |
| `aaen2024density_tilt` | 2024 | 密度 ↔ 甲状腺倾斜 ↔ EGG，跨响度条件 |
| `aaen2024effects_taxonomy` | 2024 | 声门上振动效果新分类体系 |

### 4.2 早期声学探测（AES，边界文献）

| BibTeX Key | 年份 | 贡献 |
|------------|------|------|
| `brixen2012acoustic_detection` | 2012 | 首次系统尝试声学检测 vocal modes |
| `brixen2013acoustical_characteristics` | 2013 | 四模式声学特征描述 |
| `brixen2014onset_features` | 2014 | **起音 (onset)** 对 mode 感知的关键作用 |

### 4.3 临床延伸

| BibTeX Key | 说明 |
|------------|------|
| `mcglashan2023cvt4mtd` | CVT 用于肌紧张性发声障碍 (MTD) 的可行性研究 |

---

## 5. CVT 自动分类与机器学习

> **你的主战场**: `cvt_analyse/` 45 维特征 + RF/GB/LR；`hinrichs_mixed/` ensemble ~0.70 cross-singer acc。

| BibTeX Key | 方法 | 数据 | 结果 | 局限 |
|------------|------|------|------|------|
| `sol2023cvt_xgboost` | XGBoost + VQ/α/LTAS-MFCC/Glottal（4 特征消融） | CVI 内部 41 歌手 (13M/28F)，8 sub-cat × 3 pitch × 各自 vowel，self-report GT，**不公开** | **Metal 二元**: M 92.1% / F 87.3% / Total 88.7% F1；**4-mode**: M 70.1% / F 68.7% / Total 69.2% macro-F1；**Density (按 mode 条件化)**: N 48.8% / E 71.9% / O 63.4% F1；**α-only 与全特征无统计显著差异**；**人类 panel**: metal 96.1% / mode 80.4% / Falsetto 90.4% (model 56.2% — 最大 gap) | LOO-CV 41 歌手；9 个样本<10 条歌手抽作 early-stopping validation；未控 mic/距嘴/SNR → SIL/MFCC-0 受 mic 距离污染；self-report GT 无独立验证 |
| `hinrichs2026cvt_dataset` | XGB/SVM/RF/ResNet18/34 | 3752 unique productions × 4 mic = 13335 samples, 4 歌手 (s1/s3/s4 ≥ 15 年 CVT, s2 ≈5 年) | **Annotated**: ResNet18 **81.3%** bal. acc · **Nominal**: Pret. ResNet34 **95.3%** (5-fold CV, mic-grouped split) | 感知标注 Fleiss' κ = 0.45（去最低 K 半音 → 0.54）；loudness+energy 归一化必做；详细复现 checklist 与对照矩阵见精读笔记 |
| `voice2mode2026` | HuBERT/wav2vec2 + LR/SVM | Sundberg 4 phonation (Proutskova 763 段) | HuBERT ~**95.7%** (low/mid layer) | **Sundberg 4-mode ≠ CVT 4-mode**；仅 sundberg 数据集可用 SSL 早期层 fine-tune；混淆矩阵显示 neutral ↔ breathy 难分；SSL early-layer 思路直接可迁移到 Hinrichs；详见 `notes/Tier_A_core/voice2mode2026.md` |

### 关键工程经验（来自 Hinrichs 2026）

1. **能量归一化必须做** — Edge/Overdrive 天然更高能量，否则被当成隐式特征
2. **低音区标注一致性差** — 忽略最低 K 个半音后 Fleiss' κ 从 0.45 → 0.54
3. **VocalSet 标签不可直接映射 CVT** — 需要独立 CVT 标注数据
4. **Cross-singer 评估不可省略** — GroupKFold by singer 是真实泛化指标

---

## 6. EVT（Estill Voice Training）

> EVT 文献远少于 CVT，但生理测量方法可对照。

| BibTeX Key | 年份 | 要点 |
|------------|------|------|
| `yanagisawa1989aryepiglottic` | 1989 | **EVT 奠基**：仅 twang/belt/opera 见 AES→ringing；N=5 定性。精读：`notes/Tier_A_core/yanagisawa1989aryepiglottic.md` |
| `fantini2017estill` | 2017 | CFP vs 非 EVT：扰动+频谱控制更优；回顾性 N=35；单一练习。精读：`notes/Tier_A_core/fantini2017estill.md` |
| `barone2019estill_acoustic` | 2021 | Body-Cover 四条件（≠6 qualities）；7 指标 **88.1%**；Psg+airflow+jitter **88.7%**；EGG CQ 不区分。精读：`notes/Tier_A_core/barone2019estill_acoustic.md` |
| `fric2023estill_laryngoscopy` | 2023 | **Frič et al.**（非 Fantini）HSV+GAT；N=1；Factor1 后内收区分 belt/AES。精读：`notes/Tier_A_core/fric2023estill_laryngoscopy.md` |
| `grillo2021gvptm_evt` | 2021 | N=82 GVPTM+EVT stimulability；F0↑ 维持实习；tele≈in-person；小效应+发明人 COI。精读：`notes/Tier_A_core/grillo2021gvptm_evt.md` |

**EVT Voice Qualities**: Speech, Falsetto, Sob, Twang, Opera, Belt（及变体）  
**Body-Cover 四条件**（Barone 2019）: Slack / Thick / Thin / Stiff — 独立于 6 qualities 的声带振动模式训练单元

---

## 7. 发声模式 / 音质（平行理论体系）

> 基于 Johan Sundberg 四分类：breathy / neutral / flow / pressed。  
> 方法论（glottal IAIF、SFFCC、SSL）可直接迁移到 CVT 4-mode。

| BibTeX Key | 年份 | 会议/期刊 | 方法 |
|------------|------|----------|------|
| `proutskova2012phonation_dataset` | 2012 | ISMIR | 首个歌唱 phonation 公开数据集（CC-BY-NC-SA, 763 wavs, 1 女高音, Sundberg 4-mode）|
| `proutskova2013phonation_detection` | 2013 | JNMR | IAIF + 6 维 glottal 参数（AQ/NAQ/ClQ/OQ1/DH12/HRF）+ RBF-SVM, 4-class **65% avg (54.8-73.3% per-vowel)** |
| `rouas2016phonation_modes` | 2016 | INTERSPEECH | 声学+glottal 描述符，~80% 识别率 |
| `stoller2016phonation_classification` | 2016 | ISMIR | 神经网络 + 互信息特征选择，F1 > 0.85 |
| `kadiri2018phonation_sffcc` | 2018 | INTERSPEECH | 激励源特征 + SFFCC |
| `kadiri2020phonation_review` | 2020 | Speech Communication | 综述 |
| `access2023phonation_mps` | 2023 | IEEE Access | 调制功率谱 (MPS)，优于 glottal 参考特征 |
| `borsky2017modal_nonmodal` | 2017 | TASLP | 模态/非模态 + EGG |
| `kreiman2015intraspeaker` | 2015 | INTERSPEECH | 声学 vs 感知音质变异 |
| `reddy2024wsn_phonation` | 2024 | JASA Express Letters | **WSN 特征**，phonation +9% |
| `liu2025vocal_strain` | 2025 | J Voice | WSN+eGeMAPS，歌唱紧张度 86% |
| `saldias2024twang` | 2024 | Logopedics | Twang 感知相关频谱特征 |

---

## 8. 声区 / Register / Mix Voice

> 与 CVT Highway/Byway 切换、passaggio 分析相关。

| BibTeX Key | 要点 |
|------------|------|
| `aaen2019laryngeal_tilt` | CVT density (laryngeal tilt) 替代 CT-TA "mix" 概念；推翻 Kochis-Jennings 2014 EMG 假设 |
| `mehta2020mixed_chest_falsetto` | chest/mix/falsetto 多参数 glottal 研究 |
| `signals2025register_classification` | XGB + DE 优化，chest/mix/head 97.6%（小数据集） |
| `kim2025avra_register` | 男声流行歌曲 register 分类 + AVRA 软件 |

---

## 9. 公开数据集

| BibTeX Key | 名称 | 规模 | 标签 | CVT 可用性 |
|------------|------|------|------|-----------|
| `hinrichs2026cvt_dataset` | Hinrichs CVT Dataset | 3752 unique productions（×4 mic = 13335 samples）, 4 歌手 (2M/2F), 44.1kHz/16bit | Neutral/Edge/Curbing/Overdrive (nominal + annotated + strong/weak consensus 子集) | ★★★★★ 唯一直接 CVT 公开集；CC BY-NC 4.0；Zenodo 14276415 (1.4 GB) |
| `wilkins2018vocalset` | **VocalSet** | **10.1h, 20 歌手 (11M/9F), a cappella** | **17 技巧** (含 belt/vibrato/breathy/rasp 等) | ★★★☆☆ 技巧参考，非 CVT 术语；VTC baseline + singer-ID baseline；4 类 augmentation (singer/technique/pitch/range)；详见 `notes/Tier_A_core/wilkins2018vocalset.md` |
| `annotated_vocalset2022` | Annotated-VocalSet | VocalSet + 音符 | 同上 + pitch | ★★★☆☆ 旋律+技巧联合 |
| `proutskova2012phonation_dataset` | Proutskova Phonation | ~700, 1 女高音 | breathy/neutral/flow/pressed | ★★★☆☆ Sundberg 体系 |
| `svqtd2022` | SVQTD | YouTube 古典男高音 | 多种声乐副语言属性 | ★★☆☆☆ 教学法标签 |
| `zhang2024gtsinger` | **GTSinger** | 80.6h, 20 歌手, 9 语 | 6 技巧 phoneme 标注 | ★★★★☆ 技巧可控 SVS 最大公开集 |
| `wang2022opencpop` | OpenCpop | 5.2h, 100 中文流行曲 | MIDI + 音素对齐 | ★★★☆☆ 中文 SVS 标准基线 |
| `zhang2022m4singer` | M4Singer | 29.8h, 20 歌手, 700 曲 | 乐谱 + SATB | ★★★☆☆ 零样本多歌手 SVS |
| `dai2023singstyle111` | SingStyle111 | 12.8h, 8 歌手, 3 语 | 同歌手多风格 | ★★★☆☆ 风格迁移/技巧参考 |
| `huang2021opensinger` | OpenSinger | 50h, 66 歌手 | 中文流行 | ★★★☆☆ 多歌手 timbre 多样性 |
| `liu2022popcs` | PopCS | 5.9h, 117 曲 | 无 MIDI（DiffSinger 语料） | ★★☆☆☆ 数据增强 |
| `liu2022nsvb` | PopBuTFy (NSVB) | 50.8h, 34 歌手 | 业余/专业平行 | ★★★☆☆ 歌声美化/SVC 参考 |
| `sharma2021nhss` | NHSS | 4.8h, 10 歌手 | speech↔singing 平行 | ★★☆☆☆ speech-to-singing |
| `lee2020kvt` | KVT | 466 K-pop 曲 | 70 声乐语义标签 | ★★★☆☆ 技巧/音色 tag 对标 CVT |

**你的私有数据**: `data/IPhone/` 1665–1916 段，3 歌手 × 4 mode，与 Hinrichs 命名规范兼容。

---

## 10. 特征工程与声门源分析

| 特征族 | 代表文献 (BibTeX Key) | 适用 CVT 维度 |
|--------|----------------------|--------------|
| LTAS / α-ratio | `sol2023cvt_xgboost`, `mcglashan2017overdrive_edge` | metal 感、Edge 高频 |
| HNR / jitter / shimmer | 通用 voice quality | Neutral vs 金属模式 |
| Glottal IAIF/GIF | `alku2011gif_review`, `proutskova2013phonation_detection`, `rouas2016phonation_modes` | pressed/breathy |
| WSN 小波散射 | `reddy2024wsn_phonation`, `liu2025vocal_strain` | phonation/紧张度 SOTA |
| eGeMAPS (openSMILE) | `eyben2016egemaps`, `eyben2010opensmile` | 88 维标准 + 提取工具 |
| F0 提取 | `kim2018crepe`, `wei2023rmvpe`, `morise2017harvest` | 单声部 / 多声部 / WORLD 系 |
| 参数化声学分析 | `morise2016world` | F0/MGC/BAP，级联 SVS 前端 |
| 源滤波经典 | `alku1992iaif`, `fant1985lf`, `kreiman2012voice_quality`, `garellek2016voice_quality` | IAIF/LF 模型/spectral slope |
| EGG contact quotient | `aaen2019laryngeal_tilt`, `aaen2021extreme_effects`, `aaen2019air_added` | 金属模式声带闭合；**reduced density → CQ↓ 是 tilt 物理指纹** |
| MFCC / 频段能量比 | `sol2023cvt_xgboost`, 你的 `01_extract_features.py` | 全模式 |
| MPS (调制功率谱) | `access2023phonation_mps` | vibrato + 声带张力 |
| Onset 特征 | `brixen2014onset_features` | 起音区分 mode |

**注意**: GIF 在高音歌唱（>B4）性能下降 (`access2023phonation_mps`)。

---

## 11. 自监督学习 / 深度学习表征

| BibTeX Key | 模型 | 任务 | 关键结论 |
|------------|------|------|---------|
| `voice2mode2026` | HuBERT / wav2vec2 / WavLM × LR/SVM | phonation 4-class (Sundberg) | HuBERT **早期层** (~95.7%) > wav2vec2 早期层 (~94%) > 手工特征 |
| `mert2023` | MERT (HuBERT-style) | 音乐理解 | 你的 `03e_benchmark_mert.py` 对标 |
| `ssl_svc2023` | HuBERT / wav2vec2 | SVC | ASR fine-tuned SSL 输入 |
| `arc_cpc_svc2022` | CPC + reference | SVC | 高保真转换 |
| `codecmos2025` | w2v2 + Neural Codec | 歌声 MOS | SSL + codec 融合 |
| `pssqa2024` | SSL + pitch/spectrum | SingMOS | VoiceMOS 2024 Track 2 冠军 |
| `musa_voice2026` | CLAP / Whisper | VocalSet VTC | PMT/TMT 分模型 + 按性别 |

**对你项目的启示**:
- HuBERT/MERT **早期层** > 深层（ASR 层丢失声学细节）；voice2mode 2026 在 Sundberg 4 phonation 跑 3 SSL × 2 classifier grid 实证 ~95.7%；混淆矩阵显示 neutral ↔ breathy 难分 → CVT 的 Neutral ↔ Curbing 可能同性质难分
- CLAP/Whisper 在 VocalSet 上 PMT/TMT 分治有效，可借鉴到 CVT 4-class
- 你的 benchmark 结果见 `hinrichs_mixed/benchmark_mert.csv`
- 综述参考: `humphrey2019singing_analysis` (IEEE SPM 2019) 给出 singing-voice 路线图（详见 `notes/Tier_A_core/humphrey2019singing_analysis.md`）

---

## 12. 源-滤波器 / 可微声学模型

> 把 CVT mode 映射到 source (声门激励) + filter (声道) 可解释参数。

| BibTeX Key | 方法 | 可控参数 |
|------------|------|---------|
| `roebe2012excitation_svs` | 激励源修改 | glottal 波形 |
| `arnela2019mri_fem` | MRI → 3D FEM | 声道几何 |
| `taslp2024formant_tuning` | MRI → 迭代调 formant | F1–F5, 歌唱共振峰簇 |
| `golf2023` | Glottal wavetable + LPC | 可微 glottal pulse |
| `sifisinger2024` | F0 source + mcep filter | 端到端 SVS |
| `sifigan2025` | Source-Filter HiFi-GAN | F0 可控声码器 |
| `hifiglot2024` | 可微 resonant filter | f0 + F1–F4 + spectral tilt |

**研究机会**: CVT mode → glottal pulse shape / spectral tilt / formant target 条件输入。

---

## 13. 技巧可控合成（SVS / TTS）

| BibTeX Key | 系统 | 控制维度 | 架构 |
|------------|------|---------|------|
| `gst2018` | Global Style Tokens | 无监督风格 token | Tacotron + GST |
| `voice2mode2026` | SSL-based 分类 | phonation 4-class | HuBERT early layer + SVM | ← CVT 模式分类的 SSL baseline 范式 |
| `scvalle2023` | SC VALL-E | emotion/rate/pitch/intensity | Neural codec LM |
| `techsinger2025` | **TechSinger** | 7 技巧 (mixed/falsetto/breathy/bubble/vibrato/pharyngeal/intensity) × 5 语 | **FMPP (ODE-based F0)** + **CFGFMP (CFG 流匹配 mel postnet)** + **Squeezeformer detector** + **FLAN-T5 prompt predictor** |
| `zhang2024tcsinger` | **TCSinger** | GTSinger 6 技巧 + 风格 | 零样本 + 多级风格控制 |
| `yamamoto2023nnsvs` | NNSVS | 模块化 score→参数→vocoder | PyTorch 工具包 |
| `lu2020xiaoicesing` | XiaoiceSing | WORLD 声学参数 | FastSpeech 级联经典 |
| `pan2025synthetic_singers` | **Synthetic Singers 综述** (IJCNLP-AACL 2025) | SVS 全景 | 数据集/评测/架构索引；**Humphrey 2019 + Pan 2025 = 综述双锚**（前者学术深度 / 后者工程全景） |
| `zhang2024stylesinger` | **StyleSinger** | 域外风格迁移 | TCSinger 生态；风格 token |
| `shi2024ace` | ACE 数据集 | 合成器增强 ~130h | 多歌手 SVS 训练 |
| `yamamoto2023primadnn` | PrimaDNN | J-POP 技巧检测 | belting/vibrato 等 17 类 |
| `expressive_tts_review2024` | 综述 | — | GST/VAE/reference encoder 三代 |

**TechSinger 架构（CVT 接入参考）**:
```
technique detector → phoneme-level label → flow matching decoder
                  ↘ prompt-based predictor (自然语言控制)
```

---

## 14. 声道成像 / rtMRI / 声学仿真

| BibTeX Key | 方法 | 与 CVT 关系 |
|------------|------|------------|
| `bresch2010rtmri_soprano` | RT-MRI 共振调谐 | 高音区 formant 调整 |
| `echternach2015high_f0` | 女高音 F0>1kHz 声道 | 极限音高声学 |
| `sorensen2017mri_database` | USC rtMRI 数据库 | 免费研究资源 |
| `leppavuori2021mri_vocal_modes` | CVT 4-mode MRI (N=4) + 15 测量 | **直接相关 — 唯一物理几何 GT**；详见 `notes/Tier_A_core/leppavuori2021mri_vocal_modes.md` |
| `rtmri_toolbox2024` | 开源 rtMRI 测量工具 | 声道形状提取 pipeline |

---

## 15. CVT ↔ EVT ↔ 其他体系映射表

> 非一一对应，仅供研究设计参考。

| CVT Mode | 近似 EVT Quality | Sundberg Phonation | VocalSet 技巧 | TechSinger 技巧 | 声学线索 |
|----------|---------------|-------------------|--------------|---------|
| **Neutral** | Speech / Falsetto (non-metallic) | neutral / breathy | straight, breathy | 低 metal、HNR 高、喉最低位 |
| **Curbing** | Sob (+ 少量 hold) | flow (resonant) | — | **mixed (vibrato)** | hold + 少量 metal、无 twang |
| **Overdrive** | Belt (full metallic) | pressed | belt | **intensity** | 高 SPL、CQ 高、LTAS 高频 |
| **Edge** | Twang + Belt 极端 | pressed (extreme) | — | **pharyngeal + intensity** | 2–6 kHz 嘶声、aryepiglottic 收缩 |

| CVT 概念 | 传统 Register 术语 | 替代方案 (Aaen 2019) |
|---------|-------------------|---------------------|
| reduced density | "mix register" | laryngeal tilt |
| metal amount | belting | Overdrive vs Edge 细分 |
| necessary twang | — | 所有 mode 的基底 twang |

**TechSinger 7 技巧 ↔ CVT 4-mode 映射 (基于 techsinger2025 §5.4 分析)**：
- 5/7 直接覆盖 (intensity / breathy / pharyngeal / vibrato / mixed)
- 2/7 仅部分 (bubble ≈ falsetto 副效应 / glissando = 乐谱可推断)
- **缺失**：CVT 的 Edge vs Overdrive 区别 (TechSinger 仅 pharyngeal 笼统)
- **缺失**：CVT 的 mode ↔ metal 二维性 (TechSinger 把它们压成单维 intensity+pharyngeal)

---

## 16. AI 扩展：声学理论 × 模型架构

> 详见 [`cvt_evt_literature_ai.bib`](./cvt_evt_literature_ai.bib)。本节按**从表征到生成**的 pipeline 组织，便于设计「CVT mode 条件声学模型」实验。

### 16.1 表征层：从手工特征到基础模型

| BibTeX Key | 架构 | 输入 | 输出 | 与 CVT 结合点 |
|------------|------|------|------|--------------|
| `baevski2020wav2vec2` | CNN + Transformer, 对比学习 | 原始波形 | 帧级 embedding | voice2mode 基线之一 |
| `hsu2021hubert` | CNN + Transformer, 掩码预测 | 原始波形 | 帧级 embedding | **你的 HuBERT benchmark 理论基础** |
| `chen2022wavlm` | HuBERT + 去噪目标 | 原始波形 | 全栈 speech embedding | 比 HuBERT 更适合 paralinguistic |
| `radford2023whisper` | Encoder-Decoder, 弱监督 | 波形 | 文本+embedding | MuSA Voice TMT 分类 |
| `qian2022contentvec` | HuBERT + 说话人解耦 | 波形 | content embedding | **RVC/So-VITS 默认 encoder** |
| `wu2023clap` | 对比语言-音频预训练 | 波形+文本 | 联合 embedding | 自然语言描述 mode/技巧 |
| `mert2023` | HuBERT-style, 音乐预训练 | 波形 | 音乐/歌声 embedding | **你的 MERT benchmark** |

**实验启示（来自 voice2mode + 你的 benchmark）**：
- 取 SSL **早期层**（保留声学细节），晚期层偏 ASR 语义
- 帧级 embedding → 时序池化 / 轻量头（SVM/XGB/LGBM/MLP）
- GroupKFold by singer 评估不可省略

### 16.2 物理先验层：可微信号处理 × 神经网络

| BibTeX Key | 架构 | 声学先验 | 可解释参数 |
|------------|------|---------|-----------|
| `engel2020ddsp` | NN → DSP 参数 → 可微合成 | 谐波+噪声+滤波器 | f0, loudness, timbre |
| `colon2023ddsp_review` | 综述 | DDSP 全谱系 | — |
| `wang2019neural_source_filter` | Neural source-filter | 声门源 + 声道滤波 | f0, spectral envelope |
| `juvela2019differentiable_glot` | 可微 glottal 模型 | LF 模型 | glottal pulse shape |
| `valin2019lpcnet` | LPC + 小型 NN | 线性预测 | LPC 系数 |
| `golf2023` | Glottal wavetable + LPC | 歌唱专用 | glottal flow 形状 |
| `zhang2022visinger2` | VITS + DDSP synthesizer | 谐波/噪声分离 | 避免 text-to-phase |
| `yu2023ddsp_svc` | DDSP + SVC | 实时转换 | pitch-aware |

**CVT mode 注入思路**：
```
mode label → embedding → 预测 glottal pulse 参数 / LPC 系数 / spectral tilt
         → 不同 mode 对应不同 source-filter 流形
```

### 16.3 生成层：SVS 架构演进

| 阶段 | 代表论文 (Key) | 架构范式 | 条件控制 |
|------|---------------|---------|---------|
| GAN 声学模型 | `chen2020hifisinger` | GAN + F0/时长 | 音高、时长 |
| 扩散模型 | `liu2022diffsinger` | Shallow Diffusion | score + 浅步加速 |
| 端到端+DSP | `zhang2022visinger2` | VAE-GAN + DDSP decoder | F0 + DSP 监督 |
| Flow Matching | `techsinger2025` | CFM + FMPP | **phoneme-level 技巧 label** |
| Flow Matching 基础 | `lipman2023flowmatching` | 连续归一化流 | 通用生成框架 |

**TechSinger 架构（CVT 条件 SVS 直接参考）**：
```
score/text → technique detector → phoneme-level CVT/mode label
           → flow matching pitch predictor (FMPP)
           → classifier-free guidance mel postnet
           → vocoder
```

### 16.4 转换层：SVC / VC 架构

| BibTeX Key | 架构 | 内容编码 | 音色编码 | 与 CVT 关系 |
|------------|------|---------|---------|------------|
| `kim2021vits` | VAE + GAN + flow | 文本/phoneme | speaker embedding | SVC 基础架构 |
| `liu2021softvc` | Soft speech units | 离散/软单元 | — | So-VITS 前置 |
| `luo2020svc_disentangled` | GMVAE | content | **singer × technique 解耦** | **VocalSet 技巧解耦** |
| `ssl_svc2023` | ASR-finetuned SSL + HiFi-GAN | 内容 | F0 harmonic | 无需 disentangle 训练 |
| `liu2022diffsvc` | DDPM | content + F0 | diffusion | 扩散 SVC |
| `qian2019autovc` | Autoencoder | 解耦 latent | zero-shot | 风格迁移基础 |
| `sovits_svc2023` | VITS + SoftVC | ContentVec/HuBERT | NSF-HiFiGAN | **工程主流 SVC** |
| `wei2023rmvpe` | U-Net + GRU | — | 多声部 F0 | RVC/Seed-VC 默认 |
| `liu2024seedvc` | Diffusion Transformer | in-context ref | timbre shifter | 零样本 VC/SVC |
| `qin2023openvoice` | 即时克隆 | speaker embedding | 轻量 | Seed-VC 对比基线 |
| `le2023voicebox` | Flow matching | 非 AR 扩散 | 零样本 TTS/VC | 大规模预训练 VC |
| `ren2025reflowvc` | Rectified flow | content + ref | 少步采样 | 实时 VC 候选 |
| `li2023freevc` | 无文本 one-shot | 自监督 content | timbre | 无标注 VC |
| `choi2023diffhiervc` | 层级扩散 | pitch + voice 解耦 | diffusion | Diff-Pitch + DiffVoice |
| `choi2024dddmvc` | 解耦扩散 VC | content/style | DDDM | 与 DiffSVC 互补 |
| `choi2021nansy` | NANSY | pitch/timbre 解耦 | 分析合成 | 显式 F0/谱包络 |
| `choi2022nansypp` | NANSY++ | 统一 VC/TTS/SVS | 分析合成 | 技巧保留转换参考 |

**RVC / So-VITS 架构（工程实现）**：
```
HuBERT/ContentVec → content features
FAISS retrieval → 目标歌手特征混合 (index_rate)   [RVC]
VITS decoder + F0 (RMVPE/CREPE)
```
Key: `zhang2023retrievalvc`（RVC 项目引用）, `sovits_svc2023`, `wei2023rmvpe`

### 16.5 声码器 / 编解码器

| BibTeX Key | 类型 | 特点 |
|------------|------|------|
| `kong2020hifigan` | GAN vocoder | 高保真、广泛基线 |
| `yamamoto2020parallel_wavegan` | 非自回归 GAN | 蒸馏-free；XiaoiceSing/NNSVS |
| `lee2023bigvgan` | 大尺度 GAN vocoder | 44.1kHz 全频带 |
| `defossez2022encodec` | Neural codec | 离散 token, VALL-E 基础 |
| `zeghidour2021soundstream` | Neural codec | 端到端压缩 |
| `oord2016wavenet` | 自回归 | 原始波形生成奠基 |
| `song2023dspgan` | DSP 监督 GAN vocoder | F0/谱包络显式；So-VITS 后处理 |

### 16.6 通用 AI 架构基础

| BibTeX Key | 架构 | 在音频领域的用途 |
|------------|------|----------------|
| `vaswani2017transformer` | Self-Attention | HuBERT/WavLM/Whisper 骨干 |
| `gulati2020conformer` | Conv + Transformer | ASR/音频编码 |
| `he2016resnet` | 残差 CNN | Hinrichs CVT 分类 baseline |
| `dosovitskiy2021vit` | Vision Transformer | 迁移到 mel-spectrogram |
| `ho2020ddpm` / `song2021scorebased` | 扩散模型 | DiffSinger/DiffSVC 基础 |
| `lipman2023flowmatching` | Flow Matching | TechSinger/Matcha-TTS |
| `kingma2014vae` | VAE | 解耦表示 (Luo 2020) |
| `gst2018` | Global Style Tokens | 无监督风格控制（见核心库） |
| `shen2023naturalspeech2` | Codec LM + 扩散 | 零样本 TTS/歌声 token 范式 |
| `borsos2023audiolm` / `agostinelli2023musiclm` | 语义+声学 token LM | 文本/旋律条件生成 |
| `zhang2023speechtokenizer` | 层次 RVQ token | VC/SVS 离散化前端 |
| `du2024cosyvoice` | LLM + flow TTS | 零样本克隆；Seed-VC 基线 |

### 16.7 声学补遗（Tier 2 扩展）

| BibTeX Key | 贡献 |
|------------|------|
| `li2021residual_phonation` | Residual Attention CNN, phonation 94.58% |
| `luo2020svc_disentangled` | GMVAE 解耦 singer/technique (VocalSet) |
| `kurihara2022jpop_technique` | **时序**技巧检测（非仅 clip 分类） |
| `nercessian2023realtime_svc` | DAW 插件级实时 SVC |
| `yu2023ddsp_svc` | DDSP-based SVC 系统 |

### 16.8 Tier A 补遗（2026-07-07，+23 篇）

> 综述索引、评测基准、SVS 工具链与 SVC 生态；与 CVT 项目直接相关的「缺口填补」。

#### 综述与评测

| BibTeX Key | 类型 | 用途 |
|------------|------|------|
| `pan2025synthetic_singers` | SVS 全景综述 (IJCNLP-AACL 2025) | **扩展阅读索引**；数据集/架构/评测一览 |
| `tang2025singmospro` | SingMOS-Pro 基准 | 分类/合成结果的 perceptual MOS 验证 |
| `santos2026asa_survey` | ASA/SIP 30+ 年综述 | 歌唱教学反馈、自动评分历史 |

#### SVS 工具链

| BibTeX Key | 类型 | 用途 |
|------------|------|------|
| `hono2021sinsy` | 开源 SVS 先驱 | NNSVS 继承基线 |
| `yamamoto2023nnsvs` | 模块化工具包 | score→参数→vocoder 实验平台 |
| `shi2022muskits` | 端到端工具包 | 快速 SVS 原型 |
| `lu2020xiaoicesing` | 级联 SVS | WORLD + FastSpeech 经典管线 |
| `yamamoto2020parallel_wavegan` | 声码器 | 非自回归波形生成 |

#### 声学分析工具（核心库 `cvt_evt_literature.bib`）

| BibTeX Key | 类型 | 与 CVT 项目关系 |
|------------|------|----------------|
| `alku2011gif_review` | GIF 方法论综述 | IAIF/VQ 特征理论根 |
| `reddy2024wsn_phonation` | WSN phonation | 比手工 glottal 特征更强 |
| `liu2025vocal_strain` | 歌唱紧张度 | density/过载的感知代理指标 |
| `kim2018crepe` | CNN F0 | 单声部基线 |
| `morise2016world` | 参数化分析 | XiaoiceSing/NNSVS 前端 |
| `eyben2016egemaps` | 标准特征集 | 对标你的 45 维手工特征 |

#### 新增数据集（核心库）

`zhang2024gtsinger`, `wang2022opencpop`, `zhang2022m4singer`, `dai2023singstyle111` — 见 [§9](#9-公开数据集)。

### 16.9 Tier B 补遗（2026-07-07，+31 篇）

> 扩展 AI 架构视野、加深理论根、补评测与数据；优先级低于 Tier A。

#### 大模型 / 离散 Token 音频

| BibTeX Key | 架构 | 与 CVT 关系 |
|------------|------|------------|
| `shen2023naturalspeech2` | Codec + 扩散 TTS | 零样本歌声生成范式 |
| `borsos2023audiolm` | 语义+声学 token LM | MusicLM/SpeechTokenizer 前置 |
| `agostinelli2023musiclm` | 文本→音乐 | 旋律/风格语义控制参考 |
| `zhang2023speechtokenizer` | 层次 RVQ token | VC/SVS 离散化前端 |
| `du2024cosyvoice` | LLM + flow TTS | 零样本克隆；Seed-VC 基线 |

#### 扩散 / Flow 语音转换

| BibTeX Key | 方法 | 备注 |
|------------|------|------|
| `le2023voicebox` | Flow matching 非 AR | 零样本 TTS/VC/去噪 |
| `ren2025reflowvc` | Rectified flow VC | 少步采样 |
| `li2023freevc` | 无文本 one-shot VC | content 解耦 |
| `choi2023diffhiervc` | 层级扩散 VC | Diff-Pitch + DiffVoice |
| `choi2024dddmvc` | 解耦扩散 VC | 与 DiffSVC 互补 |

#### 技巧 SVS / 风格

| BibTeX Key | 方法 | 备注 |
|------------|------|------|
| `zhang2024stylesinger` | 域外风格迁移 SVS | TCSinger 生态 |
| `shi2024ace` | 合成器增强数据 ACE | ~130h 多歌手 |
| `yamamoto2023primadnn` | J-POP 技巧检测 | belting/vibrato 等 |
| `dcnn_vocalset2022` | Deformable CNN + VocalSet | belt 等 17 技巧（核心库） |

#### 评测 / 基准

| BibTeX Key | 类型 | 用途 |
|------------|------|------|
| `saeki2022utmos` | MOS 预测 | 通用 speech/VC 质量 |
| `reddy2021dnsmos` | MOS 预测 | 噪声场景；P.835 扩展 |
| `phukan2025batch` | SingMOS 融合 | BATCH + 多 PTM |
| `huang2023svcc` | SVCC 2023 | SVC 系统横向对比 |

#### 分析合成 / 声码器

| BibTeX Key | 类型 | 用途 |
|------------|------|------|
| `choi2021nansy` | NANSY | pitch/timbre 解耦 |
| `choi2022nansypp` | NANSY++ | 统一 VC/TTS/SVS |
| `song2023dspgan` | DSP 监督 GAN vocoder | So-VITS 后处理 |

### 16.10 Tier C 边界探索（2026-07-07，+16 篇代表）

> **定位**：领域相关但与 CVT/EVT × 声学模型主线弱耦合；每方向各收 **4 篇代表**，作后续扩方向索引，非穷尽清单。

#### Tier C 四方向概况

| 方向 | 粗估体量 | 与 CVT 项目关系 | 何时值得深入 |
|------|----------|----------------|-------------|
| **AC 纯 MIR** | 500+ 篇 | 和弦/歌词/结构/节拍；歌曲级 pipeline 辅助 | 做整曲 mode 时序、歌词–phonation 联合、passage 分段 |
| **AD 纯 TTS** | 300+ 篇 | 朗读语音合成，无 singing/quality 控制 | speech-to-singing（`sharma2021nhss`）、TTS→SVS 迁移 |
| **AE 早期 HMM-SVS** | ~50 篇 | Pre-2015 参数/拼接/HMM 歌声合成 | 理解 NNSVS/Sinsy 历史、源滤波 SVS 演进 |
| **AF 病理嗓音** | ~100 篇 | 嗓音障碍检测，任务偏离 CVT 四模式 | 借 CNN/openSMILE/非线性特征做跨域迁移 |

**库内已有、未重复入库的 TTS 基础**：`shen2018tacotron2`、`ren2020fastspeech`（见 §16.6 Tier U）。

#### AC — 纯 MIR（核心库）

| BibTeX Key | 代表贡献 | 探索用途 |
|------------|---------|---------|
| `korzeniowski2016deep_chroma` | Deep Chroma + 和弦识别 | 和声层特征；弱相关 baseline |
| `meseguerbrocal2018dali` | DALI 5358 曲歌词+note 对齐 | 歌词–旋律强制对齐；SVS 数据构建 |
| `paulus2010music_structure` | 音乐结构分析 SoTA 报告 | verse/chorus 分段 → mode 段级统计 |
| `bock2016beat_downbeat` | RNN 节拍+downbeat | 小节级滑窗分类；madmom 生态 |

#### AD — 纯 TTS（AI 库）

| BibTeX Key | 代表贡献 | 探索用途 |
|------------|---------|---------|
| `ren2021fastspeech2` | duration/pitch/energy 显式 TTS | XiaoiceSing/FastSpeech 系上游 |
| `kim2020glowtts` | Flow + 单调对齐并行 TTS | 无外部 aligner 的 TTS 范式 |
| `tan2022naturalspeech` | VAE 先验增强 TTS | NaturalSpeech 2（Tier B）前置 |
| `li2019transformer_tts` | Transformer 替代 RNN TTS | 与 HuBERT/Conformer 架构同族 |

#### AE — 早期 HMM-SVS（核心库）

| BibTeX Key | 代表贡献 | 探索用途 |
|------------|---------|---------|
| `kenmochi2007vocaloid` | Vocaloid 商业拼接 SVS | 拼接合成历史；与 CVT mode 无标签 |
| `oura2010sinsy_hmm` | HMM 参数化 Sinsy | → `hono2021sinsy` / `yamamoto2023nnsvs` 演进链 |
| `zen2009hts` | HTS 工具包综述 | STRAIGHT/HSMM/GV；Sinsy 技术栈根 |
| `bonada2003sample_singing` | 谱拼接+源滤波 SVS | Vocaloid 前身；源滤波合成历史 |

#### AF — 病理嗓音（核心库）

| BibTeX Key | 代表贡献 | 探索用途 |
|------------|---------|---------|
| `orozco2014parkinson_corpus` | 50 PD + 50 HC 西语语料 | sustained vowel 特征工程参考 |
| `maryn2009voice_quality` | 音质声学指标 meta-analysis | HNR/CPP 等临床指标 vs 你的 45 维 |
| `little2007voice_disorder` | 非线性 recurrence + SVM | 跨域分类器/特征选择思路 |
| `huckvale2021voice_disorder` | Saarbrücken Voice Database 评测 | 病理检测 benchmark 协议 |

#### 后续扩库检索词（Tier C 全景）

| 方向 | 推荐检索式 | 典型 venue |
|------|-----------|-----------|
| MIR | `chord recognition`, `lyrics alignment`, `music structure`, `beat tracking` | ISMIR, TISMIR |
| 纯 TTS | `text-to-speech`, `non-autoregressive TTS`, `duration predictor` | ICASSP, Interspeech, ICLR |
| 早期 SVS | `HMM singing`, `STRAIGHT singing`, `Vocaloid`, `concatenative singing` | SSW, ICASSP (<2015) |
| 病理嗓音 | `dysphonia detection`, `voice pathology`, `Saarbrücken Voice Database` | JASA, J Voice, Interspeech |

---

## 17. 架构选型决策树

```
你的目标是什么？
│
├─ 分类 CVT 4-mode（已有数据）
│   ├─ 跨歌手泛化优先 → LR/Linear + SSL early layer (voice2mode 2026: HuBERT low/mid layer ~95.7%)
│   ├─ 同歌手精度优先 → LightGBM + 手工特征 (Sol/Hinrichs 路线)
│   └─ 端到端 → ResNet34 on mel-spec (Hinrichs baseline)
│
├─ 歌曲级连续 mode 分析
│   ├─ 滑窗分类 + 时序平滑 (MuSA Voice / J-POP 路线)
│   └─ 帧级 SSL embedding + HMM/CRF 后处理
│
├─ mode 条件合成（SVS）
│   ├─ 有 score/歌词 → TechSinger 式 flow matching + mode label
│   ├─ 物理可解释 → DDSP/GOLF + mode→glottal params
│   └─ 快速原型 → GST/style token 无监督聚类 mode
│       ├─ 多语言技巧 → TechSinger flow matching (FMPP+CFGFMP)
│       └─ 自然语言控制 → FLAN-T5 prompt encoder + mode classifier
│
├─ mode 保留转换（SVC）
│   ├─ 保 content 换 timbre → HuBERT + VITS (So-VITS/RVC)
│   ├─ 显式技巧解耦 → GMVAE (Luo 2020)
│   └─ 保 mode 不丢失 → 检查 content encoder 是否剥离 technique
│
└─ 探索新架构
    ├─ SSL 表征 + 物理解码器 (DDSP head)
    ├─ Diffusion/Flow + mode embedding
    └─ CLAP 文本 prompt → mode 控制

**注（来自 `paper/notes/_ad_hoc/fluid_fan2024.md` §B）**：Fluid (Fan 2024) 给出
vision-AR scaling 的方法论——"continuous token + random order + diffusion head
是 369M 打败 20B 的关键"。在 voice 场景对应：
- mel-spec = continuous token（与 VQ-phoneme 比，scaling 优势已实证）
- "按频段显著性采样" = random order（避免 onset→mode 因果链）
- 6-layer diffusion head = 输出分布模型（替代 softmax + CE）
→ 在 Hinrichs 上跑 MAR-style 实验是 §18 第一个"语音可迁移"具体 actionable。
```

---

## 18. 研究空白与机会

| 空白 | 现状 | 你的优势 / AI 方向 |
|------|------|-------------------|
| CVT 公开数据 | 仅 Hinrichs 3752 样本 | IPhone 1916 + 教材扩充 + Leppävuori MRI (4 mode 物理 GT, N=4) |
| CVT → 条件生成 | TechSinger 用不同技巧体系 | **mode embedding → DDSP/Flow 参数** |
| CVT 条件 SVC | RVC 不保留 technique | ContentVec + mode-adversarial |
| CVT ↔ EVT 统一标签 | 无映射论文 | cross-walk + 联合训练 |
| SSL + CVT | voice2mode 是 Sundberg 非 CVT | **已做 HuBERT/MERT benchmark**；早期层 (low/mid layer) 是 sweet spot（~95.7% on Sundberg）；混淆矩阵显示 neutral ↔ breathy 难分；SSL early-layer 思路直接迁移到 Hinrichs |
| 帧级 mode 检测 | 多数论文 clip 级 | 滑窗 + 时序模型 (J-POP 2022) |
| CLAP 文本控制 CVT | 未探索 | "sing in Edge mode" prompt |
| 跨歌手泛化 | Sol/Hinrichs LOO <75% | ensemble LR+LGBM ~0.70 |
| AR scaling in voice | 没人跑过 369M-1B 自回归 |
| **SSL early-layer on Hinrichs** | voice2mode 在 Sundberg 95.7% 未在 CVT 验证 | 借 voice2mode 范式在 Hinrichs 4-mode 跑 SSL early-layer baseline；预期 +5-10% vs 你 current 0.70 (具体见 `notes/Tier_A_core/voice2mode2026.md` §B) |
| **CVT MRI 物理约束** | Leppävuori N=4 MRI 未用作 ML 约束 | 把 15 个解剖测量作 hard/soft constraint 加到分类 head（loss: L = L_CE + λ·L_anatomy）；novel 角度 |
| **Laryngeal tilt 物理指纹** | aaen2019 reduced density = EGG CQ↓ + LTAS H7-H20↓ + SPL↓ 未被自动化 | 在你 Hinrichs 特征上加 CQ / Qx + LTAS-H7H20 比值作维度特征；预期能区分 strong/weak consensus 物理机制 |
| **TechSinger prompt 控制** | TechSinger 7 技巧 ≠ CVT 4-mode | 训练 FLAN-T5 输入 "Neutral singing" / "Edge metallic" → mode embedding；用 prompt-based SVC 控制 | **Fluid (Fan 2024) 启示**：continuous token + random order + diffusion head 在 vision 已证可 scale——同思路在 Hinrichs 上跑 1B 模型可突破 85%+（见 `notes/_ad_hoc/fluid_fan2024.md` §B1 Action 1） |
| 歌曲级连续分析 | 多数 sustained vowel | `song_analyzer.py` 原型 |
| 歌唱质量客观评测 | SingMOS 为主 | `tang2025singmospro` 验证分类/合成 perceptual 质量 |

---

## 19. 检索与扩展策略

### Semantic Scholar 批量查询

```
"Complete Vocal Technique" OR "vocal mode" AND (acoustic OR classification)
"Estill Voice Training" AND (acoustic OR glottal)
phonation mode AND singing AND (classification OR dataset)
HuBERT OR MERT AND (singing OR voice quality)
differentiable digital signal processing AND (singing OR voice)
flow matching AND (singing OR speech synthesis)
ContentVec AND voice conversion
CLAP AND vocal technique
```

### 追引用链

```
hinrichs2026cvt_dataset
  → sol2023cvt_xgboost
    → aaen2021deconstructing_timbre
      → mcglashan2017overdrive_edge / thuesen2017curbing
        → brixen2012acoustic_detection (AES 系列)
```

### 推荐阅读顺序

| 阶段 | 文献 | 时间 |
|------|------|------|
| 1. 建标签 | `aaen2021deconstructing_timbre`, `mcglashan2017overdrive_edge`, `yanagisawa1989aryepiglottic`, `fantini2017estill`, `barone2019estill_acoustic` | 1 周 |
| 2. 建分类 | `sol2023cvt_xgboost`, `hinrichs2026cvt_dataset`, `voice2mode2026` | 1 周 |
| 3. 扩展 | `techsinger2025`, `zhang2024gtsinger`, `golf2023`, `reddy2024wsn_phonation` | 1 周 |
| 4. 评估 | `tang2025singmospro`, `humphrey2019singing_analysis`, `pan2025synthetic_singers` | 1 周 |
| 5. 工具链 | `yamamoto2023nnsvs`, `sovits_svc2023`, `wei2023rmvpe` | 按需 |

---

## 附录：BibTeX Key 速查表

<details>
<summary>点击展开全部 Key</summary>

```
# A. CVT 实证
mcglashan2017overdrive_edge, thuesen2017curbing, aaen2017rough_effects,
aaen2019laryngeal_tilt, aaen2019air_added, aaen2021deconstructing_timbre,
aaen2021extreme_effects, aaen2022extreme_vocals_health, leppavuori2021mri_vocal_modes,
aaen2024timbre_assessment, aaen2024density_tilt, aaen2024effects_taxonomy,
brixen2012acoustic_detection, brixen2013acoustical_characteristics, brixen2014onset_features,
mcglashan2023cvt4mtd

# B. CVT ML
sol2023cvt_xgboost, hinrichs2026cvt_dataset, voice2mode2026

# C. EVT
yanagisawa1989aryepiglottic, fantini2017estill, barone2019estill_acoustic,
fric2023estill_laryngoscopy, grillo2021gvptm_evt

# D. Phonation
proutskova2012phonation_dataset, proutskova2013phonation_detection,
rouas2016phonation_modes, stoller2016phonation_classification,
kadiri2018phonation_sffcc, kadiri2020phonation_review,
access2023phonation_mps, borsky2017modal_nonmodal, kreiman2015intraspeaker,
reddy2024wsn_phonation, liu2025vocal_strain, saldias2024twang

# E. Register
mehta2020mixed_chest_falsetto, signals2025register_classification, kim2025avra_register

# F. Datasets
wilkins2018vocalset, annotated_vocalset2022, svqtd2022,
zhang2024gtsinger, wang2022opencpop, zhang2022m4singer, dai2023singstyle111,
huang2021opensinger, liu2022popcs, liu2022nsvb, sharma2021nhss, lee2020kvt

# M. 声学分析工具 (Tier A+B)
alku2011gif_review, kim2018crepe, morise2016world, eyben2016egemaps,
alku1992iaif, fant1985lf, kreiman2012voice_quality, garellek2016voice_quality,
eyben2010opensmile, morise2017harvest

# G. VocalSet ML
dcnn_vocalset2022, fazekas2020vocal_timbre, musa_voice2026, yamamoto2023primadnn

# H. SSL
humphrey2019singing_analysis, mert2023, ssl_svc2023, arc_cpc_svc2022,
codecmos2025, pssqa2024

# I. Source-Filter
roebe2012excitation_svs, arnela2019mri_fem, taslp2024formant_tuning,
golf2023, sifisinger2024, sifigan2025, hifiglot2024

# J. Controllable Synthesis
gst2018, scvalle2023, techsinger2025, zhang2024tcsinger, zhang2024stylesinger,
shi2024ace, expressive_tts_review2024

# K. Imaging
bresch2010rtmri_soprano, echternach2015high_f0, sorensen2017mri_database,
rtmri_toolbox2024

# L. Reference
henrich2008voice_quality_terminology, sadolin2013cvt, sundberg1987science,
sundberg2004pressedness

# V. Tier A 综述/评测 (AI 库)
pan2025synthetic_singers, tang2025singmospro, santos2026asa_survey

# W. Tier A 工具链/SVC (AI 库)
zhang2024tcsinger, yamamoto2023nnsvs, hono2021sinsy, shi2022muskits,
lu2020xiaoicesing, yamamoto2020parallel_wavegan,
sovits_svc2023, wei2023rmvpe, liu2024seedvc, qin2023openvoice

# X–AB. Tier B (AI 库)
shen2023naturalspeech2, borsos2023audiolm, agostinelli2023musiclm,
zhang2023speechtokenizer, du2024cosyvoice, ren2025reflowvc, choi2023diffhiervc,
le2023voicebox, li2023freevc, zhang2024stylesinger, shi2024ace,
saeki2022utmos, reddy2021dnsmos, phukan2025batch, huang2023svcc,
song2023dspgan, choi2021nansy, choi2022nansypp, choi2024dddmvc

# Tier B 声学/数据 (核心库)
alku1992iaif, fant1985lf, kreiman2012voice_quality, eyben2010opensmile,
morise2017harvest, huang2021opensinger, liu2022popcs, liu2022nsvb,
sharma2021nhss, lee2020kvt, yamamoto2023primadnn, garellek2016voice_quality

# AC–AF. Tier C (核心库 MIR/HMM/病理 + AI 库 TTS)
korzeniowski2016deep_chroma, meseguerbrocal2018dali, paulus2010music_structure,
bock2016beat_downbeat, kenmochi2007vocaloid, oura2010sinsy_hmm, zen2009hts,
bonada2003sample_singing, orozco2014parkinson_corpus, maryn2009voice_quality,
little2007voice_disorder, huckvale2021voice_disorder,
ren2021fastspeech2, kim2020glowtts, tan2022naturalspeech, li2019transformer_tts
```

</details>

---

*本文档随项目进展更新。如有新论文，追加到 `cvt_evt_literature.bib` 并在对应章节补充一行即可。*
