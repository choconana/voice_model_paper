# Wilkins, Seetharaman, Wahl & Pardo (2018) — *VocalSet: A Singing Voice Dataset*

> Bibkey: `wilkins2018vocalset`  
> Type: Tier-A core  ·  Status: ✅ NOTE COMPLETE  ·  Last updated: 2026-07-09

---

## 0. Meta-info & Source

| Field | Value |
|---|---|
| **Authors** | Julia Wilkins¹², Prem Seetharaman¹, Alison Wahl²³, Bryan Pardo¹ |
| **Affiliations** | ¹ Northwestern CS, ² Northwestern Music, ³ Ithaca College Music |
| **Title** | *VocalSet: A Singing Voice Dataset* |
| **Venue** | ISMIR 2018, Paris, France, pp. 468–474 |
| **License** | CC BY 4.0 |
| **Dataset DOI** | `10.5281/zenodo.1193957` (latest version `10.5281/zenodo.1203819`) |
| **PDF source** | `https://archives.ismir.net/ismir2018/paper/000114.pdf` |
| **Funding** | NSF #1420971 + Northwestern CIRC in the Arts |
| **Key Words** | singing voice dataset · vocal technique · singer identification · neural networks |

> ⚠ **重要**：VocalSet 是**歌唱技巧分类**领域**引用最多**的公开数据集（20 歌手 × 17 技巧 × 5 元音 × 多个音乐上下文）。但**标签不是 CVT 4 mode**——是混合的**歌唱教学法标签**（vibrato, straight tone, belt, breathy, lip trill, vocal fry, trill, trillo, inhaled singing, spoken）。breathy / belt 与 CVT/EVT 有部分重叠但不完全对应。

---

## 1. Core Contribution (TL;DR)

> **10.1 小时 / 3,560 个 WAV 文件 / 20 位专业歌手 / 11 男 9 女 / 17 种歌唱技巧 / 5 个元音 / 4 种音乐上下文**（琶音、音阶、长音、片段）的**无伴奏人声数据集**，CC BY 4.0 开源。同时给出 2 个**基线分类任务**：① **10 技巧分类**（CNN） ② **20 歌手识别**（CNN）。

**对 voice_models 的价值**：
- 是**目前最大**的"歌手 × 技巧 × 元音"笛卡尔积数据集（除 Hinrichs 2026 外）
- 可作**预训练数据**（20 歌手 SSL 预训练）+ CVT 微调
- **belt** 标签 ≈ CVT 金属 mode（粗略映射）；**breathy** ≈ CVT Neutral 或 breathy；**vibrato** 是 modulation 技巧，独立于 CVT mode
- 17 技巧的 ontology 图（图 4）值得借鉴作**标签层级设计**

---

## 2. Background — 为什么需要 VocalSet

### 2.1 之前数据集的局限（表对比）

| 数据集 | 歌手数 | 技巧范围 | 音域 | 上下文 |
|---|---|---|---|---|
| **Phonation Modes (Proutskova)** | 1 (女高) | 4 (breathy/neutral/flow/pressed) | A3-G5 (2.5 倍频程) | 持续元音 |
| **Vocobox** | 1 | 元音 + 辅音 | 宽 | 单元音/辅音 |
| **Singing Voice (Black 2014)** | 28 (业余-专业) | 单一风格 (中国戏曲) | 宽 | 连续片段 |
| **VocalSet** | **20** | **17** | **宽** | **4 种上下文** |

→ VocalSet 的核心卖点：**多歌手 + 多技巧 + 多音乐上下文** 三维同时具备。

---

## 3. Methods — 数据集构建

### 3.1 歌手招募

- 9 女 + 11 男 = 20 专业歌手
- 标准：声乐表演本科/研究生学位 + 部分收入来自演唱
- 年龄 μ=30.9, σ=8.7（20–32 集中）
- 声部：soprano, mezzo, countertenor, tenor, baritone, bass
- 女 2 声部 vs 男 5 声部 → **女歌手声部相似度更高**（影响分类）

### 3.2 录音协议

- **Audio-Technica AT2020 电容麦**，cardioid
- 录音棚隔离，**站立**
- 给参考音高 + 节拍器（"fast"=330 BPM, "slow"=60 BPM）
- 44.1 kHz / 16-bit WAV

### 3.3 数据组织（ontology）

- 3,560 WAV 文件 / 10.1 小时 / 时长 < 1 秒 — 1 分钟
- 4 种音乐上下文：
  - **Arpeggios**（琶音）
  - **Scales**（音阶）
  - **Long tones**（长音）
  - **Excerpts**（片段：Row Your Boat / Caro Mio Ben / Dona Nobis Pacem / 自选）
