# Aaen, McGlashan, Sadolin (2019) — *Investigating Laryngeal "Tilt" on Same-pitch Phonation: Preliminary Findings of Vocal Mode Metal and Density Parameters as Alternatives to CT-TA "Mix"*

> Bibkey: `aaen2019laryngeal_tilt`  
> Type: Tier-A core  ·  Status: ✅ NOTE COMPLETE  ·  Last updated: 2026-07-09

---

## 0. Meta-info & Source

| Field | Value |
|---|---|
| **Authors** | Mathias Aaen, Julian McGlashan, Cathrine Sadolin |
| **Affiliation** | Complete Vocal Institute (CVI) · Aarhus University · Nottingham University Hospitals |
| **Title** | *Investigating Laryngeal "Tilt" on Same-pitch Phonation — Preliminary Findings of Vocal Mode Metal and Density Parameters as Alternatives to Cricothyroid-Thyroarytenoid "Mix"* |
| **Venue** | *Journal of Voice*, vol. 33(5), pp. 806.e9–806.e21 |
| **Year (online)** | 2018 (DOI registered Feb 2018) |
| **Year (issue)** | **2019 (Sept)** |
| **DOI** | `10.1016/j.jvoice.2018.02.023` |
| **PII** | `S0892199718300407` |
| **PMID** | 30122461 |
| **Data** | Mendeley Data `f7wzchzrjd` (v2, 2018-08-29) + `8dtbcy797p` (tilt example video) |
| **License (data)** | CC BY-NC 3.0 |
| **PDF source** | paywalled; abstract + Section snippets + discussion 公开 |
| **Cited by** | 13 篇（截至 2026-07），含 Aaen 2021 deconst-timbre + Aaen 2021 extreme-effects |
| **Key Words** | Complete Vocal Technique · Density · Laryngeal tilt · Metal · Mix register |

> ⚠ **重要**：本研究是 **CVI 内部 Aaen 三部曲**的**理论桥梁**——把 "mix register" 模糊术语替换为 CVT 的 **metal × density** 二维参数体系。N=3 探索性研究，**统计不可外推**，但物理证据（喉镜+高帧率+EGG+LTAS）是**首例**。

---

## 1. Core Contribution (TL;DR)

> **首次在同 pitch 同 volume 条件下发现"喉倾斜 (laryngeal tilt)"是 reduced density 的物理机制**，推翻 "mix = CT-TA 共收缩" 的传统假设。

**三大关键发现**：
1. **Laryngeal tilt** = 甲状软骨前倾 + 环杓后复合体黏膜拉伸 + 中缩咽肌后上收缩 → 伴随 EGG **contact quotient 下降**、SPL 下降、LTAS 第 7-20 谐波能量下降
2. **同 pitch 下**歌手可在 Curbing/Overdrive/Edge 三模式自由切换 tilt → **mode 与 tilt 独立**
3. **density 是独立参数**（不是 mix register 的别名）→ 建议学界弃用 "mix" 术语

**对 voice_models 的价值**：
- **density 维度的物理锚点**（EGG CQ↓ + LTAS H7-H20↓）→ 你 45 维特征中可直接加 CQ + LTAS-H7H20 比值
- **同 pitch 同 mode 不同 density** 是实验范式创新 → 可作 Hinrichs 标签精化（Hinrichs 已用 strong/weak consensus → 本研究进一步物理化）
- **反对 "mix register"** 是立场声明 → 你论文写作可直接引用作术语论证
- **N=3 探索性** 警示你自己研究要扩 N

---

## 2. Background — "Mix Register" 之争

### 2.1 "Mix" 术语的两套用法

| 流派 | 术语 | 含义 | 问题 |
|---|---|---|---|
| **传统 CT-TA 学派** | "chestmix / headmix" | TA-dominant vs CT-dominant 共收缩 | **无 EMG 直接证据**：Kochis-Jennings 2014 EMG 实验发现 CT/TA 比与 register **无关**，仅与 pitch 相关；深层原因：TA 对 F0 的影响**非线性**（CT 高激活 + TA → F0↓，CT 低激活 + TA → F0↑）→ 单看 ratio 必然失败 |
| **CVT 教学法** | "reduced density" | 在 CVT app 中定义为 0-100% 连续标度（<50% 为 reduced） | 物理机制未知 |

→ 本研究目的：**用直接测量取代概念假设**

### 2.2 已知矛盾

