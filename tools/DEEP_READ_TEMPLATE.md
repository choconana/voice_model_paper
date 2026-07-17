# Deep-Read 16 节精读笔记模板

> **来源**：`d:/projects/codes/voice_models/.codex/skills/deep-read-academic-paper/SKILL.md`
> **适配对象**：voice_models 项目所有论文笔记
> **本模板由 deep-read-academic-paper 16 节结构 + 现有 Tier A 9 节内容合并而成**

---

## 模板正文结构（必须 16 节齐全，缺一不可）

每篇笔记必须按以下顺序撰写，每节都必须有实质内容（不能空着或只有一句话）：

```
# 论文中文题目（English Title）
> 定位: 一句话说明这篇论文在你 voice_models 项目中的角色
> Bibkey, Tier, 状态（NOTE COMPLETE / PDF unavailable / abstract-only）
> 解读日期

---

## 0 · 为什么精读这篇 (motivation)
[3-5 行，说明为什么 voice_models 项目要读这篇，与项目哪一节对接]

---

## 1 · 一句话判断
[一句话给出论文 idea + result + biggest caveat，对应 rubric verdict]

---

## 2 · 论文信息 (bibliographic verification)
[Markdown 表格，10+ 字段]
- Authors（含单位）
- Affiliation
- Title（英文原文）
- Venue / Status / Year
- arXiv ID + version + date
- DOI
- OpenAlex W-ID + 引用数
- PDF 源 + 文件大小
- Code URL
- License

---

## 3 · 摘要全文翻译（**用户最关键需求**）
### 3.1 原文摘要
[逐字摘抄 paper abstract，附页码/section 锚点]
### 3.2 全文翻译（中文）
[逐字翻译，保留所有数字、modal verb、hedging、causal strength]
### 3.3 用大白话说
[3-5 句通俗解释：问题、做了什么、发现了什么、为什么重要、最大 caveat]

---

## 4 · 论文正文结构概览（**用户最关键需求**）
[按 paper 实际章节顺序，每节说明 purpose + 关键产出 + 与全文 argument 关系]

| 章节 | 标题 | 目的 | 关键产出 |
|---|---|---|---|
| §1 | Introduction | 动机 + 3 大贡献 | 3 contribution bullets |
| §2 | ... | ... | ... |
| ... | ... | ... | ... |

**Argument flow**: [3-5 句说明全文论证链]

---

## 5 · 零基础背景课（**用户最关键需求**）
按 SKILL 的 6 步 background ladder 写：
1. 日常生活类比
2. 精确领域定义
3. 为什么这个领域关心这个问题
4. 之前方法做了什么
5. 还有哪些没解决
6. 本文从哪里进入

---

## 6 · 论文逻辑地图与贡献拆解
**Logic chain**: problem -> gap -> proposed idea -> mechanism -> evidence -> conclusion
**Claimed contributions** (作者自报) vs **Supported contributions** (实际证据支持)

| 贡献 | 作者声称 | 实际支持 | 证据强度 |
|---|---|---|---|

---

## 7 · 名词术语清单（**用户最关键需求**）
| 英文术语 | 中文翻译 | 通俗定义 | 本文作用 | 易混淆 |
|---|---|---|---|---|
| 至少 15 行 | | | | |

---

## 8 · 方法精读（**用户最关键需求**：equation card）
### 8.1 Pipeline 总览（ASCII 框图）
### 8.2 关键公式逐条拆解（每个 focal equation 9 步）

每个公式必须包含：
1. **Purpose** — 这个量回答什么问题
2. **Origin** — 来源（定义/推导/前作引用/设计选择）
3. **Formula** — 公式 + 锚点（Eq. X / §X.Y）
4. **Symbol table** — 符号表（变量 / 类型 / 单位 / 范围）
5. **Term-by-term** — 逐项解读
6. **Worked example** — 代入小数值
7. **Interpretation** — 高/低/0/极值含义
8. **Why this choice** — 为什么选这个
9. **Limitations** — 假设、不稳定性、边界

### 8.3 算法伪代码 / 训练流程
### 8.4 训练细节（hyperparameter、数据集、batch size、optimizer、GPU 时间）

---

## 9 · 实验逐项详解（**用户最关键需求**：experiment card）
每个 experiment 必须包含：
| 字段 | 内容 |
|---|---|
| Question | 假设/不确定性 |
| Inputs | 数据/被试/样本 |
| Changed variable | 改变什么 |
| Controls | 固定什么 |
| Baselines | 对比什么 + 为什么 |
| Split / Protocol | 分割/协议 |
| Metric | 定义 + 为什么合适 |
| Result | 数字 + 通俗含义 |
| Done well | 强化推断的设计 |
| Weakness | 混淆/泄漏/偏差 |
| Improvement | 改进方案 |

---

## 10 · 数据集与开放资源卡（**用户最关键需求**）
- Name / Creator / Purpose
- DOI / canonical URL
- 单位（一帧/一段/一首歌）
- 样本量、类别均衡
- 收集设备/流程/预处理
- 标注说明、标注者、协议、agreement
- 官方 splits + leakage 风险
- 格式 + 大小 + 工具
- Public/Request-only + 验证
- License + 商业使用限制
- Consent / privacy / ethics
- 维护 + 已知 bias + 不适用场景

---

## 11 · 主张—证据矩阵（**用户最关键需求**：claim-evidence audit）
| Claim | Evidence anchor | Evidence type | Directness | Alternatives | Boundary | Resolution |
|---|---|---|---|---|---|---|

至少 5 行，覆盖 abstract + conclusion 的主要声明

---

## 12 · 局限、反例与改进方案
按 SKILL rubric 区分：
- **Fatal validity threat**（致命威胁）
- **Important limitation**（重要限制）
- **Reproducibility gap**（复现缺口）
- **Minor reporting weakness**（小问题）
- **Future opportunity**（未来机会）

每个 issue 必须配：`issue -> consequence -> evidence anchor -> proposed fix -> expected information gained`

---

## 13 · 复现路线（**用户最关键需求**）
- Dependencies（代码、数据、模型、环境、硬件）
- Ordered steps
- Risks
- Rough resource cost（GPU hours / data size / wall time）
- Exact reproduction vs conceptual reimplementation 区别

---

## 14 · 与 voice_models 项目对接
[10-20 行，说明具体怎么用，用在哪，约束是什么]

---

## 15 · 带走的知识与待追问问题
### 15.1 带走的知识（3-5 条）
### 15.2 待追问问题（3-5 个，作者问答 / journal club prompts）
### 15.3 未来工作（3-5 条）

---

## 16 · 红黄绿旗 + 评级
### 16.1 红旗（必读警告）
### 16.2 黄旗（重要 caveat）
### 16.3 绿旗（强项）
### 16.4 总体评级（strongly supported / supported with important caveats / suggestive / insufficiently supported / cannot assess）

---

# 写作约束
1. **每篇不少于 600 行**（旧模板 200-400 行 → 新模板至少 600 行）
2. **用中文写**（论文专有英文术语保留）
3. **必须引用页码/section/equation/table/figure 锚点**（如 "§4.2", "Table 1", "Eq. 3"）
4. **Reported vs Derived vs Unverified 三态标注**：
   - **【Reported】** 论文明确说
   - **【Derived】** 从论文信息推算
   - **【Unverified】** 可信但未确认
5. **绝不编造数据**：原文没有就标注「原文未给」
6. **零基础可读**：从第 5 节开始，任何外行能跟上
7. **翻译完整**：摘要逐字翻译 + 用大白话说 + body 翻译（≤8 页短文）或逐节细致总结

---

# Agent 执行流程
1. 读取 PDF（用 Read 工具，max 1000 行/page 30）
2. 若有解析后 MD，优先读 MD（`notes/_md/<key>.md`）
3. 若无 PDF，访问 CrossRef / OpenAlex 查元数据，标注「⚠️ PDF unavailable」
4. 按 16 节写笔记，落盘到 `notes/Tier_A_core/<key>.md`
5. 自检：必须 16 节齐全 + 600 行 + 中文撰写
6. 返回报告
