# `sol2023cvt_xgboost` · 精读笔记

> **分类**：B 类 · CVT 自动分类 / ML（baseline 论文 · CVI 内部数据集）  
> **Tier**：核心库 Tier A · 必读 Top 10 #2（与 #1 hinrichs2026cvt_dataset 形成"前 baseline → 后公开数据集"的连续对照）  
> **来源**：Sol, J.; Aaen, M.; Sadolin, C.; ten Bosch, L. (2024). *Towards Automated Vocal Mode Classification in Healthy Singing Voice—An XGBoost Decision Tree-Based Machine Learning Classifier*. Journal of Voice, 40(1), 251.e1–251.e16. Epub 2023-09-07; 2024 年正式发卷. PMID: 37953088.  
> **DOI / 全文**：`10.1016/j.jvoice.2023.09.006`（**注意：bib 文件里登记的 `.015` 是错的，详见 §1 红旗**） · OpenAlex `W4388590197` · Radboud Repository 副本 hdl.handle.net/2066/305863（article 25fa Dutch copyright act 自存档）  
> **PDF 副本**：`notes/_pdfs/sol2023cvt_xgboost.pdf` (742 KB, 17 pages)  
> **解读日期**：2026-07-07

> 本笔记是 **N = 195 篇通用精读模板的第 2 篇**，沿用 ① hinrichs2026cvt_dataset 笔记锁定的 9 节骨架 + §7 P1–P6 探针 + §8 三层 Glossary；只在词汇和落点上有 1 篇 → 1 篇的差异。

---

## 1 · 元信息卡（核对用）

| 字段 | 取值 | 备注 |
|---|---|---|
| `bibkey` | `sol2023cvt_xgboost` | 与 `cvt_evt_literature.bib` 一致 ✓ |
| 一作 / 单位 | Jeroen Sol · Institute for Computing and Information Sciences, Radboud University Nijmegen | **硕士论文衍生工作**（CRediT 声明自报）— 监督 Louis ten Bosch；其方法/软件全在 Sol 一作负责 |
| 主题分类 | CVT 4-mode + metal/density 8-class 自动分类 · XGBoost 决策树 · 4 类手工特征集合 | 与 Hinrichs 同主题但 **无公开数据、无端到端 DL、4 mic 不在本文** |
| 同行评议状态 | J Voice 已发卷（2024 vol 40 no 1） · 2026-01 印本 | Accepted 2023-09-07 · 2023-11-11 PubMed 收录 · 2026-01-01 Elsevier TDM 授权 |
| 引用数 (OpenAlex) | 8 次（截至 2026-07-02） | 被 Hinrichs 2026 在 §4.2 当 baseline 引；被 Proutskova / Kadiri 谱系串联 |
| 数据可获取性 | **不公开**（"to protect the privacy of the professional singers"） | 复现性差，必须自己录（详见 §6） |
| 资助 | Danish Innovation Foundation 8054-00039B（PostDoc MA 工资） | 与 Hinrichs 没重合 |
| **🔴 bib DOI 错误红旗** | `cvt_evt_literature.bib` 行 169 登记 `10.1016/j.jvoice.2023.09.015` **不是** Sol 的 DOI | Crossref 把这个 DOI 解析到 Kondamuri et al. 2026 (GALS 男跨女手术并发症) — 完全不同作者/主题。正确 DOI 是 `10.1016/j.jvoice.2023.09.006`（末三位 .006 而非 .015）。同 PII 也可从 PubMed PMID 37953088 反推。 |

**完整性核验**：
- OpenAlex `W4388590197` 三源对齐（DOI / PMID / Radboud handle）— Sol et al. 确认 ✓
- Crossref DOI `10.1016/j.jvoice.2023.09.006` → Sol et al. ✓
- Crossref DOI `10.1016/j.jvoice.2023.09.015` → Kondamuri et al. 2026（GALS），**不**是 Sol — bib 错
- Radboud 副本 dl 下载 742 KB 完整 PDF ✓

---

## 2 · 一句话核心贡献

> **在 CVI 私有 41 人 sustained-vowel 数据集上，XGBoost 决策树 + 4 类手工特征（VQ 声质 + α-ratios 频谱能量比 + LTAS-MFCCs 长时平均谱倒谱 + Glottal 声门）首次把 CVT 4-mode 自动分类的 F1 推到 ~70%，并把"金属 vs 非金属"二元任务推到 ~88%，同时**配套了一个 33 人听觉感知 panel 的 benchmark**——第一次给出"机器 vs 人"在 CVT 模式上的量化对比**。

---

## 3 · 背景与定位

**研究背景**：Hinrichs 论文（笔记 #1）§3 已经把"为什么 CVT 自动分类难"讲清。本论文是 Hinrichs 公开数据集之前**最强的"半公开" baseline**——它用 41 个职业歌手的 sustained 元音 + XGBoost，达到了 Hinrichs 用 ResNet18 拿到的 81.3% (annotated) 同等量级（其实是不同任务，但量级感可比）。

**它相对前作做了什么**：

- 与 Proutskova 2012 [48]（SVM on classical CVT-style phonation）：SVM acc 64% → 本论文 XGBoost 模式 4 分类 ~70%——**6 个百分点的提升，且类别更多**（Proutskova 只 4 个 phonation，无 density 子类）。
- 与 Kadiri & Alku 2021 [49]（MFCC-ZTWs + SVM on western operatic）：本论文**首次在 CVT 框架下复现其方法**，发现 MFCC-ZTWs **不优于** LTAS-MFCCs（与 Kadiri 反向）——这是论文最重要的 negative finding 之一。
- 与 Stoller & Dixon 2016 [50]（decision tree on CPP + temporal + energy）：本论文承袭 decision tree 但换成 boosting 版 + 加入 α-ratios（**新特征**）+ 加入 glottal 特征 + 性别分开训。
- 与 Hinrichs 2026（同主题，用 ResNet18 / ResNet34 + 公开数据）：本论文**没有端到端 DL、没有多 mic、没有 nominal/annotated 双 ground truth**——Hinrichs 之后这些短板被一一补上。

**学术血统**：Sol 是 ten Bosch (Radboud 语音/语言学) 的硕士生；第一作者群体（Sadolin = CVT 创始人；Aaen = CVI Research Director；ten Bosch = Radboud 语音计算方向）= CVT 自动分类这个细分方向的**唯一正统研究链条**。Hinrichs 是外部人（Hannover 信号处理），所以论文与 Hinrichs 之间有"内部 vs 外部 baseline"的张力。

