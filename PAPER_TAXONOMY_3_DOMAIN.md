# CVT/EVT 论文三大领域分类整理

> **范围**: 同一 198 篇库（核心 102 + AI 96），按**应用领域 × 方法论**重新归类  
> **生成日期**: 2026-07-09  
> **关联**: [`CVT_EVT_LITERATURE_SURVEY.md`](./CVT_EVT_LITERATURE_SURVEY.md)（按 A–AF 字母编号）、[`cvt_evt_literature.bib`](./cvt_evt_literature.bib)、[`cvt_evt_literature_ai.bib`](./cvt_evt_literature_ai.bib)  
> **目的**: 比综述的"字母编号"更符合**读论文时大脑的导航逻辑**——你想找"医学期刊里关于 CVT 的"vs"AI 顶会里关于 SVS 的"vs"音频算法里关于声门分析的"

---

## 目录

1. [分类维度说明](#1-分类维度说明)
2. [医学 / 声乐领域](#2-医学--声乐领域-med--vocal-pedagogy)
3. [音频算法](#3-音频算法-audio--signal-processing)
4. [AI 模型](#4-ai-模型-deep-learning--generative-models)
5. [跨领域映射](#5-跨领域映射-cross-domain-mapping)
6. [voice_models 项目 pull-list](#6-voice_models-项目-pull-list)

---

## 1. 分类维度说明

### 1.1 三大领域定义

| 领域 | 核心问题 | 主要 venue | 你的关切 |
|---|---|---|---|
| **医学 / 声乐** | CVT/EVT 模式的**生理机制**是什么？声带 + 喉部 + 声道如何调整？| J Voice, Logopedics, Folia Phoniatr, JASA, J Speech Lang Hear Res | **理解 CVT 5 维框架**、作术语论证 |
| **音频算法** | 怎么**测量 + 建模**歌声信号？特征、提取、分析合成 | Interspeech, ICASSP, EUSIPCO, Speech Communication | **45 维手工特征 + EGG/LTAS pipeline** |
| **AI 模型** | 怎么用深度学习 / 大模型 / 生成模型做**分类 + 合成 + 转换** | AAAI, NeurIPS, ICML, ISMIR, TASLP, IEEE SPM | **SSL baseline + SVS/SVC 系统** |

### 1.2 与综述 A–AF 编号的对应

| 综述分类 | 三大领域对应 | 篇数 |
|---|---|---|
| A (CVT 生理/声学实证) | **医学/声乐** | 16 |
| B (CVT 自动分类/ML) | **AI 模型** | 3 |
| C (EVT) | **医学/声乐** | 5 |
| D (发声模式/音质) | **医学/声乐** + **音频算法** | 11 |
| E (声区/Register) | **医学/声乐** | 3 |
| F (公开数据集) | 横跨三类 | 12 |
| G (VocalSet 技巧分类) | **AI 模型** | 4 |
| H (SSL/深度学习) | **AI 模型** | 6 |
| I (源-滤波器) | **音频算法** | 9 |
| J (可控合成) | **AI 模型** | 5 |
| K (声道成像) | **医学/声乐** | 4 |
| L (术语/教材) | **医学/声乐** | 4 |
| M (声学分析工具) | **音频算法** | 9 |
| N (声学补遗) | **音频算法** + **AI 模型** | 6 |
| O (可微 DSP) | **AI 模型** + **音频算法** | 6 |
| P (SSL/基础模型) | **AI 模型** | 9 |
| Q (神经声码器) | **AI 模型** + **音频算法** | 7 |
| R (SVS) | **AI 模型** | 11 |
| S (SVC) | **AI 模型** | 16 |
| T (表达性/生成范式) | **AI 模型** | 12 |
| U (通用 AI 架构) | **AI 模型** | 10 |
| V (Tier A 综述/评测) | 横跨 | 3 |
| W (Tier A 工具链) | **AI 模型** | 5 |
| X (Tier B 大模型/Token) | **AI 模型** | 5 |
| Y (Tier B 扩散/Flow VC) | **AI 模型** | 5 |
| Z (Tier B 评测) | **AI 模型** | 4 |
| AA (Tier B 分析合成) | **音频算法** | 2 |
| AB (Tier B 扩展数据/技巧) | **AI 模型** | 3 |
| AC (Tier C MIR) | （AI 旁支，不进三大类） | 4 |
| AD (Tier C TTS) | **AI 模型**（边缘） | 4 |
| AE (Tier C HMM-SVS) | **音频算法**（历史） | 4 |
| AF (Tier C 病理嗓音) | **医学/声乐**（边缘） | 4 |

**统计**：医学/声乐 ≈ **45 篇** / 音频算法 ≈ **35 篇** / AI 模型 ≈ **110 篇** / 横跨 ≈ **5 篇**

---

## 2. 医学 / 声乐领域 (Med & Vocal Pedagogy)

> **目的**: 理解 CVT/EVT 的物理 + 解剖 + 教学法基础  
> **代表性 venue**: Journal of Voice, Logopedics Phoniatrics Vocology, Folia Phoniatrica, JASA, J Speech Lang Hear Res  
> **对你项目的价值**: ① 标签语义 ② 物理 anchor ③ 论文术语论证 ④ 与 MRI/喉镜数据集互证

### 2.1 CVT 核心实证（金属模式 + 喉镜证据链）

| Bibkey | 年份 | 贡献 | 与你项目 |
|---|---|---|---|
| `mcglashan2017overdrive_edge` | 2017 | OD/Edge 配对：5 维 4 H reject，喉镜可见差异 | ★★★★★ 必读 |
| `thuesen2017curbing` | 2017 | Curbing "metallic in-between"，与 OD/Edge 配对 | ★★★★★ |
| `aaen2017rough_effects` | 2017/20 | Distortion/Growl/Grunt 喉镜可识别 | ★★★ |
| `aaen2019laryngeal_tilt` | 2019 | Laryngeal tilt = reduced density 物理机制 | ★★★★★ |
| `aaen2019air_added` | 2019 | 加气声 (Air Added) EGG + 声学量化 | ★★★★ |
| `aaen2021deconstructing_timbre` | 2021 | **5 维音色框架**：mode/metal/density/larynx/coloring | ★★★★★ |
| `aaen2021extreme_effects` | 2021 | 32 名专业歌手极端效果 EGG 测量 | ★★★★ |
| `leppavuori2021mri_vocal_modes` | 2021 | 4 mode MRI 几何 GT（N=4, 15 测量） | ★★★★★ |
| `aaen2024timbre_assessment` | 2024 | 4 种 timbre 评估模型的人类一致性对比 | ★★★★ |
| `aaen2024density_tilt` | 2024 | 密度 ↔ 喉倾斜 ↔ EGG，跨响度条件 | ★★★★ |
| `aaen2024effects_taxonomy` | 2024 | 声门上振动效果新分类体系 | ★★★ |

### 2.2 早期声学探测（AES 边界）

| Bibkey | 年份 | 贡献 |
|---|---|---|
| `brixen2012acoustic_detection` | 2012 | 首次系统尝试声学检测 vocal modes |
| `brixen2013acoustical_characteristics` | 2013 | 四模式声学特征描述 |
| `brixen2014onset_features` | 2014 | **起音 (onset)** 对 mode 感知的关键作用 |

### 2.3 EVT（Estill Voice Training）

| Bibkey | 年份 | 贡献 |
|---|---|---|
| `yanagisawa1989aryepiglottic` | 1989 | aryepiglottic constriction → ringing quality；EVT 奠基喉镜证据 |
| `fantini2017estill` | 2017 | EVT 证书歌手在扰动控制、频谱能量分布上显著优于对照 |
| `barone2019estill_acoustic` | 2021 | Slack/Thick/Thin/Stiff 四条件声学+气动验证；88.1% 准确率 |
| `fric2023estill_laryngoscopy` | 2023 | 高速喉镜 + GAT（Frič et al.）；Belt 与 aryepiglottic sphincter 相关 |
| `grillo2021gvptm_evt` | 2021 | GVPTM + EVT stimulability；N=82 师范生嗓音预防 RCT |

### 2.4 平行发声模式 / 音质理论

| Bibkey | 年份 | 贡献 |
|---|---|---|
| `proutskova2012phonation_dataset` | 2012 | 首个歌唱 phonation 公开数据集（Sundberg 4-mode） |
| `proutskova2013phonation_detection` | 2013 | IAIF + 6 维 glottal 参数 + RBF-SVM, 4-class 65% |
| `rouas2016phonation_modes` | 2016 | 声学+glottal 描述符，~80% 识别率 |
| `stoller2016phonation_classification` | 2016 | 神经网络 + 互信息特征选择，F1 > 0.85 |
| `kadiri2018phonation_sffcc` | 2018 | 激励源特征 + SFFCC |
| `kadiri2020phonation_review` | 2020 | 综述 |
| `access2023phonation_mps` | 2023 | 调制功率谱 (MPS)，优于 glottal 参考特征 |
| `borsky2017modal_nonmodal` | 2017 | 模态/非模态 + EGG |
| `kreiman2015intraspeaker` | 2015 | 声学 vs 感知音质变异 |
| `reddy2024wsn_phonation` | 2024 | WSN 特征，phonation +9% |
| `liu2025vocal_strain` | 2025 | WSN+eGeMAPS，歌唱紧张度 86% |
| `saldias2024twang` | 2024 | Twang 感知相关频谱特征 |

### 2.5 声区 / Register / Mix Voice

| Bibkey | 贡献 |
|---|---|
| `aaen2019laryngeal_tilt` | CVT density 替代 CT-TA "mix" 概念 |
| `mehta2020mixed_chest_falsetto` | chest/mix/falsetto 多参数 glottal 研究 |
| `signals2025register_classification` | XGB + DE 优化，chest/mix/head 97.6% |
| `kim2025avra_register` | 男声流行歌曲 register 分类 + AVRA 软件 |

### 2.6 临床延伸

| Bibkey | 说明 |
|---|---|
| `mcglashan2023cvt4mtd` | CVT 用于肌紧张性发声障碍 (MTD) 的可行性研究 |
| `orozco2014parkinson_corpus` | 50 PD + 50 HC 西语语料 |
| `maryn2009voice_quality` | 音质声学指标 meta-analysis |
| `little2007voice_disorder` | 非线性 recurrence + SVM |
| `huckvale2021voice_disorder` | Saarbrücken Voice Database 评测 |

### 2.7 综述 / 教材

| Bibkey | 贡献 |
|---|---|
| `humphrey2019singing_analysis` | IEEE SPM 综述：源-滤波器 + MFCC + fluctogram |
| `sadolin2000complete_vocal_technique` | CVT 原始教材 |
| `sundberg1987science_singing` | Sundberg 经典声学教材 |
| `henrich2006register_garcia` | Register 术语历史（Garcia → 现代） |
| `kochisjennings2014ct_ta_emg` | CT/TA EMG 实验（推翻 mix register 假设） |
| `chhetri2014canine_ta_ct` | canine TA-CT 共激活非线性 |
| `alzamendi2024mri_ta_ct` | MRI 模型验证 TA-CT 共激活 |
| `pan2025synthetic_singers` | IJCNLP-AACL 2025 SVS 全景综述 |
| `santos2026asa_survey` | ASA/SIP 30+ 年综述 |

---

## 3. 音频算法 (Audio / Signal Processing)

> **目的**: 怎么把歌声信号变成可分析的**特征 + 重建**  
> **代表性 venue**: IEEE/ACM Trans. Audio Speech Lang Process, Speech Communication, J Acoust Soc Am, ICASSP, Interspeech, EUSIPCO  
> **对你项目的价值**: ① 45 维手工特征的物理意义 ② 声门参数计算 ③ 分析合成 pipeline ④ vocoder 选择

### 3.1 声门源分析（IAIF / GIF / LF 模型）

| Bibkey | 贡献 |
|---|---|
| `alku2011gif_review` | GIF 方法论综述 |
| `alku1992iaif` | IAIF 原始 |
| `fant1985lf` | LF 模型 |
| `juvela2019differentiable_glot` | 可微 glottal 模型 |
| `valin2019lpcnet` | LPC + 小型 NN |
| `golf2023` | Glottal wavetable + LPC（歌唱专用） |
| `chiu2008glotcal_source` | 声门源估计 |
| `kadiri2018phonation_sffcc` | 激励源特征 + SFFCC |
| `millgard2016flow_glottogram` | 流动声门图 |

### 3.2 特征工程工具（特征族 + 提取）

| Bibkey | 贡献 |
|---|---|
| `eyben2010opensmile` | openSMILE 工具 |
| `eyben2016egemaps` | eGeMAPS 标准 88 维 |
| `kim2018crepe` | CNN F0 提取 |
| `wei2023rmvpe` | U-Net + GRU 多声部 F0 |
| `morise2017harvest` | Harvest F0 |
| `morise2016world` | WORLD 参数化分析（F0/MGC/BAP） |
| `kreiman2012voice_quality` | 音质经典 |
| `garellek2016voice_quality` | spectral slope + voice quality |
| `reddy2024wsn_phonation` | WSN 小波散射 |
| `access2023phonation_mps` | MPS 调制功率谱 |

### 3.3 源-滤波可微合成

| Bibkey | 贡献 |
|---|---|
| `engel2020ddsp` | DDSP（谐波+噪声+滤波器） |
| `colon2023ddsp_review` | 综述 |
| `wang2019neural_source_filter` | Neural source-filter |
| `taslp2024formant_tuning` | MRI → 迭代调 formant |
| `hifiglot2024` | 可微 resonant filter |
| `sifigan2025` | Source-Filter HiFi-GAN |
| `sifisinger2024` | F0 source + mcep filter |
| `arnela2019mri_fem` | MRI → 3D FEM |

### 3.4 分析合成 / 声码器

| Bibkey | 贡献 |
|---|---|
| `kong2020hifigan` | HiFi-GAN |
| `kong2020hifisinger` | HiFiSinger |
| `yamamoto2020parallel_wavegan` | Parallel WaveGAN |
| `lee2023bigvgan` | BigVGAN 44.1kHz |
| `song2023dspgan` | DSP 监督 GAN vocoder |
| `defossez2022encodec` | EnCodec neural codec |
| `zeghidour2021soundstream` | SoundStream |
| `oord2016wavenet` | WaveNet |
| `choi2021nansy` | NANSY 分析合成 |
| `choi2022nansypp` | NANSY++ 统一 VC/TTS/SVS |
| `morise2016world` | WORLD 系 |

### 3.5 早期参数 / 拼接合成（历史 AE）

| Bibkey | 贡献 |
|---|---|
| `kenmochi2007vocaloid` | Vocaloid 商业拼接 |
| `oura2010sinsy_hmm` | HMM Sinsy |
| `zen2009hts` | HTS 工具包综述 |
| `bonada2003sample_singing` | 谱拼接 SVS |

---

## 4. AI 模型 (Deep Learning & Generative Models)

> **目的**: 怎么用深度学习做**分类 + 合成 + 转换 + 评测**  
> **代表性 venue**: AAAI, NeurIPS, ICML, ICLR, Interspeech, ICASSP, TASLP, IEEE SPM, ISMIR  
> **对你项目的价值**: ① SSL baseline ② SVS/SVC 系统架构 ③ 评测指标 ④ prompt/control 设计

### 4.1 CVT 自动分类（B + Sol/Hinrichs 核心）

| Bibkey | 贡献 |
|---|---|
| `sol2023cvt_xgboost` | XGBoost + 4 类手工特征，Metal 88.7% F1, 4-mode 69.2% F1 |
| `hinrichs2026cvt_dataset` | ResNet18 81.3% / Pret. ResNet34 95.3% (5-fold mic-grouped) |
| `voice2mode2026` | HuBERT 早期层 ~95.7% on Sundberg 4 phonation |
| `techsinger2025` | Squeezeformer technique detector (Flow Matching 生成侧) |

### 4.2 VocalSet 技巧分类（G）

| Bibkey | 贡献 |
|---|---|
| `dcnn_vocalset2022` | Deformable CNN + VocalSet |
| `musa_voice2026` | CLAP/Whisper PMT/TMT |
| `kurihara2022jpop_technique` | 时序技巧检测 |
| `yamamoto2023primadnn` | J-POP 17 技巧检测 |

### 4.3 自监督学习（SSL 表征 + 基础模型）

| Bibkey | 贡献 |
|---|---|
| `baevski2020wav2vec2` | wav2vec 2.0 |
| `hsu2021hubert` | HuBERT |
| `chen2022wavlm` | WavLM |
| `radford2023whisper` | Whisper |
| `qian2022contentvec` | ContentVec 说话人解耦 |
| `wu2023clap` | CLAP 文本-音频 |
| `mert2023` | MERT 音乐预训练 |
| `codecmos2025` | w2v2 + Neural Codec |
| `pssqa2024` | SSL + pitch/spectrum |

### 4.4 通用 AI 架构（U）

| Bibkey | 贡献 |
|---|---|
| `vaswani2017transformer` | Self-Attention |
| `gulati2020conformer` | Conv + Transformer |
| `he2016resnet` | 残差 CNN |
| `dosovitskiy2021vit` | ViT |
| `ho2020ddpm` / `song2021scorebased` | 扩散模型 |
| `lipman2023flowmatching` | Flow Matching |
| `kingma2014vae` | VAE |
| `gst2018` | GST 风格 token |
| `li2021residual_phonation` | Residual Attention CNN, phonation 94.58% |
| `luo2020svc_disentangled` | GMVAE 解耦 singer/technique |

### 4.5 SVS 歌唱合成（R + J）

| Bibkey | 贡献 |
|---|---|
| `techsinger2025` | Flow matching + 7 技巧控制 |
| `zhang2024tcsinger` | TCSinger 零样本多风格 |
| `zhang2024stylesinger` | StyleSinger 域外风格 |
| `yamamoto2023nnsvs` | NNSVS 工具包 |
| `lu2020xiaoicesing` | XiaoiceSing WORLD |
| `hono2021sinsy` | Sinsy 开源 |
| `shi2022muskits` | Muskits 端到端 |
| `shi2024ace` | ACE 数据集 |
| `liu2022diffsinger` | DiffSinger shallow diffusion |
| `zhang2022visinger2` | VITS + DDSP |
| `yu2023ddsp_svc` | DDSP-based SVC |
| `chen2020hifisinger` | HiFiSinger GAN |

### 4.6 SVC / VC 语音转换（S）

| Bibkey | 贡献 |
|---|---|
| `kim2021vits` | VITS VAE+GAN+flow |
| `liu2021softvc` | Soft speech units |
| `sovits_svc2023` | So-VITS 工程主流 |
| `qian2019autovc` | AutoAE 解耦 |
| `zhang2023retrievalvc` | RVC FAISS 检索 |
| `liu2022diffsvc` | DiffSVC |
| `liu2024seedvc` | Diffusion Transformer |
| `qin2023openvoice` | OpenVoice 即时克隆 |
| `le2023voicebox` | Voicebox flow matching |
| `ren2025reflowvc` | Rectified flow VC |
| `li2023freevc` | 无文本 one-shot |
| `choi2023diffhiervc` | 层级扩散 |
| `choi2024dddmvc` | DDDM 解耦扩散 |
| `ssl_svc2023` | SSL + HiFi-GAN |
| `arc_cpc_svc2022` | CPC + reference |
| `nercessian2023realtime_svc` | DAW 插件实时 |

### 4.7 大模型 / 离散 Token（X）

| Bibkey | 贡献 |
|---|---|
| `shen2023naturalspeech2` | Codec + 扩散 TTS |
| `borsos2023audiolm` | 语义+声学 token LM |
| `agostinelli2023musiclm` | 文本→音乐 |
| `zhang2023speechtokenizer` | 层次 RVQ token |
| `du2024cosyvoice` | LLM + flow TTS |

### 4.8 扩散 / Flow VC（Y）

| Bibkey | 贡献 |
|---|---|
| `le2023voicebox` | 见 §4.6 |
| `ren2025reflowvc` | 见 §4.6 |
| `li2023freevc` | 见 §4.6 |
| `choi2023diffhiervc` | 见 §4.6 |
| `choi2024dddmvc` | 见 §4.6 |

### 4.9 评测 / 基准（Z）

| Bibkey | 贡献 |
|---|---|
| `saeki2022utmos` | MOS 预测 |
| `reddy2021dnsmos` | MOS 噪声场景 |
| `phukan2025batch` | SingMOS 融合 |
| `huang2023svcc` | SVCC 2023 |
| `tang2025singmospro` | SingMOS-Pro 基准 |
| `pan2025synthetic_singers` | SVS 综述（评测部分） |
| `santos2026asa_survey` | ASA/SIP 综述（评测部分） |

### 4.10 表达性 / 生成范式（T）

| Bibkey | 贡献 |
|---|---|
| `scvalle2023` | SC VALL-E |
| `expressive_tts_review2024` | 综述 |
| `fluid_fan2024` | Fluid (Fan 2024) AR scaling (单独 _ad_hoc) |
| 其他 T 类 | 见综述 §16.4 |

### 4.11 声码器 / 编解码（Q — AI 部分）

| Bibkey | 贡献 |
|---|---|
| `kong2020hifigan` | 见 §3.4 |
| `yamamoto2020parallel_wavegan` | 见 §3.4 |
| `lee2023bigvgan` | 见 §3.4 |
| `defossez2022encodec` | 见 §3.4 |
| `zeghidour2021soundstream` | 见 §3.4 |
| `oord2016wavenet` | 见 §3.4 |
| `song2023dspgan` | 见 §3.4 |

### 4.12 数据扩展 / 补充数据集（AB）

| Bibkey | 贡献 |
|---|---|
| `shi2024ace` | 见 §4.5 |
| `liu2022popcs` | PopCS 数据 |
| `liu2022nsvb` | NSVB PopBuTFy |

### 4.13 工具链（W）

| Bibkey | 贡献 |
|---|---|
| `yamamoto2023nnsvs` | 见 §4.5 |
| `hono2021sinsy` | 见 §4.5 |
| `shi2022muskits` | 见 §4.5 |
| `lu2020xiaoicesing` | 见 §4.5 |
| `yamamoto2020parallel_wavegan` | 见 §4.5 |

---

## 5. 跨领域映射 (Cross-Domain Mapping)

> 同一篇论文可被三类引用；这里列出**跨领域种子论文**（你做交叉创新时优先看）。

### 5.1 医学 → AI（用 AI 解医学问题）

| Bibkey | 跨域点 |
|---|---|
| `sol2023cvt_xgboost` | **医学 CVT 标签 + AI 分类器**（XGBoost + 手工特征） |
| `hinrichs2026cvt_dataset` | **医学 CVT 数据 + AI SSL baseline** |
| `voice2mode2026` | **医学 phonation + AI SSL 早期层** |
| `musa_voice2026` | **医学 VocalSet 17 技巧 + AI CLAP** |
| `li2021residual_phonation` | **医学 phonation + AI CNN** |
| `kurihara2022jpop_technique` | **医学 J-POP 技巧 + AI 时序模型** |
| `techsinger2025` | **医学 CVT 7 技巧 + AI flow matching 生成** |

### 5.2 音频算法 → AI（用 AI 改进算法）

| Bibkey | 跨域点 |
|---|---|
| `engel2020ddsp` | **音频 DSP + AI 可微合成** |
| `juvela2019differentiable_glot` | **声门源 + AI 可微建模** |
| `valin2019lpcnet` | **LPC 音频 + AI 神经网络** |
| `golf2023` | **glottal wavetable + AI LPC** |
| `taslp2024formant_tuning` | **共振峰调谐 + AI MRI 数据** |
| `sifigan2025` / `sifisinger2024` / `hifiglot2024` | **源-滤波 + AI HiFi-GAN 系** |
| `song2023dspgan` | **DSP 监督 + AI GAN** |

### 5.3 医学 → 音频算法（用算法测医学）

| Bibkey | 跨域点 |
|---|---|
| `proutskova2013phonation_detection` | **Sundberg phonation + IAIF 声门参数** |
| `rouas2016phonation_modes` | **phonation + glottal features** |
| `stoller2016phonation_classification` | **phonation + MI 特征选择** |
| `kadiri2018phonation_sffcc` | **phonation + SFFCC** |
| `access2023phonation_mps` | **phonation + MPS** |
| `reddy2024wsn_phonation` | **phonation + WSN 小波散射** |
| `liu2025vocal_strain` | **phonation + eGeMAPS** |

### 5.4 三大领域完整循环

```
        医学/声乐 ◄──── 音频算法 ────► AI 模型
              ▲                          │
              └──── 跨域创新 ←───────────┘
```

- **医学 → AI**：用 AI 解医学问题（**应用驱动**）
- **AI → 医学**：医学为 AI 提供标签和 ground truth（**数据驱动**）
- **音频算法 → AI**：AI 改进算法（**方法驱动**）
- **医学 → 音频算法**：算法测医学（**测量驱动**）

---

## 6. voice_models 项目 pull-list

> 按三大领域分类，列出**对你 voice_models 项目最直接有用**的论文

### 6.1 必读（医学/声乐 — 标签 + 物理 anchor）

1. `aaen2021deconstructing_timbre` — 5 维框架 = 特征工程骨架
2. `aaen2019laryngeal_tilt` — reduced density = laryngeal tilt + EGG CQ↓ + LTAS H7-H20↓
3. `leppavuori2021mri_vocal_modes` — 4 mode MRI 几何 GT
4. `mcglashan2017overdrive_edge` — OD/Edge 配对证据
5. `thuesen2017curbing` — Curbing 配对证据

### 6.2 推荐（音频算法 — 特征 + 测量）

6. `eyben2016egemaps` — 88 维标准（对标你的 45 维）
7. `morise2016world` — WORLD 参数化分析
8. `reddy2024wsn_phonation` — WSN 优于手工 glottal 特征
9. `alku2011gif_review` — IAIF/GIF 方法论综述
10. `access2023phonation_mps` — MPS 调制功率谱

### 6.3 推荐（AI 模型 — SSL baseline + 生成）

11. `voice2mode2026` — SSL early-layer baseline 范式
12. `techsinger2025` — Flow matching + Squeezeformer detector 架构
13. `hsu2021hubert` — HuBERT（SSL 基础）
14. `wu2023clap` — CLAP（文本 prompt 控制）
15. `lipman2023flowmatching` — Flow matching 基础
16. `le2023voicebox` — Voicebox flow matching 大规模生成

### 6.4 跨域种子（创新点）

17. `proutskova2013phonation_detection` — 跨域：医学 phonation + 音频 glottal + AI SVM
18. `sol2023cvt_xgboost` — 跨域：医学 CVT + 音频 4 类特征 + AI XGBoost
19. `hinrichs2026cvt_dataset` — 跨域：医学 CVT + 音频 4 mic + AI SSL baseline
20. `engel2020ddsp` — 跨域：音频 DSP + AI 可微（你的 mode 注入思路）

### 6.5 工程工具链（按需）

21. `yamamoto2023nnsvs` — SVS 工具链
22. `sovits_svc2023` — 工程 SVC 主流
23. `wei2023rmvpe` — RVC 默认 F0
24. `kong2020hifigan` — 通用声码器
25. `lee2023bigvgan` — 高保真声码器

---

## 7. 与综述 A–AF 的快速对照表

| 综述分类 | 三大领域 | 数量 |
|---|---|---|
| A CVT 实证 | 医学 | 16 |
| B CVT ML | AI | 3 |
| C EVT | 医学 | 5 |
| D 发声模式 | 医学 + 音频 | 11 |
| E Register | 医学 | 3 |
| F 数据集 | 横跨 | 12 |
| G VocalSet | AI | 4 |
| H SSL | AI | 6 |
| I 源-滤波 | 音频 | 9 |
| J 可控合成 | AI | 5 |
| K 声道成像 | 医学 | 4 |
| L 教材 | 医学 | 4 |
| M 分析工具 | 音频 | 9 |
| N 补遗 | 音频 + AI | 6 |
| O 可微 DSP | AI + 音频 | 6 |
| P SSL 基础 | AI | 9 |
| Q 声码器 | AI + 音频 | 7 |
| R SVS | AI | 11 |
| S SVC | AI | 16 |
| T 表达性 | AI | 12 |
| U 通用 AI | AI | 10 |
| V Tier A 综述 | 横跨 | 3 |
| W 工具链 | AI | 5 |
| X Tier B 大模型 | AI | 5 |
| Y Tier B 扩散 | AI | 5 |
| Z Tier B 评测 | AI | 4 |
| AA Tier B 分析合成 | 音频 | 2 |
| AB Tier B 数据 | AI | 3 |
| AC Tier C MIR | （旁支） | 4 |
| AD Tier C TTS | AI 边缘 | 4 |
| AE Tier C HMM | 音频历史 | 4 |
| AF Tier C 病理 | 医学边缘 | 4 |

**统计**：
- 医学/声乐领域 ≈ **45 篇** (23%)
- 音频算法 ≈ **35 篇** (18%)
- AI 模型 ≈ **110 篇** (56%)
- 横跨/旁支 ≈ **5 篇** (3%)

---

## 7b. bibkey 前缀统计（2026-07-09 实测）

> 由 `paper/tools/bibkey_prefix_stats.py` 生成；拆分到 **核心库** 与 **AI 库**。

### 核心库 `cvt_evt_literature.bib`（99 条，按作者姓+年份前缀）

| 前缀族 | 篇数 | 代表 |
|---|---|---|
| **aaen** | 12 | `aaen2017rough_effects` / `aaen2019laryngeal_tilt` / `aaen2021deconstructing_timbre` / `aaen2024timbre_assessment` / `aaen2024density_tilt` / `aaen2024effects_taxonomy` |
| **fantini** | 2 | EVT 系列 |
| **brixen** | 3 | AES 边界系列 |
| **mcglashan / thuesen** | 3 | OD/Edge/Curbing 配对 |
| **proutskova / rouas / stoller / kadiri / access** | 5 | phonation 系列 |
| **borsky / kreiman / saldias / mehta / signals / kim** | 6 | register / 音质 |
| **hinrichs / sol / voice2mode** | 3 | CVT 自动分类 |
| **wilkins / annotated / svqtd / dcnn / fazekas / musa / humphrey** | 7 | VocalSet / 数据 |
| **mert / ssl / arc / codecmos / pssqa** | 5 | SSL/深度 |
| **roebe / arnela / taslp / golf / sifisinger / sifigan / hifiglot** | 7 | 源-滤波可微 |
| **gst / scvalle / techsinger / expressive** | 4 | 可控合成 |
| **bresch / echternach / sorensen / rtmri** | 4 | rtMRI |
| **henrich / sadolin / sundberg** | 3 | 教材 |
| **alku / reddy / liu** | 4 | glottal + WSN |
| **kim / morise / eyben / kreiman / garellek** | 6 | 工具 |
| **zhang / wang / dai / huang / lee / yamamoto / sharma / liu** | 8 | 数据集 |
| **alku1992 / fant1985** | 2 | 历史 |
| **korzeniowski / meseguer / paulus / bock** | 4 | Tier C MIR |
| **kenmochi / oura / zen / bonada** | 4 | Tier C HMM-SVS |
| **orozco / maryn / little / huckvale** | 4 | Tier C 病理 |
| **合计** | **99** | |

### AI 库 `cvt_evt_literature_ai.bib`（96 条，按作者姓+年份前缀）

| 前缀族 | 篇数 | 代表 |
|---|---|---|
| **hsu** | 2 | `hsu2021hubert` + `hsu2021hubert_singing` （唯一同前缀 2 条）|
| **li / luo / kurihara / nercessian / yu / alonso / engel / colon / wang / juvela / valin / mor** | 12 | DDSP + 可微 |
| **baevski / chen / radford / baevski2022 / wu / qian / schneider** | 7 | SSL 基础 |
| **kong / lee / kumar / defossez / zeghidour / ren / song / defossez2022** | 8 | 声码器 |
| **liu / zhang / ren / chen / wang** (SVS) | 7 | SVS 模型 |
| **kim / liu / zhang / liu2 / popov / song / qian / casanova / wang2** | 8 | SVC/VC |
| **shen / ren / guo / lipman / ho / song / gulati / dosovitskiy / he / vaswani / oord / salimans / goodfellow / kingma / chen2 / devlin** | 16 | TTS / 通用架构 |
| **pan / tang / santos** | 3 | 综述 |
| **zhang / yamamoto / hono / shi / lu / yamamoto2 / sovits / wei / liu3 / qin** | 10 | 工具链 |
| **shen / borsos / agostinelli / zhang / du** | 5 | 大模型/Token |
| **ren / choi / le / li / zhang2 / shi** | 6 | 扩散 / Flow VC |
| **saeki / reddy / phukan / huang / song2** | 5 | 评测 |
| **choi / ren2 / kim2 / tan / li2** | 5 | TTS 边缘 |
| **choi / song2** (分析合成) | 2 | NANSY 系 |
| **合计** | **96** | |

### 跨库统计

- **总条目数**: 195（核心 99 + AI 96）
- **去重前缀数**: 194（仅 `hsu2021hubert` 出现 2 次，分别在 TASLP 和 Interspeech）
- **author 年份命名规范**: `{lastname_lowercase}{year}{keyword}`（覆盖率 ≈ 90%）
- **例外**: `annotated`, `dcnn`, `musa`, `ssl`, `arc`, `rtmri`, `gst`, `expressive`, `sovits`, `hifiglot`（无作者姓氏）

---

## 8. 行动建议

### 8.1 按领域优先级读

| 你的当前阶段 | 推荐领域 | 必读 |
|---|---|---|
| **建标签 + 物理 anchor** | 医学/声乐 | §2.1 CVT 核心实证（11 篇） |
| **建特征 pipeline** | 音频算法 | §3.1-3.2 声门 + 特征（20 篇） |
| **建分类器 / baseline** | AI 模型 | §4.1-4.3 CVT 分类 + SSL（15 篇） |
| **创新 (跨域)** | 跨域映射 | §5 + §6.4 跨域种子 |

### 8.2 三领域对照阅读建议

- **同一个 mode 在三个领域的视角**：
  - 医学视角：喉部 7 位点 + EGG + LTAS
  - 音频视角：声门源 + 频谱 + 谐波
  - AI 视角：SSL 早期层 + flow matching + 帧级分类
  → 你做 Hinrichs 4-mode 分类器时，**用 AI 模型 + 音频特征 + 医学 anchor** 三方互证

### 8.3 给跨域 paper 写作的提示

写"CVT-aware SVS"或"医学引导的 AI 分类"等跨域 paper 时：
1. **医学 grounding** — 引用 `aaen2021deconstructing_timbre` + `aaen2019laryngeal_tilt`
2. **音频 baseline** — 引用 `proutskova2013phonation_detection` + `access2023phonation_mps`
3. **AI 架构** — 引用 `voice2mode2026` + `techsinger2025` + `lipman2023flowmatching`
4. **数据集** — 引用 `hinrichs2026cvt_dataset` + `wilkins2018vocalset`
5. **评测** — 引用 `sol2023cvt_xgboost` (baseline) + `tang2025singmospro` (MOS)

---

*本文档由 CVT/EVT 论文分类整理工具生成；与综述 `CVT_EVT_LITERATURE_SURVEY.md` 互补——综述按 A–AF 字母分类，本文按三大领域分类。*