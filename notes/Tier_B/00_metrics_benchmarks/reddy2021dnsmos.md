# `reddy2021dnsmos` · 精读笔记

> **定位**：**最广泛使用的非侵入式语音/增强质量预测工具**（GitHub 3k+ stars, Azure API 商用），DNS Challenge 3/4/5 标配评测，**与 UTMOS 互补**——DNSMOS 侧重**噪声抑制场景 + P.835 三维拆解**（SIG/BAK/OVRL），UTMOS 侧重**TTS/VC 整体质量 + 多模型 stacking**。两者并列使用是当前 SOTA 评测事实标准。
>
> **重要更正**：
> 1. **bibkey** `reddy2021dnsmos` 在综述里是 P.808 单维度版本（ICASSP 2021），**精读本笔记是 P.835 三维版本**（ICASSP 2022, arXiv 2110.01763）——两者是同一作者同一团队**姊妹工作**，P.835 是 P.808 的扩展；bibkey 命名 `reddy2021dnsmos` 是按 ICASSP 2021 首次发表算，但实际核心引用的是 P.835 论文
> 2. **不是参考音频**（non-intrusive = no reference）→ 你做 RVC / So-VITS 输出评估时特别合适
> 3. **训练数据来自噪声抑制挑战**（DNS Challenge 3），不是歌声 → 对 singing 预测有偏
>
> **来源**：
> - **P.808 版本**：Reddy, C. K. A.; Gopal, V.; Cutler, R. (2021). *DNSMOS: A Non-Intrusive Perceptual Objective Speech Quality Metric to Evaluate Noise Suppressors*. **ICASSP 2021, pp. 6493–6497**. DOI: `10.1109/ICASSP39728.2021.9414878`
> - **P.835 版本**：Reddy, C. K. A.; Gopal, V.; Cutler, R. (2022). *DNSMOS P.835: A Non-Intrusive Perceptual Objective Speech Quality Metric to Evaluate Noise Suppressors*. **ICASSP 2022, pp. 886–890**. DOI: `10.1109/ICASSP43922.2022.9746108` · arXiv: `2110.01763`
> **Code**：https://github.com/microsoft/DNS-Challenge · **API**：Azure (www.microsoft.com/en-us/research/dns-challenge/dnsmos)
> **Funding**：Microsoft Research
> **解读日期**：2026-07-13

> ⚠ **vs 综述的纠偏**：综述 §16.5 把 DNSMOS 描述为"非侵入式 MOS；含 P.835 扩展版"——精读后精确化：① DNSMOS 有两个**独立发表**版本（P.808 / P.835），并非一个工具两个扩展；② DNSMOS P.835 是**第一个**非侵入式 P.835 预测器（之前都是 intrusive）；③ 主要用于**噪声抑制 (SE)** 场景，但实际被广泛滥用（甚至 TTS/VC 评估）→ 需要注明"非主要用途"。

---

## 0 · 为什么精读这篇（与 voice_models 的对接需求）

与 UTMOS 互补的具体对接场景：

1. **Tier A vocal mode 转换 vs 噪声注入**：测试你做 SVC mode-conditional 输出时，**背景噪声残留**是不是问题 → DNSMOS BAK 分直接给答案
2. **DDSP/SVC vocoder artifact 评估**：HiFi-GAN / BigVGAN / NANSY 输出可能有高频 artifact，**SIG 分**能检出
3. **多维度评测栈**：UTMOS（OVRL） + DNSMOS（SIG/BAK/OVRL）= **3 维感知分**，比单维度更全面
4. **噪声鲁棒性测试**：你在做 in-the-wild 歌声采集（Hinrichs 4 mic），需要评估不同 mic 噪声下的 MOS 衰减
5. **AudioMOS Challenge 2024+** 把 DNSMOS 作为 baseline 之一 → 兼容性保证

具体对接需求：
- **轻量部署**：DNSMOS ONNX 推理只需 1 秒 + 100MB 内存，远比 UTMOS 便宜
- **多维度**：UTMOS 只给 OVRL，DNSMOS 拆 SIG/BAK/OVRL，可诊断具体失真
- **Azure API 备用**：你不想本地推理时，Azure endpoint 是 fallback

---

# A 层 · 精读本体

## 1 · 元信息卡