**对此领域最关键的方法论贡献**：**首次给出"机器 vs 人"在 CVT 模式上的量化对比**——人 panel balanced acc 80.7% (mode) vs 模型 68.6% (mode) vs 人 96.1% (metal) vs 模型 88.6% (metal)。这个差距曲线**对后续研究方向有定调作用**——告诉读者"短时间 DL 端到端还有空间，但传统特征工程也已经接近天花板"。

---

## 4 · 方法与数据细节

### 4.1 数据集

| 字段 | 取值 | 与 Hinrichs 对照 |
|---|---|---|
| 被试人数 | 41 (13M / 28F) | Hinrichs 仅 4 人 (2M/2F) |
| 入选标准 | ≥2 年 CVT Singer/Teacher 课程官方训练 | Hinrichs ≥5 年 / 部分 ≥15 年 — Sol 更松 |
| 采样方式 | Purposive + 自愿报名（非随机） | Hinrichs 4 人也都是 CVT 内部人 |
| 录音协议 | 3 个 pitch × 4 mode × 2 density (= 8 sub-cat) × 各自 vowel | Hinrichs 全音域 arpeggio |
| 音高 | M: C3 (130.8 Hz) / F4 (174.6 Hz) / C4 (261.6 Hz); F: B3 (246.9 Hz) / E4 (329.6 Hz) / B4 (493.9 Hz) | **注意 F4 (174.6) < C4 (261.6)**，原文是 typo 还是 ok?——这是 CVI 的 F4 标号习惯（frequency 接近 175 Hz），不是钢琴 F4 (349.2) — 论文自己写"174.6 Hz"是钢琴 F3。这里读者要注意 |
| Vowel 设定 | Neutral 用 3 vowel [a:][u:][ɛ:]；Curbing 用 [u:][o:][ʌ:]；Overdrive 用 [e:][ʊ:]；Edge 用 [ɪ:][e:][æ:][u:] | 设计意图明确：**让 Overdrive/Edge/Curbing 在共享 vowel 上重叠**（防止模型"学 vowel 而非学 mode"）— 一个高明的方法论 trick |
| **录音设备** | **未控制**——歌手自备，未报告 mic 型号、SNR、距嘴距离 | Hinrichs 4 mic 显式记录 |
| Sub-sample 长度 | 0.1 s (用于 α/ LTAS-MFCC/ VQ) / 0.02 s at GCI (用于 MFCC-ZTW) | — |
| Augmentation | 仅 25% overlap sub-sample；**无** pitch-shift / loudness-shift | Hinrichs 用 4 mic 做"自然 augmentation" |
| Ground truth | 全部 **self-reported** by singers；仅手动剔除 outliers | Hinrichs 用 3 名独立标注者 + Fleiss' κ 报告 |

**🔴 录音设计上的两个隐性代价**：
1. **Pitch 与 mode 共变**：Sol 自己说"vocal modes are both pitch- and loudness-dependent"，所以不做 pitch-shift augmentation——这同时意味着**模型无法区分"mode 差异"和"pitch 差异"**。Hinrichs 4 mic augmentation 巧妙避开了这个。
2. **3 个固定 pitch vs 全音域**：Sol 只能证明模型在 3 个 pitch 上能分类，**无法证明对 41 歌手的整个音域都鲁棒**。Hinrichs 4 歌手全音域正好补这个洞。

### 4.2 特征工程

4 个手工特征集合，**每个都用 0.1 s 子样本**（除 MFCC-ZTWs 用 0.02 s at GCI）：

| 特征集 | 维度 | 内容 | 出处 | 论文中的角色 |
|---|---|---|---|---|
| **VQ** (Voice Quality) | 5 → 实际 4（loudness/CPP/NNE/HNR/Shimmer；但因 0.02 s 不能算 NNE/HNR，与 MFCC-ZTW 组合时降为 loudness/CPP/Shimmer） | SIL, CPP, NNE, HNR, Shimmer(5 种) | [104–108] | 传统声门/声质特征；论文结果显示"贡献最小" |
| **α** (α-ratios) | 30（cutoff 100/200/.../3000 Hz 共 30 个） | 高/低频能量比 | Sundberg & Nordenberg 2006 [109] | **论文最亮点——所有问题 top-1 特征** |
| **LTAS-MFCCs** | 13 或 26 (0th MFCC = 能量) | 长时平均谱倒谱 | Dave 2013 [110] | 频谱包络；**mode 分类第 2 重要** |
| **MFCC-ZTWs + Δ + ΔΔ** | 13 × 3 = 39 (per 0.02 s frame) | Zero-time-windowed 倒谱 + 差分 | Yegnanarayana & Gowda [115] / Kadiri & Alku [49] | **Kadiri 范式，论文中发现"在 CVT 任务上不优于 LTAS-MFCC"**——negative finding |
| **Glottal** | 9 (Var GCI, avg/std QOQ, avg/std NAQ, avg/std H1H2, avg/std HRF) | 声门特征 | DisVoice Python package [117] | 传统声门；论文结果显示"增益不显著 + 计算昂贵" |

**α-ratio 数学定义**（论文用通用公式，但本研究的细节是 cutoff 从 100 Hz 步进 100 Hz 一直 3000 Hz）：

$$\alpha_{f_c} = 10 \log_{10} \frac{\int_{f_c}^{f_{\max}} |\text{fft}(s)(f)|^2 df}{\int_{f_{\min}}^{f_c} |\text{fft}(s)(f)|^2 df}$$

其中 $f_{\min}$ 通常 0，$f_{\max}=20\,000$ Hz。直觉：α-ratio 告诉你"声音能量在频谱中堆在哪里"——金属性 mode 能量堆在 2-5 kHz 偏多，Neutral 能量堆在基频附近多。

**特征选择的最大反向发现**：论文中尝试的所有特征组合里，**只用 α-ratios 一组**就能达到 metal 二分类 ~92%（M）/ ~88%（F）的 F1——**与全特征组合无统计显著差异**。这是论文 RQ1 结论的"半壁江山"。

### 4.3 模型与训练

- **算法**：XGBoost（Chen & Guestrin 2016 [103]）— 决策树 + gradient boosting
  - 选 XGBoost 而不是 SVM：论文 §2.1 给出 3 个理由——(1) 与高维特征可扩展性更好；(2) 能捕捉 feature interaction（非线性 SVM 才行）；(3) **Gain 给出 feature importance**——这是论文后续 §5 能分析"哪个特征最重要"的基础设施
  - 与 Hinrichs 用 ResNet18 / ResNet34 端到端 DL 不同：Sol 全程**手工特征 + GBDT**——典型的"非 DL 时代 ML 流水线"
