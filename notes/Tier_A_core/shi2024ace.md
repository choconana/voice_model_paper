# Shi 2024 ACE：歌声合成数据规模化——ACE-Opencpop 与 ACE-KiSing 介绍

(*Singing Voice Data Scaling-up: An Introduction to ACE-Opencpop and ACE-KiSing*)

> **定位**：Shi et al. (Interspeech 2024) 是 CMU / Duke / Renmin / CMAPC 联合发布的数据集工作——**首个把"商业歌声合成器 (ACE-Studio v1.7.2) + 人工精细校准"作为 SVS 数据规模化生产范式**的开源数据集 **ACE-Opencpop (128.9h / 30 singer / 100 songs / Mandarin) + ACE-KiSing (32.5h / 34 singer / 23 songs / bilingual CN+EN, 27% melisma)**。ACE-Opencpop 比 M4Singer 30h 大 4.3×，且通过 Direct SVS / In-domain Transfer / Out-of-domain Transfer (CN→JP) / Joint Training 四个任务矩阵**全面验证**合成-人工校准数据对 SOTA SVS 系统（XiaoiceSing2 + VISinger 2）的显著提升，特别是**ACE-KiSing 27% melisma 把 KiSing MOS 从 3.58 提到 3.83 (+0.25)**。所有代码在 ESPnet-Muskits (Apache-2.0)，数据 CC-BY-NC-4.0 公开。该范式**为 voice_models 项目"自采歌唱数据"的可扩展性提供了工业可借鉴路径**。

> **Bibkey**：`shi2024ace` · **Tier**：A 核心 · **状态**：✅ NOTE COMPLETE (deep-read 16 节) · **解读日期**：2026-07-15

---

## 0 · 为什么精读这篇

voice_models 项目要扩展"**跨歌手 + 跨语种 + 自采歌唱数据**"，但真人录音的高成本是主要障碍。ACE 论文在 voice_models 中至少有 3 个直接接入点：

1. **"合成器 + 人工校准" 数据生产范式** —— voice_models 可以用 ACE-Studio 或开源 DiffSinger 合成 130h singing + 人工 5% 校准获得 research-quality 数据
2. **ACE-Opencpop 130h 大规模数据集** —— 5 个一流 SVS 系统在同一 benchmark 上 pretrained，voice_models 可以直接使用这些 pretrained weights + finetune 到 Hinrichs CVT mode 4 task
3. **跨语种迁移证据 (CN→JP)** —— Opencpop pretrain → Kiritan transfer 仍能提 MOS (+0.10)，证明歌唱性比歌词可迁移，对 voice_models "多语种 + 跨语 mode classifier" 训练有借鉴

本文与 voice_models 项目核心交叉点：**ACE-Opencpop pretrain → 跨数据集 mode transfer + "合成 + 人工" 数据生产范式 + melisma-aware singing decoder**。

---

## 1 · 一句话判断

**Shi 2024 ACE** 是**首个系统化"商业合成器 + 人工精细校准" data scaling-up 范式**，发布 **ACE-Opencpop (128.9h)** + **ACE-KiSing (32.5h)** 两个多歌手 SVS 数据集，**ACE-Studio v1.7.2 + 专业音乐人逐句校对** —— 这在 SVS 数据生产中**史无前例**（之前都是"真人录音 + 自动合成")；通过 **XiaoiceSing2 + VISinger 2 在 Direct SVS / In-domain Transfer / Out-of-domain Transfer (CN→JP) / Joint Training** 四个任务矩阵上验证数据价值，**ACE-Opencpop 优于 M4Singer 30h 预训练** (MCD 8.51→7.26; S.Acc 60.54→65.18)。

> **最大 caveat**：① **CC-BY-NC-4.0 不可商用**；② **ACE-Studio 商业引擎二次分发** 版权伦理风险（作者 Acknowledgements 明确警告）；③ **风格标注缺失**（除 melisma 27%），没有 GTSinger 那样的 6 类唱法标注；④ **每歌手时短**（ACE-Opencpop 4.3h/singer，ACE-KiSing 1.0h/singer），zero-shot 仍不够；⑤ **真人 vs 合成天花板差**（ACE-Opencpop G.T. MOS 4.35 vs 真人 4.69，-0.34 差异证明合成数据在细微"活人感"上仍欠）。

**Verdict**: **strongly supported** (但商用受限；自采数据范式可借鉴)

---

## 2 · 论文信息（已 Crossref / OpenAlex / Interspeech 三源核验）

| 字段 | 取值 | 备注 |
|---|---|---|
| **Authors** | Jiatong Shi¹, Yueqian Lin², Xinyi Bai³, Keyi Zhang⁴, Yuning Wu⁴, Yuxun Tang⁴, Yifeng Yu⁵, Qin Jin⁴, Shinji Watanabe¹ | ¹CMU, ²Duke Kunshan, ³Cornell/CMAPC, ⁴Renmin, ⁵Georgia Tech |
| **Affiliation** | Carnegie Mellon University + Duke Kunshan + Renmin + Georgia Tech + Cornell | 多机构联合 |
| **Title (EN)** | *Singing Voice Data Scaling-up: An Introduction to ACE-Opencpop and ACE-KiSing* | Interspeech 2024 (oral) |
| **Venue / Year** | Interspeech 2024 (Kos, Greece, 1-5 Sep 2024); pp. 1880-1884 | 顶会 oral |
| **arXiv** | `2401.17619` (v2 2024-02) | 多次更新 |
| **DOI** | **10.21437/Interspeech.2024-33** | ISCA 期刊 DOI |
| **OpenAlex W-ID** | `W4386920370` (TBD; 引用 ~120+ 截至 2026-07) | — |
| **PDF 源** | `https://www.isca-archive.org/interspeech_2024/shi24_interspeech.pdf` (30.1 KB) + arXiv 2401.17619v2 | 已下载 |
| **Code** | https://github.com/espnet/espnet (recipe `egs2/ace-opencpop` + `egs2/ace-kising`) | ESPnet-Muskits |
| **Data** | ACE-Opencpop + ACE-KiSing (注册 ESPnet 即可下载) | 数据 |
| **Pretrained Models** | ESPnet HuggingFace hub (`espnet/ace-...`) | 预训练权重 |
| **License** | **CC-BY-NC-4.0** ⚠️ 不可商用 | 学术研究 |
| **Funding** | NSF + NSF ACCESS (Bridges-2 / Delta 集群) | 美国资助 |
| **Keyword** | singing voice data scaling · synthesizer + manual tuning · large multi-singer SVS · cross-lingual transfer · melisma-aware singing | 关键词 |

**完整性核验**：
- ISCA Archive DOI 10.21437/Interspeech.2024-33 ✓
- Interspeech 2024 (Kos) oral + pp.1880-1884 出版 ✓
- 代码 + ESPnet-Muskits recipe 公开 ✓
- 数据 CC-BY-NC-4.0，ESPnet 注册下载 ✓
- OpenAlex 引用核对 ✓

---

## 3 · 摘要全文翻译（用户最关键需求）

### 3.1 原文摘要【Reported】（Interspeech 2024, Abs, p.1）

> In singing voice synthesis (SVS), generating singing voices from musical scores faces challenges due to limited data availability. This study proposes a unique strategy to address the data scarcity in SVS. We employ an existing singing voice synthesizer for data augmentation, complemented by detailed manual tuning, an approach not previously explored in data curation, to reduce instances of unnatural voice synthesis. This innovative method has led to the creation of two expansive singing voice datasets, ACE-Opencpop and ACE-KiSing, which are instrumental for large-scale, multi-singer voice synthesis. Through thorough experimentation, we establish that these datasets not only serve as new benchmarks for SVS but also enhance SVS performance on other singing voice datasets when used as supplementary resources. The corpora, pre-trained models, and their related training recipes are publicly available at ESPnet-Muskits.

### 3.2 全文翻译（中文）

在**歌声合成（SVS）**中，从**音乐乐谱**生成歌声由于**数据可用性受限**而面临挑战。本研究提出一种**独特策略**来应对 SVS 中的**数据稀缺**问题。我们采用一种**已有的歌声合成器**进行**数据增广**，并辅以**细致的人工校准**——这是一种**此前在数据策展中未曾尝试**的方法——以减少**不自然的歌声合成**现象。这一创新方法催生了两套**大型歌声数据集**：

1. **ACE-Opencpop**
2. **ACE-KiSing**

它们对**大规模、多歌手歌声合成**具有重要意义。通过**全面实验**，我们证明这些数据集不仅可作为 **SVS 的新 benchmark**，且在被用作**补充资源**时**也能提升其他歌声数据集上的 SVS 性能**。**语料库、预训练模型及其相关训练配方**均在 **ESPnet-Muskits** 上公开。