- 5 个元音：a, e, i, o, u
- 大调：C major + 部分 F major

### 3.4 17 个 vocal techniques（Table 2）

**用于 10-way 分类任务**（加粗）：

1. **Vibrato** (255 例, 57.8 min)
2. **Straight tone** (361, 71.7)
3. **Belt** (205, 26.2)
4. **Breathy** (200, 28.0)
5. **Lip trill** (202, 24.4)
6. **Spoken** (20, 4.1)
7. **Inhaled singing** (100, 9.95)
8. **Trill** (上 semitone, 95, 18.5)
9. **Trillo** (goat tone, 100, 14.5)
10. **Vocal fry** (198, 34.1)

**未用于分类**（与动态幅度绑定，标签不可靠）：

- Fast/articulated forte, Fast/articulated piano
- Slow/legato forte, Slow/legato piano
- Full voice forte, Full voice pianissimo
- Messa di voce
- Straight tone excerpt, Molto vibrato excerpt, Excerpt of choice

### 3.5 预处理

- 去头/中/尾静音
- 切 3 秒非重叠 chunk
- 44.1 kHz → 3*44100 = 132,300 样本/段
- mean-std 归一化（避免振幅特征）
- **不重叠切分** → 排除音乐上下文作为分类特征（context-invariance）

### 3.6 Baseline 模型架构（Table 1）

3 层 1D-CNN：

```
Input: 3 sec × 44100 (132,300)
├ Conv1: 16 filters, (1,128), stride (1,1), ReLU
├ BatchNorm1
├ MaxPool1: (1,64), stride (1,8)
├ Conv2: 8 filters, (1,64), stride (1,1), ReLU
├ BatchNorm2
├ MaxPool2: (1,64), stride (1,8)
├ Conv3: 32 filters, (1,256), stride (1,1), ReLU
├ BatchNorm3
├ MaxPool3: (1,64), stride (1,8)
├ Dense1: 32 units, ReLU, L2=1e-3, dropout=0.4
└ Dense2: 10 (技巧) / 20 (歌手) units, softmax
```

- **RMSProp**, lr=1e-4
- Batch=64, 200,000 iterations
- Cross-entropy loss
- PyTorch

### 3.7 数据增强

- 训练集 **±0.5 和 ±0.25 半音** pitch shift
- 技巧分类：**有**增强；歌手 ID：**无**增强

---

## 4. Results

### 4.1 技巧分类（10-way）

| 指标 | 数值 |
|---|---|
| Prior (always predict "straight") | 0.242 |
| **Precision** | **0.676** |
| **Recall** | **0.619** |
| Top-2 Accuracy | 0.801 |
| Top-3 Accuracy | 0.867 |
| 增强后 Recall | 0.628 |

### 4.2 歌手识别（20-way）

| 指标 | 数值 |
|---|---|
| Precision | 0.473 |
| Recall | 0.516 |
| Top-2 Accuracy | 0.638 |
| Top-3 Accuracy | 0.700 |
| **男歌手 Accuracy** | **0.684** |
| **女歌手 Accuracy** | **0.351** |

**关键观察**：
- 女歌手识别率**远低于**男歌手（0.35 vs 0.68）→ **女歌手声部相似（仅 2 个）** 导致难分
- 男歌手 5 个声部 → 音域差异是强特征

### 4.3 混淆矩阵分析

**技巧混淆**：
- **vibrato ↔ straight** 最常误判（类别不均衡：vibrato 和 straight 样本最多）
- **belt** 被误判为 **vibrato**（歌手带 vibrato 唱 belt）
- **trill ↔ vibrato** 略有混淆（梅尔谱相似）

**歌手混淆**：
- 女歌手互相误判严重（声部相似）
- 男歌手易分（声部差异）

---

## 5. Discussion — 关键洞察

### 5.1 类别不均衡的影响

vibrato + straight ≈ 一半训练样本 → 模型偏向这两个类别

### 5.2 数据增强的局限

Pitch shift ±0.25/0.5 半音 → 提升有限（+0.009 Recall）→ pitch augmentation 不是 vocal technique 分类的强信号

### 5.3 CNN 在歌唱上的可行性

3 层 1D-CNN + 200K iter → 0.62 Recall → 说明**任务可以用端到端深度学习解决**（虽然不如 SSL）

### 5.4 数据集的设计哲学