- **Hirano 1970s**：TA 在 chest 主导、falsetto TA 最低 → 暗示 register ↔ TA activity
- **Kochis-Jennings 2014** EMG：**未发现 CT/TA-dominant 与 register 相关** → 仅由 pitch 决定
- **Chhetri 2014 / Yin & Zhang 2013**：TA-CT 共激活复杂非线性 → 解释 Kochis-Jennings 为何失败
- **Sunberg 2015**：belt 与 neutral 的呼吸 + 声学差异（Overdrive 类似 belt）
- **McGlashan 2017 / Aaen 2017 (Curbing)**：OD/Edge/Curbing 三模式 **喉镜可见差异**（overlap 但显著）

### 2.3 CVT 4-mode 已确立的差异（本研究背景引用）

| 模式 | 已有声学/喉镜特征 | 引文 |
|---|---|---|
| **Overdrive** | 全金属、直接、shout-like；H2 主导；CQ = 55.3 ± 8.5%；声门上前后缩窄 | McGlashan 2017 |
| **Edge** | 全金属、轻、aggressive、screamy；CQ = 58.4 ± 7.2%；声门上渐进缩窄 | McGlashan 2017 |
| **Curbing** | 弱金属、plaintive、restrained；H1 主导、H2 低；CQ = 50.95 ± 8%；**矩形 ventricular folds active** | Aaen 2017 |
| **Neutral** | 非金属、未在金属系列中研究 | — |

---

## 3. Methods

### 3.1 参与者（N=3）

| 编号 | 性别 | 年龄 | 经验 | 角色 |
|---|---|---|---|---|
| S1 | 男 | 27 | 5 年 CVT 教学 + 20+ 年演唱 | 完整 4 mode × 2 metal × 2 density × 2 pitch |
| S2 | 男 | — | CVI 内部 | 重复验证 |
| S3 | 男 | — | CVI 内部 | 重复验证 |

**关键限制**：3 名全部为 **CVI 内部教师/歌手** → CVI bias；全男性 → 性别泛化未知

### 3.2 实验条件

**2 × 3 × 2 × 2 = 24 条件**：
- **2 mode**：Overdrive / Edge（主要对比）；Curbing（验证用）
- **2 metal**：full metallic / reduced metallic
- **2 density**：full density / reduced density
- **2 pitch**：low (G3) / high (B4)

### 3.3 5 维同步测量

```
[1] Laryngostroboscopy: Olympus 软镜 + Laryngostrobe 软件 (30 fps 闪光)
     ↓ 喉部 7+ 解剖位点观察
[2] High-Speed Videoendoscopy: 1000+ fps
     ↓ 声带振动细节
[3] EGG (Laryngograph): contact quotient (CQ), fundamental freq perturbation
     ↓ 声门闭合度量
[4] LTAS (1/3 octave): 50 Hz – 10 kHz
     ↓ 长时频谱
[5] Acoustic (SpeechStudio): SPL, F0, harmonics
     ↓ 声学
```

### 3.4 7 个研究假设

- **H1**: Curbing vs reduced-density Curbing → 无差异
- **H2**: full-metal full-density Overdrive vs reduced-metal reduced-density Overdrive → 无差异
- **H3**: full-metal full-density Overdrive vs reduced-metal full-density Overdrive → 无差异
- **H4**: full-metal full-density Edge vs reduced-metal reduced-density Edge → 无差异
- **H5**: full-metal full-density Edge vs reduced-metal full-density Edge → 无差异（看起来与 H4 重？实际 H4 vs H5 区别在 **density** 而非 metal；可能文档笔误）
- **H6**: reduced-metal reduced-density Overdrive vs Curbing → 无差异
- **H7**: reduced-metal reduced-density Edge vs Curbing → 无差异

→ **关键零假设**：H1-H7 全部 reject → reduced density 是物理可观测差异

---

## 4. Results

### 4.1 Laryngeal Tilt = 物理现象

**reduced density condition 下**观察到：
1. **甲状软骨前倾** (thyroid cartilage tilting forward)
2. **覆盖环杓复合体的黏膜拉伸** (mucosa covering cricoid-arytenoid complex stretching)
3. **后环状软骨黏膜拉伸** (posterior cricoid mucosa stretching)
4. **中缩咽肌 (middle constrictor) 后上、略上收缩** (upward posterior, slightly superior contraction)

### 4.2 同步声门/声学变化