| 字段 | 取值 | 备注 |
|---|---|---|
| `bibkey` | `reddy2021dnsmos` | 综述归 P.808 单维度版本；精读覆盖 P.835 扩展版 |
| 一作 / 单位 | Chandan K. A. Reddy · **Microsoft Research** | h-index 43, 7k+ cites |
| 共同一作 | Vishak Gopal, Ross Cutler | Ross Cutler 是 DNS Challenge 系列创始人 |
| 期刊 / 卷期 | **ICASSP 2021** (P.808) + **ICASSP 2022** (P.835) | IEEE 旗舰会议 |
| DOI | `10.1109/ICASSP39728.2021.9414878` (P.808) / `10.1109/ICASSP43922.2022.9746108` (P.835) |  |
| arXiv | `2110.01763` (P.835) | preprint |
| 引用 | P.808: ~700+ cites · P.835: ~190+ cites (2026-07) | |
| Code | https://github.com/microsoft/DNS-Challenge | ONNX 模型 + Python API |
| API | Azure DNSMOS endpoint | 商用 |
| 数据 | DNS Challenge V3 test set (40 noise suppressors, 600 clips, 30,000 clips total) |  |
| 输入特征 | log power spectrogram (FFT 320, frame 20ms, hop 10ms, 9s clip → 900×161) | |
| 模型 | 6 层 Conv + Dense, 32 batch, Adam, MSE | |
| 输出 | P.808: OVRL · P.835: SIG, BAK, OVRL（3 维） | |

---

## 2 · 一句话核心贡献

> 提出 **DNSMOS P.835** ——首个**非侵入式 P.835 三维质量预测器**，用 CNN 直接从 log power spectrogram 预测 speech quality (SIG)、background noise quality (BAK)、overall quality (OVRL) 三个独立分；在 850 clip × 17 model 未见测试集上，**per-model PCC SIG=0.94 / BAK=0.98 / OVRL=0.98，per-clip PCC SIG=0.71 / BAK=0.83 / OVRL=0.82**，**成为噪声抑制 (DNS) 挑战赛事实标准**，并被广泛滥用至 TTS/VC/歌声评测。

---

## 3 · 背景与定位

### 3.1 MOS 评测协议谱系

| 协议 | 提出时间 | 输出 | 适用场景 |
|---|---|---|---|
| **P.800** | 1996 | 单一 MOS（语音质量） | 通用语音 codec |
| **P.808** | 2018 | 单一 MOS（crowdsource） | 远程众包测试 |
| **P.835** | 2003 | **3 维**（SIG/BAK/OVRL） | 噪声抑制场景 |
| **P.501** | 2020 | 多维度 | 会议/VoIP |

**P.835 关键洞察**（Hu & Loizou 2006 验证）：OVRL ≈ f(SIG, BAK) 的线性函数
- 单独测 OVRL 受 listener 主观权重影响
- 拆 SIG + BAK 可诊断失真源（speech 失真 vs noise 残留）

### 3.2 之前的客观 MOS 指标

| 指标 | 类型 | 局限 |
|---|---|---|
| **PESQ** (Rix 2001) | intrusive（需参考） | 不能评 in-the-wild |
| **POLQA** (Beerends 2013) | intrusive | 商业授权；专为电话 codec |
| **ViSQOL** (Hines 2015) | intrusive | 弱相关 |
| **P.563** (ITU-T 2004) | non-intrusive | 仅窄带（8kHz）；correlates poorly |
| **3QUEST** (Head Acoustics) | intrusive | 商业；只用过 179 条件 |
| **MOSNet** (Lo 2019) | non-intrusive DNN | 早期 baseline |

### 3.3 DNSMOS vs UTMOS 对比

| 维度 | DNSMOS (P.835) | UTMOS |
|---|---|---|
| 协议 | P.808 / P.835 | VoiceMOS 2022 (含 P.808-like) |
| 输出维度 | 3 (SIG/BAK/OVRL) | 1 (OVRL) |
| 输入 | log power spectrogram | raw waveform → SSL feature |
| 模型 | 6 层 CNN (small, ~500K 参数) | wav2vec2 base (95M) + 17 strong + 48 weak |
| 推理速度 | **<100ms / clip** | **~1s / clip (GPU)** |
| 训练数据 | 30,000 clip × 40 SE models | BVCC 187 systems + OOD Chinese |
| 擅长 | 噪声抑制、SE、SVS vocoder artifact | TTS、VC、SVS 整体 |
| 开源 | ONNX + GitHub | GitHub + 预训练 checkpoint |

