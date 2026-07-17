# Ani Justus, Agrawal, Kadiri & Narayanan (2026) — *voice2mode: Phonation Mode Classification in Singing using Self-Supervised Speech Models*

> Bibkey: `voice2mode2026`  
> Type: Tier-A core  ·  Status: ✅ NOTE COMPLETE  ·  Last updated: 2026-07-09

---

## 0. Meta-info & Source

| Field | Value |
|---|---|
| **Authors** | Aju Ani Justus¹, Ruchit Agrawal², Sudarsana Reddy Kadiri³, Shrikanth Narayanan³ |
| **Affiliations** | ¹ University of Birmingham (UK), ² Carnegie Mellon (Qatar), ³ USC (LA, USA) |
| **Title** | *voice2mode: Phonation Mode Classification in Singing using Self-Supervised Speech Models* |
| **Venue** | Open MIND 2026 (CC-BY) — 预印本 |
| **arXiv** | `2602.13928` (2026-02-14) |
| **OpenAlex** | https://openalex.org/W7129194168 |
| **License** | CC-BY (green OA) |
| **Code** | 公开（GitHub 仓库 — 论文 footnote 1 引用） |
| **PDF source** | `https://arxiv.org/pdf/2602.13928` |
| **Key Words** | phonation mode classification; singing; self-supervised models; speech and audio processing; transfer learning |

> ⚠ **重要**：voice2mode 用的是 **Sundberg 4 phonation（breathy / modal / flow / pressed）**，**不是 CVT 4 mode**——数据集来自 Proutskova 2012 (CC-BY-NC-SA)。综述里 §2 #4 标注的 "HuBERT ~95.7%" 完全准确，但应明确**标签体系是 Sundberg 而非 CVT**。

---

## 1. Core Contribution (TL;DR)

> **首个用 SSL 语音基础模型（HuBERT, wav2vec2-Base/Large）做歌唱 phonation mode 分类的工作**。Proutskova 数据集 763 段持续元音，4 类（Sundberg breathy/modal/flow/pressed），单女高音，A3–G5。**HuBERT 第 5 层 embedding + SVM → 95.7% ± 3.0%**，比最佳手工特征（spectrogram + SVM = 79.9%）**绝对提升 12–15%**。

**对 voice_models 的价值**：
- **直接可迁移到你的 `voice_models/03e_benchmark_mert.py`** — 同样的 SSL + 浅分类器范式
- **layer-wise 分析证据**：早期层 ≈ 声学/语音细节；晚期层 ≈ ASR 语义 → **你的模型应该取早期层 embedding**
- 但标签是 **Sundberg 4 mode**，不是 CVT → 需要做**标签映射**才能用到你的 CVT 任务
- Proutskova 数据集（CC-BY-NC-SA，**已分析过的同一份**）→ 可直接复用做 CVT 任务的 SSL 基线

---

## 2. Background — 为什么 SSL 是关键

### 2.1 之前方法的局限

| 路线 | 局限 |
|---|---|
| **手工特征**（Proutskova 2013 glottal inverse filtering） | 需要精确 source-filter 分离 → 高音域不可靠 |
| **调制谱特征**（Brandner 2023） | 仍是手工设计 |
| **Modulation spectra + cepstral**（Rouas 2016, Stoller 2016） | 浅层架构 |
| **ResNet/CRNN**（Sun 2020, Wang 2023） | 需要大量标签 + 任务特定设计 |
| **Wavelet scattering**（Mittapalle 2024） | 手工设计的小波路径 |

### 2.2 SSL 在 speech 语音质量上的成功

- Kadiri 2024 (CSL)：HuBERT / wav2vec2 在**语音** voice quality 上显著优于谱特征
- 但**歌唱 vs 语音**有 3 大差异：
  1. **持续元音**（vs 语音的瞬态）
  2. **vibrato**
  3. **音高范围广**（A3–G5 = 2.5 倍频程）
- → 需要验证 SSL 是否能迁移到歌唱

---

## 3. Methods

### 3.1 数据集

- **Proutskova 2012/2013 数据集**（CC-BY-NC-SA, 公开）
- 763 段持续元音
- **单女高音**，俄罗斯专业歌手
- 4 类 phonation mode（Sundberg 体系）：breathy / modal / flow / pressed
- 9 个元音：A, AE, I, O, U, UE, Y, OE, E
- 音高：A3–G5（2.5 倍频程）
- 采样率 44.1 kHz → 下采样到 16 kHz（SSL 模型要求）+ 归一化 [-1, +1]