- 17 个技巧覆盖**传统 + 扩展技巧**（vocal fry, trill, inhaled）
- 多音乐上下文避免"单一上下文过拟合"
- 多歌手保证**跨歌手泛化**

---

## 6. Reproducibility & Limitations

### 6.1 优势

- **公开数据集**（CC BY 4.0, Zenodo）
- **完整 metadata**（歌手、技巧、元音、音乐上下文）
- **baseline 代码**（PyTorch, ISMIR 2018 demo website）
- **4 种音乐上下文**让模型能学 context-invariant 特征
- **20 歌手**远超之前数据集

### 6.2 局限

| 限制 | 影响 |
|---|---|
| **17 技巧非正交**（vibrato 与 belt 可同时） | 标签不一致 → 训练噪声 |
| **女歌手仅 2 声部** → 歌手 ID 严重不均衡 | 限制性别泛化实验 |
| **基线模型简单**（3 层 CNN） | 当代 SOTA 应是 SSL 或大 CNN |
| **未标注 CVT mode** | 标签体系与 CVT 不直接对应 |
| **数据增强收益小** | pitch shift 对 vocal technique 不是关键信号 |
| **录音条件单一**（同一录音棚 / 同一麦克风） | 缺乏跨录音环境鲁棒性 |
| **歌手 ID 测试男女不均** | 模型在女歌手上不可靠 |

### 6.3 Open Issues

1. **CVT 标签映射**：17 技巧 ↔ CVT 4 mode 的 ground-truth 映射未做
2. **跨数据集验证**：VocalSet 训练 → Hinrichs / Proutskova 测试
3. **SSL 提升空间**：用 HuBERT / wav2vec2 layer-wise 取代 3 层 CNN
4. **女歌手识别**：增加女歌手声部多样性
5. **多录音环境**：让数据集包含卧室 / 户外 / 手机录音

---

## 7. Experimental Deconstruction (P1–P6)

### P1 — 论文是否作了 baseline 比较？
✗ 没有手工特征 baseline；只给 CNN baseline。**当代视角不足**——应补 SSL / MFCC baseline。

### P2 — 数据集是否公开？
✓ **CC BY 4.0 + Zenodo** — 完全公开

### P3 — 是否有代码 / pipeline？
✓ PyTorch baseline + demo website

### P4 — 关键 insight 是不是过度声称？
✓ 保守。明确指出 17 技巧有 overlap，类别不均衡，女歌手 ID 失败等

### P5 — 与你 voice_models 的连接点？
- **belt** 标签 ≈ CVT 金属 mode 集合 → 可作粗略监督
- **breathy** ≈ CVT breathy / Neutral → 可作迁移基准
- **vocal fry** ≈ creak → Hinrichs 6 类中第 6 类
- **20 歌手 SSL 预训练**：用 VocalSet 训练通用 SSL，再在 Hinrichs 数据上微调
- **3-秒 chunk + 上下文多样**：你的 voice_models 也应该用 3 秒左右 chunk + 多种 musical context

### P6 — 如果重做实验，会怎么改？
1. **SSL baseline**：HuBERT layer 5 embedding + 浅分类器（与 voice2mode 一致）
2. **跨数据集**：在 Hinrichs 2026 上 zero-shot test VocalSet 训练的模型
3. **CVT 标签映射**：belt→{OD, Edge}, breathy→{Neutral, breathy}, vocal fry→creak, vibrato=modulation 独立标注
4. **数据增强**：除 pitch shift 外加 formant shift / time stretch
5. **多录音环境**：加 in-the-wild 录音（手机、耳机、卧室）

---

## 8. Glossary (3-tier)

### Tier-1 — 核心术语

| 术语 | 定义 |
|---|---|
| **VocalSet** | 本数据集（10.1h, 20 歌手, 17 技巧） |
| **Vocal technique** | 歌唱技巧（vibrato, belt, breathy 等） |
| **Vibrato** | 振动音：音高有规律的小幅波动（~5-7 Hz） |
| **Straight tone** | 直音：音高无波动 |
| **Belt** | 喊唱：金属感强、高声压的歌唱方式 |
| **Breathy** | 气声：声门不完全闭合，有漏气感 |
| **Vocal fry** | 气泡音：极低声门振动 |
| **Trill** | 颤音：相邻两音快速交替 |
| **Trillo (goat tone)** | 羊叫声：极端气泡音 |
| **Inhaled singing** | 吸气式歌唱：吸气时发声 |
| **Lip trill** | 唇颤音：边吹气边颤唇发声 |
| **Spoken** | 说话：非歌唱的语音 |
| **Messa di voce** | 渐强渐弱（crescendo + decrescendo） |