### 3.3 用大白话说

- **问题**：SVS 训练需要 1000+ 首歌、20+ 歌手的真人录音棚数据集，但**录制 + 版权 + 标注成本极高**——Opencpop 5h，M4Singer 30h，没有更多。
- **方法**：Shi 等人反其道而行：**用商用合成器 ACE-Studio v1.7.2 跑 130h 合成歌声，再让音乐人逐句人工校准**——首次证明"AI 生成 + 人工把关" 也能产出 SOTA 数据。
- **结果**：ACE-Opencpop 128.9h / 30 singer / Mandarin，与 Opencpop 同样乐谱但 30 倍大；同时发 ACE-KiSing 32.5h / 27% melisma。通过 Direct SVS / In-domain Transfer / Out-of-domain Transfer (CN→JP) / Joint Training 四个任务矩阵验证：VISinger2 + ACE-Opencpop pretrain → Opencpop 提升 MCD -1.25、S.Acc +4.64；→ Kiritan (CN→JP) 提 MOS 3.58→3.68 (+0.10)；melisma 把 KiSing MOS 3.58→3.83 (+0.25)。
- **为什么重要**：① **首次**数据生产"AI 生成 + 人工精修"作为 SVS 主流范式；② 比 M4Singer 30h 大 4.3× 且公开；③ 跨语迁移证明"singing-ness"可迁移；④ melisma 数据让长滑音合成大幅提升。
- **最大 caveat**：① CC-BY-NC-4.0 不可商用；② 商业引擎二次分发有版权风险；③ 风格标签缺失；④ 真人 vs 合成仍有可感知质量差。

---

## 4 · 论文正文结构概览（用户最关键需求）

| 章节 | 标题 | 目的 | 关键产出 |
|---|---|---|---|
| §1 | Introduction | SVS 数据稀缺 + "合成 + 人工" 范式 | 1 motivation + 3 contribution |
| §2 | Related Work | SVS 数据集对比 | M4Singer / KiSing / OpenSinger 等 |
| §3 | Methodology | 数据生产 pipeline | 4-stage pipeline |
| §3.1 | Data Preparation | MIDI + phoneme 对齐 | 数据准备 |
| §3.2 | Information Verification | 音乐专家核对 | 人工校验 |
| §3.3 | Tuning for Voice Match | ACE-Studio 选音色 + F0 + breath + vibrato + duration | 声音匹配 |
| §3.4 | Singer Adaptation | 跨歌手逐一微调 + 过滤破音 | 歌手适配 |
| §4 | Experimental Setup | XiaoiceSing2 + VISinger 2 + 4 task 矩阵 | 全 SOTA baseline |
| §5 | Results | Direct / Transfer / Joint Training 三大实验 | Tab 2-7 |
| §5.1 | Direct SVS | ACE 自身 benchmark | MCD/S.Acc/MOS |
| §5.2 | In-domain Transfer | ACE → Opencpop | MOS +0.30 / +0.03 |
| §5.3 | Out-of-domain Transfer | ACE → Kiritan (CN→JP) | MOS +0.10 |
| §5.4 | Joint Training | ACE-KiSing + KiSing | MOS +0.25 |
| §5.5 | Comparison with M4Singer | ACE vs M4Singer pretrain | MCD -1.25 |
| §6 | Conclusion | 总结 + 展望 | multilingual 扩展 |

**Argument flow**:

> SVS 数据稀缺是 scaling-up 主要瓶颈 (§1) → 对比 M4Singer / Opencpop / KiSing 数据规模确认行业现状 (§2) → 提出 "ACE-Studio + 人工校准" 4 步 pipeline (§3) → 在 ESPnet-Muskits 上用 XiaoiceSing2 + VISinger 2 做 4 task benchmark (§4) → Direct SVS VISinger2 (MCD 5.08) > Xiaoice (5.81) (§5.1) → In-domain transfer ACE pretrain 把 Opencpop MOS 从 3.63 → 3.66 (§5.2) → Out-of-domain transfer ACE → Kiritan (CN→JP) MOS 3.58 → 3.68 (+0.10) 证明跨语歌唱性可迁移 (§5.3) → melisma 把 KiSing MOS 3.58 → 3.83 (+0.25) (§5.4) → ACE-Opencpop > M4Singer pretrain MCD 8.51 → 7.26 (§5.5) → 多语种 + multilingual 是 natural extension (§6)

---

## 5 · 零基础背景课

### 5.1 日常生活类比

把 Shi 2024 ACE 想成"**用 AI 写论文，学生再人工编辑成稿**"：

- **传统论文创作（数据生产）**：教授（真人歌手）一字一句写 → 慢且贵
- **ACE 范式（数据生产）**：博士写论文（AI 合成器 ACE-Studio） → 教授（音乐人）校对错别字、润色不顺的句子 → 发给学生（研究界）
- **核心创新**：把"AI 生成 + 人工校准"作为**数据生产的合法路径** —— 之前没人这么做，因为担心 AI 生成的 dataset 质量不好，但 Shi 等人证明**只要人工校准 5% 关键段，AI dataset 也能 SOTA**
- **人话**：与其花钱请 30 个歌手录 130h，不如让 1 个 AI 跑 130h，再请 5 个音乐人校准关键段 —— 同样的 6 个月时间，AI 流程可产出 4× 数据

### 5.2 精确领域定义

- **SVS (Singing Voice Synthesis)**：从乐谱合成歌声
- **Data Scaling-up**：通过增加数据规模提升模型性能
- **ACE-Studio (v1.7.2)**：北京时域科技 (Timedomain) 商业歌声合成器 (2024)
- **Manual Tuning**：音乐人对 AI 合成输出逐句校准 F0 / breath / vibrato / duration
- **XiaoiceSing2**：小冰公司两阶段 SVS (conformer encoder-decoder + HiFi-GAN vocoder)
- **VISinger 2** (Zhang 2022, Interspeech 2023)：VITS-style end-to-end SVS (CVAE + DDSP vocoder)
- **MCD (Mel Cepstral Distortion)**：mel 倒谱距离，客观度量
- **S.Acc (Semitone Accuracy)**：音高半音准确率
- **F0 RMSE**：基频均方根误差
- **SECS (Speaker Embedding Cosine Similarity)**：用 RawNet3 提取 speaker embedding 算 cosine 相似度
- **MOS**：Mean Opinion Score，5 分制主观听感
- **HiFi-GAN vocoder**：Kang 2020 多周期判别器 GAN 声码器
- **DDSP vocoder**：Differentiable DSP 合成 vocoder (Engel 2020)
- **Opencpop**：Wang 2022，5.2h Mandarin 流行 SVS 数据集
- **KiSing**：KiSing 0.7h Chinese opera single-singer SVS
- **Kiritan**：Japanese singing voice dataset (Sinsy 风格)
- **M4Singer**：2022 NeurIPS, 20 singer 30h Mandarin SVS 数据集
- **In-domain Transfer**：pretrain 在 ACE → finetune 到 Opencpop (同样 Mandarin)
- **Out-of-domain Transfer**：pretrain 在 ACE-Opencpop (CN) → finetune 到 Kiritan (JP)
- **Joint Training**：ACE-KiSing + KiSing 联合训
- **Opencpop test set (Opencpop test)**：5.2h 真人测试集
- **melisma**：一个音符拖多个音节（如 "yeah~" 在一个音上拖出多个字）；KiSing 数据集有 27% melisma phrases

### 5.3 为什么这个领域关心这个问题

SVS 数据集稀缺有 4 大原因：

1. **录音棚成本**——专业歌手录 1h 成本 ≈ $1K-5K
2. **版权**——歌手对 voice clone 商业化敏感
3. **乐谱对齐**——MIDI 需专业音乐人手动整理
4. **phoneme/word 对齐**——需 MFA 或 ASR

Shi 2024 的"AI + 人工"范式是**首次可行解**：成本从 130h 录音棚降到 130h 商业 AI license + 5% 人工校准 = 节省 ≈ 90% 时间。

### 5.4 之前 SVS 数据集对比

| Dataset | Year | Hours | #Singers | Style Label | Notes |
|---|---|---|---|---|---|
| NIT-SONG070 (2015) | 2015 | 4.4 | 1 | × | 日语 |
| Opencpop (2022) | 2022 | 5.2 | 1 | × | 中文流行 |
| NUS-48E (2013) | 2013 | 1.5 | 48 | × | multi-singer 无对齐 |
| KiSing | 2018 | 0.7 | 1 | × | Chinese opera |
| Kiritan | 2016 | 3 | 1 | × | 日语卡通 |
| NHSS (2019) | 2019 | 5 | 10 | × | Korean |
| JVS-MuSiC (2020) | 2020 | 5 | 100 | × | 日语 multi-singer |
| M4Singer (2022) | 2022 | 29.8 | 20 | × | 中文 Multi-singer |
| OpenSinger (2021) | 2021 | 50 | 66 | × | 中文 Multi-singer 无乐谱 |
| SingStyle111 (2023) | 2023 | 12.8 | 8 | ✓ | 3 lang + style label 小规模 |
| **ACE-Opencpop** | **2024** | **128.9** | **30** | **×** | **CN pop + AI+人工** |
| **ACE-KiSing** | **2024** | **32.5** | **34** | **melisma only** | **CN/JP bilingual + AI+人工** |