### 3.2 Feature Extractor (FE)

3 个 SSL 模型：

| 模型 | 层数 | 维度 | 预训练数据 | 备注 |
|---|---|---|---|---|
| **wav2vec2-Base** | 12 + 输入层 | 768 | LibriSpeech (ASR fine-tuned) | |
| **wav2vec2-Large** | 24 + 输入层 | 1024 | 同上 | |
| **HuBERT** | 24 + 输入层 | 1024 | LibriSpeech + masked prediction of clustered units | **冠军模型** |

提取方式：每个 layer 输出 + CNN 输入层 = N 个 sequence → **global mean pooling** → 1 个固定向量

→ 13 个 wav2vec2-Base 向量，25 个 wav2vec2-Large 向量，25 个 HuBERT 向量 per sample

### 3.3 Classifier (PMC)

| 分类器 | 备注 |
|---|---|
| **SVM (linear kernel)** | C, gamma 网格搜索 |
| **XGBoost** | lr, depth 网格搜索 |

→ 简化（因数据量小，763 段）

### 3.4 评估

- **Stratified 5-fold CV**（每 fold 含全部 4 类）
- 报告 mean ± std accuracy + 混淆矩阵

### 3.5 Baselines

| Baseline | 维度 | 描述 |
|---|---|---|
| Spectrogram | 513 | 25ms Hamming, 5ms hop, 1024 FFT, log-magnitude, time-averaged |
| Mel-spectrogram | 80 | 80 mel-bands, log, time-averaged |
| MFCC | 39 | 13 coeff + Δ + ΔΔ, time-averaged |

---

## 4. Results

### 4.1 Baseline 性能 (Table 1)

| Feature | SVM | XGB |
|---|---|---|
| Spectrogram | **79.9 ± 2.6** | 79.6 ± 3.1 |
| Mel-spectrogram | 79.0 ± 2.7 | 79.8 ± 2.6 |
| MFCC | 73.2 ± 4.2 | 74.1 ± 3.3 |

→ Spectrogram + SVM 最佳 baseline

### 4.2 SSL Best-Layer 性能 (Table 2)

| Feature | Best Layer | SVM | XGB |
|---|---|---|---|
| Spectrogram (baseline) | — | 79.9 | 79.6 |
| wav2vec2-Base | **Layer 0** | 90.7 ± 5.1 | 83.7 ± 7.0 |
| wav2vec2-Large | **Layer 0** | 90.2 ± 5.3 | 82.6 ± 5.1 |
| **HuBERT** | **Layer 5** | **95.7 ± 3.0** | 92.0 ± 4.0 |

→ HuBERT 绝对比 baseline 高 **12-15%**
→ wav2vec2-Base 在 Layer 0 优于 Large，但 Large 在其他层普遍更好

### 4.3 Layer-wise 趋势 (Figures 2-3)

**关键发现 — 早期层 vs 晚期层**：

- **早期层（layer 0–5）** 表现最好 → 保留**声学/语音细节**
- **晚期层** 表现下降 → 过度**专门化 ASR 任务**，丢失 phonation 相关细节
- 3 个模型一致

### 4.4 混淆矩阵 (Figure 4)

| 误判 | Baseline (Spectrogram) | HuBERT Layer 5 |
|---|---|---|
| breathy ↔ modal | 高混淆 | 大幅改善 |
| pressed ↔ flow | 高混淆 | 大幅改善 |

→ SSL embedding 在 **Sundberg 4 mode 边界** 上区分力远优于谱特征

### 4.5 模型比较

- HuBERT > wav2vec2-Large > wav2vec2-Base（layer 5 时）
- 大模型不一定更好：wav2vec2-Large 在最深层"过度 ASR 化"
- 假设：Large 模型的更深表示过度专门化 speech recognition target → 对 sustained singing vowel 的细微声学线索敏感性下降

---

## 5. Discussion — 关键洞察

### 5.1 SSL 跨域迁移能力

> "modern deep audio representations generalize beyond speech and can be exploited in MIR"

- 预训练在 LibriSpeech → 在歌唱上仍 SOTA
- 暗示：SSL 学习的**通用声学表征**涵盖歌唱

### 5.2 早期层是关键

> "lower layers, which retain acoustic/phonetic detail, are more effective than top layers specialized for ASR"

- 适用你 voice_models 的所有 SSL baseline

### 5.3 与手工特征的根本差异