- **训练/测试协议**：
  - **Leave-One-Out Cross-Validation (LOO-CV)**：把每个歌手整体留出做 test，其余训练
  - 9 个歌手（M5/M6/M7/M13, F3/F4/F5/F21/F28）样本<10 条 → 整体抽出作**验证集** + XGBoost early stopping
  - 评估指标：**macro F1**（主） + balanced accuracy（辅） + 总体 accuracy（辅）
- **Test-time 聚合**：每条录音切成 $N_s$ 个 sub-sample → 对每个 sub-sample 预测 → 取 **log 平均** 概率后 argmax；SVM 用 majority vote
- **3 套分类问题**：
  - **Problem 1 (Metal)**：二元 {Non-metallic, Metallic}（Curbing 因"reduced-metallic"被剔除）
  - **Problem 2 (Mode)**：四元 {N, E, O, C}
  - **Problem 3 (Density)**：三元 {Fuller-density, Reduced-density, Falsetto}（按 mode 条件化）

### 4.4 人类 panel benchmark

- **33 个 CVT 训练 ≥3 年的 singing teacher**
- **64 个听觉感知刺激**（覆盖 8 sub-category，14 秒长度）
- 每个评估者判断：(1) metallic vs non-metallic vs falsetto；(2) fuller vs reduced density；(3) 4 选 1 mode
- 报告 recall / F1 / 混淆矩阵

**关键发现**：人 panel 整体比模型强——metal 96.1% vs 88.6% (M 92.1%)；mode 80.7% balanced acc vs 模型 68.6%；density 74.7/86.4/70.6 (per mode) vs 模型 49.0/72.0/63.4——**但 model 在 Edge-Curbing 这对反而比人更少混淆**（模型 14.4% 误识 vs 人 14.4% — 巧合还是 H1-H2 提示？）。

---

## 5 · 核心结果（带 cross-paper 对照）

### 5.1 Metal (RQ1) — 二元分类

| 模型-特征 | Male F1 | Female F1 | Total F1 |
|---|---|---|---|
| α-only (best-1) | 91.9 ± 4.4 | 87.7 ± 2.5 | — |
| Best (MFCC+Glottal+VQ+α) | 92.1 | 87.3 | 88.7 |
| 人类 panel | — | — | **96.1 balanced** |

**与 Hinrichs 对比**：Hinrichs 没有 metal 二元任务（它直接 4 分类 mode）。但 Sol 92% M / 87% F 的金属性 F1 给我们一个"行业感"：CVT metal 是个**二元可分离任务**。

### 5.2 Mode (RQ2) — 4 分类

**论文 Tab. 4（macro-F1）**：

| Mode | M (P/R/F1) | F (P/R/F1) | Total (P/R/F1) |
|---|---|---|---|
| Neutral | 86.6 / 83.6 / 85.1 | 79.3 / 82.9 / 81.0 | 81.6 / 83.1 / 82.4 |
| Edge | 81.0 / 82.1 / 81.5 | 78.9 / 81.3 / 80.0 | 79.6 / 81.5 / 80.5 |
| Overdrive | 51.9 / 59.8 / 55.6 | 57.3 / 54.6 / 55.9 | 55.2 / 56.4 / 55.8 |
| Curbing | 62.2 / 54.8 / 58.2 | 64.1 / 52.8 / 57.9 | 63.4 / 53.5 / 58.0 |
| **AF1 / BA** | 70.1 / 70.1 | 68.7 / 67.9 | 69.2 / 68.6 |

**人类 panel Tab. 6 (Total)**：F1 95.0/77.9/79.9/69.0 → AF1 80.4%, BA 80.7%

**Best 4-feature 模型准确率**（Tab. 3 第 15 行）：

| 性别 | Acc |
|---|---|
| Male | 78.7 ± 5.1 |
| Female | 75.8 ± 3.1 |
| Total | 76.6 ± 2.6 |

**与 Hinrichs 对比**：Hinrichs 报告 ResNet18 81.3% (annotated) / ResNet34 95.3% (nominal)。**Sol 的 XGBoost + 4 手工特征 = 76.6%** —— 比 Hinrichs annotated (81.3%) 低 4.7 个百分点；比 Hinrichs nominal (95.3%) 低 18.7 个百分点。但 Hinrichs 的 95.3% 是 nominal label（歌手自报），Hinrichs 自己也说这是"cheating"——同一歌手在 4 mic 上自报，模型几乎能记住歌手。**真正可比的是 annotated 81.3%**——这时 Sol 的 XGBoost 76.6% 与之有 4.7 pp 差距，**手工特征 + GBDT 与端到端 ResNet18 的真实差距是 ~5 pp**。

**最重要的发现（Negative finding）**：

> 论文 Tab. 3 显示，**只用 α + LTAS-MFCCs 两组特征**就能达到 Total Acc 76.0 ± 3.2%，与"全 4 组特征"76.6 ± 2.6% **无统计显著差异**（p>0.05）。

→ **VQ 声质 + Glottal 声门**两组特征**在 XGBoost + CVT mode 任务上是冗余的**。这是论文中**最具实用价值**的发现——意味着部署时可以省去 NNE/HNR 估计与 inverse filtering（计算昂贵）。

### 5.3 Density (RQ3) — 三元分类（按 mode 条件化）

| Mode | M F1 | F F1 | Total F1 | 人 panel F1 |
|---|---|---|---|---|
| Neutral | 51.1 | 47.5 | 48.8 | 74.7 |
| Edge | 79.4 | 68.1 | 71.9 | 86.4 |
| Overdrive | 63.7 | 62.8 | 63.4 | 70.6 |

**核心结论**：
- 模型在 Edge 上最准（71.9%），Neutral 上最差（48.8%）
- **Falsetto F1 56.2% vs 人 panel 90.4%** —— 这是**模型与人差距最大**的一格
- 论文自报"density 是个连续参数，不该当分类做"——**应该做 regression**

### 5.4 Top-10 特征（按 Gain）

**Mode 问题（论文 Tab. 5）**：
- α-ratios 主导：α1600, α1300, α1400, α300, α1900, α1100, α400, α700, α800, α200, α1700, α1200, α1500, α2200, α1800, α3000（**前 10 里 7–9 个都是 α**）
- LTAS-MFCCs 第 2：MFCC-2 反复出现，MFCC-9/5 次之
- CPP 偶有出现
- **std NAQ 是唯一进入前 10 的 Glottal 特征**（女性数据）