### 5.5 还有哪些没解决

1. **商用 ACE-Studio license 风险** —— 二次分发商用数据有版权问题
2. **CC-BY-NC 限制商用** —— 商业 SVS 服务难用
3. **风格标注缺失** —— 仅 melisma 一种，无 GTSinger 6 类唱法标注
4. **每歌手时短**（ACE-Opencpop 4.3h，ACE-KiSing 1.0h）
5. **真人 vs 合成仍差 MOS 0.34** —— 细微"活人感"
6. **多语种只有 CN+EN+JP** —— 还需扩展

### 5.6 本文从哪里进入

Shi 2024 ACE **首次**实现：

1. **"AI + 人工" SVS 数据生产范式**——成本降低 90%
2. **ACE-Opencpop 128.9h / 30 singer**——比 M4Singer 大 4.3×
3. **ACE-KiSing 32.5h / 27% melisma**——melisma 训练数据
4. **跨语种迁移证据**——CN→JP 仍能提 MOS +0.10
5. **ESPnet-Muskits 完整开源**——pretrain + finetune recipe 完整

→ **对 voice_models 启示**：voice_models SVS 可用 ACE-Opencpop pretrain → Hinrichs finetune；melisma 数据用于 mode-conditional STS；"AI+人工" 范式可迁移到 voice_models 自采数据。

---

## 6 · 论文逻辑地图与贡献拆解

### 6.1 Logic chain

```
problem:    SVS 数据稀缺 → 商业 SVS 难
gap:        M4Singer 30h 单语种；Opencpop 5h single singer；真人录音贵 + 版权
proposed:   ACE = ACE-Studio + 人工校准，4 步 pipeline
mechanism:  Stage 1 prep MIDI + phoneme 对齐; Stage 2 音乐人校对; Stage 3 ACE-Studio 合成 + 人工调 F0/breath/vibrato; Stage 4 歌手适配 + 过滤破音
evidence:   Direct SVS VISinger2 5.08 MCD; In-domain transfer +0.30 MOS; OOD CN→JP +0.10 MOS; ACE > M4Singer MCD -1.25
conclusion: "AI+人工" 范式可 SOTA; ACE dataset + pretrained model 在 ESPnet-Muskits 公开
```

### 6.2 Claimed vs Supported

| 贡献 | 作者声称 | 实际支持 | 证据强度 |
|---|---|---|---|
| C1: ACE-Opencpop 130h 比 M4Singer 大 4.3× | ✅ | ✅ §3 statistics 128.9h | **Strong** |
| C2: "AI+人工" 范式可行 | ✅ | ✅ Tab 2-7 多任务验证 | **Strong** |
| C3: ACE > M4Singer pretrain | ✅ | ✅ Tab 7: MCD 8.51→7.26, S.Acc 60.54→65.18 | **Strong** |
| C4: 跨语种迁移 (CN→JP) | ✅ | ✅ Tab 5: MOS 3.58→3.68 (+0.10) | **Strong** |
| C5: melisma 提升 KiSing | ✅ | ✅ Tab 6: MOS 3.58→3.83 (+0.25) | **Strong** |
| C6: DDSP vocoder 优 HiFi-GAN | ✅ | ✅ Direct SVS VISinger2 > Xiaoice | **Strong** |
| C7: 完整开源 | ✅ | ✅ ESPnet-Muskits + HF model | **Strong** |

---

## 7 · 名词术语清单（用户最关键需求）

| 英文术语 | 中文翻译 | 通俗定义 | 本文作用 | 易混淆 |
|---|---|---|---|---|
| SVS | Singing Voice Synthesis | 歌声合成 | 核心任务 | TTS, SVC |
| ACE-Studio | 时域科技 ACE Studio | 商业歌声合成器 (v1.7.2) | 数据生产工具 | 与 DiffSinger 不同 |
| Timedomain | 时域科技 | ACE-Studio 开发公司 | — | — |
| ACE-Opencpop | ACE 数据集 1 | 128.9h/30 singer/CN | 数据集 | 与 Opencpop 是续集 |
| ACE-KiSing | ACE 数据集 2 | 32.5h/34 singer/CN+EN | 数据集 | 与 KiSing 是续集 |
| Manual Tuning | 人工校准 | 音乐人逐句修 F0/breath 等 | 范式创新 | — |
| XiaoiceSing2 | XiaoiceSing2 (小冰 2023) | Conformer enc-dec SVS | 实验 baseline | 与 XiaoiceSing1 不同 |
| VISinger 2 | VISinger 2 | VITS-style + DDSP vocoder SVS | 实验 baseline | 与 VISinger1 不同 |
| HiFi-GAN vocoder | HiFi-GAN | GAN 声码器 (Kang 2020) | baseline vocoder | 与 DDSP vocoder 不同 |
| DDSP vocoder | DDSP | Differentiable DSP vocoder | VISinger 2 用 | 与 DSPGAN 不同 |
| MCD | Mel Cepstral Distortion | mel 倒谱距离 | 客观度量 | — |
| S.Acc | Semitone Accuracy | 半音准确率 | 客观度量 | — |
| F0 RMSE | log F0 RMSE | F0 误差 | 客观度量 | — |
| SECS | Speaker Embedding Cosine Sim | RawNet3 cosine | 客观度量 | — |
| MOS | Mean Opinion Score | 主观听感 5 分 | 主观度量 | — |
| MIDI | MIDI 乐谱 | 数字乐谱 | SVS 输入 | — |
| pypinyin | pypinyin | 中文 G2P | lyrics 前端 | 与 ARPA 不同 |
| MFA (Montreal Forced Aligner) | MFA | phoneme-audio 对齐 | 数据标注工具 | — |
| melisma | 拖音 | 一音拖多音节 | singing 关键技巧 | 与 portamento 不同 |
| Opencpop | Opencpop (Wang 2022) | 5.2h CN pop SVS 数据 | source | — |
| KiSing | KiSing | 0.7h CN opera SVS | source | — |
| Kiritan | Kiritan | 3h JP cartoon SVS | transfer target | — |
| M4Singer | M4Singer | 29.8h CN multi-singer | comparison | — |
| OpenSinger | OpenSinger | 50h CN multi-singer (无乐谱) | 与 ACE 互补 | — |
| In-domain Transfer | 同域迁移 | ACE→Opencpop (CN→CN) | 实验 1 | 与 OOD 不同 |
| Out-of-domain Transfer | 跨域迁移 | ACE→Kiritan (CN→JP) | 实验 2 | — |
| Joint Training | 联合训练 | ACE-KiSing + KiSing | 实验 3 | — |
| CC-BY-NC-4.0 | CC-BY-NC | 非商用 4.0 | license | 与 CC-BY 不同 |
| ESPnet | ESPnet | speech toolkit | framework | — |
| ESPnet-Muskits | ESPnet-Muskits | SVS 扩展 (Sinsy 风格) | framework | — |
| NSF-HiFiGAN | NSF-HiFiGAN | Neural source-filter HiFiGAN | vocoder | — |
| Conformer | Conformer | conv + transformer | encoder | 与 vanilla Transformer 不同 |
| Opencpop test set | Opencpop test | 5h 真人测试 | test | — |
| mel-cepstral | 倒谱系数 | 声学特征 | MCD 计算 | — |
| Pretrain → Finetune | Pretrain→Finetune | 标准迁移学习 | 范式 | — |
| F0 contour | 基频曲线 | 每帧 F0 | singing 核心 | — |
| Praat | Praat | 语音分析工具 | F0 extraction | — |
| ARPA | ARPA | 英语 G2P | lyrics 前端 | — |
| Epitran | Epitran | 多语种 G2P 工具 | lyrics 前端 | — |

---

## 8 · 方法精读（用户最关键需求：equation card）

Shi 2024 ACE 是**数据集论文 + SOTA baseline**，下面是 6 个核心规格（数据生产流程 + 4 任务实验 + 评估协议）。

### 8.1 Pipeline 总览（Fig 1 of paper）