手工特征：固定维度 + 固定变换 → 模型只能选
SSL embedding：可学习 + 层级抽象 → 模型自动找到相关模式

---

## 6. Reproducibility & Limitations

### 6.1 优势

- **公开数据集**（Proutskova 2012）
- **公开代码**（论文 footnote 1）
- **完整 5-fold CV**（每 fold 含全部 4 类）
- **Layer-wise 分析** 给出每层表现 → 可指导后续工作
- **3 个 SSL 模型 + 2 个 baseline + 2 个 classifier** → 完整 ablation

### 6.2 局限

| 限制 | 影响 |
|---|---|
| **单歌手**（俄罗斯女高音） | 不能证明跨歌手泛化能力 |
| **单性别**（女） | 不能外推到男声 |
| **持续元音** | 不能外推到连续歌唱片段（含词、动态、breath 等） |
| **简化的 4 标签** | Sundberg 体系 ≠ CVT 体系；标签粒度有限 |
| **数据量小**（763 段） | fine-tuning 受限 |
| **未考虑 pitch 信息** | 高音域 phonation 模式可能不同（与 Kadiri 2020 一致） |
| **无 temporal 建模** | 仅 global mean pooling，丢失时序信息 |

### 6.3 Open Issues

1. **跨歌手泛化**：763 段同歌手 → 实际工程中是否需要 fine-tuning？
2. **跨性别**：男声 phonation 模式是否有显著差异？
3. **连续歌唱**：含词 / 动态 / breath 切换的更自然场景
4. **CVT 4 mode 迁移**：用同样的 SSL embedding 框架迁移到 Hinrichs 数据集
5. **fine-tune vs freeze**：SSL 模型是否需要 fine-tune 到歌唱？

---

## 7. Experimental Deconstruction (P1–P6)

### P1 — 论文是否作了 baseline 比较？
✓ **完整** — 3 手工特征 × 2 分类器 + 3 SSL × 2 分类器 = 12 个对比

### P2 — 数据集是否公开？
✓ **CC-BY-NC-SA**（Proutskova 2012）—— Hinrichs 同样 CC-BY，但 voice2mode 不限制作商用（NC 限制）

### P3 — 是否有代码 / pipeline？
✓ 公开 GitHub 仓库（论文 footnote 1）

### P4 — 关键 insight 是不是过度声称？
⚠ 部分。**"95.7% 是最佳" 是单歌手单性别结果**——不应外推到"SSL 解决 phonation 分类"。但论文 Conclusion 措辞谨慎。

### P5 — 与你 voice_models 的连接点？
- **SSL 早期层范式**直接可迁移 → 你的 `03e_benchmark_mert.py` 应该用 **HuBERT layer 5–8**
- **Proutskova 数据集** 已在你的 `notes/_md/` → 可直接拿来做**CVT 任务的零样本基线**（虽然标签是 Sundberg）
- **Sundberg ↔ CVT 映射**是下一步关键工作（breathy ≈ ?; pressed ≈ ?; flow ≈ ?; modal ≈ ?）
- **单歌手限制**意味着你的 Hinrichs 数据集（多歌手）有更高泛化价值

### P6 — 如果重做实验，会怎么改？
1. **跨歌手 CV** — 留出 1–2 个歌手作 test，其他训练（与 Hinrichs 的 production-level split 一致）
2. **MERT / MusicFM / Jukemir** 作 SSL baseline（已有部分你的 `03e_benchmark_mert.py`）
3. **加 CVT 4 mode 数据**（Hinrichs 2026）作 cross-dataset 验证
4. **fine-tune vs freeze** 系统比较
5. **时序建模**：mean pooling → attention pooling 或 CNN head

---

## 8. Glossary (3-tier)

### Tier-1 — 核心术语

| 术语 | 定义 |
|---|---|
| **Phonation mode (Sundberg)** | breathy / modal / flow / pressed 四类声门振动模式 |
| **Breathy** | 声门未完全闭合，气流湍流 → 听感"漏气" |
| **Modal** | 正常声门振动完全闭合 |
| **Flow** | 介于 breathy 和 pressed 之间，共鸣强 |
| **Pressed** | 声门下压高，声门紧绷 |
| **SSL** | Self-Supervised Learning（自监督学习） |
| **Foundation model** | 基础模型：大规模预训练、可迁移多任务 |
| **HuBERT** | Hidden-Unit BERT，语音 SSL 模型 |
| **wav2vec 2.0** | Facebook AI 语音 SSL 模型 |
| **Layer-wise** | 逐层（每个 transformer 层单独提 embedding） |

