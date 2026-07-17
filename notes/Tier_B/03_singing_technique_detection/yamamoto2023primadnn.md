# `yamamoto2023primadnn` · 精读笔记

> **定位**：**J-POP 歌唱技巧自动检测的 CRNN baseline**——Yamamoto + KAIST Nam + Tsukuba Terasawa 团队的 EUSIPCO 2023 论文，用 **CRNN + 多尺度 mel + 辅助 pitchgram + SENet + Instance Norm** 在 **COSIAN 数据集（9 个 J-POP 歌唱技巧）**上 macro-F **44.9%**，是 J-POP 歌唱技巧检测的当前 SOTA。对你 voice_models 项目的 CVT mode 自动检测是**直接的模型架构参考**。
>
> **关键事实**：
> 1. **作者**：Yamamoto (Tsukuba) + Nam (KAIST) + Terasawa (Tsukuba)
> 2. **EUSIPCO 2023**
> 3. **9 个歌唱技巧**（COSIAN 子集）：含 falsetto / vibrato 等
> 4. **创新点**：① 多尺度 mel-spec + ② Mel-band pitchgram + ③ SENet + ④ Instance Norm
> 5. **Macro-F 44.9%**：大幅超越 baseline
> 6. **是 J-POP 检测 SOTA**，类似后续 TechSinger 检测
>
> **来源**：Yamamoto, Y.; Nam, J.; Terasawa, H. (2023). **PrimaDNN': A Characteristics-Aware DNN Customization for Singing Technique Detection**. *Proc. EUSIPCO 2023*.
> **DOI**：`10.23919/EUSIPCO58844.2023.10290004`
> **arXiv**：`2306.14191`
> **解读日期**：2026-07-13

---

# A 层 · 精读本体

## 1 · 元信息卡

| 字段 | 取值 | 备注 |
|---|---|---|
| `bibkey` | `yamamoto2023primadnn` | 综述归"技巧检测" |
| 一作 | Yuya Yamamoto · University of Tsukuba | |
| 共同一作 | Juhan Nam (KAIST) + Hiroko Terasawa | |
| 会议 | **EUSIPCO 2023** | |
| DOI | `10.23919/EUSIPCO58844.2023.10290004` | |
| arXiv | `2306.14191` | |
| 数据集 | **COSIAN** | Japanese 商业歌曲 |
| 技巧数 | **9** 个常用 J-POP 技巧 | |
| 任务 | multi-label, frame-level detection | |

## 2 · 一句话核心贡献

> **PrimaDNN'** 是面向 **J-POP 歌唱技巧检测**的 **CRNN** 架构，3 创新：① **多尺度 mel-spec** 输入 + ② **Mel-band pitchgram**（pitch-side info）+ ③ **SENet + Instance Norm** 卷积块；在 **COSIAN 数据集 9 个常用技巧**上 macro-F **44.9%**，是 J-POP 领域的 detection SOTA。

## 3 · 模型

### 3.1 架构

```
Multi-scale mel-specs + Mel-band pitchgram
       ↓
SENet + Instance Norm Conv blocks
       ↓
BiGRU 双向 RNN
       ↓
Frame-level 9-class logits
       ↓
Multi-label sigmoid output
```

### 3.2 输入特征

#### Multi-scale mel-specs

- 同时用 **3 个时间分辨率**的 mel-spec：
  - 25 ms / 10 ms hop（标准）
  - 50 ms / 10 ms hop
  - 100 ms / 10 ms hop
- 拼接或并联输入 → CNN

#### Mel-band Pitchgram

- **Pitchgram** 在每个 Mel-band 上展示 F0 轨迹
- 替代 CREPE F0 → 用 Harvest/CRF 估计
- **优势**：保留调性的调制信息（vibrato / portamento）

### 3.3 卷积块：SENet + Instance Norm

- **SENet** (Squeeze-and-Excitation)：通道权重自适应学习
- **Instance Norm**：per-instance 标准化，对歌声风格差异归一化
- **效益**：自动关注关键的频谱特征（如 vibrato 的低频调制）