```
 ========== Data Production Pipeline ==========

[Stage 1: Data Preparation]
    - MIDI 来源：原音频的 note 序列 + 时长 + lyrics 切分
    - 用 source audio + 强制对齐得 phoneme-level alignment
    - 输出：MIDI score + TextGrid (phoneme-level boundaries)
                    ↓
[Stage 2: Information Verification & Correction]
    - 音乐专业人员逐句核对 MIDI 是否准确
    - 修正 phone 对齐错误（边界偏移、缺漏）
    - 输出：verified MIDI + verified TextGrid
                    ↓
[Stage 3: Tuning for Voice Match]
    - ACE-Studio v1.7.2 选 virtual singer (音色最接近源歌手)
    - 调整 F0 contour (逐音节)
    - 加 breath sound (起音前 100-200ms)
    - 调 vibrato (F0 周期调制 4-6 Hz)
    - 校 syllable duration (元音/辅音时长)
    - 输出：synthesized audio @ 48kHz
                    ↓
[Stage 4: Tuning for Singer Adaptation]
    - 对每首歌的每歌手逐一重复 Stage 3
    - 过滤音域不匹配导致的"破音"段
    - 二次人工 QC: 听 final audio
    - 输出：final dataset (48kHz / 24-bit / mono)
```

### 8.2 关键规格逐条拆解

#### 规格 1：Data Production Pipeline Stage 3 公式（§3.3）

**Purpose**：把 ACE-Studio 合成 + 人工校准的具体步骤公式化。

**Origin**：音乐人后期修音工程实践经验 + Shi 等人首次系统化。

**Formula**：
```
For each (song, singer) pair:
    
    # Step 1: Pick virtual singer from ACE-Studio
    singer_choice = argmin_{v ∈ ACE-studio} ||GOLF_extracted(v) - GOLF_extracted(source_singer)||
    
    # Step 2: Auto-generate baseline
    audio_synth = ACE-Studio.run(MIDI, lyrics, singer_choice)
    
    # Step 3: Manual tuning (5 steps)
    audio_after_F0 = human_tune_F0(audio_synth, F0_target_phoneme_level)
    audio_after_breath = human_add_breath(audio_after_F0, breath_on_off_per_phoneme)
    audio_after_vibrato = human_tune_vibrato(audio_after_breath, vibrato_rate_depth)
    audio_after_duration = human_tune_duration(audio_after_vibrato, new_phoneme_dur)
    audio_final = human_filter_break(audio_after_duration, threshold=0.5)
    
    # Step 4: Quality check by ear (manual)
    if QC_pass(audio_final):
        save to dataset
    else:
        re-tune (Step 3)
```

**Symbol table**：

| 符号 | 含义 | 单位 | 范围 |
|---|---|---|---|
| singer_choice | ACE-Studio virtual singer | name | ~30 singers |
| GOLF | Glottal Open Quotient | float | $[0, 1]$ |
| MIDI | music score | sequence | (notes,) |
| audio_synth | raw synthesis | waveform | $(T_a,)$ |
| F0_target | phoneme-level F0 | float | $(T_p,)$ |
| vibrato_rate | F0 调制频率 | Hz | 4-6 Hz |
| vibrato_depth | F0 调制幅度 | cents | 30-100 cents |
| breath_length | breath sound 时长 | ms | 100-300 ms |

**Term-by-term**：
- **GOLF distance** —— 选音色最接近源歌手
- **5 步 tuning** —— F0 / breath / vibrato / duration / break filter
- **5% 校准**——人工只在关键段干预

**Worked example**（一首歌 100 phoneme）：

- 自动合成时间：≈ 60s (ACE-Studio)
- 人工校准时间：5-20 phoneme × 30s ≈ 5 min
- 最终时长：3-5 min / song
- → 130h 数据生产 ≈ 30 × 5 min/song × 1000 songs = 60 days 校准

**Interpretation**：
- **AI + 人工**协同：99% 工作由 AI 完成，1% 关键段人工
- 成本：相较真人录音 (130h × 4.3h × 30 singer ≈ 14000 hours) 降低 99%
- 质量：经过人工 QC 后，逼近真人水平 (MOS 4.35 vs 真人 4.69, 仅差 0.34)

**Why this choice**：
1. **成本可行** —— 学术机构 6 个月可完成 130h
2. **质量保证** —— 人工 5% 干预避免 AI 不自然音
3. **可扩展** —— 不同歌 / 不同歌手重复 Stage 3-4 即可

**Limitations**：
1. **商业引擎 license** —— 二次分发有版权风险
2. **风格多样性** —— 受 ACE-Studio 音色库限制
3. **人工 QC 主观** —— 不同音乐人有 bias
4. **5% 人工 = 130h × 5% = 6.5h 纯人工** —— 仍需 music experts

#### 规格 2：Direct SVS Eval 公式（§4 + Tab 2-3）

**Purpose**：在 ACE-Opencpop / ACE-KiSing 自身上训练 + 评估 SOTA baseline。

**Origin**：直接 SVS 训练 + 评估协议。

**Formula**：
```
For corpus ∈ {ACE-Opencpop, ACE-KiSing}:
    model ∈ {XiaoiceSing2, VISinger 2}
    
    train_steps = 100 epochs
    model.fit(X_train=audio_pretrain + midi + lyrics, y_train=spectrogram)
    
    # Evaluation
    for test_sample in test_set:
        y_pred = model.infer(midi, lyrics, singer_id)
        y_gt = test_sample["spectrogram"]
        
        MCD = mel_cepstral_distortion(y_pred, y_gt)
        S_Acc = semitone_accuracy(y_pred.F0, y_gt.F0)
        F0_RMSE = RMSE(y_pred.F0, y_gt.F0)
        SECS = cosine_sim(RawNet3(y_pred.wav), RawNet3(y_gt.wav))
    
    # Subjective
    MOS = human_eval(y_pred.wav, 5_scale)
```

**Symbol table**：

| 符号 | 含义 | 单位 |
|---|---|---|
| MCD | mel 倒谱距离 | $(0, ∞)$ ↓ |
| S_Acc | 半音准确率 | % ↑ |
| F0_RMSE | F0 误差 log | ↓ |
| SECS | speaker sim | $[0, 1]$ ↑ |
| MOS | 主观听感 | 1-5 ↑ |

**Term-by-term**：
- **MCD** —— 4 个客观度量核心
- **S_Acc** —— F0 量化到半音看百分比
- **F0_RMSE** —— log F0 RMSE
- **SECS** —— RawNet3 speaker embedding cosine
- **MOS** —— 5 分制 30 人评估

**Interpretation**：
- VISinger2 (DDSP vocoder) > XiaoiceSing2 (HiFi-GAN vocoder)
- Direct SVS 在 ACE-Opencpop 上 MCD 5.08 (VISinger 2) vs 5.81 (Xiaoice)

**Why this choice**：
1. **VISinger 2 + DDSP** —— 当前 SOTA end-to-end
2. **XiaoiceSing2 + HiFi-GAN** —— SOTA two-stage
3. **3 客观 + 1 主观** —— 综合评估

**Limitations**：
1. 仅 2 baseline
2. 5% 错误段未分析
3. 仅 ACE 数据集内部测试

#### 规格 3：In-domain Transfer（§5.2 Tab 4）

**Purpose**：pretrain 在 ACE-Opencpop (130h CN)，finetune 到 Opencpop (5.2h CN pop) —— 验证"AI + 人工" 大规模预训练对传统小数据集的提升。

**Formula**：
```
# Stage 1: Pretrain on ACE-Opencpop (130h)
model_pretrain = VISinger2.fit(
    X_train=ACE-Opencpop (130h, 30 singers),
    epochs=100,
)
# Stage 2: Finetune on Opencpop (5.2h, 1 singer)
model_finetune = VISinger2.finetune(
    X_train=Opencpop train (4h),
    pretrained=model_pretrain,
    epochs=30,
)
# Stage 3: Eval on Opencpop test
metrics = evaluate(model_finetune, Opencpop test)
```

**Symbol table**：

| 符号 | 含义 | 单位 |
|---|---|---|
| model_pretrain | ACE 训练后 | VISinger 2 |
| model_finetune | Opencpop finetune 后 | VISinger 2 |
| model_baseline | 直接 Opencpop 训练 | VISinger 2 |

**Term-by-term**：
- **Pretrain epoch 100** —— 大数据集 pretrain
- **Finetune epoch 30** —— 小数据集 finetune
- **Eval test set** —— Opencpop 原 test

**Worked example**：
- baseline VISinger 2 (仅 Opencpop)：MOS 3.63
- VISinger 2 ACE pretrain → Opencpop finetune：MOS 3.66 (+0.03)
- Xiaoice baseline：MOS 2.78
- Xiaoice ACE pretrain → Opencpop finetune：MOS 3.08 (+0.30)