| 维度 | full density | reduced density (tilt) | 变化 |
|---|---|---|---|
| **EGG CQ** | 高 | **低** | ↓ 显著 |
| **SPL** | 高 | **低** | ↓ 显著 |
| **LTAS H7-H20** | 高能量 | **低能量** | ↓ 显著 |
| **Pitch** | 不变 | 不变 | =（核心控制变量） |
| **Volume** | 不变 | 不变 | =（核心控制变量） |

### 4.3 三个金属模式的 tilt 反应

| Mode | full-metal full-density | reduced-metal reduced-density | tilt 程度 |
|---|---|---|---|
| **Overdrive** | H2 主导、CQ=55.3% | tilt 后 CQ↓、H7-H20↓ | ✓ 显著 tilt |
| **Edge** | H2 主导、CQ=58.4%、声门上前后缩窄 | tilt 后同上 | ✓ 显著 tilt |
| **Curbing** | H1 主导、CQ=50.95%、ventricular folds 矩形 | 仅 reduced-density 时 tilt | ✓ tilt 存在但更轻 |

→ **tilt 是 mode-agnostic 物理现象**，Curbing 本身就含 tilt 元素

### 4.4 假说 reject 总结

**全部 7 个 H0 reject** → reduced density 是 **mode-independent 物理参数**，不是 mix register 的别名词。

---

## 5. Discussion — 关键洞察

### 5.1 推翻 "Mix Register" 的依据

- "Mix" 暗示 CT-TA 共收缩 → **EMG 不支持**（Kochis-Jennings 2014）
- "Mix" 在 4 mode (Neutral/Curbing/OD/Edge) 体系里**含糊**：只对应 reduced density 现象
- **CVT 的 metal × density 二维参数**更精确：metal = 声门上 + 声带张紧；density = 喉倾斜 + CQ

### 5.2 Laryngeal Tilt 的解剖基础

| 物理现象 | 解剖机制 | 类比 |
|---|---|---|
| 甲状软骨前倾 | 舌骨上肌群 + **喉外肌**（CT 主要拉长声带，F0 控制而非 tilt） | 物理"上提 + 前倾"耦合 |
| 黏膜拉伸 | 杓状软骨后倾（被动） | 类似 "swallow-like" |
| 中缩咽肌收缩 | 咽壁张力上升 | 与 yodeling 相关 |
| **整体** | **= larynx height ↑ + anterior tilt** | 复合动作 |

→ **tilt 不是单一肌肉动作**而是多肌肉协同 → 难以 EMG 量化（哪个肌肉 lead？）

### 5.3 与 voice science 主线的关系

- **与 Register 关系**：低密度 = "mix" 听觉印象，**但物理上是 tilt**
- **与 CT-TA 关系**：tilt 不依赖 CT/TA ratio → 解耦
- **与呼吸关系**：tilt 不改变 SPL/subglottal pressure → 是声门/声门上事件

### 5.4 教学方法学影响

- **CVI app 已实现 0-100% density 滑块** → 本研究给物理锚点
- **未来教学**：可用 EGG CQ + LTAS H7-H20 作 real-time feedback
- **术语统一建议**：研究界应用 **density / metal** 替代 **mix register**

---

## 6. Reproducibility & Limitations

### 6.1 优势

- **同 pitch 同 volume 控制变量** → 排除 pitch / SPL 混淆
- **5 维同步测量**（喉镜 + 高帧率 + EGG + LTAS + 声学） → 跨证据收敛
- **数据集公开** (Mendeley CC BY-NC 3.0) → 含 laryngoscopic video
- **0-100% continuous scale** 取代 binary "mix yes/no"
- **明确 reject 7 假设** → 物理证据明确

### 6.2 局限

| 限制 | 影响 |
|---|---|
| **N=3** | 探索性 pilot，统计不可外推 |
| **全男性** | 性别泛化未知；女性 tilt 幅度可能不同 |
| **CVI 内部** | 教学法 bias；外部 singer 可能无法复制 tilt |
| **音节 sustained vowel** | 动态歌唱中的 tilt 时序未研究 |
| **仅 1 个 vowel** | vowel-dependent effect 未知 |
| **2 pitch** (G3, B4) | 高音区 (>C5) tilt 是否保持？ |
| **EMG 缺** | tilt 的肌肉协同 (CT/TA/中缩咽肌) 量化未知 |
| **无 rating 协议** | reduced/full density 是 singer 自评 → 主观 |

### 6.3 Open Issues（待未来研究）