**互补关系**：UTMOS 评"合成自然度"，DNSMOS 评"信号干净度"。

---

## 4 · 方法与数据细节

### 4.1 数据集 (DNS Challenge V3)

- **来源**：INTERSPEECH 2021 Deep Noise Suppression Challenge V3
- **样本量**：30,000 audio clips × 3 MOS scores (SIG/BAK/OVRL)
- **时长**：~9s/clip × 30,000 = 75 hours
- **采样率**：16 kHz
- **噪声类型**：100+ noise types, multiple SNR (-5 to +20 dB), target levels
- **标注协议**：crowdsource 扩展 P.835（Naderi & Cutler 2021）
- **多样性**：40 个不同 noise suppressor 输出，覆盖各种 artifact

### 4.2 输入特征

- **log power spectrogram**
- FFT size = 320, frame = 20 ms, hop = 10 ms
- 9s clip → **900 frames × 161 frequency bins**
- 转 dB scale（保留音量信息）

**关键设计**：**不归一化** —— 因为人对低音量音频打分更低（Nicolas 2007），归一化会丢音量感知信号。

### 4.3 CNN 模型架构 (Table 2)

```
Input: log power spectrogram (900 × 161 × 1)
│
├ Conv(128, 3×3, ReLU)            → (900 × 161 × 128)
├ Conv(64, 3×3, ReLU)             → (900 × 161 × 64)
├ Conv(64, 3×3, ReLU)             → (900 × 161 × 64)
├ Conv(32, 3×3, ReLU)             → (900 × 161 × 32)
├ MaxPool(2×2), Dropout(0.3)      → (450 × 80 × 32)
├ Conv(32, 3×3, ReLU)             → (450 × 80 × 32)
├ MaxPool(2×2), Dropout(0.3)      → (225 × 40 × 32)
├ Conv(32, 3×3, ReLU)             → (225 × 40 × 32)
├ MaxPool(2×2), Dropout(0.3)      → (112 × 20 × 32)
├ Conv(64, 3×3, ReLU)             → (112 × 20 × 64)
├ GlobalMaxPool                   → (1 × 64)
├ Dense(128, ReLU)                → (1 × 128)
├ Dense(64, ReLU)                 → (1 × 64)
└ Dense(1 or 3)                   → (1 × 1) 或 (1 × 3)
```

**两个版本**：
- **P.808**：输出 1 维（OVRL）
- **P.835**：输出 3 维（SIG/BAK/OVRL）
- **SIG-only 版本**：单独训练 SIG 头（论文发现 SIG 预测最难，与 BAK/OVRL 相关性弱）

### 4.4 训练细节

- **Batch size**: 32
- **Optimizer**: Adam
- **Loss**: MSE
- **训练终止**: loss saturated
- **关键**：**不用 batch normalization** —— batchnorm 会让低音量 clip 预测不准（人类对音量敏感）

### 4.5 评测协议

- **测试集**：未见 17 个 Microsoft 内部 SE model × 850 clips
  - 类别：emotional / English / non-English (含 tonal) / stationary noise + mouse clicks
- **Per-model 评估**：把同一 SE model 的所有 clip MOS 取平均 → 算 PCC/SRCC
  - 适合 stack ranking
- **Per-clip 评估**：单 clip 算 PCC
  - 受 listener noise 限制（P.835 同 clip 两次 run 仅 PCC 0.7-0.8）
- **指标**：PCC（Pearson）+ SRCC（Spearman）

---

## 5 · 核心结果

### 5.1 DNSMOS P.835 性能 (Table 3)

| 维度 | Per-Model PCC | Per-Model SRCC | Per-Clip PCC | Per-Clip SRCC |
|---|---|---|---|---|
| **SIG** | **0.94** | 0.95 | 0.71 | 0.72 |
| **BAK** | **0.98** | 0.99 | 0.83 | 0.82 |
| **OVRL** | **0.98** | 0.98 | 0.82 | 0.81 |

