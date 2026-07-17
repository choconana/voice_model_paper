# `sharma2021nhss` · 精读笔记

> **定位**：**首款 speech-singing 平行数据集（NUS-HLT Speak-Sing）**——10 位歌手（5男5女）× 10 英文流行歌曲 = 100 首，同时录制**歌唱**和**朗读**版本，提供**4.8-7h** 音频 + utterance/word 级标注。对你 voice_models 项目的 speech-to-singing / singing-to-speech 转换研究是**唯一公开平行数据集**——尤其对 CVT 模式的 speech/singing 切换研究有价值。
>
> **关键事实**：
> 1. **作者**：Bidisha Sharma + NUS HLT (Haizhou Li 团队)
> 2. **Speech Communication, 133, 9-22 (2021)**
> 3. **100 曲 / 10 歌手 / 7h**（综述 bib 里说 4.8h → 实际是 7h）
> 4. **每首歌两版**：专业歌声 + 自然朗读
> 5. **首个公开 speech-singing parallel 数据集**
> 6. **DOI**：`10.1016/j.specom.2021.07.002` (综述笔误为 .001 ，实际为 .07.002)
>
> **来源**：Sharma, B.; Gao, X.; Vijayan, K.; Tian, X.; Li, H. (2021). **NHSS: A Speech and Singing Parallel Database**. *Speech Communication, 133, 9-22*.
> **DOI**：`10.1016/j.specom.2021.07.002`
> **arXiv**：`2012.00337`
> **项目页**：`https://hltnus.github.io/NHSSDatabase/`
> **数据集获取**：邮件申请（research license）
> **Code**：公开 benchmark（speech-singing alignment / 谱映射）
> **解读日期**：2026-07-13

---

# A 层 · 精读本体

## 1 · 元信息卡

| 字段 | 取值 | 备注 |
|---|---|---|
| `bibkey` | `sharma2021nhss` | 综述归"数据集" |
| 一作 | Bidisha Sharma · NUS HLT | |
| 团队 | NUS-HLT (Haizhou Li group) | |
| 期刊 | **Speech Communication, 133, 9-22** | 2021 |
| DOI | `10.1016/j.specom.2021.07.002` | |
| arXiv | `2012.00337` | |
| 引用 | ~50 cites | 较新数据集 |
| 规模 | **100 曲 / 10 歌手 / 7h** | 综述笔误 4.8h |
| 语言 | 英文流行 | |

## 2 · 一句话核心贡献

> **NUS-HLT Speak-Sing (NHSS)** 数据库收录 **10 位职业歌手（5M+5F）演唱 100 首英文流行歌曲的歌唱 + 朗读版本**（共 7h），含 manual utterance 与 word-level 标注，是**首个公开 speech-singing 平行数据集**，为 speech-to-singing conversion / singing-to-speech / 比较学 (acoustic attributes) / 协同合成四大任务提供 benchmark。

## 3 · 数据集详情

### 3.1 歌手

| 类型 | 人数 |
|---|---|
| Male | 5 |
| Female | 5 |

### 3.2 数据规模

| 项 | 取值 |
|---|---|
| 总歌手 | 10 |
| 总曲数 | 100 |
| 每歌手曲数 | 10 |
| 录制版本 | **sing + speak**（每首 2 版本） |
| 总时长 | **7 hours** |

### 3.3 标注

- **utterance-level**：每句时间戳 + 文本
- **word-level**：单词时间戳 + 文本
- **说话边界**（silence / breath 等）
- **歌词对齐**：singing 与 spoken 歌词对齐
- **声学标注**：F0, ABP（?），MCEP（mel-cepstrum）

### 3.4 录音设置

- studio-quality 麦克风（condenser）
- 24 kHz / 16 bit
- 安静环境
- 自然朗读（"in their natural reading manner"）
- 专业演唱（sing to original key）

## 4 · Benchmark 任务与结果

### 4.1 4 大应用

| 任务 | 描述 |
|---|---|
| **Acoustic Comparison** | speech vs singing 声学属性对比 |
| **Cooperative Synthesis** | speech + singing 联合合成 |
| **Singing Voice Conversion** | 跨 singer 转换 |
| **Speech-to-Singing Conversion** | **核心应用**：speech → singing |

### 4.2 Speech-to-Singing 关键发现

- Speech-to-singing alignment 必须考虑 **F0 / duration / energy**
- Spectral mapping 使用 WORLD vocoder
- 实测任务：speaker-conversion 保留身份 + 改变 prosody

### 4.3 Acoustic Difference

| 属性 | Speech | Singing | 差异 |
|---|---|---|---|
| **F0 range** | 100-250 Hz | 100-500+ Hz | singing 极差大 |
| **F0 contour** | 平滑 | 跳进跳出 | singing 不连续 |
| **Duration** | 短 (5-15 ms) | 长 (50-500 ms) | singing 长 |
| **Vibrato** | 无 | 强 | singing 特点 |
| **Breath** | 多 | 少 | singing 紧密 |
| **Vowel prolongation** | 短 | 长 | singing 延音 |

## 5 · voice_models 的 actionable

1. **Speech-to-Singing 任务**：用 NHSS 训练 S2S baseline（与 Hinrichs 串联）
2. **CVT mode 跨 singer 转换**：用 NHSS 跨 singer 数据 + Hinrichs mode label
3. **Acoustic property 对比**：用 NHSS speech vs singing 测你 45 维差异
4. **多任务学习**：用 NHSS (speech/singing pair) + Hinrichs (4 mode) 多任务联合训练
5. **数据扩展**：从 4 mic × 4 singer × 4 mode 扩展到 NHSS 10 singer × 100 曲
6. **Mode-aware S2S**：把 CVT mode 信息融入 S2S 转换
7. **数据集获取**：邮件申请 NUS HLT 团队

## 6 · 与其他论文的连接

- `lee2020kvt` → K-pop 跨 singer 多标签数据集
- `liu2022popcs` → 中文 SVS 数据集
- `huang2021opensinger` → 中文大规模 multi-singer

---

> **3 行总结**：
> ① **NHSS = 100 曲 / 10 歌手 / 7h 双语 + speech-singing 平行数据集**，NUS-HLT 2021 Speech Communication，需邮件申请 research license；
> ② 首个公开 speech-singing parallel 数据集，支持 **speech-to-singing conversion / acoustic comparison / cooperative synthesis** 等任务；
> ③ 对你 voice_models：**speech-to-singing CVT-aware 转换**的必备数据集，结合 Hinrichs 4 mode 可训练 mode-aware S2S 模型。

> **Open**：① 仅英文；② 数据需申请；③ 100 曲对现代 S2S 可能不够（参考后续 NUS 团队扩展）。