1. **N 扩展**：N>30 多歌手 + 多性别跨文化验证
2. **tilt 量化**：从 qualitative (laryngoscope) → quantitative (e.g. CT 角度测量 from MRI)
3. **EMG 同步**：CT/TA/中缩咽肌 active EMG 验证
4. **动态 tilt**：连续音 / legato 中 tilt 是否保持
5. **女性 tilt**：女性歌手是否同样执行 tilt
6. **tilt 的声学指纹**：CQ↓ + H7-H20↓ 之外的特征（如 alpha ratio, H1-H2）

---

## 7. Experimental Deconstruction (P1–P6)

### P1 — 论文是否作了 baseline 比较？
⚠ **无对照组**：H1-H7 是 self-comparison（同一歌手不同条件）；未对比 "未训练歌手" → 无法判断 tilt 是否 CVT-specific

### P2 — 数据集是否公开？
✓ Mendeley `f7wzchzrjd` (CC BY-NC 3.0) + tilt example video `8dtbcy797p`；含 laryngoscopic video；**音频未单独公开**

### P3 — 是否有 code / pipeline？
✗ **无代码**；Laryngograph + SpeechStudio 是商用闭源软件 → 复现成本高

### P4 — 关键 insight 是不是过度声称？
✓ **保守但意义重大**：N=3 探索性但结论明确（推翻 mix 术语）；建议学界术语统一是合理建议

### P5 — 与你 voice_models 的连接点？
- **45 维特征加 EGG CQ + LTAS H7-H20** → 直接捕获 tilt 信号
- **reduced/full density 二分类** 可在 Hinrichs 标注协议上加维度
- **sustained-vowel 设计** 与 Hinrichs 一致 → tilt 特征可直接迁移
- **支持你的 CVT-vs-mix 论点**（论文 Introduction 用作术语论证）
- **同 pitch 同 volume 控制变量** → 你 Hinrichs 特征工程的 best-practice 模板

### P6 — 如果重做实验，会怎么改？
1. **N=30**（10M/10F/10 other-style），跨 CVI / 非 CVI 双组
2. **加 MRI / 超声** → tilt 的软骨角度直接量化
3. **加 EMG** → CT/TA/中缩咽肌 active profile
4. **加 voice2mode-style SSL** → 看 SSL embedding 是否自动学到 density 维度
5. **动态 tilt**：连续音 / 滑音 / 转音中 tilt 时序
6. **加 perceptual study** → 受试者盲评 reduced/full density 与 tilt 物理量相关

---

## 8. Glossary (3-tier)

### Tier-1 — 核心术语

| 术语 | 定义 |
|---|---|
| **Laryngeal Tilt** | 甲状软骨前倾 + 黏膜拉伸 + 中缩咽肌后上收缩的复合动作（reduced density 物理机制） |
| **Density (CVT)** | 0-100% 连续标度；>50% full, <50% reduced |
| **Metal (CVT)** | 0-100% 连续标度；声带上 + 声门上张紧度 |
| **Mix Register** | 传统 CT-TA 共收缩理论；本研究认为应弃用 |
| **Contact Quotient (CQ)** | EGG 度量；声带闭合时间 / 周期；reduced density → CQ↓ |
| **CT muscle** | Cricothyroid 肌（环甲肌），**拉长+拉紧声带 → F0↑**（共识清楚：旋转甲状软骨，拉伸声带）|
| **TA muscle** | Thyroarytenoid 肌（甲杓肌），**三重功能**：① 缩短声带 ② 增加 body stiffness ③ 加强声门闭合；**对 F0 的影响非线性**：CT 高激活 + TA → F0↓（经典），CT 低激活 + TA → F0↑（反直觉）；这正是 Kochis-Jennings 2014 EMG 找不到 "CT/TA ratio ↔ register" 的物理原因 |
| **Middle Constrictor** | 中缩咽肌，咽壁张力调节 |
| **Laryngostroboscopy** | 喉动态镜检；30 fps 闪光 |
| **High-speed videoendoscopy** | 高帧率 (>1000 fps) 内窥镜 |

### Tier-2 — 方法术语

| 术语 | 定义 |
|---|---|
| **EGG (Electroglottography)** | 电声门图；颈电极测声带接触面积 |
| **LTAS (Long-Time Average Spectrum)** | 长时平均谱；频域能量分布 |
| **MDVP (Multi-Dimensional Voice Profile)** | 多维声门 + 声学测量套件（KayPENTAX） |
| **SpeechStudio** | Laryngograph 商用分析软件 |
| **Laryngograph** | 英国 EGG 设备厂商 |
| **VFL (Vocal Fold Length)** | 声带长度；MRI 可量化 |
| **Petiole** | 会厌软骨柄（epiglottic cartilage stalk） |
| **Arytenoid-cuneiform complex** | 杓状-楔状软骨复合体 |
| **Aryepiglottic folds** | 杓会厌皱襞 |
| **Piriform sinuses** | 梨状隐窝；咽部两侧 |