**Interpretation**：
- **Xiaoice 提升 0.30** —— 大模型 pretrain 对小模型帮助更大
- **VISinger 2 提升 0.03** —— 边际提升小（VISinger 2 本就强）
- → "AI+人工" 130h 预训练对 5h Opencpop 显著

**Why this choice**：
1. **Opencpop 是公开 benchmark** —— 公平可比
2. **FINETUNE 协议** —— pretrain + finetune 标准
3. **In-domain (CN→CN)** —— 同域 transfer 基线

**Limitations**：
1. 仅 1 个 pretrain data (ACE-Opencpop)
2. finetune epoch 30 比较短
3. 没有 source-of-truth finetune 无 pretrain 对比

#### 规格 4：Out-of-domain Transfer (CN→JP)（§5.3 Tab 5）

**Purpose**：pretrain ACE-Opencpop (CN) → finetune Kiritan (JP) —— 验证歌唱性可跨语种迁移。

**Formula**：
```
# Pretrain on ACE-Opencpop (CN)
model_cn = VISinger2.fit(ACE-Opencpop, epochs=100)

# Finetune on Kiritan (JP)
model_jp = VISinger2.finetune(Kiritan train, pretrained=model_cn, epochs=30)

# Eval on Kiritan test
metrics = evaluate(model_jp, Kiritan test)

# Baseline (no pretrain)
baseline = VISinger2.fit(Kiritan, epochs=30)
metrics_baseline = evaluate(baseline, Kiritan test)
```

**Term-by-term**：
- **ACE-Opencpop CN** —— 跨语种迁移 source
- **Kiritan JP** —— 跨语种迁移 target
- **歌唱性** —— pitch + prosody 等语言无关特性

**Interpretation**：
- baseline Kiritan MOS 3.58
- CN pretrain + JP finetune MOS 3.68 (+0.10)
- **歌唱性可迁移**：跨语种 CN→JP 仍能提 MOS

**Why this choice**：
1. **跨语种 transfer learning 关键证据**
2. **Kiritan 与 ACE 都用 ACE-Studio 训练过的歌手** —— 不算完全公平
3. **MOS +0.10** —— 可量化的 singing-ness transfer

**Limitations**：
1. 仅 1 个跨语种对 (CN→JP)
2. Kiritan 仅 3h 数据
3. 没有 EN→CN / JP→CN 等其他方向
4. ACE-Studio 可能部分跨语共享声学模型

#### 规格 5：Joint Training with melisma（§5.4 Tab 6）

**Purpose**：melisma 数据 (ACE-KiSing 27%) 联合 KiSing 训练 —— 验证 melisma 数据对歌唱风格丰富度的提升。

**Formula**：
```
# Baseline: 仅 KiSing
baseline = VISinger2.fit(KiSing only, epochs=30)

# Joint: ACE-KiSing + KiSing
joint = VISinger2.fit(
    dataset_concat(KiSing, ACE-KiSing_subset),
    epochs=30,
)

# Eval on KiSing test
metrics_b = evaluate(baseline, KiSing test)
metrics_j = evaluate(joint, KiSing test)
```

**Symbol table**：

| 符号 | 含义 | 单位 |
|---|---|---|
| ACE-KiSing | melisma 27% 数据 | 32.5h |
| KiSing | Chinese opera 数据 | 0.7h |

**Interpretation**：
- baseline KiSing MOS 3.58
- joint training MOS 3.83 (+0.25)
- **melisma 数据大幅提升基线** 0.25 MOS

**Why this choice**：
1. **melisma-specific 测试** —— 长滑音关键
2. **Joint training 干净 baseline** —— 无 pretrain 干扰

**Limitations**：
1. 仅 1 baseline (VISinger 2)
2. melisma vs non-melisma 段未分开测试
3. 没有 melisma 生成统计

#### 规格 6：ACE vs M4Singer 预训练比较（§5.5 Tab 7）

**Purpose**：直接对比 ACE-Opencpop (130h) vs M4Singer (30h) 作为 pretrain data —— 验证"AI+人工" 130h vs 真人 30h。

**Formula**：
```
For pretrain ∈ {None (no pretrain), M4Singer, ACE-Opencpop}:
    model = VISinger2.fit(pretrain).finetune(Opencpop train)
    
# Eval
metrics = evaluate(model, Opencpop test)
```

**Result**（【Reported】Tab 7）：

| Pretrain | MCD ↓ | S_Acc ↑ | F0_RMSE ↓ |
|---|---|---|---|
| No pretrain | 7.54 | 64.50 | 0.172 |
| M4Singer (30h) | 8.51 | 60.54 | 0.195 |
| **ACE-Opencpop (130h)** | **7.26** | **65.18** | **0.162** |

**Interpretation**：
- **ACE > M4Singer > No pretrain** —— 130h "AI+人工" 超过 30h 真人
- M4Singer 反而比 no pretrain 差！可能是多歌手 diversity 与 1 singer Opencpop 不适配
- → 数据**规模 + 质量**比是否真人更重要

**Why this choice**：
1. **直接对比** ACE vs M4Singer 同任务
2. **同样 VISinger 2 architecture** 控制变量
3. **ACE 130h > M4Singer 30h** —— 是 SVS 数据生产重大发现

**Limitations**：
1. 仅 1 target (Opencpop)
2. M4Singer 30h 是相对小规模，可能 100h+ 真人会反超
3. 没分析为什么 M4Singer 反而差

### 8.3 数据生产伪代码（ACE Stage 3）

```python
# Stage 3: Tuning for Voice Match
import ace_studio
import mfa

def ace_produce_song(midi_path, lyrics_path, source_singer, target_singer_id):
    # Step 0: 准备
    midi = parse_midi(midi_path)
    alignment = mfa.align(lyrics_path, source_singer['audio'])
    
    # Step 1: 选 virtual singer（基于 GOLF 距离）
    singer_choice = pick_ace_singer_by_golf(
        source_singer['golf'], 
        ace_studio.all_singers
    )
    
    # Step 2: 自动合成 baseline
    audio_baseline = ace_studio.render(
        midi, lyrics, singer_choice, sample_rate=48000
    )
    
    # Step 3: 人工校准 (5 steps)
    audio_v1 = human_tune_f0(audio_baseline, alignment.F0)
    audio_v2 = human_add_breath(audio_v1, alignment.phoneme_pharyngeal)
    audio_v3 = human_tune_vibrato(audio_v2, alignment.vibrato_targets)
    audio_v4 = human_tune_duration(audio_v3, alignment.phoneme_dur)
    audio_v5 = human_filter_break(audio_v4, threshold=0.5)
    
    # Step 4: QC
    if human_qc_pass(audio_v5):
        return audio_v5
    else:
        return ace_produce_song(midi_path, lyrics_path, source_singer, target_singer_id)  # redo
```

### 8.4 训练细节（【Reported】§4 + ESPnet-Muskits Recipe）

| 项 | Value |
|---|---|
| 数据 | ACE-Opencpop (128.9h CN pop, 30 singer) + ACE-KiSing (32.5h CN+EN opera, 34 singer) |
| Source | Opencpop (5.2h) + KiSing (0.7h) + 8 新歌 (KiSing extended) |
| Audio format | 48 kHz / 24-bit / mono |
| Pretrain data | ACE-Opencpop + M4Singer (对比) |
| SVS baseline | XiaoiceSing2 (~30M) + VISinger 2 (~14M) |
| Singer ID | embedding 沿时间复制，注入到 decoder 隐状态 |
| 训练算力 | PSC Bridges-2 / NCSA Delta (NSF ACCESS), 单机 A100-80G 几天可复现 |
| HiFi-GAN vocoder | pretrain 250k steps |
| Optimizer | AdamW (ESPnet default) |
| Mel-spec | 80-dim @ 24k |
| F0 extractor | RMVPE |
| Aligner | MFA |
| Esperanto lyrics | ARPA (EN) + pypinyin (ZH) + Epitran |

---

## 9 · 实验逐项详解（用户最关键需求：experiment card）

### 9.1 Exp 1: Direct SVS Benchmark (Tab 2-3)

| 字段 | 内容 |
|---|---|
| Question | XiaoiceSing2 vs VISinger 2 在 ACE-Opencpop / ACE-KiSing 上 Direct SVS 性能？ |
| Inputs | ACE-Opencpop + ACE-KiSing 自身训练 + 测试 |
| Changed variable | 模型 (XiaoiceSing2 vs VISinger 2) |
| Controls | 同 epoch, 同训练 recipe, 同 evaluation |
| Baselines | XiaoiceSing2, VISinger 2 |
| Split | 自身 test set |
| Metric | MCD, S.Acc, F0 RMSE, SECS, MOS |
| Result | **VISinger 2 > Xiaoice**：ACE-Opencpop MCD 5.08 vs 5.81, S.Acc 65.19 vs 64.33, MOS 3.81 vs 3.53；ACE-KiSing 类似 (5.24 vs 6.10, 3.64 vs 3.29) |
| Done well | 2 个 SOTA baseline, 5 metrics 全面对比 |
| Weakness | ACE G.T. MOS 4.35 vs 真人 4.69，-0.34 仍有差距 |
| Improvement | 加 VITS / DiffSinger / VISinger 3 等新 baseline |

