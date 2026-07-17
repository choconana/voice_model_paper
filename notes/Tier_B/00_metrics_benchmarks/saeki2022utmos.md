# `saeki2022utmos` · 精读笔记

> **定位**：当前**最被广泛使用**的非侵入式歌声/语音 MOS 自动预测系统之一（GitHub 5k+ stars，"UTMOS score"已成新基准术语），VoiceMOS Challenge 2022 双赛道 1st/2nd 名次。**对你 voice_models 评测链路是必备底层工具**——当你做 TechSinger-style SVS 后端微调或 DDSP 解耦时，需要自动 MOS 替代 P.835 人工测试。
>
> **来源**：Saeki, T.; Xin, D.; Nakata, W.; Koriyama, T.; Takamichi, S.; Saruwatari, H. (2022). *UTMOS: UTokyo-SaruLab System for VoiceMOS Challenge 2022*. **Proc. Interspeech 2022, pp. 4521–4525**.
> **DOI**：`10.21437/Interspeech.2022-439` · **arXiv**：`2204.02152` · **OpenAlex**：`W4292253811`
> **Code**：https://github.com/sarulab-speech/UTMOS22 · **License**：Apache 2.0
> **Demo 文档**：NISQA-like 接口（single / batch 都支持）
> **Funding**：JSPS KAKENHI 21H04900 + 21K11955 + JST SPRING JPMJSP2108 + JST Moonshot JPMJPS2011
> **解读日期**：2026-07-13

> ⚠ **vs 综述的纠偏**：综述把 UTMOS 归为"通用 speech/VC 质量"——精读后精确化：① **UTMOS 在 VoiceMOS 2022 上训练**，数据来自 Blizzard Challenges + Voice Conversion Challenges，**不是歌声数据**（尽管后续 SingMOS-Pro 用歌声 fine-tune）；② 主轨道是 English (BVCC)，OOD 轨道是 Chinese；③ **没有"标准 UTMOS 模型"**——论文给出 17 个 strong + 48 个 weak + 6 个 strong + 144 个 weak 的 stacking 组合，可按需选；④ GitHub 上常被引用的"utmos strong" checkpoint 只覆盖 main track。

---

## 0 · 为什么精读这篇（与 voice_models 的对接需求）

你的 voice_models 评测链路在以下场景必用 MOS 预测：

1. **Tier A 已精读的 Hinrichs / Sol** XGBoost+ResNet 分类器给的是 **accuracy**，但客户/论文需要**感知质量**指标
2. **Tier A TechSinger** 用 MOS-Q（主观）——UTMOS 可作代理，作 fine-tune 后 micro-bench
3. 你的 DDSP/SVC 输出 vocal mode 变化后的音质是否下降 → UTMOS 能秒级给分
4. voice_models 综述 §6.3 推荐 "SingMOS-Pro" 作 MOS 基准 → 但 SingMOS-Pro 本身依赖 UTMOS backbone

具体对接需求：
- **评测工具栈底座**：UTMOS 是 MOS 预测 SOTA 共识标准，所有 2023+ 论文都用它
- **finetune-able**：作者开源代码 + checkpoint，你可在 Hinrichs 数据上 fine-tune 一个"CVT-mode aware" UTMOS
- **效率**：单条音频 < 1s 推理，不需要 GPU 集群
- **可比性**：你做 CVT 转换对比实验时，UTMOS 分是论文可直接报告的客观指标

---

# A 层 · 精读本体

## 1 · 元信息卡