### Tier-2 — 方法术语

| 术语 | 定义 |
|---|---|
| **LibriSpeech** | 1000h 英语朗读语音库（SSL 常用预训练数据） |
| **Global mean pooling** | 对时间维度求平均 → 1 个固定向量 |
| **Stratified k-fold CV** | 分层 K 折交叉验证（每折保持类比例） |
| **Linear-kernel SVM** | 线性核支持向量机 |
| **XGBoost** | eXtreme Gradient Boosting（梯度提升树） |
| **Hyperparameter grid search** | 超参数网格搜索 |
| **ASR** | Automatic Speech Recognition（自动语音识别） |

### Tier-3 — 声学 / 技术

| 术语 | 定义 |
|---|---|
| **Glottal inverse filtering** | 声门反滤波：从语音反推声门波形 |
| **Modulation spectral features** | 调制谱特征：分析慢变包络 |
| **Mel-spectrogram** | 梅尔频谱图：模拟人耳听觉的频域表示 |
| **MFCC** | Mel-Frequency Cepstral Coefficients（梅尔频率倒谱系数） |
| **Δ / ΔΔ** | 一阶 / 二阶时间导数（动态特征） |
| **Hamming window** | 汉明窗：25ms 窗函数 |
| **FFT** | Fast Fourier Transform（快速傅里叶变换） |
| **Hidden units (HuBERT)** | HuBERT 通过 k-means 聚类得到的离散语音单元 |

---

## 9. Pending Tasks & Cross-Links

### 9.1 直接相关 (Tier-A 内部)

- **`proutskova2013phonation_detection.md`** — **同一份数据集**（763 段），但用 IAIF + 6 维 glottal features + SVM → 65% avg。Voice2mode 用 SSL → 95.7% → **同一数据集上 +30% 绝对提升**！
- **`hinrichs2026cvt_dataset.md`** — voice2mode 方法可直接迁移到 Hinrichs 的 CVT 4 mode 数据 → 期待更高的 CVT 分类准确率
- **`sol2023cvt_xgboost.md`** — Sol 用手工 LTAS-MFCCs + XGBoost → 可与 voice2mode SSL + XGBoost 直接比较
- **`fluid_fan2024.md`** — voice2mode 的"早期层保留细节"是 SSL 通用规律，可与 Fluid 的"早期层保留空间细节"对比

### 9.2 间接相关 (跨方法)

- **`aaen2021deconstructing_timbre.md`** — Aaen 5 维音色框架 vs voice2mode 4 维 Sundberg 标签 → 不直接对应
- **`leppavuori2021mri_vocal_modes.md`** — MRI 提供物理 ground-truth；voice2mode SSL 提供数据驱动 ground-truth；两者可互为 sanity check

### 9.3 给 voice_models 的具体动作

1. **复制 SSL pipeline**：参考 voice2mode 的 HuBERT layer 5 + SVM → 用于你的 `03e_benchmark_mert.py` baseline
2. **标签映射实验**：把 voice2mode 训练好的 4-mode 分类器在 Hinrichs 数据上 zero-shot test（即使标签体系不同，phonation mode 跨体系有部分重叠）
3. **跨歌手 CV**：Hinrichs 已经做了；可在 Proutskova 上重做 voice2mode 但用 leave-one-singer-out
4. **SSL 模型扩展**：MERT (音乐理解), MusicFM, Jukemir 替代 wav2vec2/HuBERT，看歌唱专用预训练是否进一步提升

---

## 10. Quick Reference Card

> **3 行总结**：① voice2mode = SSL 语音模型（HuBERT layer 5）+ 浅分类器 → Proutskova 763 段 4 mode = 95.7%；② 早期层（layer 0–5）保留声学细节，晚期层过度 ASR 化；③ 标签是 **Sundberg breathy/modal/flow/pressed**，不是 CVT——但方法可迁移。

> **对你的 voice_models**：① **直接可迁移**到你的 `03e_benchmark_mert.py` — 用 HuBERT early layer + SVM；② 同一数据集（Proutskova）+ SSL 比手工特征高 **30%** → SSL 是必走路线；③ 标签体系差异是开放问题——做 Sundberg↔CVT 映射是潜在论文点。

> **Open**：单歌手单性别结果不能外推；未 fine-tune SSL；无时序建模；CVT 迁移未做。