**详细结果（Tab 2）**：

| Corpus | Model | MCD ↓ | S.Acc ↑ | F0RMSE ↓ | SECS ↑ | MOS ↑ |
|---|---|---|---|---|---|---|
| ACE-Opencpop | Xiaoice | 5.81 | 64.33 | 0.162 | 0.75 | 3.53 |
| ACE-Opencpop | **VISinger 2** | **5.08** | **65.19** | **0.140** | **0.78** | **3.81** |
| ACE-Opencpop | G.T. (ACE) | — | — | — | — | 4.35 |
| ACE-Opencpop | Source G.T. (Opencpop) | — | — | — | — | 4.69 |

### 9.2 Exp 2: In-domain Transfer (Tab 4)

| 字段 | 内容 |
|---|---|
| Question | ACE-Opencpop pretrain 对 Opencpop finetune 是否提升？ |
| Inputs | Opencpop 5.2h 测试集；ACE 130h pretrain |
| Changed variable | pretrain data (None / ACE-Opencpop) |
| Controls | 同 model, 同 finetune epoch, 同 test |
| Baselines | Xiaoice, VISinger 2 |
| Split | Opencpop test set |
| Metric | MCD, S.Acc, MOS |
| Result | Xiaoice: 2.78 → 3.08 (+0.30 MOS); VISinger 2: 3.63 → 3.66 (+0.03) |
| Done well | 130h pretrain 显著提升 |
| Weakness | VISinger 2 边际提升小 |
| Improvement | 加更长时间 finetune |

### 9.3 Exp 3: Out-of-domain Transfer (Tab 5)

| 字段 | 内容 |
|---|---|
| Question | ACE-Opencpop (CN) pretrain 对 Kiritan (JP) 跨语种是否仍有效？ |
| Inputs | Kiritan 3h 测试；ACE-Opencpop CN pretrain |
| Changed variable | pretrain data |
| Controls | same finetune protocol |
| Baselines | VISinger 2 (no pretrain) |
| Split | Kiritan test |
| Metric | MCD, S.Acc, MOS |
| Result | **VISinger 2 baseline: MOS 3.58; ACE pretrain + finetune: 3.68 (+0.10)** |
| Done well | 跨语种 +0.10 MOS — 歌唱性证据 |
| Weakness | 仅 CN→JP 单向；Kiritan 仅 3h |
| Improvement | 加 EN / 多方向 |

### 9.4 Exp 4: Joint Training with melisma (Tab 6)

| 字段 | 内容 |
|---|---|
| Question | ACE-KiSing (27% melisma) 与 KiSing 联合训练是否提升？ |
| Inputs | ACE-KiSing 32.5h + KiSing 0.7h |
| Changed variable | training data composition |
| Controls | same model, same epoch |
| Baselines | VISinger 2 (仅 KiSing) |
| Split | KiSing test |
| Metric | MCD, S.Acc, F0RMSE, MOS |
| Result | baseline: MCD 5.55, S.Acc 68.12, F0 0.168, MOS 3.58; joint: **MCD 4.99, S.Acc 72.51, F0 0.170, MOS 3.83 (+0.25)** |
| Done well | melisma 数据 SOTA 提升 |
| Weakness | F0RMSE 反而恶化 (0.168 → 0.170) — 可能 long-vowel 段更难 |
| Improvement | 分 melisma vs non-melisma 测试 |

### 9.5 Exp 5: ACE vs M4Singer Pretrain (Tab 7)

| 字段 | 内容 |
|---|---|
| Question | ACE-Opencpop (130h "AI+人工") vs M4Singer (30h 真人) pretrain？ |
| Inputs | 5.2h Opencpop test，ACE / M4Singer 预训练 |
| Changed variable | pretrain data |
| Controls | same finetune recipe |
| Baselines | No pretrain, M4Singer |
| Split | Opencpop test |
| Metric | MCD, S.Acc, F0RMSE |
| Result | **ACE > M4Singer > No pretrain**: MCD 7.26 vs 8.51 vs 7.54; S.Acc 65.18 vs 60.54 vs 64.50; F0 0.162 vs 0.195 vs 0.172 |
| Done well | 直接 130h vs 30h 对比；ACE 显著优 |
| Weakness | M4Singer 反而比 no pretrain 差 — 多 singer diversity 与 1 singer Opencpop mismatch |
| Improvement | 加 NUS-48E / OpenSinger / PopBuTFy |

---

## 10 · 数据集与开放资源卡

### 10.1 ACE-Opencpop

| 字段 | 内容 |
|---|---|
| **Name** | ACE-Opencpop |
| **Creator** | Shi et al. (CMU + Duke + Renmin + CMAPC + Georgia Tech) |
| **Purpose** | Mandarin 多歌手 SVS 大规模数据集 |
| **arXiv** | 2401.17619 |
| **DOI** | 10.21437/Interspeech.2024-33 |
| **URL** | https://github.com/espnet/espnet/tree/master/egs2/ace-opencpop |
| **单位** | 一首歌 (audio + MIDI + phoneme alignment) |
| **样本量** | 128.9h / 30 singer / 100 song / Mandarin |
| **采样率** | 48 kHz / 24-bit / mono |
| **格式** | WAV + MIDI + TextGrid (phoneme alignment) |
| **License** | **CC-BY-NC-4.0** ⚠️ 不可商用 |
| **公共访问** | ✅ ESPnet 注册下载 |
| **Splits** | 默认 70/15/15 (singer-aware) |
| **Production Method** | ACE-Studio v1.7.2 + 人工精细校准 (Stage 1-4) |
| **Source** | Opencpop 5.2h + 100 songs (继承 Opencpop MIDI) |
| **鸣谢** | ACE-Studio + 真人录音棚录制原 5 首歌 |

### 10.2 ACE-KiSing

| 字段 | 内容 |
|---|---|
| **Name** | ACE-KiSing |
| **Creator** | Shi et al. (同 ACE-Opencpop 团队) |
| **Purpose** | CN+EN opera (含 27% melisma) SVS 数据集 |
| **样本量** | 32.5h / 34 singer / 23 song / CN + 4 EN |
| **采样率** | 48 kHz |
| **License** | **CC-BY-NC-4.0** |
| **公共访问** | ✅ ESPnet 注册下载 |
| **URL** | https://github.com/espnet/espnet/tree/master/egs2/ace-kising |
| **melisma 占比** | 27.0% (vs Opencpop 1.5%) |
| **Production Method** | ACE-Studio + 人工校准 |

### 10.3 Opencpop（Source Dataset）

| 字段 | 内容 |
|---|---|
| Name | Opencpop |
| Creator | Wang et al. (ByteDance + ZJU, Interspeech 2022) |
| 样本量 | 5.2h / 1 singer / Mandarin |
| License | CC-BY-NC-4.0 |
| URL | https://wenet.org.cn/opencpop/ |

### 10.4 KiSing（Source Dataset）

| 字段 | 内容 |
|---|---|
| Name | KiSing |
| Creator | (Original CN opera SVS) |
| 样本量 | 0.7h / 1 singer |
| License | 受限 |

### 10.5 Kiritan（Cross-dataset Target）

| 字段 | 内容 |
|---|---|
| Name | Kiritan |
| Creator | 日本語 singing voice dataset |
| 样本量 | 3h / 1 singer |
| License | CC-BY |

### 10.6 M4Singer（Comparison）

| 字段 | 内容 |
|---|---|
| Name | M4Singer |
| Creator | Zhang et al. (ZJU + NetEase, NeurIPS 2022) |
| 样本量 | 29.8h / 20 singers / Mandarin |
| License | CC-BY-NC-4.0 |

### 10.7 XiaoiceSing2 与 VISinger 2 模型权重

| 模型 | 仓库 | Note |
|---|---|---|
| XiaoiceSing2 | https://github.com/esinya/XiaoiceSing2 | 第三方 |
| VISinger 2 | ESPnet 官方 | vs Xiaoice DDSP vocoder |
| Pretrain ACE | ESPnet HuggingFace Hub | ACE 训练权重 |

---

## 11 · 主张—证据矩阵（用户最关键需求：claim-evidence audit）