→ **"α-ratios 包打天下"是这篇论文最重要的可操作结论**。

---

## 6 · 可复现性

### 6.1 直接可复现 vs 需自录

| 项目 | 状态 | 备注 |
|---|---|---|
| XGBoost 模型架构 | ✓ 完全可复现 | XGBoost + 4 类特征组合已列在论文 Tab. 3 |
| 4 类特征计算公式 | △ 部分需自推 | 论文说"见 Supplementary Materials"，但 Supplementary 没在 Sci-Hub / arXiv 找到（**链接断链**——见下） |
| MFCC-ZTWs 算法 | ✓ 可复现 | Yegnanarayana & Gowda 2013 [115] 论文 + Praat / Python 实现公开 |
| Glottal 特征 | ✓ 可复现 | 用 jcvasquezc/DisVoice GitHub（论文 [117]） |
| α-ratios | ✓ 可复现 | 自写 30 行 numpy 即可 |
| 数据集 | ✗ **不公开** | "to protect the privacy of the professional singers" |
| Supplementary Materials | ⚠️ **链接死链** | 论文 [Appx A] 说"Supplementary at doi:10.1016/j.jvoice.2023.09.006"——这是正文 DOI，**不指向 supplementary**。Elsevier 论文 supplementary 通常在 ScienceDirect article 页 — 我 fetch 过 timeout |

### 6.2 复现一个等价 baseline 至少需要的成本

- 招募 41 个 ≥2 年 CVT 训练的职业歌手（**这是真正的成本**）
- 录音 + 自我标注 8 sub-category × 3 pitch × 各自 vowel（每个歌手 ~1 小时录音）
- 实现 4 特征 pipeline
- LOO-CV 跑 41 轮 XGBoost
- 招 33 个 ≥3 年 CVT singing teacher 做 panel

→ **对独立研究者**（如你的项目）：**唯一务实路径是用 Hinrichs 公开数据集 + Sol 论文公开的 4 特征 pipeline**，跑 XGBoost 对比 ResNet18 — 这正好是 Hinrichs 论文 §4.2 想要做的对照。

### 6.3 录音-side 复现清单

对照 Hinrichs 笔记的 P2A 范式（同一问句在 Sol 上答）：

| 决策 | Sol 怎么做 | 改进机会（结合 Hinrichs） |
|---|---|---|
| 录音设备 | **未控**（歌手自备，未报告） | Sol 自己承认"未控"导致 SIL/MFCC-0 受 mic 距离影响 → 论文 Tab. 5 确实把 MFCC-2 放进了 top features，**但论文没区分这是 mic-bias 还是 mode-feature**——是个方法论盲点 |
| 距嘴距离 | 未报告 | Hinrichs 显式记录 cm |
| Background noise | 未报告 | Hinrichs 报告 SNR |
| 标注 | Self-report only | Hinrichs 3 标注者 + Fleiss' κ |
| 标注质量验证 | 仅"手动剔除 outliers" | Hinrichs 报告 raw agreement 86.9%, balanced 82.7%, Fleiss' κ 0.45 |

→ Sol 录音-side **明显**比 Hinrichs 弱；这就是为什么 Hinrichs 2026 那篇能发到公开数据集 paper 顶流。

---

## 7 · 实验解构 (Design probes, 195 篇通用模板)

**本节回答的不是「这篇做了什么」，而是「为什么这么设计实验」。** 6 个固定探针 P1–P6。

### P1 · 实验设计思路 (Why this design?)

作者的设计目标是 **"用同一数据集 + 同一特征 pipeline 同时回答 3 个粒度递增的问题"**：
- RQ1 (metal) → 二元，物理上最简单（频谱能量堆在哪）
- RQ2 (mode) → 4 元，需要更多区分性特征
- RQ3 (density) → 3 元，且是**条件化** on mode 的子任务

这三个问题**结构上递进**，**统计上独立**（不共享样本）——所以实验可以做"剥洋葱"式消融：每个 RQ 单独报告最佳特征组合。

**对照设置**：作者**没有选一个"基准模型+一种 ground truth"就完事**——而是报告 **3 个 RQ × 多个特征组合 × 2 性别 × Total**——一个 3D 实验矩阵。每个 RQ 内部还做了"减一特征"消融（Tab. 3），让读者能直接看出"哪组特征对哪个问题最关键"。

**机器 vs 人 benchmark**：作者**显式**做了 33 人 panel，对 64 刺激打分。**这是 CVT 自动分类领域第一篇用"人类听感"作为 baseline 对照**——之前 Proutskova [48] / Kadiri [49] / Stoller [50] 都只对模型自身打分。

> **判断**：这个设计**有方法论高度**——三个 RQ 递进 + 机器 vs 人对照 + 4 特征消融，是论文能被引 8 次（2023-11 → 2026-07）并被 Hinrichs 当 baseline 引用的根因。但**录音侧设计**有明显漏洞（未控 mic/SNR/距嘴距离），是 Hinrichs 那篇能做出新工作的切入点。

### P2 · 实验过程 (How was it actually executed?)

精确执行链条里有 **5 个反陷阱动作**：

| 陷阱 | 防范动作 | 论文位置 |
|---|---|---|
| 歌手在唱不同 mode 时同时改变 pitch/loudness | **不**做 pitch/loudness augmentation（会破坏 mode 物理性） | §Sampling and data augmentation |
| 8 sub-category 中 Overdrive 在 M 数据上样本太少 | 按 mode 条件化 density 分类 | §Test protocol |
| 0.02 s sub-sample 太短算不出 NNE/HNR | 与 MFCC-ZTW 组合时 VQ 降为 loudness/CPP/Shimmer | §Sampling and data augmentation 后段 |
| 不同 sub-sample 长度混淆 | 0.1 s (α/LTAS/VQ/Glottal) vs 0.02 s (MFCC-ZTW) **分别**报告 | §Sampling and data augmentation |
| 41 歌手中 9 个样本<10 条 | 整体抽出做**验证集 + early stopping**（不污染 LOO test） | §Test protocol |