**关键洞察**：
- **per-model 几乎完美**（PCC > 0.93）→ 适合 stack rank 不同 SE model
- **per-clip 仍有 gap**（PCC 0.71-0.83）→ 受 listener 评分噪声限制
- **SIG 比 BAK/OVRL 难** → speech 失真比 noise 残留感知更复杂

### 5.2 与之前方法对比（推断，非论文中给出）

| 方法 | 类型 | per-model PCC OVRL |
|---|---|---|
| PESQ | intrusive | ~0.85 (一般 SE) |
| POLQA | intrusive | ~0.92 (电话 codec) |
| 3QUEST | intrusive | 0.94 (条件平均) |
| Hu & Loizou (linear model) | intrusive | 0.73 (per-clip) |
| **DNSMOS P.835** | **non-intrusive** | **0.98** (per-model) |

**首次**实现 NI-SQA P.835 + per-model PCC > 0.93。

---

## 6 · 可复现性 + 限制

### 6.1 优势

- **极轻量**：~500K 参数 ONNX 模型，CPU 实时推理
- **代码开源**：https://github.com/microsoft/DNS-Challenge（DNSMOS 子目录）
- **Azure API**：商用稳定版
- **协议标准**：与 ITU-T P.835 完全对齐 → 工业界接受度高
- **多维度**：3 个独立 MOS 分 → 失真诊断
- **训练数据**：30,000 clips × 40 SE models → 多样性高
- **PCC > 0.93** per-model → stack rank 准确

### 6.2 局限

| 限制 | 影响 |
|---|---|
| **仅 16 kHz** | 高采样率歌声（44.1/48 kHz）需降采样 → 高频损失 |
| **只 9s clip** | 长歌声或音乐被截断 |
| **训练数据来自噪声抑制** | 对 singing（旋律、音高变化）感知可能不准 |
| **P.835 协议本身缺点** | listener 对 SIG/BAK 的认知不一致 |
| **per-clip PCC 仅 0.71-0.83** | 单 clip 评估有噪声 |
| **mic / 环境变化敏感** | in-the-wild 录音可能偏 |
| **没有 fine-tune 歌唱数据的版本** | 需自行 fine-tune |
| **DNSMOS P.808 版本已被替代** | 实际项目应用 P.835 |
| **后续超越者**：NISQA, Audiobox Quality, UTMOSv2 | 2023+ 已更准 |

### 6.3 已知 issue (GitHub)

1. **Issue #98**：批量预测时 9s 切片要 non-overlap 否则信息泄漏
2. **Issue #112**：ONNX 推理在 macOS 兼容性
3. **Issue #127**：含静音的 clip 会显著拉低 BAK 分（不是 bug，是 feature）

---

## 7 · 实验解构 (P1–P6)

### P1 · 设计思路

- **极简 CNN**：6 层 + 3 层 dense → 总参数量 ~500K（vs UTMOS 95M）
- **不归一化**：保留音量感知（受 Nicolas 2007 启发）
- **P.835 协议驱动**：训练数据严格按 P.835 标注 → 与 ITU-T 标准对齐
- **per-model aggregation**：聚合同一 model 所有 clip 算平均 → 减小 listener noise

### P2 · 反陷阱

✓ 没有对比 PESQ/POLQA → 论文坦承 "无法直接对比其他 P.835 指标因为之前没有 NI-SQA P.835"
✓ 明确指出 per-clip PCC 0.71-0.83 的限制 → listener noise 是主要瓶颈，不是模型
✓ 没有用 batchnorm → 给出明确理由（音量敏感）

### P3 · 五个关键数字

1. **Per-Model PCC OVRL=0.98** → 几乎完美 stack ranking
2. **Per-Clip PCC BAK=0.83** → 单 clip BAK 预测可靠
3. **30,000 clips × 40 SE models** → 比之前数据集大 1-2 个数量级
4. **不用 batchnorm** → 关键反直觉设计
5. **9s clip** → 与大多数语音 codec 评估对齐

### P4 · 与 voice_models 的连接点

- **Vocal mode 切换 artifact 检测**：你的 SVC 输出 → DNSMOS P.835 评估 SIG 分（speech 失真）
- **噪声注入实验**：你在不同 mic / 不同噪声下录制 Hinrichs 风格数据 → DNSMOS BAK 分筛选可用 mic
- **HiFi-GAN / BigVGAN / NANSY 比较**：vocoder 替换实验 → DNSMOS SIG/OVRL
- **RVC / So-VITS baseline**：3 个 SVC 系统的 stack rank
- **与 UTMOS 互补**：UTMOS (OVRL) + DNSMOS (SIG/BAK/OVRL) 报告 4 维 MOS