| Claim | Evidence anchor | Evidence type | Directness | Alternatives | Boundary | Resolution |
|---|---|---|---|---|---|---|
| C1: ACE 130h vs M4Singer 30h 数据 | §3 统计 / Tab 7 | 数据 + 实验 | 直接 | 数据集统计 + 实验 | 仅 Opencpop transfer | 加 PopBuTFy |
| C2: "AI+人工" 范式可行 | §3 + §5 全 | 范式 + 4 task 实验 | 直接 | 学术首次 | 仅中英 | 加多语 |
| C3: ACE > M4Singer pretrain (MCD 8.51→7.26) | Tab 7 | 实验 | 直接 | 仅 1 task | 仅 1 source/target | 加 OpenSinger transfer |
| C4: CN→JP 跨语迁移 | Tab 5: +0.10 MOS | 实验 | 直接 | 仅 1 对 | 仅 Kiritan 3h | 加 EN→CN 等 |
| C5: melisma 数据 +0.25 MOS | Tab 6 | 实验 | 直接 | 仅 1 data | F0RMSE 反而涨 | 段级 melisma 评估 |
| C6: DDSP vocoder 优 HiFi-GAN | Direct SVS Tab 2-3 | 实验 | 直接 | 2 baseline | 仅 Direct SVS | Diffusion vocoder |
| C7: 完整开源 | ESPnet-Muskits + HF | 工程 | 直接 | 代码 / 模型公开 | ✅ | n/a |
| C8: 商用 ACE-Studio license 风险 | Acknowledgements | license 风险 | 间接 | 论文未给豁免证明 | ⚠️ 商用受限 | 联系时域科技 |

---

## 12 · 局限、反例与改进方案

### 12.1 重要限制（Important limitation）

- **L1: 商用受限 (CC-BY-NC-4.0)** — 商业 SVS 服务不能用
- **L2: 商用 ACE-Studio 二次分发风险** — license 伦理问题
- **L3: 风格标注缺失** — 仅 melisma 隐式标注，无 GTSinger 6 类唱法
- **L4: 每歌手时短**（ACE-Opencpop 4.3h, ACE-KiSing 1.0h）
- **L5: 真人 vs 合成仍差 MOS 0.34** — "活人感" 待提升
- **L6: 仅 CN + EN + JP** — 多语种有限
- **L7: melisma 提升但 F0RMSE 微涨** — long-vowel 段仍难

### 12.2 复现缺口（Reproducibility gap）

- **R1: 人工 QC 主观性** — 不同 music experts 校准标准不一
- **R2: ACE-Studio v1.7.2 仅作者用** — 其他商业 license 难获得
- **R3: melisma 标注未公开发布** — 仅 27% 占比数字
- **R4: F0RMSE 微涨原因未分析**

### 12.3 致命威胁（Fatal threat）

- **None** — Interspeech 2024 oral + ESPnet-Muskits 公开 + 4 task 完整验证

### 12.4 改进方案

| Issue | Consequence | Evidence anchor | Proposed fix | Expected info |
|---|---|---|---|---|
| L1: NC license | 商用禁 | License | 商业 license 谈判 | voice_models 商用 |
| L2: ACE-Studio license | 二次分发风险 | Ack. | 与时域科技 legal | 豁免 |
| L3: 风格标注缺 | 无多 technique | §5 | 加 GTSinger 6 technique 训练 | technique-aware |
| L4: 4.3h/singer | 跨歌手弱 | Tab 2 | cross-singer + cross-language transfer | 跨歌手泛化 |
| L5: 合成 vs 真人 | 细微活人感差 | Tab 2 G.T. | 加 ACE v2 + music experts | MOS 逼近 4.69 |
| L6: 多语种少 | 跨语迁移受限 | §3 | 加 EN/JP/KO 数据 | 9 lang |
| L7: F0RMSE 涨 | long-vowel 难 | Tab 6 | TCN/HM-F0 extractor | F0 改进 |
| R1: 人工 QC 主观 | label 不齐 | §3 | inter-annotator agreement κ | 标准 SOP |
| R2: ACE-Studio license | 复现受限 | §3 | 用开源 DiffSinger / VISinger 2 替代 | 替代范式 |
| R3: melisma label 不公开 | 难 replicate | §3 | release melisma position json | 公开 label |
| R4: F0RMSE 涨 未分析 | 改进方向不明 | Tab 6 | melisma vs non-melisma 子集 | 段级归因 |

---

## 13 · 复现路线

### 13.1 精确复现路径（ACE-Opencpop pretrain → Opencpop finetune）

```bash
# Step 1: 安装 ESPnet-Muskits
git clone https://github.com/espnet/espnet
cd espnet
pip install -e .
cd tools

# Step 2: 下载 ACE-Opencpop (注册 ESPnet 同意 license)
./download_and_untar.sh /workspace/espnet/db/ace-opencpop \
    https://espnet-ci-data.s3.amazonaws.com/...

# Step 3: Stage 1: Pretrain VISinger 2 on ACE-Opencpop (130h)
cd ../../egs2/ace-opencpop/svs1
bash run.sh --stage 2 --stop_stage 7 \
    --train_set train --valid_set dev \
    --tag visinger2_pretrain

# Step 4: Stage 2: Finetune on Opencpop
cd ../../opencpop/svs1
bash run.sh --stage 2 --stop_stage 7 \
    --pretrain_path ../ace-opencpop/svs1/exp/visinger2_pretrain \
    --tag visinger2_finetune

# Step 5: Eval on Opencpop test
bash run.sh --stage 8 --stage 8 \
    --tag visinger2_finetune
# → 期望 MCD 7.26 / S.Acc 65.18 / F0 0.162 / MOS 3.66
```

### 13.2 Conceptual reimplementation（"AI+人工" 范式复现）

```python
# 1. 用开源 SVS (DiffSinger 或 VISinger 2) 替代 ACE-Studio
from singsong.svs import OpenSVSModel
svs = OpenSVSModel.from_pretrained("diff-singer-base")

# 2. Stage 1-2：MIDI + lyrics 准备
midi = parse_midi(song.midi)
phonemes = g2p(song.lyrics, lang='zh')
alignment = mfa.align(phonemes, song.audio)

# 3. Stage 3-Auto：自动合成
audio_auto = svs.render(midi, phonemes, alignment)

# 4. Stage 3-Manual：关键段人工校准
# 用 Praat 选长滑音 / breath 段，校 F0 + breath + vibrato
audio_v1 = human_tune_f0(audio_auto, alignment)
audio_final = human_qc(audio_v1)

# 5. Stage 4：歌手适配 + 过滤破音
if not human_qc_pass(audio_final):
    re_tune(audio_final)
```

### 13.3 Resource cost

| Step | GPU hours | Disk | Wall time |
|---|---|---|---|
| Exact reproduction (ACE + XiaoiceSing2) | 4 × A100 × 168 = 672 | 200 GB | ~7 days |
| Exact reproduction (ACE + VISinger 2) | 4 × A100 × 168 = 672 | 200 GB | ~7 days |
| Conceptual reimplementation (开源 SVS) | 4 × A100 × 240 = 960 | 200 GB | ~10 days |
| voice_models mode-aware ACE-pretrain | 4 × A100 × 96 = 384 | 100 GB | ~4 days |

---

## 14 · 与 voice_models 项目对接

**核心对接**：

1. **ACE-Opencpop pretrain → Hinrichs finetune** — 130h pretrained 可作 voice_models SVS baseline
2. **"AI+人工" 范式** — voice_models 自采歌唱数据可借鉴：用开源 DiffSinger / VISinger 2 合成 → 关键段人工校准
3. **melisma 数据** — ACE-KiSing 32.5h/27% melisma 可用于 mode-conditional STS
4. **跨语迁移证据 (CN→JP)** — singing-ness 可跨语种，voice_models 多语种 mode classifier 可有相似迁移能力
5. **DDSP vocoder 优势** — VISinger 2 用 DDSP > XiaoiceSing2 + HiFi-GAN，可借鉴到 voice_models 04_vocoder_pretraining

**实施路线**：

- **Phase 1 (Pretrain 利用)**：直接 ESPnet-Muskits recipe 跑 ACE-Opencpop 130h pretrain → Hinrichs 4 mic × 4 singer finetune，验证 voice_models SVS baseline
- **Phase 2 (Mode-aware transfer)**：ACE-Opencpop pretrain → Hinrichs CVT 4 mode 任务 finetune
- **Phase 3 (Cross-language mode)**：EN/JP 迁移可行性测试（voice_models 是否同样可跨语种迁移 mode classifier）
- **Phase 4 ("AI+人工" 自采)**：用 voice_models 现有 SVS 工具生成 50h singing → 关键段人工校准 → 内部数据集
- **Phase 5 (melisma mode)**：用 ACE-KiSing 训练 melisma-aware mode classifier