### Tier-3 — 解剖 / 声乐

| 术语 | 定义 |
|---|---|
| **Thyroid cartilage** | 甲状软骨（"Adam's apple"） |
| **Cricoid cartilage** | 环状软骨 |
| **Arytenoid cartilage** | 杓状软骨 |
| **Cuneiform cartilage** | 楔状软骨 |
| **Epiglottis** | 会厌 |
| **Supraglottic structures** | 声门上结构（会厌、杓会厌皱襞、梨状隐窝等） |
| **Ventricular folds** | 假声带（声带上方） |
| **Vocal fold mucosa** | 声带黏膜（覆盖层） |
| **Posterior cricoid** | 环状软骨后板 |
| **Pharyngeal wall** | 咽壁 |
| **Yodeling** | 约德尔唱法；快速 register 切换 |

---

## 9. Pending Tasks & Cross-Links

### 9.1 直接相关 (Tier-A 内部)

- **`aaen2021deconstructing_timbre.md`** — 本研究提供的 **density 物理机制** = 5 维框架的 **density** 参数实验证据
- **`aaen2017overdrive_edge_belting.md`** — OD/Edge 喉镜基线（与本研究的 full-density OD/Edge 对照）
- **`aaen2017curbing_metallic_inbetween.md`** — Curbing 喉镜基线；Curbing 本身就含 tilt 元素（与 H7 对应）
- **`leppavuori2021mri_vocal_modes.md`** — 4 mode MRI 是 tilt 的几何层验证 → MRI VFL + 喉位变化 = tilt 量化
- **`hinrichs2026cvt_dataset.md`** — Hinrichs 数据集未标 density 维度 → **可加 reduced/full density 子标注**
- **`sol2023cvt_xgboost.md`** — Sol 4-mode 分类 + density 子类（条件化）→ 物理 anchor 对应

### 9.2 间接相关 (跨方法)

- **`voice2mode2026.md`** — SSL 早期层学到的 4-mode 区分是否自动捕获 density 维度？
- **`wilkins2018vocalset.md`** — 17 技巧的 "belt" = full-density full-metal OD/Edge；breathy ≈ reduced density
- **`proutskova2013phonation_detection.md`** — Sundberg 4 phonation 与 CVT density 体系的关系
- **`aaen2019air_added.md`** — Air Added 效果与 reduced density 的交互

### 9.3 给 voice_models 的具体动作

1. **加 EGG CQ 特征** → 你 45 维特征 + CQ / Qx = 直接捕获 tilt 信号
2. **加 LTAS H7-H20 能量比** → 频域 tilt 指纹
3. **Hinrichs 数据集扩标注** → 加 reduced/full density 子标签（基于 strong/weak consensus → 物理验证）
4. **特征工程加 alpha-ratio H7-H20 / H1-H6** → tilt vs non-tilt 区分
5. **SSL embedding 探针**：训练 Hinrichs 4-mode 分类器后看哪一维对应 density（与 metal 正交？）
6. **论文写作用 mix register 替代论证**：本研究是反对 mix 术语的物理证据

---

## 10. Quick Reference Card

> **3 行总结**：① Aaen 2019 = reduced density = laryngeal tilt（甲状软骨前倾 + 黏膜拉伸 + 中缩咽肌收缩）+ EGG CQ↓ + LTAS H7-H20↓ + SPL↓，同 pitch 同 volume 排除；② N=3 探索性研究，但 7 个零假设全 reject → 推翻 "mix = CT-TA 共收缩" 假设（物理原因：TA 对 F0 影响非线性 → CT/TA ratio 无法预测 register）；③ CVT metal × density 二维参数体系首次物理化，建议学界弃用 mix register 术语。

> **对你的 voice_models**：① 45 维特征加 CQ + LTAS H7-H20 比值 → tilt 物理指纹；② Hinrichs 数据集加 reduced/full density 子标注（与 strong/weak consensus 互补）；③ SSL embedding 探针 → 看是否自动捕获 density；④ 论文 Introduction 引用本研究作 mix 术语替代论证。

> **Open**：N=3 全男 + CVI bias；无 EMG；仅 sustained vowel；tilt 量化需 MRI / 超声；动态 tilt 时序未研究；女性 tilt 幅度未知。