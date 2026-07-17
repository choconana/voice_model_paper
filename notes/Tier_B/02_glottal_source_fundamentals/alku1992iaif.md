# `alku1992iaif` · 精读笔记

> **定位**：**Glottal Inverse Filtering 领域的算法里程碑**——PSIAIF（Pitch-Synchronous Iterative Adaptive Inverse Filtering）是 GIF 领域**使用最广泛的算法之一**（原始 IAIF 1991 + Pitch-sync 增强 1992），**419 cites (2026)**。对你 voice_models 项目是**声门源估计的算法工具**——你 45 维特征若要计算 NAQ/OQ/CQ 等声门源参数，必须先经过 GIF 这一步。
>
> **关键事实**：
> 1. **PSIAIF = IAIF + pitch-synchronous refinement**
> 2. **两步法**：先用 async IAIF 确定帧边界 → 再用 sync IAIF 精细化分析
> 3. **419 cites** → GIF 算法的经典参考实现
> 4. **失败案例**：F1 低的元音 + pressed phonation 失败
> 5. **Aalto University (前 Helsinki University of Technology)** 团队延续工作
>
> **来源**：Alku, P. (1992). **Glottal wave analysis with Pitch Synchronous Iterative Adaptive Inverse Filtering**. *Speech Communication, 11(2-3), 109-118*.
> **DOI**：`10.1016/0167-6393(92)90005-R`
> **引用**：419 cites (2026)
> **Code**：Aalto TKK Aparat → 后续 `Airas 2008` 工具
> **解读日期**：2026-07-13

---

# A 层 · 精读本体

## 1 · 元信息卡

| 字段 | 取值 | 备注 |
|---|---|---|
| `bibkey` | `alku1992iaif` | 综述归"声学算法经典" |
| 一作 / 单位 | Paavo Alku · Helsinki University of Technology (现 Aalto) | Finland |
| 期刊 | Speech Communication, 11(2-3), 109-118 | 1992 |
| DOI | `10.1016/0167-6393(92)90005-R` | |
| 引用 | **419 cites (2026)** | **GIF 算法经典参考** |
| 前身 | Eurospeech 1991 (alku91) | |
| 算法名 | **PSIAIF** = IAIF + Pitch-Synchronous | |
| 方法 | **两步 IAIF**：async → find frames → sync IAIF | |

## 2 · 一句话核心贡献

> 提出 **PSIAIF (Pitch-Synchronous IAIF)** 算法：先用 IAIF（Iterative Adaptive Inverse Filtering）对语音信号做**异步**分析，确定**每个声门开帧的位置和长度**；再以这些帧的**单基音周期为单位**对原始信号做**同步 IAIF**精细化分析，得到每个周期的高精度声门脉冲波形。在 synthetic 和 natural 元音上**比传统 IAIF 更准**，**对 F1 低的 pressed 元音仍失效**。是**后续 GIF 研究的算法基石**。

## 3 · 算法

### 3.1 源-声道模型

s(t) = U_g(t) * V(t) * L(t)

- U_g(t): glottal source 声门脉冲
- V(t): vocal tract 声道
- L(t): lip radiation 唇辐射

### 3.2 IAIF 第一轮（异步）

**Step 1**: 用 low-order (typically 2nd-order) all-pole filter 估计**平均**声门贡献 → G_avg_est
**Step 2**: 从信号中减去 G_avg_est → 得到声门贡献消除后的信号
**Step 3**: 对减后信号做 high-order LPC → 估计 V(t) 声道
**Step 4**: 用 1/(V*L) 逆滤波 → 得到 U_g(t)
（**iterative**：重复 step 1-4 直到收敛）

### 3.3 PSIAIF 第二轮（同步）

**Step A**: 用异步 IAIF 估计整个 U_g(t)（span 多个基音周期）
**Step B**: 找每个基音周期的 glottal opening instants (GOI)（局部最大处）
**Step C**: 在每个 GOI 区间做 IAIF（基音同步）
**Step D**: 拼接 → 最终精确的 U_g(t)

### 3.4 流程图

```
speech → [async IAIF] → U_g_est → [GOI detection] → frame positions
                                              ↓
speech → [sync IAIF per frame] → final U_g(per pitch period)
```

### 3.5 与传统 closed-phase CPIF 区别

| 算法 | 步骤 | 优 |
|---|---|---|
| **CPIF (Rothenberg 1973)** | 假设 closed phase 内无声门激励 → 直接 LPC | 简单 |
| **IAIF (Alku 1991)** | 迭代低阶 → 高阶 → 双除 | 鲁棒 |
| **PSIAIF (Alku 1992)** | IAIF + 基音同步 | **更精细** |

### 3.6 评测

- **Synthetic vowels**: LF model 合成 → 已知 U_g(t) → 误差评估
- **Natural sustained vowels**: 真人录音 → 与手动 fine-tune 对比
- **F1/F2 不同的元音**：/[a], [i], [u]/
- **Phonation types**：modal / breathy / pressed

## 4 · 关键结果

- **PSIAIF 显著优于异步 IAIF**：单基音周期精度提升
- **Modal phonation 上准确**：波形与 LF model 拟合
- **Breathy phonation**：UA 估计仍可用但 closed phase 短 → 噪声敏感
- **Pressed phonation**：若 F1 < 100 Hz → 失败
- **标准 timing error**：~1 sample

## 5 · voice_models 的 actionable

1. **用 PSIAIF 算 NAQ/OQ/CQ**：
   - TKK Aparat 开源工具 → 或自己用 LPC 实现
   - 输入：sustained vowel (CVT 标准是 /a/)
   - 输出：每周期 OQ/SQ/NAQ
2. **PVG-Airflow GIF 工具**：替代品
3. **Praat-parselmouth**：手动 fine-tune 可作 gold standard
4. **不要直接用 PSIAIF 在 continuous speech**：同步丢失
5. **NAQ vs OQ vs CQ 选择**：NAQ (Alku 2002) **比 OQ 更鲁棒**，优先选 NAQ
6. **失败阈值**：F1 < 100 Hz 元音 → 跳过；pressed voice → 人工干预

## 6 · 与 voice_models 特征的连接

你 45 维特征中的：
- **NAQ** = \max|U_g| / \bar{U_g} (基于 PSIAIF 输出)
- **OQ** = open phase / period length
- **CQ** = 1 - OQ
- **SQ** = (closing time) / (opening time)

要算这些，必须先用 PSIAIF 提取 U_g(t)。

---

> **3 行总结**：
> ① PSIAIF = **异步 IAIF 确定帧 + 同步 IAIF 精细化**的两步法 GIF 算法（419 cites）；
> ② 比传统 IAIF 准，但 **F1 低的 pressed 元音失效**；
> ③ 对你 voice_models：**NAQ/OQ/CQ 等声门源参数必须先用 PSIAIF 提取**，是 45 维手工特征的关键前置工具。

> **Open**：① 对连读语音不友好；② TKK Aparat 是开源实现但维护较少；③ 现代方法（深度学习 IAIF）正在超越传统 PSIAIF。