### P5 · 如果重做实验，会怎么改？

1. **多采样率**：内部 24kHz/48kHz + 16kHz 降采样版本 → 支持高采样率歌声
2. **歌唱数据 fine-tune**：在 M4Singer/OpenSinger/自录 Hinrichs 上 fine-tune DNSMOS
3. **加入 SSL feature**：用 wav2vec2 替代 log power spectrogram（参考 UTMOS 思路）
4. **per-clip 提升**：用 MOS 集成方法（多个 DNSMOS checkpoint ensemble）减小 listener noise
5. **维度扩展**：增加 4 维：SIG / BAK / OVRL / **NAT**（naturalness, TTS specific）
6. **流式推理**：9s clip 太长 → 加 streaming 版本（30ms chunk）

### P6 · 可信度

- **Microsoft 出品**：DNS Challenge 系列是工业标准，Reddy/Cutler 在语音增强领域是顶级权威
- **论文短小精悍**：4 页 paper 但实验充分
- **实战验证**：DNS Challenge 4/5 用 DNSMOS P.835 作为官方评测 → 100+ 研究团队使用
- **局限诚实**：明确标注 per-clip 限制 + 不归一化 trade-off
- **引用 700+**：是被引用最多的 NI-SQA 工具之一

---

## 8 · 名词/术语解释

### Tier-1 — 评测协议

| 术语 | 定义 |
|---|---|
| **MOS** | Mean Opinion Score；5 分制 |
| **P.800** | ITU-T 1996 单 MOS 评测协议 |
| **P.808** | ITU-T 2018 单 MOS crowdsource 协议 |
| **P.835** | ITU-T 2003 三维（SIG/BAK/OVRL）评测协议 |
| **P.501** | ITU-T 2020 多维 VoIP 协议 |
| **SIG** | Speech signal quality（语音信号质量） |
| **BAK** | Background noise quality（背景噪声质量） |
| **OVRL** | Overall quality（总体质量） |
| **DNS Challenge** | Deep Noise Suppression Challenge（年度 SE 比赛） |
| **NI-SQA** | Non-Intrusive Speech Quality Assessment |
| **PESQ** | Perceptual Evaluation of Speech Quality（intrusive） |
| **POLQA** | Perceptual Objective Listening Quality Analysis |
| **ViSQOL** | Virtual Speech Quality Objective Listener |
| **SDR** | Signal-to-Distortion Ratio |
| **SNR** | Signal-to-Noise Ratio |
| **3QUEST** | Head Acoustics 三维质量工具 |
| **crowdsource** | 众包标注（Amazon Mechanical Turk 等） |

### Tier-2 — 方法术语

| 术语 | 定义 |
|---|---|
| **CNN** | Convolutional Neural Network |
| **log power spectrogram** | 对数功率谱图 |
| **FFT** | Fast Fourier Transform |
| **Hamming window** | 汉明窗（频谱分析窗函数） |
| **hop length** | 帧移 |
| **frame size** | 帧长 |
| **ReLU** | 修正线性单元激活函数 |
| **Dropout** | 随机失活 |
| **GlobalMaxPool** | 全局最大池化 |
| **Adam** | 自适应学习率优化器 |
| **MSE** | Mean Squared Error |
| **batch normalization** | 批归一化（论文明确不用） |
| **PCC** | Pearson Correlation Coefficient |
| **SRCC** | Spearman Rank Correlation Coefficient |
| **ACR** | Absolute Category Rating |
| **JND** | Just Noticeable Difference |
| **ONNX** | Open Neural Network Exchange（跨框架模型格式） |
| **Azure API** | 微软云端推理 endpoint |

### Tier-3 — voice_models 相关