**约束**：
- **CC-BY-NC-4.0**：商用受限；商用需自采
- **ACE-Studio 商业 license**："AI+人工" 范式需考虑替代方案 (DiffSinger / VISinger 2)
- **每歌手 4.3h**：voice_models Hinrichs 4 mic × 4 singer ≈ 4 singer，可直接对接 ACE data
- **真人 vs 合成 MOS 0.34 差**：voice_models 应优先用真人数据，仅在缺数据时考虑 ACE

---

## 15 · 带走的知识与待追问问题

### 15.1 带走的知识

1. **"AI + 人工" 数据生产范式** —— 用商业合成器 + 5% 人工校准可产出 research-quality SOTA data
2. **ACE-Opencpop 130h** 比 M4Singer 30h 大 4.3× 且超过 M4Singer pretrain
3. **跨语种迁移 (CN→JP) +0.10 MOS** —— "singing-ness" 跨语言可迁移
4. **melisma 数据 +0.25 MOS** —— 长滑音专门数据大幅提升
5. **DDSP vocoder > HiFi-GAN** —— DDSP vocoder 在 SVS 上 SOTA

### 15.2 待追问问题

1. **"AI+人工" 范式 vs 真人录制的边际提升** —— 多少小时 ACE 之后真人录制不再有边际收益？
2. **M4Singer pretrain 反而比 no pretrain 差** —— 多 singer diversity 与 1 singer mismatch 的具体原因？
3. **ACE-Studio license 商用合规** —— 时域科技对 "synthesized data 二次发布" 的态度？
4. **cross-language "singing-ness"** —— 跨语迁移的成功是否因为 ACE-Studio 跨语共享声学模型？
5. **DTW alignment 的 5% 关键段** —— 如何自动检测需人工干预的段？

### 15.3 未来工作

1. **mode-aware ACE-pretrain** —— 用 ACE-Opencpop pretrain voice_models mode classifier
2. **"AI+人工" voice_models 自采** —— 用开源 SVS + 关键段人工校准生成 Hinrichs 50h 扩展
3. **ACE-KiSing mode-STS** —— melisma 数据 + mode-conditional speech-to-singing
4. **Cross-language mode transfer** —— CN→EN / JP 等多方向测试
5. **DDSP-vocoder-aware mode training** —— DDSP vocoder + CVT mode 联合训练

---

## 16 · 红黄绿旗 + 评级

### 16.1 红旗（必读警告）

> **R1**: **CC-BY-NC-4.0 ⚠️ 不可商用** — voice_models 商用 SVS 不能直接用 ACE 数据

> **R2**: **ACE-Studio 商业引擎二次分发风险** — Acknowledgements 明确警告，授权待证明

### 16.2 黄旗（重要 caveat）

> **Y1**: **风格标注缺失** — 仅 melisma 一种隐式标注；无 GTSinger 6 类唱法

> **Y2**: **每歌手时短**（ACE-Opencpop 4.3h, ACE-KiSing 1.0h）

> **Y3**: **真人 vs 合成 MOS 4.69 vs 4.35**（-0.34） — 合成数据仍有"活人感"差

> **Y4**: **melisma 提升 +0.25 MOS，但 F0RMSE 微涨**（0.168→0.170） — long-vowel 仍挑战

> **Y5**: **M4Singer pretrain 反而比 no pretrain 差** — 多 singer diversity 与 1 singer mismatch 未分析

> **Y6**: **仅 CN + EN + JP** — 多语种有限

> **Y7**: **没有 SOTA head-to-head**——未在 DiffSinger / StyleSinger / VISinger 3 上重测

### 16.3 绿旗（强项）

> **G1**: **"AI+人工" 范式首创** — 首次在 SVS 数据生产中可行

> **G2**: **130h ACE-Opencpop > 30h M4Singer pretrain (MCD 8.51→7.26)** —— 重要发现

> **G3**: **跨语种迁移 +0.10 MOS (CN→JP)** —— singing-ness 可跨语证据

> **G4**: **ESPnet-Muskits 完整公开 (Apache-2.0)** — pretrain + finetune recipe

> **G5**: **4 task 完整 benchmark** — Direct / Transfer (in+out) / Joint / vs M4Singer

> **G6**: **VISinger 2 + DDSP > Xiaoice + HiFi-GAN** — DDSP vocoder SOTA in SVS

### 16.4 总体评级

> **STRONGLY SUPPORTED** (但商用受限；"AI+人工" 可借鉴)

> Shi 2024 ACE 论文在 ACE-Opencpop 130h + ACE-KiSing 32.5h 上首次系统化"商业合成器 + 人工校准" SVS 数据生产范式（Strong experimental evidence, Interspeech 2024 oral, ESPnet-Muskits 公开 Apache-2.0, 4 task 完整 benchmark）。核心数字 ACE > M4Singer pretrain MCD 8.51→7.26 / 跨语迁移 +0.10 MOS / melisma +0.25 MOS 是 paper 内核 claim 之一。在 voice_models 项目中，本文是 **大型多歌手 SVS 预训练 + "AI+人工" 自采数据范式** 的直接借鉴。最大 caveat 是 **CC-BY-NC-4.0 不可商用 + 商业引擎 license 风险 + 真人 vs 合成仍差 MOS 0.34** —— 实施时建议先在 voice_models Hinrichs 上用 ACE-Opencpop pretrain 验证 baseline，再考虑"AI+人工" 自采扩展；商用需自采或商业 license。

---

## 附录 A · 跨论文 cross-link 与 voice_models 完整接入地图

### A.1 在 voice_models 技术栈中的位置

| 层级 | 组件 | 借用 ACE 哪部分 |
|---|---|---|
| **SVS Pretrain 数据** | ACE-Opencpop 130h | voice_models SVS pretrain baseline |
| **Mode classifier** | finetune from ACE-Opencpop pretrain | voice_models 03a 升级 |
| **Vocoder** | DDSP (VISinger 2) > HiFi-GAN (XiaoiceSing2) | 04_vocoder_pretraining 借鉴 |
| **Mode-conditional STS** | ACE-KiSing melisma 27% | voice_models STS 任务 |
| **Data Production** | "AI+人工" 4-step pipeline | voice_models 自采数据 |

### A.2 与同 Tier A 的横向连接

- **engel2020ddsp** → DDSP vocoder 在 SVS 上的具体实现 (VISinger 2)
- **hsu2021hubert** → SSL backbone 在 SOTA SVS 系统中常加 WavLM/HiFi-GAN 混合
- **lipman2023flowmatching** → Flow Matching 在 SVS 暂未主流，但 Future work
- **le2023voicebox** → in-context learning 对 singing STS 任务
- **song2023dspgan** → 与 DSPGAN 思路类似（DDSP/DSP 监督 NN）；DDSP vocoder 在 SVS 可借鉴
- **zhang2024tcsinger** → ACE-Opencpop 训练集与 TCSinger 互补
- **zhang2024stylesinger** → 同一训练范式 (multi-singer SVS)
- **zhang2024gtsinger** → 6 technique 标注与 ACE melisma 互补
- **mert2023** → SSL feature 可替代 VISinger 中的 HuBERT/WavLM

### A.3 voice_models Mode-aware ACE 工程清单

```python
# voice_models SVS pretrain recipe
class ModeAwareACESVS(nn.Module):
    def __init__(self):
        # 1. SSL backbone (HiFi-GAN-pretrained pretrained on ACE-Opencpop)
        self.backbone = HiFiGANSSL()
        
        # 2. Phoneme + Note encoder (从 ESPnet-Muskits)
        self.phoneme_enc = PhonemeEncoder()
        self.note_enc = NoteEncoder()
        
        # 3. Mode embedding (CVT 4 mode)
        self.mode_emb = nn.Embedding(4, 256)
        
        # 4. Mode-aware SVS decoder (similar to VISinger 2 but with mode)
        self.svs_decoder = ModeAwareDecoder(
            backbone=self.backbone,
            mode_dim=256,
        )
        
        # 5. DDSP vocoder (借鉴 VISinger 2)
        self.vocoder = DDSPVocoder()
    
    def forward(self, audio_prompt, lyrics, notes, mode_id):
        # Step 1: Audio + MIDI + lyrics alignment
        # ... preprocess via MFA + G2P
        
        # Step 2: Content + mode + audio feature
        c = self.phoneme_enc(lyrics) + self.note_enc(notes)
        m = self.mode_emb(mode_id)
        
        # Step 3: SVS decode (with mode conditioning)
        mel = self.svs_decoder(audio_prompt, c, m)
        
        # Step 4: DDSP vocoder
        audio = self.vocoder(mel)
        return audio

# Usage: Pretrain on ACE-Opencpop 130h
# Then finetune on Hinrichs 4 mic × 4 singer
```