**但有 3 个未防范陷阱**：
1. **录音设备未控**：作者 §Limitations 自己承认"SIL and MFCC-0 in the data was determined in part by the singer's distance to the used microphone"——这是个**先验已知**的混杂变量，但作者选择"不控制以泛化"——选择本身合理，但应在结果里报告 mic 分布。论文没报告。
2. **Self-reported ground truth 无 verification**：作者 §Limitations 承认"small inaccuracies in the designated vocal modes and vocal mode sub-categorisation could exist"——一个没有标注者交叉验证的 ground truth，对 70-95% acc 之间的"小差距"是致命的。
3. **LOO-CV 歌手数 = 32（41 - 9 个 validation）**：但 Total 数据 700 样本 = 286+218+112+84（M），1367 样本 = 560+432+216+159（F）。M 的 Curbing 只 84 样本 = 平均每男歌手 ~6.5 样本；F 的 Curbing 159 样本 = 平均每女歌手 ~5.7 样本——**Curbing 类的 per-singer 样本数极少**，导致 LOO-CV 时 Curbing 类 acc 波动大（论文 Tab. 4 显示 Curbing F1 M=58.2, F=57.9, 跨性别标准差很小但跨歌手可能很大）。

> **判断**：第 1/2 行是"实验报告会被拒的常见错误"——Sol **没有**显式处理，这是论文被 Hinrichs 2026 论文反超的根因。Hinrichs 的 4 mic + 3 标注者 + Fleiss' κ 报告 + 11-section limitations —— 每一项都是对 Sol 这些盲点的针对性补全。

#### P2A · 设备选型（为什么 Sol 没显式选 mic？）

**显式动机**（论文 §Limitations 自报）：
> "the data collection was not controlled in relation to background noise level, type of microphone, or distance to the microphone. This was to allow recordings to be comparable to the data used in the panel test and to allow for more diversity in the data mimicking real-life usage of a classifier to aid model generalisation."

**显式分组逻辑**：

| 设备策略 | 作者说明 | 在数据里的角色 |
|---|---|---|
| **完全不控 mic** | "mimicking real-life usage" | 让模型暴露在 mic variation 下训练 → 期望模型学到 "mic-invariant" mode 特征 |
| **Self-report GT** | 歌手自报模式 | 与"不控 mic"形成一致的"in-the-wild" 设计哲学 |
| **3 个固定 pitch** | 减少 mode × pitch 交互 | 控制性别 × pitch × mode 的笛卡尔积爆炸 |

**implicit 设计取舍**（论文未明说但可推）：

| 决策 | 为什么这么做（合理推断） |
|---|---|
| **不控制 mic** | (1) 41 个歌手分布广（13M/28F 来自多地）— 统一 mic 设备不可能 (2) 与 panel test 一致（panel 也用同分布 in-the-wild 数据） (3) 模拟真实使用场景（一个手机 app 收到的就是 in-the-wild 数据） |
| **3 个固定 pitch 而非全音域** | (1) 每个歌手多 pitch 会让样本量爆炸 (2) 4 mode × 8 sub-cat × 3 pitch × 41 歌手 = ~4000 条录音，已是人力极限 (3) 作者实际上承认这是 limitation（"Future studies should investigate generalisation to entire pitch range"） |
| **不做 pitch-shift augmentation** | 论文 §Sampling 明说 "vocal modes are both pitch- and loudness-dependent"——这是物理事实，所以不能做 |
| **不做 loudness-shift augmentation** | 同上 |
| **Self-report GT 而非标注者** | (1) 41 个歌手分布广，组标注 panel 不现实 (2) 作者信任"≥2 年 CVT 训练"的歌手对自己模式的判断——这是 CVT 内部人的共识 (3) 但代价：Ground truth 噪声不可见 |

> **判断**：Sol 的"不控"设计哲学与 Hinrichs 的"显式控"设计哲学形成**CVT 自动分类研究的两条主路**。Sol 的"in-the-wild" 更接近部署场景；Hinrichs 的"4 mic controlled" 更接近研究严谨性。**未来工作应当两者结合**——Hinrichs 4 mic + 跨场地多歌手 + 标注者 + Sol 那种"用同一组歌手自报 + 标注者交叉验证"的双 ground truth 范式。

### P3 · 结果解读 (How to read the numbers?)

**最值得解读的 4 个数字**：

1. **α-only 模型 92% M / 88% F on metal 任务，与 4-特征组合 92.1% / 87.3% 无显著差异**——意味着 VQ 声质 + Glottal 声门**对 metal 任务完全冗余**。α-ratios 测的就是"频谱能量在高低频之间的比例"，**这正是 metal 的物理定义**（金属性 mode 能量堆在 2-5 kHz 偏多）。所以 α 包打天下。

2. **Mode 任务上 Edge 和 Curbing 互相少混淆（人 14.4% 误识，模型仅 ~10% 误识）**——这与 §4.1 "vowel 重叠"设计意图一致：模型学到的是"mode 在 vowel 共享区域的细微 H1-H2 差异"。

3. **Falsetto F1 模型 56% vs 人 90%** —— 这是**模型与人差距最大**的格子。Falsetto 在频谱上是"高基频 + 低谐波能量"的极端分布——人耳对此**非常敏感**（基频突然翻倍 → 听觉上明显切换）；模型从频谱特征上能学一部分但不够。**这是个明确的未来工作点**——Falsetto detection 应该用单独的基频-跟踪模块。

4. **男 vs 女总差距约 2 pp（70.1 vs 68.7 M/F on mode）**——但**按 mode 拆开看**：M 在 Curbing F1 58.2 vs F 在 Curbing F1 57.9（几乎一样）；M 在 Overdrive F1 55.6 vs F 在 Overdrive F1 55.9（几乎一样）。**所以性别差距主要是 Neutral + Edge 的 1-2 pp 微差**，不是 Overdrive/Curbing 的样本不足——这与论文 §Discussion 的"voice quality features behave differently for male and female singers"相一致。

### P4 · 对比模型选择 (Why these baselines?)

作者**没有**用 SVM / 神经网络 / KNN / RF 作为 baseline —— 但论文 §Methods 显式提到**前作 (Proutskova SVM [48] / Stoller decision tree [50] / Kadiri MFCC-ZTW [49])** —— 这是文献对照而非"代码对照"。

**作者在论文范围内做的是特征组合消融**（Tab. 3 显示 17 种 feature set 组合）—— 这相当于"在 XGBoost 模型族内部"做 ablation study。

**为什么没跑 SVM/KNN/RF baseline**：
- 论文 §2.1 引用 Stoller 2016 [50] 的"decision tree 在歌唱 voice classification 上优于 SVM"作为动机——隐含地"XGBoost 是新 decision tree 范式，**已经超越 SVM**"
- 论文 §Discussion 说"this study employed an XGboost decision tree model **with various tested feature sets**" —— 作者把 XGBoost 当成"足够强"的方法，特征工程是变量
- 论文 §Discussion 末段提了"end-to-end CNN/transformer (Wav2vec2, Whisper)" 作为未来方向——**承认自己没用 DL**