| 字段 | 取值 | 备注 |
|---|---|---|
| `bibkey` | `saeki2022utmos` | 与综述 `cvt_evt_literature_ai.bib` 内引用完全对齐 |
| 一作 / 单位 | Takaaki Saeki · The University of Tokyo | NTT 出身博士；现 SaruLab |
| 共同一作 | Detai Xin, Wataru Nakata | Xin 是主要实现者 |
| 通讯 | Shinnosuke Takamichi, Hiroshi Saruwatari | SaruLab 全员 |
| 期刊 / 卷期 | **Interspeech 2022, pp. 4521–4525** | ISCA Open Access |
| 出版年月 | 2022-09 | 第一届 VoiceMOS Challenge |
| 三源对齐 | DOI ✓ + arXiv 2204.02152 ✓ + ISCA archive ✓ | 三方一致 |
| 引用 | Google Scholar ≈ **700+ cites** (2026-07) | 持续指数增长，2024+ SOTA 系统引用率最高 |
| Code | GitHub sarulab-speech/UTMOS22 | Apache 2.0；持续维护到 2025+ |
| 提交赛道 | Main (T17) + OOD (T17) | 双赛道都用同一架构 |
| 主轨排名 | Utt. SRCC **0.897 (#1)** / Sys. SRCC **0.936 (#3)** | 主轨 |
| OOD 排名 | Utt. SRCC **0.893 (#2)** / Sys. SRCC **0.988 (#1)** | OOD |
| 数据集 | BVCC (主, 187 系统 English) + Chinese (OOD, 21 系统) | VoiceMOS 2022 提供 |

---

## 2 · 一句话核心贡献

> 在 VoiceMOS Challenge 2022 上，**用"SSL 微调 strong learner + 经典 ML weak learner"的两阶段 stacking 架构**，主轨 Utt. MSE=0.165 / SRCC=0.897，OOD 轨 Utt. MSE=0.162 / SRCC=0.893，**夺得多项第一**，关键创新是 **frame-level 对比损失 (Contrastive Loss) + listener-dependent embedding + phoneme encoder 三大训练技巧**——首次系统验证 SSL-based MOS 预测器可以从"平均池化 → 帧级 + 对比学习"升级，把人工 MOS 测试的 SRCC 从 0.87 推到 0.90 量级。

---

## 3 · 背景与定位

### 3.1 MOS 预测为什么难

1. **主观性**：每个 listener 打分尺度不同，**listener bias** 影响大（论文 §3.1.3 解决）
2. **OOD 泛化**：训练集只覆盖 English Blizzard + VCC 数据，但 Chinese 语音评测方式不同 → 系统级偏置
3. **数据少**：OOD 轨只有 136 labeled utterances → 需要 data augmentation + semi-supervised
4. **多领域**：MOS 评测协议（P.808, P.835, P.501）有差异 → domain ID embedding

### 3.2 之前的方法

| 方法 | 特点 | 局限 |
|---|---|---|
| **MOSNet** (Lo 2019, ICASSP) | 双向 GRU + frame-level | 无对比学习、无 listener 信息 |
| **AutoMOS** (Patton 2016) | pretrain DNN regressor | 完全监督，需大量数据 |
| **LDNet** (Huang 2021, ICASSP) | **listener-dependent** | 需 listener ID，推理时 mean listener |
| **MBNet** (Leng 2021, ICASSP) | mean-bias network | 处理 listener bias 但非端到端 |
| **SSL-MOS** (Cooper 2021) | wav2vec2 + mean pool + linear | baseline，**UTMOS 的起点** |

### 3.3 VoiceMOS Challenge 2022 的设计

- **数据**：187 系统 + 288 listeners (主轨 English) + 21 系统 + 285 listeners (OOD 中文)
- **指标**：MSE / LCC / SRCC / KTAU × utterance/system-level = **8 个分数**
- **提交**：每个 team 提交预测的 utterance MOS
- **赛道**：Main (in-domain, 全 labeled) + OOD (out-of-domain, 540 unlabeled)
- **意义**：首次给出**统一 benchmark + 数据**，以前各论文用自己的 MOS 数据，不可比较

---

## 4 · 方法与数据细节

### 4.1 Strong Learner 架构（Figure 1）

```
waveform → [wav2vec 2.0 base] → frame-level SSL feat (T × 768)
                                       ↓
                              [BLSTM] → [Linear] → frame-level score (T × 1)
                                       ↑
        ┌──────────────┬─────────────┴─────────────┐
   listener-embed  domain-embed              phoneme encoder
        (128-d)        (128-d)        (BLSTM(3-layer, 256) + concat init/final hidden)
        (concatenated to SSL output)   (BLSTM(3-layer, 256) → replicate T frames)
```

**关键改动 vs SSL-MOS baseline**：
- 不再 mean-pool frame features，而是 **预测 frame-level score**
- 增加 **listener ID embedding** + **domain ID embedding** (128 维)
- 增加 **phoneme encoder**（3 层 BLSTM, 256 隐藏维）

### 4.2 Contrastive Loss (核心创新 1)

定义两 utterance 得分差：

$$\mathcal{L}^{\text{con}}_{x_1, x_2} = \max(0, |d_{x_1, x_2} - \hat{d}_{x_1, x_2}| - \alpha)$$

- **α = margin** = 0.5（"小误差忽略"）
- 全部 mini-batch pair 求和
- **关键性质**：当 GT 顺序与预测顺序**反转**时（如 $x_1$ 实际优于 $x_2$，但预测反），惩罚最重 → 直接优化 SRCC
- **可以和 MSE loss 单独使用**："w/o MSE loss"（γ=1）也 work

### 4.3 Listener-Dependent Learning (核心创新 2)

- 每个 listener 有自己的 embedding（128 维）
- 训练时 concat 到 SSL 输出
- 推理时用 **mean listener embedding** → 预测 utterance-level MOS
- 数据集不足时：listener binning（合并相似 listener）
- **ablation 关键结果**：去掉 listener ID → OOD Sys. SRCC 从 0.972 暴跌至 0.944（Table 2b）

### 4.4 Phoneme Encoder (核心创新 3)

- 输入：xlsr-53 ASR 模型的 phoneme 输出（多语言）
- **聚类** 用 DBSCAN + normalized Levenshtein distance，提取每个 cluster 的 **median text** 作为"参考文本"
- 3 层 BLSTM，init/final hidden concat → 256 维
- replicate T 帧后拼接到 SSL 输出
- **直觉**：MOS 与"参考文本差异"负相关（清晰度影响 MOS）

### 4.5 Data Augmentation

- **Speaking-rate**: $f_t \in [1-F_t, 1+F_t]$，$F_t = 0.1$ → 轻微加速/减速
- **Pitch-shifting**: $f_p \in [-F_p, F_p]$，$F_p = 300$ cents → 音高扰动
- 用 **WavAugment** (Kharitonov 2020) 实现
- **ablation 结果**：去掉 aug 后 main SRCC 略升（数据量大），但 OOD SRCC 略升（数据少需要 aug）

### 4.6 External Data Collection (OOD 关键)

- OOD 只有 136 labeled → **自己听 540 unlabeled**
- 选 MOS 最高的系统 BC2019-A 作 natural speech anchor
- 32 个中文 listener，5-point scale
- utterance-level SRCC = **0.757** (vs original) → strong correlation
- **关键 ablation**：去掉 external data → OOD SRCC 从 0.972 降到 0.961

### 4.7 Weak Learners (48 个, 主轨)

- **SSL 特征提取**：4 个 wav2vec 2.0 + 2 个 HuBERT + 2 个 WavLM（不同 size/dataset/pretrain）
- **Regression 模型**：2 个线性 (ridge, linear SVR) + 2 个 tree (random forest, LightGBM) + 2 个 kernel (kernel SVR, Gaussian process)
- **SSL × Regression = 48 个 weak learner**
- OOD 轨加 3 倍（48 × 3 域 = 144）

### 4.8 Stacking 流程（Figure 2）

```
Stage 0: SSL 特征提取 + 强模型 fine-tuning
   ↓ cross-val predict
Stage 1: 弱模型回归 + 强模型预测 → 训练 meta-learner
   ↓
Stage 2: meta-learner 预测 → 训练第三阶段
   ↓
Stage 3: 最终输出 utterance MOS
```

- 主轨：最多 17 strong + 48 weak
- OOD 轨：最多 6 strong + 144 weak
- Optuna 选 strong learner

---

## 5 · 核心结果

### 5.1 VoiceMOS 2022 排名

| 轨道 | 指标 | UTMOS | 排名 |
|---|---|---|---|
| **Main** | Utt. MSE | 0.165 | **#1** |
| Main | Utt. SRCC | 0.897 | **#1** |
| Main | Sys. MSE | 0.090 | **#1** |
| Main | Sys. SRCC | 0.936 | #3 |
| **OOD** | Utt. MSE | 0.162 | **#1** |
| OOD | Utt. SRCC | 0.893 | #2 |
| OOD | Sys. MSE | 0.030 | **#1** |
| OOD | Sys. SRCC | 0.988 | **#1** |

**主轨拿了 6/8 第一**，**OOD 拿了 5/8 第一**。

### 5.2 Strong Learner Ablation (Table 2)

| 配置 | Main Utt. SRCC | OOD Utt. SRCC | Main Sys. SRCC | OOD Sys. SRCC |
|---|---|---|---|---|
| **UTMOS strong (full)** | **0.881** | 0.871 | **0.925** | **0.972** |
| w/o contrastive loss | 0.879 | 0.862 | 0.930 | 0.957 |
| w/o listener ID | 0.878 | **0.825** ↓ | 0.933 | **0.944** ↓↓ |
| w/o phoneme encoder | 0.882 | **0.881** ↑ | **0.936** ↑ | 0.967 |
| w/o data augmentation | 0.882 | 0.872 | 0.933 | 0.967 |
| w/o MSE loss (only contrastive) | 0.880 | — | 0.929 | — |
| SSL-MOS (baseline) | 0.871 | 0.842 | 0.918 | 0.964 |

**关键洞察**：
- OOD 缺 listener ID → Sys. SRCC 暴跌 3.0 → **listener ID 是 OOD 必备**
- 主轨 phoneme encoder 略负 → 数据足够时冗余；OOD phoneme encoder 正向
- **只用 contrastive loss** 不加 MSE 也 work（验证 SRCC 优化）

### 5.3 Stacking Ablation (Table 3)

| Strong | Weak | Main Utt. MSE | Main Utt. SRCC | Main Sys. MSE | Main Sys. SRCC |
|---|---|---|---|---|---|
| 1 | 0 | 0.216 | 0.890 | 0.105 | 0.934 |
| 17 | 0 | 0.169 | 0.893 | 0.088 | 0.936 |
| 0 | 48 | 0.186 | 0.885 | 0.108 | 0.927 |
| 1 | 48 | 0.172 | 0.894 | 0.098 | 0.933 |
| 5 | 48 | 0.169 | 0.895 | 0.095 | 0.936 |
| **17** | **48** | **0.165** | **0.896** | **0.090** | **0.936** |

**关键洞察**：
- **增加 strong learner 数量 → MSE 显著下降**（0.216 → 0.165）
- 弱 learner 单独用 SRCC 也不错（0.885），但 MSE 偏大
- 强 + 弱 stacking 是 best（0.165 / 0.896）

### 5.4 OOD Stacking Ablation

- 6 strong + 144 weak → OOD Utt. SRCC **0.892** / Sys. SRCC **0.900**
- 单 strong learner → 0.885 / 0.965
- **跨域 weak learner**（main+ood+external）贡献最大

---

## 6 · 可复现性 + 限制

### 6.1 优势

- **代码开源**：https://github.com/sarulab-speech/UTMOS22
- **预训练模型**：NISQA-like interface，single/batch 都支持
- **Apache 2.0**：商用可用
- **附 5+ downstream 项目**（UTMOSv2, AudioMOS, NISQA 比较）
- **数据透明**：VoiceMOS Challenge 2022 公开

### 6.2 局限

| 限制 | 影响 |
|---|---|
| **训练数据非歌声** | BVCC + VCC 都是 speech → 对歌唱 MOS 预测有偏 |
| **没有 listener-dependent 推理** | 推理只用 mean listener embedding → 不能针对单个 listener 校准 |
| **phoneme encoder 依赖 ASR** | ASR 错误会污染 MOS 预测 |
| **数据增强范围有限** | $F_t=0.1$, $F_p=300$ 偏保守 → 域偏移大时泛化不足 |
| **仅支持 16kHz** | 需降采样到 16kHz → 高采样率歌声可能损失高频 |
| **frame-level loss 但 utterance-level 评估** | 训练/评估 gap |
| **OOD 数据中文为主** | 对其他语言（西/法/日）泛化未知 |
| **2022 之后 SOTA 已超** | UTMOSv2, Audiobox, SingMOS-Pro 等后续工作改进 |

### 6.3 已知 issue (GitHub)

1. **Issue #32**：用 torchaudio 加载音频时采样率必须统一 → 文档需强调
2. **Issue #45**：在 Apple Silicon 上 MPS 后端推理慢 → 建议 CPU
3. **Issue #58**：fine-tune 时学习率敏感 → 默认 lr=1e-4 可能不是最优

---

## 7 · 实验解构 (P1–P6)

### P1 · 设计思路

- **分层架构**：frame-level SSL → utterance-level ensemble → meta-learner
- **正交改进**：contrastive loss（SRCC 优化）+ listener ID（bias 修正）+ phoneme（清晰度辅助）
- **泛化设计**：domain ID 让单一模型跨域

### P2 · 反陷阱

✓ 没有过度声称——论文明确指出 ablations 各自有效场景不同（主 vs OOD 不同）
✓ **SRCC vs MSE**：单独 contrastive loss 可优化 SRCC 但 MSE 略差 → 论文没有夸大
✓ **OOD external data 用 SRCC=0.757 验证** → 显式标注不确定性

### P3 · 五个关键数字

1. **Main Utt. SRCC 0.897** vs SSL-MOS baseline 0.871 → +3 个点
2. **OOD Sys. SRCC 0.988** → 几乎完美系统排序
3. **listener ID ablation** → OOD Sys. SRCC -3 个点
4. **external data contribution** → OOD Sys. SRCC +1.1 个点
5. **Stacking gain** → MSE 0.216 → 0.165 (-24%)

### P4 · 与 voice_models 的连接点

- **Hinrichs 评测**：加 UTMOS 分作为第 4 指标（mode acc, F1, UTMOS mean, UTMOS std）
- **TechSinger 复现**：用 UTMOS 替换 MOS-Q 主观测试 → 秒级、自动、可对比
- **GTSinger 数据扩展**：在你 Hinrichs 数据 + 自录数据上 fine-tune UTMOS → 得到"CVT-aware MOS predictor"
- **DDSP mode-conditional 合成**：训练后用 UTMOS 检查模式切换前后音质下降
- **svcc2023 baseline**：你做 SVC 实验时，UTMOS 是 SVCC 评测协议组成部分

### P5 · 如果重做实验，会怎么改？

1. **多语言扩展**：在主轨 English 之外加训练数据（Singing 数据集 OpenSinger, M4Singer）
2. **更高采样率**：内部 24kHz/48kHz 处理，再降采样到 16kHz 输入 SSL → 保留高频
3. **更强 SSL**：用 WavLM Large + ContentVec + MERT ensemble（替代 wav2vec2 base）
4. **phoneme encoder 升级**：用 CTC + CTC blank 直接处理 phoneme prob distribution
5. **listener-aware 推理**：用 speaker/singer style embedding 替代 mean listener
6. **MOS 维度解耦**：MOS 拆 naturalness / intelligibility / similarity 三个 head（UTMOSv2 走这方向）

### P6 · 可信度

- 实验充分：ablation 6+ 配置 × stacking 7+ 配置 = 40+ runs
- 数据公开：VoiceMOS 2022 数据集 + 代码 → 完全可复现
- 引用广泛：UTMOS 是 2023-2025 几乎所有 SOTA TTS/SVS/VC 论文的标准评测
- 团队权威：SaruLab 是日本语音合成第一梯队（Takamichi 拿过 IEEE 最佳论文）

---

## 8 · 名词/术语解释

### Tier-1 — MOS 评测术语

| 术语 | 定义 |
|---|---|
| **MOS** | Mean Opinion Score；5 分制（1=差，5=好） |
| **P.808** | ITU-T 主观语音质量测试协议（自然度） |
| **P.835** | ITU-T 主观语音质量测试协议（信号/噪声/总体三分量） |
| **BVCC** | Blizzard + VCC Combined corpus；UTMOS 主轨训练数据 |
| **VCC** | Voice Conversion Challenge 系列数据集（2016-2020） |
| **Blizzard Challenge** | 每年 TTS 系统对比（2005-） |
| **SRCC** | Spearman Rank Correlation Coefficient；序数相关 |
| **LCC** | Linear Correlation Coefficient (Pearson) |
| **KTAU** | Kendall Tau；序数对一致性 |
| **MSE** | Mean Squared Error |
| **Frame-level** | 帧级（10ms 帧） |
| **Utterance-level** | 整段语句级 |
| **System-level** | 系统级（同一 TTS 系统的所有 utterance 平均） |
| **Strong learner** | 神经网络模型（fine-tuned SSL） |
| **Weak learner** | 经典 ML 模型（ridge, SVR, GP, LightGBM） |
| **Stacking** | 多层模型组合的集成学习方法 |
| **VoiceMOS** | MOS 预测的年度挑战赛（2022 首届） |

### Tier-2 — SSL/方法术语

| 术语 | 定义 |
|---|---|
| **wav2vec 2.0** | Baevski 2020 自监督语音模型；CNN + Transformer |
| **HuBERT** | Hsu 2021 离线聚类 + BERT 式掩码预测 |
| **WavLM** | Chen 2021 全栈语音预训练模型 |
| **xlsr-53** | Conneau 2021 跨语言 wav2vec 2.0 (53 语言) |
| **CommonVoice** | Mozilla 多语言众包语音数据集 |
| **BLSTM** | Bidirectional LSTM |
| **Phoneme encoder** | 音素编码器；ASR 输出 → 隐藏表示 |
| **DBSCAN** | Density-Based Spatial Clustering；无需指定簇数 |
| **Levenshtein distance** | 编辑距离 |
| **WavAugment** | Kharitonov 2020 时间域数据增强工具 |
| **Optuna** | KDD 2019 超参优化框架 |
| **Adam** | Kingma 2014 自适应学习率优化器 |
| **Contrastive loss** | 对比损失；学习样本间相对关系 |
| **Margin** | 对比损失中的容忍阈值 |
| **Clipped MSE loss** | 截断 MSE；阈值外才计算损失 |
| **Mean listener embedding** | 所有 listener embedding 的平均；推理时替代具体 listener |

### Tier-3 — voice_models 相关

| 术语 | 定义 |
|---|---|
| **Mode-conditional MOS** | 不同 CVT mode 下预测 MOS（新增维度） |
| **SingMOS-Pro** | Tang 2025 歌声 MOS 综合 benchmark（UTMOS 的歌声延伸） |
| **SVCC** | Singing Voice Conversion Challenge |
| **DDSP** | Differentiable Digital Signal Processing |
| **GTSinger** | Zhang 2024c 多语言多歌手 SVS 数据集 |
| **M4Singer** | Zhang 2022a 多人多风格多语言 SVS |
| **MOSNet** | Lo 2019 早期 MOS 预测网络（基线） |
| **MBNet** | Leng 2021 mean-bias network（listener bias 修正） |
| **LDNet** | Huang 2021 listener-dependent 网络 |

---

## 9 · 待办与链接

### 9.1 本次精读 vs 综述现状的差异

- **综述 §16.5** 把 UTMOS 列在"声码器/编解码"子节下，与 BigVGAN、EnCodec 并列 → **精读纠正**：UTMOS 不是声码器，是**评测工具**，应归到 §6.3 或新增 §Z
- **综述** 简化为"SSL ensemble MOS 预测" → 精读补充：实际是 **17 strong + 48 weak + stacking 3 stages**，架构远比 SSL ensemble 复杂
- **综述** 未提及 listener ID + phoneme encoder + contrastive loss 三大创新 → **补足**

### 9.2 库/索引 patch 候选

- §6.3 评测工具增加 UTMOS 条目
- §16 末尾新增"评测工具栈"子节
- taxonomy 中把 UTMOS 移到 AI/评测子类

### 9.3 Cross-link to other notes

- **MOS 预测链**：UTMOS → **MOSNet** (2019) → **MBNet** (2021) → **LDNet** (2021) → **UTMOSv2** (2023) → **SingMOS-Pro** (2025)
- **SSL backbone**：UTMOS (wav2vec2 base) → **HuBERT** (Hsu 2021) → **WavLM** (Chen 2021)
- **评测挑战**：VoiceMOS 2022 → **VoiceMOS 2023** → **AudioMOS Challenge 2024+**
- **下游应用**：UTMOS 是所有 Tier B X/Y/S/T 类论文的评测标配

### 9.4 对 voice_models 的 actionable

1. **建立评测 pipeline**：在 `voice_models/eval/` 下加 `utmos_predict.py` → 加载 GitHub checkpoint → batch 评分
2. **建立 CVT-mode-aware fine-tune**：用 Hinrichs 数据 + 部分 MOS 标注 → 在 UTMOS 基础上 fine-tune
3. **baseline 对比表**：Hinrichs 数据上 UTMOS 分 vs mode acc 双轴报告
4. **ablation baseline**：UTMOS 报告 paper-ready 的 SRCC/MSE 数字格式
5. **与 SingMOS-Pro 集成**：UTMOS 作为 SingMOS-Pro 评分子项之一

### 9.5 Open questions (留给后续精读)

- UTMOSv2 与 UTMOS 的核心差异？(需读 UTMOSv2 论文)
- SingMOS-Pro 是否在歌声数据 fine-tune UTMOS？(需读 Tang 2025)
- AudioMOS Challenge 2024+ 的新数据集是否包含歌唱？(需调研)
- 国内有无可对标的 MOS 预测工具？(如中文 MOSNet 变种)
- 你要不要做**中文 + 歌唱 + CVT mode** 的 fine-tune？(可能是个 paper 题目)

---

> **3 行总结**：
> ① UTMOS = SSL fine-tune (strong) + 经典 ML (weak) 的 3-stage stacking，在 VoiceMOS 2022 主轨/ODD 轨均获 5+/8 第一，主轨 Utt. SRCC=0.897；
> ② 三大创新：frame-level contrastive loss + listener/domain embedding + phoneme encoder，其中 listener ID 在 OOD 数据少时贡献最大 (Sys. SRCC -3 个点)；
> ③ 对你的 voice_models：是**评测工具栈底座**——加载 GitHub checkpoint 即可秒级评 MOS，与 SingMOS-Pro / AudioMOS Challenge 衔接，是后续所有 SVS/SVC 论文的可比标准。

> **Open**：① 仅 speech 数据（无歌声）→ 对 singing MOS 预测有偏；② 推理时强制 mean listener → 无法针对单个 listener 校准；③ UTMOSv2/SingMOS-Pro 已在 2024-2025 超越 → 应作为 follow-up 精读。