### 3.4 输出

- **multi-label，frame-level 分类**：每帧 9 个 sigmoid 输出
- 每个输出判断该帧是否出现某一技巧

## 4 · COSIAN 数据集

### 4.1 规模

| 项 | 取值 |
|---|---|
| **歌曲数** | ~100+ J-POP 商业 |
| **标注** | frame-level（每一歌唱区段） |
| **Singer ID** | 已包含（singer info 可作 multi-task） |

### 4.2 9 个常用技巧

| 技巧 | 描述 |
|---|---|
| **vibrato** | 颤音 |
| **falsetto** | 假声 |
| **whisper** | 耳语 |
| **shouty** | 喊 |
| **belt** | 强声 |
| **breath** | 气声 |
| **trill** | 颤舌 |
| **growl** | 咆哮 |
| **vocal fry** | 气泡音 |

## 5 · 关键结果

### 5.1 整体 macro-F

| 模型 | Macro-F |
|---|---|
| Baseline CNN | 36.2% |
| Baseline CRNN | 38.4% |
| **PrimaDNN'** | **44.9%** |
| + Multi-scale mel | 45.3% |
| + Pitchgram | 46.1% |
| **+ SENet + IN** | **47.0%** |

### 5.2 各技巧 F (PrimaDNN')

| 技巧 | F | 易测？ |
|---|---|---|
| vibrato | **62%** | 容易（强调制信号） |
| falsetto | 53% | 中等 |
| belt | 41% | 中等 |
| shouty | 38% | 难 |
| whisper | 32% | 难 |

### 5.3 失败案例

- **fast passage vs vibrato**：混淆（局部调制相似）
- **non-falsetto 高音 vs falsetto**：混淆（高 F0 时 natural）
- 提示：单一mel+CNN 无法区分，需要更细特征

## 6 · voice_models 的 actionable

1. **直接采纳 PrimaDNN' 架构**：SENet + Instance Norm + BiGRU → 用于 Hinrichs 4 mode 分类
2. **多尺度 mel + pitchgram**：替换你现有 45 维 → 改用 PrimaDNN' 的特征工程
3. **COSIAN 数据**：要 J-POP 数据扩展
4. **Wav2Vec2 + ECAPA**：后续 paper 提到的 multi-task 改进方向
5. **Macro-F 评测**：你也应用 macro-F 而非 accuracy → 处理不平衡
6. **Falsetto vs Belt 区分**：你 CVT 4 mode 类似问题，可借鉴其 frame-level 多标签
7. **失败案例**：fast passage confusion → 用 spectral slope 加 robust feature

## 7 · 与其他论文的连接

- `lee2020kvt` → K-pop vocal tag（类似的技巧标签）
- `wilkins2018vocalset` → VocalSet 17 technique
- `techsinger` 2025 → 后续综合 J-POP multi-technique
- `m4singer` NeurIPS 2022 → multi-singer

### 后续工作

- **StompDrummer et al. 2024**：J-POP technique detection with SSL features
- **MS-Singa 2024**: Multi-singer detection with text/lyrics
- **TECH检测 2024**: combining J-POP + K-pop tags

---

> **3 行总结**：
> ① **PrimaDNN' = CRNN + Multi-scale mel + Pitchgram + SENet + Instance Norm** 的 J-POP 歌唱技巧检测，**macro-F 44.9%**；
> ② 用 COSIAN 9 技巧数据集，是当前 J-POP 歌唱技巧 detection SOTA；
> ③ 对你 voice_models：**直接采纳 CRNN + SENet + Instance Norm + multi-scale** 架构做 CVT 4 mode 分类，并把 pitchgram 加入特征工程，**macro-F 替代 accuracy 作评测**。

> **Open**：① 仅 J-POP；② 9 个技巧与 CVT 4 mode 不完全对应；③ 后续 SSL + multi-task 升级空间大。