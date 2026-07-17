# CVT/EVT × 声学 × AI 文献库

## 文件说明

| 文件 | 篇数 | 内容 |
|------|------|------|
| [`cvt_evt_literature.bib`](./cvt_evt_literature.bib) | **102** | Tier 1+A+B+C 声学：CVT/EVT、MIR/HMM/病理代表 |
| [`cvt_evt_literature_ai.bib`](./cvt_evt_literature_ai.bib) | **96** | Tier 2+A+B+C AI：SSL、SVS/SVC、纯 TTS 代表 |
| [`CVT_EVT_LITERATURE_SURVEY.md`](./CVT_EVT_LITERATURE_SURVEY.md) | **198** | 综述文档（两库合并索引） |

**合并导入 Zotero**：两个 `.bib` 文件可同时导入，无 key 冲突。

## 研究路线：声学理论 × AI 架构

```
声学理论标签                AI 表征 / 架构              下游任务
─────────────────────────────────────────────────────────────
CVT 4-mode          →    手工特征 + XGBoost      →   分类 (Sol/Hinrichs)
                    →    HuBERT/MERT 早期层      →   分类 (voice2mode)
                    →    ResNet/CNN mel-spec     →   分类 (Hinrichs baseline)

phonation/register  →    SSL embedding + SVM     →   迁移到 CVT
                    →    Residual Attention CNN  →   phonation 4-class

source-filter 物理  →    DDSP / GOLF / SiFi      →   可解释合成
                    →    条件 glottal pulse      →   mode 可控生成

技巧/风格标签       →    GST / Flow Matching     →   TechSinger
                    →    VAE 解耦 singer×tech    →   SVC (Luo 2020)
                    →    Retrieval + HuBERT      →   RVC/So-VITS
```

## 推荐阅读路径（AI 结合探索）

1. **表征层**：`hsu2021hubert` → `voice2mode2026` → `mert2023` → `wu2023clap`
2. **物理先验层**：`engel2020ddsp` → `colon2023ddsp_review` → `golf2023` → `zhang2022visinger2`
3. **生成层**：`liu2022diffsinger` → `lipman2023flowmatching` → `techsinger2025`
4. **转换层**：`liu2021softvc` → `sovits_svc2023` → `wei2023rmvpe` → `liu2024seedvc`
5. **全景索引**：`pan2025synthetic_singers` → `zhang2024gtsinger` → `techsinger2025` / `zhang2024tcsinger`
6. **你的实验**：Hinrichs 数据 + HuBERT/MERT 特征 → 条件 DDSP/Flow 解码器

## 更新日志

- **2026-07-09 v6**：EVT 补遗 +3 篇（yanagisawa1989 / barone2019 / grillo2021）→ 核心库 **102** 篇，合计 **198** 篇
- **2026-07-07 v5**：Tier C 代表 +16 篇 → 合计 **195 篇**（MIR/纯TTS/早期HMM-SVS/病理嗓音各4篇+探索索引）
- **2026-07-07 v4**：Tier B 补遗 +31 篇 → 合计 **179 篇**（大模型音频/扩散VC/评测/NANSY/扩展数据）
- **2026-07-07 v3**：Tier A 补遗 +23 篇 → 合计 **148 篇**
- **2026-07-07 v2**：AI 扩展 +60 篇 → 合计 **125 篇**
