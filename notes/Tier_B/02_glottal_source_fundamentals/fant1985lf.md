# `fant1985lf` · 精读笔记

> **定位**：**语音合成与声门源建模的"4 参数模型圣经"**——LF model（Liljencrants-Fant model）是语音合成、TTS、声码器、声门源分析**最广泛使用的参数化模型**，**748 cites (2026)**。对你 voice_models 项目是**声门脉冲参数化的物理参考**——你 45 维手工特征中的**任何涉及声门波形的统计量**都有 LF model 的影子。
>
> **关键事实**：
> 1. **作者三巨头**：Gunnar Fant（KTH 声学之父）+ Johan Liljencrants + Q. Lin
> 2. **STL-QPSR**：Speech Transmission Lab Quarterly Progress and Status Report（KTH 经典内部报告）
> 3. **4 参数**：F0, amplitude E_e, opening phase sinusoid constant, closing exponential constant
> 4. **748 cites (2026)** → 语音合成领域基础参考
> 5. **应用**：TTS vocoder / PSOLA / 声码器 / 声门源分析
> 6. **发布于 French-Swedish Symposium, Grenoble, 1985**
>
> **来源**：Fant, G.; Liljencrants, J.; Lin, Q. (1985). **A four-parameter model of glottal flow**. *STL-QPSR (Speech Transmission Laboratory - Quarterly Progress and Status Report)*, 26(4), 1-13. (KTH, Stockholm)
> **DOI**：无（1985 paper）→ 也常被引为 French-Swedish Symposium, Grenoble, 1985
> **引用**：748 cites (2026)
> **Code**：`v_glotlf` in VOICEBOX (Imperial College)
> **解读日期**：2026-07-13

---

# A 层 · 精读本体

## 1 · 元信息卡

| 字段 | 取值 | 备注 |
|---|---|---|
| `bibkey` | `fant1985lf` | 综述归"声学经典" |
| 一作 | **Gunnar Fant** · KTH Stockholm | 声学之父（已故） |
| 共同一作 | Johan Liljencrants + Q. Lin | |
| 期刊 | **STL-QPSR 26(4), 1-13** | KTH 内部报告系列 |
| 年 | 1985 (French-Swedish Symposium, Grenoble) | |
| 引用 | **748 cites** | 语音合成必备参考 |
| 模型名 | **LF (Liljencrants-Fant) model** | |
| 参数数 | **4** 参数 | 极简 |

## 2 · 一句话核心贡献

> 提出 **LF (Liljencrants-Fant) 4 参数声门流波形模型**：用 1 个 sinusoidal opening phase + 1 个 exponential closing phase + 1 个 amplitude + 1 个 frequency 共 4 参数表达**一个基音周期的声门流波形**，**748 cites**，是 TTS 合成与声门源分析**最广泛使用**的参数化模型，**VOICEBOX 提供 v_glotlf 函数实现**。

## 3 · 模型

### 3.1 模型参数

| 参数 | 意义 |
|---|---|
| **F0** | 基频 |
| **E_e** | 流量导数峰值（amplitude scaling） |
| **t_e** | 峰值时刻 / 周期归一化（return phase boundary） |
| **t_p / t_e ratio** | peak flow 位置 |
| **alpha** | opening phase 指数增长常数 |

### 3.2 声门流导数波形（glottal flow derivative）

$$U_g'(t) = \begin{cases} 
E_e \cdot \exp(\alpha t) \cdot \sin(\omega t) & \text{opening phase} \\
-E_e \cdot \exp(-\beta (t - t_e)) & \text{closing phase (exponential return)}
\end{cases}$$

- **Opening phase**：sinusoidal + exponential growth
- **Closing phase**：exponential decay
- **Discontinuity at t_e**：模拟声门突然闭合

### 3.3 4 个标准参数

实践中常用 4 个参数表达：
1. **F0**（Hz）
2. **E_e**（amplitude）
3. **t_p/T0**（peak position / period）
4. **t_e/T0**（closure instant / period）

或 4 个不同组合：
1. **OQ (Open Quotient)** 
2. **NAQ (Normalized AQ)** 
3. **RQ (Return Phase Quotient)**
4. **SQ (Speed Quotient)**

### 3.4 应用领域

- **TTS 合成**：Klatt 合成器 → LF excitation 输入
- **Vocoder**：低比特率 LPC → LF excitation
- **Speech analysis**：LF parameters 反演 → 声门源特征
- **Source-tract interaction**：研究超音压耦合
- **Singing voice synthesis**：Lyra / NNSVS / XiaoiceSing

### 3.5 与 KLGLOTT88 / Rosenberg 模型对比

| 模型 | 复杂度 | 用途 |
|---|---|---|
| **LF (Fant 1985)** | 4 参数，**最广泛用** | TTS / 分析 |
| **KLGLOTT88 (Klatt 1988)** | 多项式，开闭不同 | 合成细节多 |
| **Rosenberg (1971)** | 简单 | 早期 |
| **Polynomial (Kaburagi 2003)** | 高阶多项式 | 高精度 |

## 4 · 关键结果

- **LF model 极简**：4 参数足够描述物理观察
- **Perceptual evaluation**：LF 合成的听感接近自然语音 → 用于 TTS
- **与 PSIAIF 配合**：先 IAIF → 拟合 LF → 4 参数化
- **逐渐被深度学习替代**：现代 SVS/TTS 用 neural vocoder → 但 LF 仍是 analysis 工具

## 5 · voice_models 的 actionable

1. **LF 参数提取**：用 `v_glotlf` VOICEBOX 实现 + 你的 GIF 输出 → 4 参数
2. **Hinrichs 数据分析**：对 4 mic × 4 singer × 4 mode 提 LF 参数 → 看 mode 区分度
3. **合成对照**：用 LF 合成 vs neural vocoder → 评 CVT-aware 合成质量
4. **不要直接用 LF 合成现代 SVS**：用 NNSVS 即可
5. **OQ/SQ + 4 LF 参数**：合起来 8 维声门源参数集
6. **不变性**：LF 参数化对 mic 距离/噪声相对鲁棒

## 6 · 与其他论文的连接

- **`alku1992iaif`** → IAIF 输出后用 LF 拟合
- **`alku2011gif_review`** → LF 是 GIF 综述的核心参数化方法之一
- **`kreiman2012voice_quality`** → OQ/CQ 与 source shape
- **`kreiman2015intraspeaker`** → 声门参数与人内差异
- **`morise2016world`** → WORLD 用 LF 风格参数化

---

> **3 行总结**：
> ① **LF (1985) = 4 参数声门流模型**（F0 + E_e + t_e + alpha），用 sinusoidal opening + exponential closing 描述每个基音周期；
> ② **748 cites**，**语音合成与声门源分析**最广泛使用，VOICEBOX 有 `v_glotlf` 实现；
> ③ 对你 voice_models：**Hinrichs 数据上提 LF 4 参数** → 与 NAQ/OQ 等合用，作为 CVT mode 分类的声门源物理学基线（不必直接用于合成）。

> **Open**：① 1985 paper 已被现代 neural vocoder（NNSVS/XiaoiceSing/DiffSinger）超越，但仍是 analysis 工具；② LF 参数化对 pressed voice 拟合差。