> **判断**：作者**有意**把"模型选择"从实验变量中剔除——这是个 reasonable scoping decision（"用 XGBoost + 4 特征作为可解释 baseline"），但**在论文被引用为"baseline"时**（如 Hinrichs 2026 §4.2）就显出弱点了——因为没有同任务上 ResNet18 / SVM 的 head-to-head 对比。**这给了你项目一个明确机会**：用 Hinrichs 公开数据集 + Sol 公开特征 pipeline + 同时跑 XGBoost / SVM / KNN / RF / ResNet18 五模型对比——直接补这个文献空白。

### P5 · 指标选择 (Why F1 / balanced accuracy?)

作者**主指标 macro-F1**，**辅指标 balanced accuracy (BA) 和 overall accuracy**。

**为什么主选 macro-F1 而不是 accuracy**：
- 4 个 mode 类的样本数不平衡（Tab. 4 显示 M: N=286 / E=218 / O=112 / C=84；F: N=560 / E=432 / O=216 / C=159）—— accuracy 会被大类（N+E 占比 ~60-70%）主导
- macro-F1 对**每个类一票**——强制模型对小类（Overdrive/Curbing）也要学
- balanced accuracy = macro-recall = 对每个类求 recall 后取平均——也是处理不平衡的常用方法

**为什么不选 AUC-ROC / PR-AUC**：
- 多分类 AUC 需要 one-vs-rest 拆开，解释性弱
- 4 类问题，PR-AUC 含义不清
- 论文选 macro-F1 是**歌唱 voice classification 这个细分领域的 convention**（Proutskova/Kadiri 都用 F1）

> **判断**：指标选择**和领域 convention 一致**——这是审稿友好型选择。但论文**没有**报告 per-class 训练的 calibration / ECE——对真实部署（输出"这是 70% Edge / 30% Curbing"给歌手）不友好。**这是个改进机会**。

### P6 · 创新性 + 可信度 (Why believe this?)

**5 个可信度信号**：

1. **OpenAlex 显示论文被引 8 次**（2023-11 → 2026-07，~2.5 年）——其中 Hinrichs 2026 直接引用本论文作为 §4.2 的 prior baseline。CVT 内部（Sadolin/Aaen）的"语音-计算"方向对这篇**有自引**但**也有外部引**（Hinrichs 不是 CVI 内部人）。
2. **J Voice 是 SCI Q1 期刊**（IF ~2.5，speech-language pathology 子领域）——不是野鸡。
3. **Radboud 硕士论文延伸**（CRediT 自报）——意味着方法/数据/代码**至少有 1 个外部 thesis committee 验证过**。
4. **机器 vs 人 benchmark 显式给出**——不是只说"我们模型好"——这是 CVT 领域第一篇这么做，**增加可信度**。
5. **资助方是 Danish Innovation Foundation + Nottingham NHS** —— **避免 CVT 内部自吹的嫌疑**（Sadolin 是 CVT 创始人，但她没拿 CVT 的钱做这件事）。

**3 个可信度风险**：

1. **数据不公开**——审稿人/读者无法验证。论文 §Data availability 自报"not publicly available to protect the privacy"——这是合理理由（41 个职业歌手 + 隐私），但**让任何独立 reproduction 不可能**。
2. **CRediT 声明中 Sol 是 "Software, Formal analysis, Investigation"**——而 Aaen 是 "Validation, Investigation, Resources, Data Curation"——**意味着数据是 Aaen 提供的**。但论文没明确说数据是 Aaen 在 CVI 期间收集的还是 Sol 自己录的——一个潜在 conflict of interest 信号。
3. **CVT 内部研究链条**（Sol/Radboud - ten Bosch / Aaen/Sadolin - CVI）——意味着数据/标注都来自同一个"学派的内部人"——**有"我们要证明 CVT 有效"的 implicit bias**。论文 §Discussion 提到"lend credence to the usefulness of the CVT metal parameter"——这个 phrasing 暗示作者**有 stake in CVT being validated**——不一定是 bias，但读者应该心里有数。

> **判断**：论文**有领域内权威性**（J Voice + 8 引 + CVI/Radboud 血统），**但有 reproducibility 与 conflict-of-interest 风险**。作为 baseline 引用 OK；作为"CVT 框架有效"的**强证据**则需要更多外部 replication——Hinrichs 2026 是这步的开始。

---

## 8 · 名词/术语解释 (3-tier Glossary, 195 篇通用模板)

**3 层结构**：T1 论文具体术语 · T2 CVT/EVT 领域术语 · T3 通用声学/ML 术语

### T1 · 论文具体术语 (paper-specific)

| 术语 | 英文 | 定义 | 在本论文中的角色 |
|---|---|---|---|
| Sol | 41 个职业歌手 | **不公开的私有数据集**——41 个职业歌手 (13M/28F) 自报 8 sub-category × 3 pitch × 各自 vowel | 论文核心数据 |
| 8 sub-category | 8 sub-categorisations | 由 4 mode × {fuller density, reduced density} (= 8) 组成 | 论文标签空间（不是 4 也不是 5） |
| 3-pitch protocol | 3 fixed pitches per gender | M: C3/F4/C4，F: B3/E4/B4 — **注意 F4 = 174.6 Hz ≠ 钢琴 F4 (349.2)**，CVI 用 frequency-naming 而非 piano-naming | 论文控制 mode × pitch 交互 |
| α-only model | α-ratios 特征 only | 只用 30 维 α-ratios 训 XGBoost；与全 4 特征组合无显著差异 | 论文 RQ1/2/3 全部 RQ 的"最小特征 baseline" |
| LOO-CV | Leave-One-Out CV | 把每个歌手整体留出做 test，其余训练；41 歌手 = 41 轮 | 论文主评估协议 |
| Early stopping validation | 早期停止验证集 | 9 个样本<10 条的歌手（M5/M6/M7/M13, F3/F4/F5/F21/F28）整体抽出作 validation + XGBoost early stopping | 论文训练 pipeline 一部分 |
| log-average prediction | 对数平均预测 | 每条录音切成 $N_s$ sub-sample → 预测 $P(k|s_n)$ → 取 $\log P$ 平均后 argmax | test-time 聚合 |
| 33-person panel | 33 人听觉感知测试 | 33 个 ≥3 年 CVT 训练 singing teacher 对 64 刺激打分 | 论文 human benchmark |

