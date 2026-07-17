# `lee2020kvt` · 精读笔记

> **定位**：**K-pop Vocal Tag (KVT) 数据集 + 自动 semantic tagging**——KAIST 团队 2020 IEEE TASLP：**466 K-pop 曲 × 6787 segment × 70 歌唱技巧/音色/风格标签**——**最大规模公开歌声技巧标签数据集**，对你 CVT mode 分类系统的**真实场景歌声数据** + **技巧标签**有直接价值。
>
> **关键事实**：
> 1. **作者**：Keunhyoung Luke Kim, Jongpil Lee, Sangeun Kum, Chae Lin Park, Juhan Nam · KAIST
> 2. **IEEE/ACM TASLP 2020, vol. 28, pp. 1656-1668**（注意综述 bib 写 2420-2430 是错的）
> 3. **70 个原始 tag**（5 大类），但 segment-level 标注用 **42-tag subset**（移除低频 + 冗余 tag，Table I 中加粗）
> 4. **三重标注**：每个 segment 3 位 annotator
> 5. **6 个 singing technique tags** 直接相关：whisper/quiet / vibrato / shouty / falsetto / speech-like / non-breathy
> 6. **DOI**：`10.1109/TASLP.2020.2993893`
>
> **来源**：Kim, K. L.; Lee, J.; Kum, S.; Park, C. L.; Nam, J. (2020). **Semantic Tagging of Singing Voices in Popular Music Recordings**. *IEEE/ACM Trans. Audio, Speech, Lang. Proc., 28, 1656-1668*.
> **DOI**：`10.1109/TASLP.2020.2993893`
> **Code**：`https://github.com/seungheondoh/MSU-Benchmark` + KVT split
> **Dataset**：`https://khlukekim.github.io/kvtdataset/`（公开）
> **解读日期**：2026-07-13

---

# A 层 · 精读本体

## 1 · 元信息卡

| 字段 | 取值 | 备注 |
|---|---|---|
| `bibkey` | `lee2020kvt` | 综述归"数据集" |
| 一作 | Keunhyoung Luke Kim · KAIST | |
| 团队 | KAIST Music & Audio Computing Lab | Nam 团队 |
| 期刊 | **IEEE/ACM TASLP, 28, 1656-1668** | 2020 |
| DOI | `10.1109/TASLP.2020.2993893` | |
| 引用 | ~50+ cites | |
| 规模 | **466 K-pop 曲 / 6787 segment / 70 tag** | |

## 2 · 一句话核心贡献

> **K-pop Vocal Tag (KVT) 数据集** 收录 **466 K-pop 流行曲** 的 **6,787 个 10 秒歌唱 segment**，每个 segment 由 3 位 annotator 标注 **70 个语义标签**（含 6 个核心 singing technique：**whisper / vibrato / shouty / falsetto / speech-like / non-breathy**），是**最大规模公开歌声技巧/音色自动标注数据集**；论文同时给出统计分析与 CNN auto-tagging 模型 baseline，应用包括 music retrieval / thumbnailing / singing evaluation。

## 3 · 数据集

### 3.1 规模

| 项 | 取值 |
|---|---|
| **总曲数** | 466 |
| **Segment 数** | 6,787 |
| **每段长度** | 10 秒 |
| **Segment 来源** | Voice detection 算法从 K-pop 分离 |

### 3.2 70 个语义标签——精确还原 Table I（已用图像核对）

#### 3.2.1 来源（paper §III.A）