### Tier-2 — 方法术语

| 术语 | 定义 |
|---|---|
| **Cardioid microphone** | 心形指向性麦克风 |
| **RMSProp** | 优化器（均方根传播） |
| **1D-CNN** | 一维卷积神经网络 |
| **L2 regularization** | L2 正则化 |
| **Dropout** | 随机失活（防止过拟合） |
| **Pitch shifting** | 音高平移（数据增强） |
| **Context-invariance** | 上下文无关性 |
| **HuBERT** | Hsu 2021 SSL 模型（语音/歌声通用表征） |
| **Wav2Vec 2.0** | Baevski 2020 SSL 模型（对比学习 + 量化） |
| **SSL** | Self-Supervised Learning（自监督学习，无需人工标签） |
| **layer-wise embedding** | 逐层 embedding（不同层捕获不同粒度信息） |
| **formant shift** | 共振峰平移（数据增强方法） |
| **time stretch** | 时间拉伸（数据增强方法） |

### Tier-3 — 声乐 / 解剖

| 术语 | 定义 |
|---|---|
| **Soprano** | 女高音 |
| **Mezzo** | 女中音 |
| **Countertenor** | 假声男高音 |
| **Tenor** | 男高音 |
| **Baritone** | 男中音 |
| **Bass** | 男低音 |
| **A cappella** | 无伴奏 |
| **BPM** | 每分钟节拍数（Beats Per Minute） |
| **Arpeggio** | 琶音（和弦音逐一演奏） |
| **Vocalise** | 元音练声曲 |

---

## 9. Pending Tasks & Cross-Links

### 9.1 直接相关 (Tier-A 内部)

- **`hinrichs2026cvt_dataset.md`** — Hinrichs 的 CVT 4 mode 数据集 vs VocalSet 的 17 技巧 → **互补**：VocalSet 标签更多元，Hinrichs 标签更纯净 CVT
- **`proutskova2013phonation_detection.md`** — Proutskova 4 phonation（breathy/modal/flow/pressed）vs VocalSet 的 breathy
- **`voice2mode2026.md`** — 在同一份 Proutskova 数据集上 SSL 95.7% → 同样的 SSL 范式应在 VocalSet 上测试
- **`sol2023cvt_xgboost.md`** — Sol 用 XGBoost，与 VocalSet baseline CNN 形成"传统 ML vs DL"对比

### 9.2 间接相关 (跨方法)

- **`techsinger2025.md`** — TechSinger 用 7 技巧（mixed/falsetto/breathy/bubble 等）→ VocalSet 17 技巧是上游数据源
- **`humphrey2019singing_analysis.md`** — Humphrey 综述把 VocalSet 列为关键数据集

### 9.3 给 voice_models 的具体动作

1. **预训练数据**：VocalSet 20 歌手 × 10.1h 用作 **SSL 预训练**（如 Wav2Vec 2.0 / HuBERT 微调），再在 Hinrichs / Proutskova 上微调
2. **belt → CVT 金属 mode 映射实验**：把 VocalSet belt 样本标签映射到 {OD, Edge, Curbing}（粗略），训练多标签分类器
3. **vocal fry → creak 映射**：VocalSet 的 vocal fry 数据 + Hinrichs 的 creak 类 = creak 分类的更大训练集
4. **女歌手 SSL**：针对 VocalSet 女歌手识别失败问题，用 SSL feature + metric learning 重做

---

## 10. Quick Reference Card

> **3 行总结**：① VocalSet = 10.1h / 20 歌手 / 17 技巧 / 5 元音 / 4 上下文 / CC BY 4.0；② 10-way 技巧分类 CNN baseline = 0.62 Recall；20-way 歌手 ID = 0.52 Recall（女歌手仅 0.35）；③ 标签是歌唱教学法混合（belt, breathy, vibrato 等），与 CVT 不直接对应但可作预训练/迁移源。

> **对你的 voice_models**：① 是**最大公开歌唱数据集** → 适合 SSL 预训练；② **belt** ≈ CVT 金属 mode 集合 → 可作粗略映射；③ baseline 较弱（CNN 0.62），用 SSL 应大幅提升；④ 女歌手 ID 失败提示你**性别平衡训练**的重要性。

> **Open**：标签体系混乱（17 技巧非正交）；女歌手偏少；单一录音环境；SSL baseline 未做；CVT 映射未做。