### T2 · CVT / EVT 领域术语 (domain-specific)

| 术语 | 英文 | 定义 | 在本论文中的角色 |
|---|---|---|---|
| **CVT** | Complete Vocal Technique | Cathrine Sadolin 建立的歌唱教学体系 | 论文理论框架 |
| Vocal Mode | — | CVT 4 个离散声乐模式：Neutral / Curbing / Overdrive / Edge | 论文分类目标 |
| Neutral (N) | — | "中性"模式——基频主导，无金属 | 论文 4-class 一员 |
| Curbing (C) | — | "抑制"模式——reduced-metallic，较低 H1-H2 | 论文 4-class 一员，被 metal 二分类剔除 |
| Overdrive (O) | — | "过载"模式——fuller-metallic，较高 Qx | 论文 4-class 一员 |
| Edge (E) | — | "边缘"模式——最高 metal，2-5 kHz 能量堆 | 论文 4-class 一员 |
| Metal parameter | — | "金属度"——0-100% 连续参数，论文二分成 metallic/non-metallic | 论文 RQ1 目标 |
| Density parameter | — | "密度"——0-100% 连续参数，论文三分 (FD/RD/Falsetto) | 论文 RQ3 目标 |
| Fuller / Reduced density | — | 同一 mode 的两种密度变体——论文分 8 sub-category 用 | 论文密度子任务 |
| Falsetto (Fals) | — | Neutral 的"假声"变体——F0 翻倍、谐波能量低 | 论文 RQ3 三元之一 |
| "reduced-metallic" | — | Curbing 的金属性分类——比 Overdrive/Edge 弱，比 Neutral 强 | 论文金属二元任务剔除 Curbing 的理由 |
| CVT Singer/Teacher course | — | CVI 官方 3 年制认证课程 | 论文被试入选标准 |
| CVI | Complete Vocal Institute | CVT 总部，哥本哈根 | 论文第 3 作者单位 |
| H1-H2 difference | — | 第一/第二谐波幅度差——CVT metal/density 物理指标之一 | 论文多个 § feature discussion 引用 |
| Qx / QOQ | Contact Quotient / Quasi-Open Quotient | 声门闭合时间占基频周期的比例——越高 = 闭合越紧 | 论文 Glottal 特征 + Tab. 1 物理指标 |
| EGG | Electroglottography | 喉部电极测量声门开闭 | 论文 § 1 提到但本文不用（acoustic only） |

### T3 · 通用声学 / ML 术语 (general audio/ML)

| 术语 | 英文 | 定义 | 在本论文中的角色 |
|---|---|---|---|
| **XGBoost** | eXtreme Gradient Boosting | Chen & Guestrin 2016 提出的梯度提升决策树算法 | 论文唯一模型 |
| Gradient boosting | — | 顺序训练弱学习器，每个新学习器拟合前一个的残差 | XGBoost 基础 |
| Gain | — | XGBoost 的 feature importance 度量——一个特征带来的 loss reduction | 论文 Tab. 5 报告 |
| **α-ratio** | alpha ratio | 高频能量 / 低频能量 的 dB 比；Sundberg & Nordenberg 2006 定义 | 论文 RQ1 关键特征 |
| **MFCC** | Mel-Frequency Cepstral Coefficient | Mel 频率刻度上的倒谱系数——经典语音特征 | 论文 LTAS-MFCCs |
| LTAS | Long-Term Average Spectrum | 长时间平均频谱——0.1 s 子样本算 MFCC 前先聚合 | 论文 LTAS-MFCCs |
| **MFCC-ZTW** | MFCC Zero-Time Windowing | Yegnanarayana & Gowda 2013 提出的"零时间窗" MFCC——瞬时高分辨率 | 论文 [49] Kadiri 范式 |
| Δ MFCC | Delta MFCC | MFCC 的一阶时间导数——捕捉动态 | 论文 MFCC-ZTW 配套 |
| ΔΔ MFCC | Delta-Delta MFCC | MFCC 的二阶时间导数 | 论文 MFCC-ZTW 配套 |
| **CPP** | Cepstral Peak Prominence | 倒谱峰值突出度——声门闭合规律的指标 | 论文 VQ 特征 |
| **NNE** | Normalised Noise Energy | 归一化噪声能量 | 论文 VQ 特征 |
| **HNR** | Harmonics-to-Noise Ratio | 谐波-噪声比——> 越高越纯净 | 论文 VQ 特征 |
| Shimmer | — | 周期间幅度扰动——5 种计算方式 (dB/relative/apq3/5/11) | 论文 VQ 特征 |
| Jitter | — | 周期间频率扰动 | 论文 §1 提到但不用（无显著差异） |
| **Spectral roll-off / α-ratio cutoff** | — | α-ratio 用 30 个 cutoff 频率（100, 200, ..., 3000 Hz） | 论文 α 特征细节 |
| DisVoice | — | jcvasquezc/DisVoice GitHub Python package——声门/声质/喉部特征库 | 论文 Glottal 特征实现 |
| **F1-score (macro)** | — | 每个类 F1 后取平均——对不平衡类友好 | 论文主指标 |
| Balanced accuracy (BA) | — | 每个类 recall 后取平均 = macro-recall | 论文辅指标 |
| **LOO-CV** | Leave-One-Out Cross-Validation | K=N 的 K-fold——每个样本单独做 test | 论文训练协议 |
| Early stopping | — | 验证集 loss plateau 时停止训练 | 论文 XGBoost 训练 |
| Inverse filtering | — | 从语音信号中估计声门波形的算法——计算昂贵 | 论文 MFCC-ZTW + Glottal 特征都需要 |
| Source-filter separation | — | 语音产生的"源-滤波器"模型分解 | 论文 §Discussion 提到，承认 CNN/transformer 端到端模型可能内化此步骤 |
| Praat | — | 语音学常用分析软件（Boersma & Weenink） | 论文不直接用，但 [104] Laryngograph Speech Studio 是同类 |

---

## 9 · 待办与链接 (195 篇通用模板)

### 9.1 这篇论文在 195 篇 batch 中的位置

- **#1** `hinrichs2026cvt_dataset`（已完成）· 公开数据集 + DL baseline
- **#2** `sol2023cvt_xgboost`（本篇）· CVI 私有数据集 + XGBoost baseline ← **你现在在这里**
- **#3** 计划 `proutskova2012cvt_svm`（SVM baseline 起点）
- **#4** 计划 `kadiri2021mfcc_ztw`（MFCC-ZTW 范式来源）
- **#5** 计划 `stoller2016decision_tree`（decision tree 起点）