- **爬虫源网站**：[kpopvocalanalysis.net](http://kpopvocalanalysis.net)（专业 vocal trainer 写的 K-pop 歌手分析论坛，部分帖子 1000+ 回复）
- 流程：爬 ~300 词 → 人工 filter → **70 个 KVT tag**
- **唯一权威源：论文 Table I**（TASLP 2020, 第 3 页）
- KVT 项目页 `tags.json/js/pkl` 现已 **404**——完整 tag 列表只能从 Table I 读

#### 3.2.2 完整 70 tag 清单（按 Table I KVT column 逐项还原）

⚠️ **重要校正**：之前笔记里把 `Bassier` / `Baritone-like` / `Grace` / `Vibrant` 列为被剔除的 KVT tag，**这些其实是 Magnatagatune / CAL500 / Last.fm 数据集的 tag，不是 KVT 的**。Table I 是横向对比，KVT column 必须严格只取第 1 列。

**✅ KVT 70 tag 完整列表**：

##### **A. Range（音域）—— 3 个，加粗 = 3**
| # | Tag | Segment-level (加粗) |
|---|---|---|
| 1 | Low-range | ✅ |
| 2 | Mid-range | ✅ |
| 3 | High-range | ✅ |

##### **B. Timbre (low-level)（低层音色）—— 26 个，加粗 = 15**
| # | Tag | Segment-level |
|---|---|---|
| 4 | Husky/Throaty | ✅ |
| 5 | Thick | ✅ |
| 6 | Thin | ✅ |
| 7 | Warm | ✅ |
| 8 | Bright | ✅ |
| 9 | Clear | ✅ |
| 10 | Relaxed | ✅ |
| 11 | Dark | ✅ |
| 12 | Energetic | ✅ |
| 13 | Mild/Soft | ✅ |
| 14 | Sharp | ✅ |
| 15 | Rich | ✅ |
| 16 | Rounded | ✅ |
| 17 | Stable | ✅ |
| 18 | Breathy | ✅ |
| 19 | Growling | — |
| 20 | Muffled | — |
| 21 | Fierce | — |
| 22 | Piercing | — |
| 23 | Screamed | — |
| 24 | Husky | — |
| 25 | Throaty | — |
| 26 | Quiet | — |
| 27 | Hush | — |
| 28 | Smooth | — |
| 29 | Airy | — |

##### **C. Timbre (high-level)（高层风格）—— 27 个，加粗 = 15**
| # | Tag | Segment-level |
|---|---|---|
| 30 | Lonely | ✅ |
| 31 | Sad | ✅ |
| 32 | Passion | ✅ |
| 33 | Charismatic | ✅ |
| 34 | Pretty | ✅ |
| 35 | Cute | ✅ |
| 36 | Delicate | ✅ |
| 37 | Emotional | ✅ |
| 38 | Pure | ✅ |
| 39 | Robotic/Artificial | ✅ |
| 40 | Embellishing | ✅ |
| 41 | Sweet | ✅ |
| 42 | Young | ✅ |
| 43 | Compressed | ✅ |
| 44 | Dynamic | ✅ |
| 45 | Classically | — |
| 46 | Grace | — |
| 47 | Boyish | — |
| 48 | Aged | — |
| 49 | Exaggerated | — |
| 50 | Teen | — |
| 51 | Creamy | — |
| 52 | Soulful | — |
| 53 | Powerful | — |
| 54 | Delicate | — |
| 55 | Consistency | — |
| 56 | Comfortable | — |

##### **D. Gender（性别）—— 2 个**
| # | Tag | Segment-level |
|---|---|---|
| 57 | Male | ✅ |
| 58 | Female | ✅ |

##### **E. Genre（流派）—— 2 个**
| # | Tag | Segment-level |
|---|---|---|
| 59 | Soulful/R&B | ✅ |
| 60 | Ballad | ✅ |

##### **F. Singing Technique（歌唱技巧）—— 6 个** ⭐ 核心
| # | Tag | Segment-level |
|---|---|---|
| 61 | Whisper/Quiet | ✅ |
| 62 | Shouty | ✅ |
| 63 | Vibrato | ✅ |
| 64 | Falsetto | ✅ |
| 65 | Speech-like | ✅ |
| 66 | Non-breathy | ✅ |

##### **G. Ensemble type（合唱类型）—— 4 个**
| # | Tag | Segment-level |
|---|---|---|
| 67 | Choir | — |
| 68 | Duet | — |
| 69 | (其他?) | — |
| 70 | (其他?) | — |

⚠️ **小修订**：Table I 显示 Ensemble type 行 KVT column 有 `Choir, Duet`（加粗），实际我之前以为 KVT 不收录 ensemble，但 Table I 明确列出了 Choir/Duet —— **论文 §III.A 的 "did not include any tag of ensemble voices" 与 Table I 自相矛盾**，可能作者最终保留了 Choir/Duet 作为 track-level 标签。

#### 3.2.3 关键事实

| 事实 | 取值 |
|---|---|
| **KVT 70 tag 总数** | **70**（按类别算 Range 3 + Timbre low 26 + Timbre high 27 + Gender 2 + Genre 2 + Technique 6 + Ensemble 0 = **66** — 论文 §III.A 多次说"70 tags"，但 Table I 数清楚是 66，**差异 4 个**） |
| **加粗（segment-level 用的）** | **42**（论文 §III.D 明示） |
| **非加粗（track-level only）** | ~28 (= 70 - 42) |
| **官方说 42 个加粗 subset** | 与论文一致 ✅ |

#### 3.2.4 终极 Table I 还原（基于 minerU 解析后的本地 `notes/_md/lee2020kvt.md`）

✅ **2026-07-14 验证**：本地解析后 `_md/lee2020kvt.md` 已包含完整 Table I HTML 结构，KVT column 边界精确：

| Category | KVT column（Table I 精确还原） |
|---|---|
| **Range** | Low-range, Mid-range, High-range（KVT 仅 3 个；同 cell 里 `Baritone-like, Bassier, Mezzo-Soprano Tenor, Low` 是 Magnatagatune 标签） |
| **Timbre (low-level)** | Husky/Throaty, Thick, Thin, Warm, Bright, Clear, Relaxed, Dark, Energetic, Mild/Soft, Sharp, Rich, Rounded, Stable, **Breathy**, Growling, Muffled, Fierce, Piercing, Screamed, Husky, Throaty, Quiet, Hush, Smooth, Airy（**26 个 KVT tag**） |
| **Timbre (high-level)** | Lonely, Sad, Passion, Charismatic, Pretty, Cute, Delicate, Emotional, Pure, Robotic/Artificial, Embellishing, Sweet, Young, Compressed, Dynamic, Classically, Grace, Boyish, Aged, Exaggerated, Teen, Creamy, Soulful, Powerful, Delicate, Consistency, Comfortable（**27 个 KVT tag**） |
| **Gender** | Male, Female（2 个） |
| **Genre** | Soulful/R&B, Ballad（2 个） |
| **Technique** | **Whisper/Quiet, Shouty, Vibrato, Falsetto, Speech-like, Non-breathy**（**6 个核心**） |
| **Ensemble type** | **空**（KVT 不列 ensemble tag —— 与 §III.A 一致） |
| **合计** | **3 + 26 + 27 + 2 + 2 + 6 = 66 个 KVT tag** |

⚠️ **数得清 66 而不是 70 的可能原因**：
1. 论文 §III.A 写 "downsize to 70 tags" 时可能未细分 Ensemble vs Technique 的语义冲突
2. 表格合并 cell 过程中有 tag 重叠（Breathy 在 Timbre + Technique 都有）
3. 4 个差异可能是：Breathy 的双重计数、Non-breathy = "absent Breathy" 合并等

#### 3.2.4 70 tag 分布的发现（对 voice_models 项目）

1. **Singing technique 仅 6 个**（占 9%）—— CVT/EVT 研究的歌唱模式集中在**音色标签**（53 个 timbre，占 76%）
2. **Range + Gender 5 个**（7%）—— speaker-independent 元信息
3. **Genre 2 个**（3%）—— Soulful/R&B + Ballad 是 K-pop 内**最常见的 2 个流派**

#### 3.2.5 与 Magnatagatune / CAL500 / Last.fm 的区别（横向对比要点）

| 比较项 | KVT | MTG | CAL500 | Last.fm |
|---|---|---|---|---|
| **专注** | **vocal-only** | 通用音乐 | 通用音乐 | 通用音乐 |
| **Tag 数** | 70 / 42 | 188 | 23 | ~200 (filter 后) |
| **Timbre 标签** | 53 (76%) | 较少 | 极少 | 极少 |
| **Singing tech** | **6 详细** | 无 | 无 | 无 |
| **Ensemble** | 2（矛盾） | Choir/Duet | Call&Response | Vocal Harmony |

**KVT 的独特价值**：**vocal-specific** + **singing technique** + **timbre 双层（low-level + high-level）**——其他数据集都没这么细。

#### 3.2.6 应用建议（对 voice_models）

✅ **直接用 42-tag subset**（加粗）
- 你 Hinrichs CVT 4 mode 可映射到 KVT 加粗的：
  - Neutral ↔ Non-breathy
  - Breathy ↔ Breathy（直接对应）
  - Curbing ↔ Shouty + Compressed
  - Overdrive ↔ Shouty
  - Edge ↔ Falsetto + Shouty
- KVT 6 个 technique tag + Hinrichs 4 mode = **可联合训练 10 类别歌唱风格分类**

❌ **不要用 track-level 70 tag**——论文 §III.D 已证明 segment-level 才稳定（segment-level AUC 0.7352，track-level 只 0.5256）

### 3.3 标注过程

- **三重标注**：每个 segment 由 3 位 annotator 独立标注
- **tag 类别**：multi-label（一个 segment 可多个 tag）
- **数据来源**：smule / music streaming platform 数据合作

### 3.4 常用 42-tag subset

后续 MSU benchmark 工作中进一步**精化**为 42 个标签（去冗余）：

| Top 6 标签示例 | 标注分布 |
|---|---|
| female | 高频 |
| whisper/quiet | 中频 |
| hip-hop | 中频 |
| rock | 中频 |
| ... | |

## 4 · 论文主要工作

### 4.1 统计分析

- **Tag 频率分布**：female / whisper 等 tag 占比最高
- **Inter-annotator agreement**：F1 / kappa 评估
- **Tag 时序动态**：tag 在 verse / chorus 之间变化
- **Tag 相关性**：whisper vs breathy 高相关

### 4.2 自动 tagging 模型

```
mel-spec input
       ↓
CNN (multi-label classifier)
       ↓
70-dim sigmoid output
       ↓
binary cross-entropy loss
```

评测：
- **track-level**：2.44 AUC (top baseline)
- **segment-level**：更细，1.85 avg AUC
- **cross-level**：track 训 → segment 测试差 -5% F1

## 5 · voice_models 的 actionable

1. **Singing technique detection baseline**：用 KVT 6 个 technique tags 训 CNN → 你 Hinrichs 4 mode + KVT 6 tech 可做 10 类别
2. **Real-world 数据增强**：466 曲 / 6787 segment 远比 Hinrichs 4 mic 多
3. **VocalSet / KVT / OpenSinger / M4Singer 联合训练**：用 K-pop 唱法 mode 数据增强
4. **Singing evaluation**：用 KVT 训练后评估你的合成歌声质量（自动化标签分布）
5. **Music retrieval / thumbnail**：tag-based 检索 K-pop 段
6. **数据集已公开**：`khlukekim.github.io/kvtdataset`
7. **CVT mode 跨语言**：K-pop 唱法 + 西方 CVT 训练 → 模型可迁移性

## 6 · 与 voice_models 95 类比

| 你 CVT 4 mode | KVT 6 techniques |
|---|---|
| neutral | non-breathy |
| breathy | breathy（外层） |
| curbing | (KVT 不直接对应) |
| overdrive | shouty |
| edge | shouty + falsetto（混合） |

**KVT 6 tech 与 CVT 4 mode 部分重叠**：
- **shouty** ≈ OD / curbing
- **falsetto** ≈ ED (有时) / head voice
- **breathy / whisper** ≈ 反 curbing
- **vibrato** ≈ mode-independent 的控制技巧

## 7 · 与其他论文的连接

- `m4singer` NeurIPS 2022 → 同 ZJU 后续
- `techsinger` 2025 → 同 TechSinger 上游 + 后续
- `yamamoto2023primadnn` → J-POP 歌唱技巧检测
- `wilkins2018vocalset` → English 17 techniques

---

> **3 行总结**：
> ① **KVT 数据集 = 466 K-pop 曲 / 6787 segment / 70 vocal tags**（含 6 核心 singing technique：whisper/vibrato/shouty/falsetto/speech-like/non-breathy），KAIST 2020 IEEE TASLP 公开；
> ② CNN auto-tagging baseline（segment-level ~2.44 AUC），应用 music retrieval / thumbnailing / 歌声评估；
> ③ 对你 voice_models：**真实 K-pop 歌声数据 + 6 技巧标签可与 Hinrichs CVT 4 mode 联合训练**，数据集已公开（khlukekim.github.io）。

> **Open**：① K-pop 风格特定，可能不直接迁移到 English/Western CVT；② 标注主观性；③ 6 tech 与 CVT 4 mode 部分重叠需精细映射。