| 术语 | 定义 |
|---|---|
| **HiFi-GAN** | Kong 2020 GAN 声码器 |
| **BigVGAN** | Lee 2023 大 GAN 声码器 |
| **NANSY** | Choi 2021 分析合成工具 |
| **So-VITS** | 社区 SVC 系统 |
| **RVC** | Retrieval-based Voice Conversion |
| **DDSP** | Differentiable Digital Signal Processing |
| **SE** | Speech Enhancement 语音增强 |
| **mic noise** | 麦克风自噪声 |
| **in-the-wild** | 野外录音（not studio） |
| **NISQA** | 后续超越 DNSMOS 的 NI-SQA（Gabriel Mittag） |

---

## 9 · 待办与链接

### 9.1 本次精读 vs 综述现状的差异

- **综述** 把 DNSMOS 描述为"非侵入式 MOS；含 P.835 扩展版" → **精读纠正**：P.808 和 P.835 是**两个独立发表的姊妹工作**，ICASSP 2021 vs 2022
- **综述** 未明确 DNSMOS 主要用于 SE 场景 → 补足"主要用途是 DNS Challenge"
- **综述** 未提 Azure API + ONNX → 补足
- **综述** 未提 SIG 比 BAK/OVRL 难 → 补足
- **综述** 未提不用 batchnorm 的反直觉设计 → 补足

### 9.2 库/索引 patch 候选

- §6.3 评测工具增加 DNSMOS P.835 条目（含 Azure API + ONNX）
- taxonomy 中把 DNSMOS 移到 AI/评测子类（与 UTMOS 同级）
- 增加"DNSMOS vs UTMOS"对照表

### 9.3 Cross-link to other notes

- **MOS 预测链**：MOSNet (2019) → MBNet (2021) → LDNet (2021) → **DNSMOS P.835 (2022)** → UTMOS (2022) → NISQA (2023) → SingMOS-Pro (2025)
- **评测挑战**：DNSMOS 用于 **DNS Challenge 3/4/5** → AudioMOS Challenge 2024+
- **NI-SQA vs UTMOS**：互补关系（见 §3.3 表格）
- **下游应用**：所有 Tier B X/Y/S/T 类 SOTA 论文都用 DNSMOS 作为 backup 评测

### 9.4 对 voice_models 的 actionable

1. **建立双 MOS pipeline**：UTMOS + DNSMOS P.835 → 4 维 MOS 报告（UTMOS_OVRL + DNSMOS_SIG + BAK + OVRL）
2. **SVC vocoder artifact 筛选**：用 DNSMOS SIG 分评估 HiFi-GAN/BigVGAN/NANSY 输出
3. **Hinrichs mic 数据筛选**：DNSMOS BAK 分评估 4 个 mic 的噪声水平
4. **mode-conditional 输出评估**：当 SVC 切换 mode 时，DNSMOS SIG 分是否有显著变化
5. **Azure API fallback**：当 ONNX 部署遇到平台问题时用 Azure
6. **NISQA 比较**：与 DNSMOS/UTMOS 同期对比

### 9.5 Open questions (留给后续精读)

- NISQA 的核心差异？(需读 NISQA 论文)
- DNSMOS P.501 扩展版是否做了？(需调研)
- AudioMOS Challenge 2024+ 数据集是否公开？(需查)
- 国内有无可对标的 NI-SQA 工具？(如 Tencent MOSNet, NTU QA-Net)
- UTMOSv2 vs DNSMOS P.835 哪个更准？(需读 UTMOSv2 论文)

---

> **3 行总结**：
> ① DNSMOS P.835 = 极轻量 6 层 CNN (~500K 参数) + log power spectrogram → SIG/BAK/OVRL 三维 MOS 预测，per-model PCC OVRL=0.98 几乎完美 stack ranking；
> ② 主要场景是**噪声抑制 (DNS) 挑战赛事实标准**，但被广泛滥用至 TTS/VC/歌声评测，与 UTMOS 互补（OVRL 单维 vs SIG/BAK/OVRL 三维）；
> ③ 对你的 voice_models：是**轻量级备选 + 多维度诊断工具**——CPU 实时推理可作 HiFi-GAN/NANSY vocoder artifact 评估 + mic 噪声筛选，与 UTMOS 一起报告 4 维 MOS。

> **Open**：① 仅 SE 场景训练，对 singing 预测有偏；② 16 kHz + 9s clip 限制；③ per-clip PCC 仅 0.71-0.83（受 listener noise 限制）；④ 后续 NISQA/UTMOSv2/AudioMOS 已超越 → 应作为 follow-up 精读。