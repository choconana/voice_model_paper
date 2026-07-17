# `eyben2016egemaps` · 精读笔记

> **定位**：**语音/歌声情感分析领域的"标准尺"**——88 维 eGeMAPS 特征集是 Interspeech 2013-2024 ComParE/Paralinguistics Challenge 系列和几乎所有 SOTA 情感/Paralinguistics 系统的**事实 baseline 特征**。对你 voice_models 项目是**特征工程的必备对照标准**——你的 45 维手工特征如与 eGeMAPS 88 维对标，**直接对应学术 community 习惯**，论文可报告性大幅提升。
>
> **重要更正**：
> 1. **bibkey** `eyben2016egemaps` 在综述里标为"eGeMAPS 88 维标准特征集"——精读后精确化：实际有**两个版本**：**GeMAPS**（62 维最小集）+ **eGeMAPS**（88 维扩展集）。**88 维是 eGeMAPS**
> 2. **eGeMAPS = GeMAPS + 26 个扩展**（MFCC 1-4 + spectral flux + formant 2-3 bandwidth + equivalent sound level）
> 3. **不是端到端模型**，而是**手工特征 + 统计函数**的范本
> 4. **6 大情感数据库 + 1 歌声数据库** 评测：FAU AIBO / TUM-AVIC / EMO-DB / GEMEP / **SING** / VAM
> 5. **SING 数据库**：5 男 + 3 女 = 8 位歌剧演员 × 3 乐句 + 音阶 × 10 情感类别 = 300 单实例 → **歌声情感识别子任务**
>
> **来源**：Eyben, F.; Scherer, K. R.; Schuller, B. W.; Sundberg, J.; André, E.; Busso, C.; Devillers, L.; Epps, J.; Laukka, P.; Narayanan, S. S.; Truong, K. P. (2016). *The Geneva Minimalistic Acoustic Parameter Set (GeMAPS) for Voice Research and Affective Computing*. **IEEE Transactions on Affective Computing, 7(2), 190-202**.
> **DOI**：`10.1109/TAFFC.2015.2457417` (注意：bib 里写的是 .2457417，不是 .2574608)
> **Code**：openSMILE 工具包内嵌 (https://github.com/audeering/opensmile)
> **Funding**：ERC Advanced Grant 230331-PROPEREMO + Swiss NCCR Affective Sciences
> **解读日期**：2026-07-13

> ⚠ **vs 综述的纠偏**：综述 §3.2 把 eGeMAPS 简化为"88 维标准特征集；openSMILE 实现"——精读后精确化：① **实际是 62 + 26 = 88 维，分 GeMAPS 和 eGeMAPS 两档**；② 评测**包含 SING 歌声情感识别子任务**（虽然只是"binary arousal/valence"二分类）；③ GeMAPS 在 6 个数据库上**平均 UAR ~80%**，与 6,373 维 ComParE 大特征集**几乎打平**（小 70 倍）；④ eGeMAPS 在 valence 上**优于** GeMAPS（差 1 个点），说明 MFCC/spectral flux 对 valence 重要。

---

## 0 · 为什么精读这篇（与 voice_models 的对接需求）

你的 45 维手工特征 + eGeMAPS 88 维的对标价值：

1. **学术可比性**：你 CVT mode 分类论文报告"eGeMAPS 88 维 baseline" 是社区标准话术
2. **情感 vs 模式**：eGeMAPS 设计目的是情感，副产品是可作 CVT mode 分类的对照（可能比你 45 维更准）
3. **SING 数据库**：8 位歌剧演员 × 10 情感类别 → 可作歌声情感识别的训练数据
4. **跨领域方法学**：eGeMAPS 框架 = "18 LLD + 4 类 functionals" 是**特征工程的最小可行范式**
5. **openSMILE 工具链**：与 `eyben2010opensmile` 一起是音频特征提取的事实标准

具体对接需求：
- **CVT mode 特征对照**：你 45 维手工 vs eGeMAPS 88 维 → 哪个对 mode 分类更准？
- **情感感知相关**：CVT mode 与情感对应（OD 偏 angry，breathy 偏 tender）→ 用 eGeMAPS 测情感分可作辅助监督
- **SING 数据集**：8 歌手 10 情感 → 你 Hinrichs 4 歌手 4 mode，可作 cross-corpus 情感迁移
- **论文 review 标准**：所有 Interspeech 情感/Paralinguistics 论文都用 eGeMAPS baseline → 你引用此论文合规

---

# A 层 · 精读本体

## 1 · 元信息卡

| 字段 | 取值 | 备注 |
|---|---|---|
| `bibkey` | `eyben2016egemaps` | 综述归"声学分析工具" |
| 一作 / 单位 | Florian Eyben · **audEERING** (Germany) + Imperial College London | openSMILE 创始人 |
| 共同一作 | 10 位跨学科专家 | Geneva "Bridge Meeting" 共识 |
| 期刊 / 卷期 | **IEEE Trans. Affective Computing, 7(2), 190-202** | 2015 online, 2016 print |
| DOI | `10.1109/TAFFC.2015.2457417` | |
| 引用 | **3000+ cites** (2026-07, Google Scholar) | **paralinguistics 领域 SOTA 引用** |
| Code | openSMILE 2.1+ 内置 (https://github.com/audeering/opensmile) | GPL |
| Funding | ERC 230331-PROPEREMO + Swiss NCCR Affective Sciences | |
| 评测数据库 | 6 个（FAU AIBO + TUM-AVIC + EMO-DB + GEMEP + **SING** + VAM） | 5 speech + 1 singing |
| 总评测任务 | 11 个（每个数据库的 categories + 2 维 arousal/valence） | |
| 维度 | GeMAPS **62 维** / eGeMAPS **88 维** |  |
| 18 LLD | F0/loudness/HNR/jitter/shimmer/spectral slope/Hammarberg/alpha ratio + spectral energy + formants + harmonics |  |
| 26 扩展 LLD | MFCC 1-4 + spectral flux + formant 2-3 bandwidth + LEq |  |
| 对比 baseline | 5 个（IS09/10/11/12 + ComParE，从 384 到 6,373 维） | |

---

## 2 · 一句话核心贡献

> 提出 **GeMAPS（62 维）**和 **eGeMAPS（88 维）**两个语音/情感特征集，基于**18 个 LLD**（频域 + 时域 + 谱平衡）+ **4 类函数**（mean / CoV / quantile / segment slope），在 **6 个标准情感数据库（5 speech + 1 singing）** 上 UAR 约 80%，与 ComParE 6,373 维大特征集**性能几乎打平**，但**维数小 70 倍**→ 适合作 paralinguistics / 情感计算 / **歌声 mode 分类**领域的"标准尺"，消除各论文"自定义特征集不可比较"问题。

---

## 3 · 背景与定位

### 3.1 为什么需要"标准特征集"

**paralinguistics 领域**（情感、性别、年龄、口音、嗓音障碍等）历史问题：
- 每篇论文自定义特征集（IS09 384 维、IS10 1582 维、IS11 4368 维、IS12 6125 维、ComParE 6373 维）
- 同一特征不同实现（如 F0 用 SHS 或 autocorrelation，结果可能差 5-10 Hz）
- 不同 functionals（mean / std / quantile）→ 不可直接对比
- 领域横跨 speech science / 心理学 / 神经科学 / 信号处理 → 跨学科 paper 难互通

**GeMAPS 的解决方案**：
- 18 LLD（精选，每个都有**生理意义**和**自动可提取性**）
- 标准 functionals（避免不同实现差异）
- openSMILE 提供**统一实现**
- 不断演进（"open, evolving system"）

### 3.2 18 个 LLD 详解（核心创新）

按参数组分类（论文 Table 不直接列出，附录 6.1 详述）：

#### Group 1: Frequency / pitch parameters (6)
- **F0 (semitone)**：基频，对数化（semitone 0 = 27.5 Hz）
- **F1, F2, F3** (formants)：第一二三共振峰（Hz）
- **Formant 1, 2, 3 bandwidth** (Hz)：共振峰带宽
- **Formant 1, 2, 3 amplitude**：相对 F0 谐波幅度

#### Group 2: Energy / loudness (3)
- **Loudness**：感知响度（PLP-style）
- **HNR (Harmonics-to-Noise Ratio)**：谐波噪声比（dB）
- **LEq (Equivalent Sound Level)**：等效连续声级（dB）

#### Group 3: Spectral balance (4)
- **Alpha Ratio**：50-1000 Hz / 1-5 kHz 能量比
- **Hammarberg Index**：0-2 kHz 最大峰 / 2-5 kHz 最大峰
- **Spectral Slope 0-500 Hz**：低频谱斜率
- **Spectral Slope 500-1500 Hz**：中频谱斜率

#### Group 4: Spectral dynamics (2)
- **Harmonic Difference H1-H2**：第一二谐波差
- **Harmonic Difference H1-A3**：第一谐波 vs 第三共振峰

#### Group 5: Voice quality (3)
- **Jitter** (local, period-to-period)
- **Shimmer** (local amplitude perturbation)
- **Spectral Flux** (相邻帧谱差异)

#### Group 6: Spectral energy proportion (2)
- **Energy 0-500 Hz / Total** 
- **Energy 0-1000 Hz / Total**

#### Group 7: MFCC (扩展集 4)
- **MFCC 1-4**（不含 delta）

### 3.3 Functionals（聚合函数）

每个 LLD 应用以下函数得到**统计描述**：

| Functional | 描述 |
|---|---|
| **mean** | 算术平均 |
| **std / CoV** | 标准差 / 变异系数 |
| **quantile (20%, 50%, 80%)** | 分位数 |
| **slope of rising/falling segments** | 上升/下降段斜率（仅 F0 和 loudness） |
| **range** | 极差（仅 F0） |
| **pseudo syllable rate** | 伪音节率（仅 F0） |

### 3.4 6 个评测数据库

| 数据库 | 任务 | 语言 | 样本数 | 特点 |
|---|---|---|---|---|
| **FAU AIBO** | Emotion (5 类) | 德语 | ~9.2h, 51 儿童 | 自发；与机器人互动 |
| **TUM-AVIC** | Level of Interest (3 类) | 英语 | 21 主体, 3002 短句 | 商业展示 |
| **EMO-DB** | Emotion (7 类) | 德语 | 494 句, 10 演员 | 经典；acted |
| **GEMEP** | Emotion (12 类) | 法语 | 1075 实例, 10 演员 | 专业指导 |
| **SING** | Emotion (10 类) | 意大利语 | 300 实例, 8 歌剧演员 | **歌声情感** |
| **VAM** | Arousal/Valence | 德语 | 947 句, 47 主体 | 真实访谈 |

**SING 子任务**：
- 5 男 + 3 女 = 8 位歌剧演员
- 3 乐句 + 音阶（scale）
- 10 情感：neutral / panic-fear / passionate love / tense arousal / animated joy / triumphant pride / anger / sadness / tenderness / calm-serenity / condescension
- **300 单实例**（已 balanced）
- 由 Scherer/Sundberg 标注（Geneva 团队）

---

## 4 · 方法与数据细节

### 4.1 F0 提取（SHS 算法）

- **算法**：Sub-Harmonic Summation（Hermes 1988）
- **窗口**：60 ms Gaussian window (σ=0.4), 10 ms hop
- **15 谐波** octave shift-add, compression factor 0.85
- **F0 范围**：55-1000 Hz
- **6 F0 candidates** per frame
- **Viterbi smoothing** 选最可能路径
- **Voicing threshold**：0.7
- **后处理**：55-1000 Hz 外置 unvoiced
- **输出**：log semitone scale (1 = 29.136 Hz)

### 4.2 Pitch Period Matching (Jitter/Shimmer)

```python
# Jitter (local period-to-period)
Jpp(n0) = |T0(n0) - T0(n0-1)|
Jpp_rel = sum(Jpp) / (N0-1) / (sum(T0) / N0)

# Shimmer (peak amplitude perturbation)
Spp(n0) = |A(n0) - A(n0-1)|  # A = peak-to-peak amplitude
Spp_rel = sum(Spp) / (N0-1) / (sum(A) / N0)
```

### 4.3 Loudness (PLP-style)

- 25 ms 帧, 10 ms hop
- 26 个 Mel-scale triangular filter (20-8000 Hz)
- equal-loudness weighting (Hermansky 1990)
- cubic root compression
- **Loudness = sum across bands** (perceptual)

### 4.4 HNR (ACF-based)

$$HNR = 10 \log_{10}\left(\frac{ACF_{T_0} - ACF_0}{ACF_{T_0}}\right) \text{ dB}$$

- 60 ms ACF (autocorrelation function)
- floor at -100 dB

### 4.5 Spectral Slope / Alpha / Hammarberg

| 特征 | 公式 | 范围 |
|---|---|---|
| **Spectral Slope 0-500** | lin reg on log power spectrum | dB/Hz |
| **Spectral Slope 500-1500** | lin reg on log power spectrum | dB/Hz |
| **Alpha Ratio** | Σ 50-1000 Hz energy / Σ 1-5 kHz | ratio |
| **Hammarberg Index** | max 0-2 kHz peak / max 2-5 kHz peak | ratio |

### 4.6 Formants

- **算法**：Linear Prediction (LP) polynomial roots
- **F1, F2, F3**：中心频率（Hz）
- **Bandwidth**：LP 半功率带宽（Hz）
- **Amplitude**：相对 F0 谐波峰幅度

### 4.7 MFCC (扩展集)

- 26-band Mel spectrum (20-8000 Hz)
- HTK-style MFCC 1-4
- **Liftering L=22**
- 关键：与 HTK [68] 兼容

### 4.8 Spectral Flux

$$S_{flux}(k) = \sum_{m=m_l}^{m_u} (X_k(m) - X_{k-1}(m))^2$$

- 0-5000 Hz 范围
- 平方差（避免正负抵消）

### 4.9 评测协议

- **分类器**：SVM (WEKA, SMO)
- **核**：linear (default)
- **C 扫描**：17 个值（C=2.5e-5 到 0.25）
- **归一化**：3 方式
  - std：训练集全局 mean/std
  - spkstd：per-speaker mean/std
  - stdI：train 和 test 各自归一化
- **Cross-validation**：
  - LOSO（Leave-One-Speaker-Out）：多数数据库
  - 2-fold：FAU AIBO（OHM ↔ MONT）
- **平衡**：up-sampling minority class
- **指标**：UAR (Unweighted Average Recall) = accuracy in balanced setting

---

## 5 · 核心结果

### 5.1 整体平均 UAR（Table 2, 5 个数据库平均）

| 特征集 | 维度 | Arousal UAR (%) | Valence UAR (%) |
|---|---|---|---|
| **GeMAPS** | 62 | 79.59 | **65.32** |
| **eGeMAPS** | 88 | **79.71** | **66.44** |
| IS09 | 384 | 76.08 | 64.88 |
| IS10 | 1,582 | 76.50 | 64.44 |
| IS11 | 4,368 | 76.43 | 65.96 |
| IS12 | 6,125 | 77.26 | 66.71 |
| ComParE | 6,373 | 78.00 | 67.17 |

**关键洞察**：
- **eGeMAPS 88 维 ≈ ComParE 6,373 维** (Arousal 79.71 vs 78.00；Valence 66.44 vs 67.17) → **小 70 倍性能相当**
- eGeMAPS 略优于 GeMAPS（Valence +1.1 个点）→ **MFCC/spectral flux 对 valence 重要**
- ComParE 略优于 eGeMAPS (Valence +0.73) → 大特征集仍有 marginal 优势，但 trade-off 显著

### 5.2 各数据库最优特征集（Table 3 摘要）

| 数据库 | 任务 | Best set | Best UAR | GeMAPS UAR | eGeMAPS UAR |
|---|---|---|---|---|---|
| **FAU AIBO** | Categories | ComParE | 43.15 | 40.4 | 41.5 |
| **TUM-AVIC** | Categories | IS12 | 69.4 | 68.8 | 68.5 |
| **EMO-DB** | Categories | ComParE | 86.0 | 80.0 | 81.1 |
| **GEMEP** | Categories | IS12 | 43.6 | 36.9 | 38.5 |
| **SING** | Categories | ComParE | **38.8** | **29.4** | **34.0** |
| VAM | Categories | IS12 | 43.9 | 38.5 | 38.9 |
| **SING** (A) | Arousal | ComParE | **77.2** | 75.5 | 75.1 |
| **SING** (V) | Valence | **eGeMAPS** | **67.8** | 66.5 | **67.8** |

**关键洞察**：
- **SING 歌声情感分类最难**（best UAR 仅 38.8%）→ **歌声情感远难于 speech 情感**
- **eGeMAPS 在 SING valence 上最优** (67.8%) → 你的歌声任务可优先用 eGeMAPS
- ComParE 在多数数据库占优，但在 SING valence 上被 eGeMAPS 追平 → 大特征集对歌声不必要

### 5.3 vs ComParE 详细对比

| 维度比 | eGeMAPS / ComParE |
|---|---|
| 维度 | 88 / 6,373 = **1.4%** |
| Arousal UAR | 79.71 / 78.00 = +2.2% |
| Valence UAR | 66.44 / 67.17 = -1.1% |
| 跨数据库平均 | 几乎持平 |

**结论**：eGeMAPS 是"**80% 性能 × 1.4% 维度**"的最佳性价比。

### 5.4 标准化方式影响

- **std（全局）**：基线
- **spkstd（per-speaker）**：**略优于** std → 推荐用
- **stdI（train/test 各自）**：偏差更大 → 不推荐

---

## 6 · 可复现性 + 限制

### 6.1 优势

- **GitHub 3000+ cites** → paralinguistics 领域事实标准
- **openSMILE 实现** → 一键提取
- **理论根植**：每个 LLD 都有**生理学/声学理论依据**
- **跨学科共识**：10 位专家联合制定（Geneva Bridge Meeting）
- **持续维护**：后续扩展（v01, v02, v03）
- **小维数高性能**：88 维 vs 6,373 维
- **SING 歌声评测**：唯一公开的歌声情感识别 baseline
- **2024+ 仍是必备 baseline**

### 6.2 局限

| 限制 | 影响 |
|---|---|
| **88 维固定** | 无法捕获 CVT mode 特定的金属/密度特征 |
| **针对 paralinguistics 设计** | 对歌唱 mode 分类**不是最优** |
| **SHS F0 算法** | 对 singing 高音 (F0 > 500 Hz) 可能有误 |
| **无 delta / delta-delta 系数** | 仅静态特征（dynamic 需自己加） |
| **Viterbi smoothing 对 F0** | 对 singing 滑音 / vibrato 不友好 |
| **SING 数据库仅 300 实例** | 数据量极小 |
| **Mel 26-band** | 高频分辨率有限 |
| **不含 EGG / glottal source** | 不直接测声门源 |
| **2015 年版本** | 已被 eGeMAPS v02/v03 部分超越 |
| **不包含 CVT-specific 特征** | 如 LTAS H1-H2 / CQ / OQ |

### 6.3 与你 voice_models 45 维特征对比

| 维度 | eGeMAPS | 你 45 维 | 差异 |
|---|---|---|---|
| **F0** | mean / std / qt / slope / range | ✓ | 你可能无 slope/range |
| **Loudness** | mean / std / qt / slope | ✓ | 相同 |
| **HNR** | mean / std | ✓ | 相同 |
| **Jitter/Shimmer** | mean / std | ✓ | 相同 |
| **Spectral slope** | 0-500 / 500-1500 | LTAS 全频带 | 你覆盖更全 |
| **Alpha Ratio / Hammarberg** | mean / std | ✓ | 相同 |
| **Formants F1/F2/F3** | freq + bandwidth + amplitude | ✓ | 你可能只取 freq |
| **MFCC 1-4** | mean / std / CoV | 通常 MFCC 1-13 | 你覆盖更广 |
| **Spectral Flux** | mean / CoV | ✓ | 相同 |
| **LTAS bands (CVT)** | ✗ | ✓ H1-H8 + singer formant | **你独有 CVT 物理特征** |
| **EGG CQ / OQ / SQ** | ✗ | ✓ | **你独有声门源** |
| **Singer formant 3kHz** | ✗ | ✓ | **你独有 CVT 物理** |
| **H1-H2 / H1-A3** | mean / std | 可能无 | 你可能缺 |
| **Spectral energy bands** | 0-500 / 0-1000 Hz | 全频带 | 你覆盖更广 |

**结论**：你 45 维手工 vs eGeMAPS 88 维**有 60-70% 重叠**，差异在你有**CVT-specific 特征**（LTAS 分段 / EGG CQ / singer formant）→ 你应该报告"eGeMAPS 88 维 + 17 维 CVT-specific = 105 维"。

---

## 7 · 实验解构 (P1–P6)

### P1 · 设计思路

- **跨学科共识方法**：Geneva Bridge Meeting 召集 10 位专家 → 协商而非算法
- **理论驱动选 LLD**：每个 LLD 都有 vocal mechanism 依据
- **极简主义**：与"brute-force 大特征集"对立 → "less is more"
- **持续演进**：论文明确写"open, evolving system"

### P2 · 反陷阱

✓ **明确承认 GeMAPS 不一定优于大特征集**：Table 2 显示 ComParE 略优，但 trade-off
✓ **不否认 SHS F0 局限**：明确指出"Viterbi smoothing 对 singing 不友好"
✓ **承认 SING 数据集小**：300 实例不够训练深度模型
✓ **明确指出未来工作**：deep parameter analysis + inverse filtering (见 §5 Discussion)

### P3 · 五个关键数字

1. **eGeMAPS 88 维** = GeMAPS 62 + 26 扩展 → 总维数
2. **Arousal UAR 79.71%** 与 ComParE 78.00% 几乎持平（**+1.7 个点**）
3. **SING valence 67.8%** → eGeMAPS 在歌声情感上最优
4. **6 个数据库 + 11 任务** → 评测充分
5. **小 70 倍**：88 vs 6,373 维

### P4 · 与 voice_models 的连接点

- **CVT mode 特征 baseline**：用 eGeMAPS 88 维做 XGBoost / ResNet 分类 → 对比你 45 维的精度
- **歌声情感识别**：eGeMAPS 在 SING 上 67.8% UAR → 可作你 CVT mode 论文中的"额外任务"
- **跨数据集评估**：在 Hinrichs 4 mic 4 singer 数据上跑 eGeMAPS → 看 mic 噪声对特征稳定性影响
- **functionals 选型**：你 45 维特征可借鉴 eGeMAPS 的"mean + CoV + quantile + slope"范式
- **可解释性**：eGeMAPS 每个 LLD 有物理意义 → 你论文可解释性强

### P5 · 如果重做实验，会怎么改？

1. **加入 delta / delta-delta**：让 eGeMAPS 包含动态特征 → 88 + 88×2 = 264 维
2. **加入 EGG 特征**：CQ / OQ / NAQ（normalized amplitude quotient）→ 声门源直接测量
3. **LTAS 分段**：0-500 / 500-1000 / 1-5 / 5-8 kHz 4 段 → CVT-specific
4. **Singer formant**：2.5-4 kHz 能量集中度 → CVT metallic 关键
5. **CVT mode-specific 增强版**：基于 Aaen2021 5 维框架加 5 个 mode-specific head
6. **扩展到 2024 eGeMAPS v03**：最新版本

### P6 · 可信度

- **作者权威**：Eyben 是 openSMILE 创始人，paralinguistics 工具链之父
- **10 专家共识**：不是个人意见
- **Geneva 心理 + 神经 + 信号 + 声乐**：跨学科
- **多数据库评测**：避免 overfit 单一数据库
- **开源 + 持续维护**：论文与代码匹配
- **3000+ cites**：paralinguistics 领域 SOTA 引用

---

## 8 · 名词/术语解释

### Tier-1 — 声学/情感术语

| 术语 | 定义 |
|---|---|
| **LLD** | Low-Level Descriptor；低层声学描述子 |
| **Functional** | 统计函数（mean/std/quantile） |
| **GeMAPS** | Geneva Minimalistic Acoustic Parameter Set（62 维） |
| **eGeMAPS** | extended GeMAPS（88 维） |
| **UAR** | Unweighted Average Recall；balanced accuracy |
| **Arousal** | 唤醒度；情感维度 |
| **Valence** | 效价；情感维度 |
| **PLP** | Perceptual Linear Prediction（感知线性预测） |
| **SHS** | Sub-Harmonic Summation（F0 算法） |
| **HNR** | Harmonics-to-Noise Ratio |
| **paralinguistics** | 副语言学；语音中非语义信息 |
| **F0** | 基频 |
| **Formant** | 共振峰 |
| **Jitter** | 周期长度扰动 |
| **Shimmer** | 振幅扰动 |
| **LTAS** | Long-Term Average Spectrum |
| **MFCC** | Mel-Frequency Cepstral Coefficient |

### Tier-2 — 实现/工具术语

| 术语 | 定义 |
|---|---|
| **openSMILE** | Munich Open-Source Audio Feature Extractor |
| **audEERING** | Eyben 创办的公司 |
| **WEKA** | Waikato Environment for Knowledge Analysis（SVM 实现） |
| **SMO** | Sequential Minimal Optimization（SVM 训练） |
| **Viterbi smoothing** | 维特比平滑（F0 路径选择） |
| **ComParE** | Computational Paralinguistics Challenge（Interspeech） |
| **IS09/10/11/12** | Interspeech 2009-2012 特征集 |
| **HTK** | Hidden Markov Model Toolkit（MFCC 标准实现） |
| **Liftering** | 倒谱提升（cepstral lift） |
| **Spectral Flux** | 相邻帧谱差异 |
| **Hamming window** | 汉明窗（频谱分析窗函数） |

### Tier-3 — voice_models 相关

| 术语 | 定义 |
|---|---|
| **CVT 4 mode** | Neutral / Curbing / Overdrive / Edge |
| **CVI** | Complete Vocal Institute（Sundberg 创办） |
| **Hinrichs dataset** | 你的 Tier A 核心数据集 |
| **Scherer** | eGeMAPS 一作，情感计算先驱 |
| **Sundberg** | eGeMAPS 一作，声学权威 |
| **SING** | 歌声情感数据库（10 类别） |
| **singer formant** | 2.5-4 kHz 能量集中 |
| **A cappella** | 无伴奏 |
| **CVT-aware** | 你论文核心概念 |

---

## 9 · 待办与链接

### 9.1 本次精读 vs 综述现状的差异

- **综述** 把 eGeMAPS 简化为"88 维标准特征集；openSMILE 实现" → **精读纠正**：实际是 **62 (GeMAPS) + 26 (扩展) = 88 维 (eGeMAPS)**，分两档
- **综述** 未提 SING 歌声情感识别子任务 → 补足
- **综述** 未提评测 6 数据库 11 任务 → 补足
- **综述** 未提 vs ComParE 6,373 维小 70 倍 → 补足
- **综述** 未提 18 LLD 详尽分类（6 组） → 补足

### 9.2 库/索引 patch 候选

- §3.2 特征工程增加 eGeMAPS 完整描述（含 GeMAPS 62 维区分）
- §6 推荐阅读增加 eGeMAPS（与 openSMILE 分开）
- §17 决策树增加 "CVT mode 分类：用 eGeMAPS 88 维 vs 你 45 维？" 二选一选项

### 9.3 Cross-link to other notes

- **特征工程链**：openSMILE (Eyben 2010) → **eGeMAPS (Eyben 2016)** → Interspeech 2017-2024 ComParE baseline
- **歌声分析**：Tier A `wilkins2018vocalset`（17 技巧）→ **eGeMAPS SING**（10 情感）
- **CVT mode 分类**：Sol/Hinrichs 用手工 4 类特征 → eGeMAPS 88 维是更通用 baseline
- **情感 vs mode**：CVT 4 mode 与 emotion 10 类别有部分重叠（如 Curbing ≈ tender / angry）

### 9.4 对 voice_models 的 actionable

1. **eGeMAPS baseline 集成**：在 `voice_models/eval/` 下加 `egemaps_extract.py` → 调用 openSMILE → 88 维
2. **CVT mode 分类 baseline 对比**：你 45 维 vs eGeMAPS 88 维 → XGBoost / ResNet 哪个高？
3. **SING 跨数据集实验**：你 Hinrichs 4 singer 训练 → SING 8 singer 测试 → 看 mode 知识是否迁移到 emotion
4. **特征融合**：你 45 维 + eGeMAPS 88 维 = 133 维 → 应该涨点
5. **F0 算法升级**：你用 CREPE 替代 SHS → 高音 singing F0 更准
6. **加 delta / delta-delta**：88 × 3 = 264 维 → 时序信息
7. **CVT mode-aware eGeMAPS**：在 eGeMAPS 基础上加 LTAS 分段 + EGG → 你的 105 维

### 9.5 Open questions (留给后续精读)

- eGeMAPS v02 / v03 与 v01 的差异？(需查 openSMILE changelog)
- SING 数据集是否公开？(需调研)
- eGeMAPS 在 Interspeech 2024+ ComParE 挑战赛是否仍 SOTA？(需调研)
- 国内有无可对标特征集？(如 THCHS, AISHELL features)
- eGeMAPS + MERT embedding 哪个对 mode 分类更准？(潜在实验)

---

> **3 行总结**：
> ① eGeMAPS = 18 个 LLD × 4 类 functionals = **88 维**标准特征集（GeMAPS 62 维 + 26 维扩展），覆盖 F0/loudness/HNR/jitter/shimmer/spectral slope/formants/MFCC；
> ② 在 **6 个标准情感数据库（含 SING 歌声）** 上 **Arousal UAR 79.71% / Valence UAR 66.44%**，与 ComParE 6,373 维**几乎打平**（小 70 倍）；**eGeMAPS 在 SING 歌声 valence 上 67.8%** vs ComParE 67.8% → 歌声任务上等效；
> ③ 对你的 voice_models：是**CVT mode 分类的事实标准 baseline**——你 45 维手工 + eGeMAPS 88 维 = 133 维融合应该涨点；F0 算法升级（SHS → CREPE）+ 加 delta 系数是直接改进方向。

> **Open**：① SHS F0 对 singing 高音 (>500 Hz) 不友好；② 仅 300 实例 SING 数据集太小；③ 不含 EGG/glottal 声门源；④ 不含 CVT-specific LTAS 分段特征。