→ 三篇"前 baseline"形成"SVM → DT → XGBoost"演化链；与 Hinrichs 的"DL 公开数据集"形成"传统 ML 私有" vs "DL 公开"对照。

### 9.2 需在 `cvt_evt_literature.bib` 修订

- **行 169** DOI 应改 `10.1016/j.jvoice.2023.09.015` → `10.1016/j.jvoice.2023.09.006`
- PII S0892199723002047（与 Crossref 解析一致）

### 9.3 需在 `CVT_EVT_LITERATURE_SURVEY.md` 修订

需查 `sol2023cvt_xgboost` 出现在哪些小节（§2 必读 / §5 CVT 自动分类 / §9 公开数据集等），逐处更新：
- 真实 DOI 校正
- 报告的指标加上"机器 vs 人"对照（如 70% 模型 vs 80% 人）
- 加 "在 Hinrichs 2026 之前最强公开可见 baseline" 的定位语

### 9.4 跨论文 cross-link

- → `hinrichs2026cvt_dataset.md` 笔记 §4.2 引了这篇 (Sol [18])；本笔记 §5.2 reverse-link 回 Hinrichs
- ← Kadiri & Alku 2021 [49] MFCC-ZTW 范式；本论文 §Discussion 显式做对比但发现 negative
- ← Proutskova 2012 [48] SVM 起点；本论文 §Intro 显式做引用
- → Aaen 2019 [90] "Density" 概念来源（同一作者）—— 在 Tab. 1 物理值表里

### 9.5 你项目可执行的下一步（来自 §7 6 个探针 + §6 复现清单）

1. **跑一遍 Hinrichs 数据集 + Sol 4 特征 + XGBoost**——对 Hinrichs ResNet18 81.3% (annotated) 做 head-to-head 对比，**直接补 Sol 论文 P4 的方法论空缺**
2. **Falsetto detection 单独模块**——Sol §5.3 发现模型 56% vs 人 90%，提示这是一个**高优先级 gap**
3. **Density estimation by regression**——Sol 论文自承"应该用 regression 不用 classification"——直接对应"CVT density 是个 0-100% 连续变量"的物理事实
4. **α-ratios + pitch-independent cutoff**——Sol 论文 §Limitations 自报"α ratio cutoffs should be n × f0 instead of n × 100 Hz"——是个直接可做的改进
5. **Curbing-Overdrive interchange**——Sol 模型 O→E 23% / C→N 31% 误识——结合 Brixen 2014 onset features，看 onset 阶段能否区分
6. **Hinrichs 数据集上重做"机器 vs 人"**——用 Hinrichs 3 标注者 vs Sol XGBoost 模型，看在公开数据上 80% → ? 的差距曲线
7. **↔ 跨域方法论映射**：见 `paper/notes/_ad_hoc/fluid_fan2024.md` §B1 结论 1（**Fluid 启示**）：Sol 报告的"α-ratios 4 维单独 ≈ 全 26 维特征"现象，是 Fluid "continuous > VQ" 命题在 voice 领域**早在 2023 年就有的局部证据**——下一步在 Hinrichs 上跑 MAR-style diffusion head（Fluid §4）看是否 1B 参数能直接到 90%+ acc。
8. **↔ 早期奠基对照**：见 `paper/notes/Tier_A_core/proutskova2013phonation_detection.md` §5.4（phonation detection 鼻祖, 2013 JNMR）：**Sol 76.6% 比 Proutskova 2013 的 65% 进步了 11 个百分点**——但**数据集 + 输入表示 + 模型**全换过（4 模式 32 歌手 14k 样本 vs 1 歌手 763 wavs；手工 α-ratios/26 特征 vs IAIF 6 维；XGBoost vs SVM）—— 进步不是单点突破。详见 proutskova2013 §5.4 cross-paper Table。
9. **↔ OD vs Edge 喉镜真值**：见 `paper/notes/Tier_A_core/aaen2017overdrive_edge_belting.md`（CVT OD/Edge 学术化起点, 2017 J Voice）：**paired within-subject 20 歌手，5 维评估 4 H 全 reject**——证明 OD 和 Edge 在**声门上结构（supraglottic）**系统性渐进收紧：Edge ventricular folds 覆盖声带 52/72 vs OD 29/72，larynx height 66 vs 38。**重要启示 for Sol**: Sol 报告 OD-Edge 可能 23% 误识率——本文证明 OD-Edge 在**声门上结构上确实不同**——Sol 的误识不是"标签混淆"，而是**声学特征 F1 重合 + 缺少 LTAS 2.5-5.1 kHz 频段**导致——下一步 Sol 补 α-ratios/LTAS 频段特征预计可降误识 5-8%。详见 aaen2017 §5.4 + §6.2 #11.
10. **↔ Curbing 完整证据链**: 见 `paper/notes/Tier_A_core/thuesen2017curbing_metallic_inbetween.md`（CVT 4-mode 第 3 mode 完整 5 维实证）。**对 Sol 的启示**: C 在 3 kHz 跌落 (singer formant 缺失) 是 C 独有特征——Sol 26 维特征中含 LTAS-MFCCs **可能已抓住了 singer formant 缺失信号**——这是 Sol 76.6% 4-mode acc 的关键 feature 之一。详见 thuesen2017 §4.6 + §5.3.

### 9.6 引用与链接

- 论文 DOI: <https://doi.org/10.1016/j.jvoice.2023.09.006>
- OpenAlex: <https://openalex.org/W4388590197>
- PubMed: <https://pubmed.ncbi.nlm.nih.gov/37953088/>
- Radboud Repository: <https://hdl.handle.net/2066/305863>
- PDF 副本: `notes/_pdfs/sol2023cvt_xgboost.pdf` (742 KB, 17 pages)
- CVT 创始人 Sadolin 主页: <https://completevocalinstitute.com/>
- XGBoost 原文: Chen & Guestrin 2016 KDD '785-794'
- α-ratio 原文: Sundberg & Nordenberg 2006 J Acoust Soc Am 120:453-457
- MFCC-ZTW 原文: Yegnanarayana & Gowda 2013 Speech Commun 55:782-795

---

**笔记结束。下一篇候选：`proutskova2012cvt_svm`（C 类 古典 phonation 起点，Kadiri 与 Sol 都引它）。**
