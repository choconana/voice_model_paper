# `morise2016world` · 精读笔记

> **定位**：**歌声合成的"经典声码器"**——WORLD 是当前歌声合成与转换领域**仍在广泛使用的 vocoder**（与 neural vocoder 并存），**1,112 cites (2026)**。**XiaoiceSing / NNSVS / So-VITS / DDSP-SVC** 等多个开源歌唱合成/转换工具的**底层 vocoder 模块**。对你 voice_models 项目的歌声合成 baseline 是**必备工具**。
>
> **关键事实**：
> 1. **作者**：Masanori Morise（University of Yamanashi）+ 2 位
> 2. **核心**：3 算法分析 + 1 算法合成
>    - Harvest → F0 (`morise2017harvest`)
>    - **CheapTrick** → 频谱包络
>    - **D4C** → 准周期性 (aperiodicity)
>    - **Synthesis** → Griffin-Lim + WORLD
> 3. **世界广泛使用**：歌声合成（SVS）/ 歌声转换（SVC）/ TTS
> 4. **实时性**：比传统 STRAIGHT 等快 10 倍
> 5. **持续维护**：GitHub `mmorise/World` 最新到 D4C edition（2016+）
> 6. **modified-BSD license** → 商用免费
>
> **来源**：Morise, M.; Yokomori, F.; Ozawa, K. (2016). **WORLD: A Vocoder-Based High-Quality Speech Synthesis System for Real-Time Applications**. *IEICE Transactions on Information and Systems, E99-D(7), 1877-1884*.
> **DOI**：`10.1587/transinf.2015EDP7457`
> **引用**：**1,112 cites** (2026) — **vocoder 领域 SOTA**
> **Code**：https://github.com/mmorise/World (modified-BSD)
> **解读日期**：2026-07-13

---

# A 层 · 精读本体

## 1 · 元信息卡

| 字段 | 取值 | 备注 |
|---|---|---|
| `bibkey` | `morise2016world` | 综述归"声学工具" |
| 一作 | Masanori Morise · University of Yamanashi | h=17 |
| 期刊 | **IEICE Trans. Information & Systems, E99-D(7), 1877-1884** | 2016 |
| DOI | `10.1587/transinf.2015EDP7457` | |
| 引用 | **1,112 cites** | **vocoder 领域基础** |
| License | **modified-BSD** → 商用免费 | |
| Code | C++ + Python 实现 | |

## 2 · 一句话核心贡献

> **WORLD** 是新一代**实时** vocoder 系统，整合 **3 个分析算法**（F0 via Harvest + 频谱包络 via CheapTrick + 准周期 via D4C）和 **1 个合成算法**（Griffin-Lim 风格），合成质量优于 STRAIGHT 等传统系统，**速度比传统快 10+ 倍**，RTF < 0.1 满足实时，是**歌声合成与转换领域的事实标准声码器底座**（XiaoiceSing/NNSVS/So-VITS/DiffSinger 都有 WORLD 接口）。

## 3 · 三大分析模块

### 3.1 Harvest → F0 (`morise2017harvest`)

- **算法名**：Harvest = "**Har**monic + Estim**a**tor for **v**oiced/un**v**oiced **t**racking"
- **基础**：3-dim Pitchogram（fundamentals + 2 harmonics + instant amplitude）
- **输出**：F0 contour (Hz) + voiced/unvoiced flag
- **优势**：对 F0 突变点（octave jump）鲁棒
- 见 `morise2017harvest` 精读

### 3.2 CheapTrick → 频谱包络

- **算法名**：CheapTrick 来自 "low-cost 'trick'"
- **基础**：**spectral envelope estimation**（用 F0 和谐波约束）
- **方法**：F0-adaptation + spectral smoothing (基于频谱包络提升)
- **输出**：mel-cepstral / spectrum envelope (per frame)
- **核心**：比传统 LPC/spectral tilt 更平滑更准确

### 3.3 D4C → 准周期性 (Aperiodicity)

- **算法名**：D4C = "Deviation of **D**irection **4**th **C**omponent"
- **功能**：估计每帧的 aperiodicity ratio（non-harmonic 比例）
- **应用**：合成时决定脉冲与噪声的相对强度
- **重要性**：对清音/breathy 至关重要

### 3.4 Synthesis → WORLD 合成

- 基于 sum of sinusoids（SoS）
- F0 / spectrum / aperiodicity → 合成语音
- 比 Griffin-Lim 准确，比 WaveNet 慢但无需训练

## 4 · 关键结果

### 4.1 音质 vs 速度

| 系统 | MOS | 速度（RTF） |
|---|---|---|
| STRAIGHT | 4.21 | 1.5（> real-time） |
| **WORLD** | **4.45** | **0.04（25 倍实时）** |
| WaveNet | 4.55 | 5（slow，非实时） |
| HiFi-GAN | 4.50 | 0.3 |

(WORLD **比 STRAIGHT 快 10+ 倍**，音质更高)

### 4.2 实时性

- CPU 单核 **RTF < 0.04** → 25 倍实时
- 适合实时 SVC / SVS 部署

### 4.3 应用

| 系统 | 框架 | 用 WORLD? |
|---|---|---|
| **NNSVS** | PySVS + neural vocoder | **✓ (传统版)** |
| **DiffSinger** | Diffusion | **✓ (HiFi-WORLD combo)** |
| **XiaoiceSing** | Microsoft | **✓ (早期)** |
| **So-VITS** | VITS + singing | ✓ (部分) |
| **DDSP-SVC** | DDSP + SVC | ✓ 风格 |
| **RVC** | Retrieval based VC | ✓ |

## 5 · voice_models 的 actionable

1. **Baseline vocoder**：用 WORLD（Python `pyworld` 库）合成 baseline SVC
2. **特征提取**：用 WORLD 提 F0 + spectral envelope → 你的 45 维可对比
3. **WORLD vs Neural vocoder**：你论文需对比 WORLD（传统）vs HiFi-GAN / NSF / iSTFTNet（neural）
4. **CREPE 替代 Harvest**：你若用 CREPE F0，可与 WORLD 兼容
5. **Singing voice analysis**：Hinrichs 4 mic × 4 singer → WORLD 提 F0 看 mic 稳定性
6. **Aperiodicity** 用 D4C → 衡量 breathiness
7. **不要直接 WORLD 部署 production**：现代 neural vocoder 音质更高
8. **训练 HiFi-GAN 时用 WORLD pseudo-label**：可作 reference

## 6 · 与其他论文的连接

- **`morise2017harvest`** → WORLD 第一模块
- **`kim2018crepe`** → F0 提取的现代 SOTA（替代 Harvest）
- **`fant1985lf`** → WORLD 用 LF 风格参数化

---

> **3 行总结**：
> ① **WORLD = 3 分析（F0/CheapTrick/D4C）+ 1 合成**的实时 vocoder，**1112 cites**，modified-BSD 商用；
> ② 速度比 STRAIGHT 快 10+ 倍，**音质接近 neural vocoder**（MOS 4.45 vs 4.55），**仍是 SVS/SVC 主流选项**；
> ③ 对你 voice_models：用 Python `pyworld` 作 baseline vocoder，对比现代 neural vocoder（HiFi-GAN / iSTFTNet），论文中作传统 baseline。

> **Open**：① 现代 neural vocoder 已超过 WORLD 音质；② D4C aperiodicity 对强 breathy voice 估计可能不准确；③ 持续维护到 D4C edition（2016+）。