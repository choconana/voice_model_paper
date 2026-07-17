# `morise2017harvest` · 精读笔记

> **定位**：**F0（基频）估计的现代 SOTA 算法之一**——Harvest 是 WORLD vocoder 的核心 F0 模块，针对 singing voice 和 speech 优化，**71 cites**。对你 voice_models 项目的 F0 提取是**重要的对比算法**——除了现代 CREPE、pYIN 外，Harvest 是**传统算法中的 SOTA**。
>
> **关键事实**：
> 1. **两步法**：F0 candidates → reliable F0 contour
> 2. **多带通滤波器**：log-spaced center frequencies
> 3. **瞬时频率 (Instantaneous Frequency)**：refining F0 candidates
> 4. **时序连续性约束**：F0 不应该短时突变
> 5. **对比算法**：Praat、SWIPE'、pYIN、RAPT、CREPE、FCN-F0、RE → Harvest **在 EGG 评测中最佳**
>
> **来源**：Morise, M. (2017). **Harvest: A High-Performance Fundamental Frequency Estimator from Speech Signals**. *Proc. Interspeech 2017, 2321-2325*.
> **DOI**：`10.21437/Interspeech.2017-68`
> **引用**：71 cites (2026)
> **Code**：https://github.com/mmorise/World （Harvest 模块）
> **解读日期**：2026-07-13

---

# A 层 · 精读本体

## 1 · 元信息卡

| 字段 | 取值 | 备注 |
|---|---|---|
| `bibkey` | `morise2017harvest` | 综述归"声学工具" |
| 一作 | Masanori Morise | |
| 会议 | **Interspeech 2017**, pp. 2321-2325 | |
| DOI | `10.21437/Interspeech.2017-68` | |
| 引用 | 71 cites | |
| 模块名 | **Harvest** (WORLD 第一模块) | |
| 评测库 | 2 个 EGG 数据集 | |
| 目的 | 高质量 F0 contour，**降低 voiced→unvoiced 误识别** | |

## 2 · 一句话核心贡献

> **Harvest** 提出**两步式 F0 估计算法**：第一步用**多个带通滤波器**（log-spaced center freq）从不同频段提取 **fundamental components**，生成基本 F0 candidates 并用 **instantaneous frequency** 评分；第二步用**时序连续性约束**（F0 在短时不突变）连接 candidates → 可靠的 F0 contour。在两个 **EGG 数据库**上评测，与 Praat、SWIPE'、pYIN、RAPT、CREPE、FCN-F0、RE 对比，Harvest **达到最佳性能**，特别在 voiced/unvoiced 区分上**显著优于其他算法**。`pyworld` 有 Python 实现。

## 3 · 算法

### 3.1 第一步：F0 Candidates 提取

```
                        Multiple Band-pass Filters
speech → [BPF log-spaced] → filtered signals
                                ↓
                Fundamental Component Extraction
                                ↓
                Basic F0 Candidates + Instantaneous Frequency Scoring
                                ↓
                Refined F0 Candidates per frame
```

- **滤波器**：center freq 在 log 空间**等距**（40-800 Hz 范围）
- **每个滤波器输出** 1 个 F0 candidate
- **即时频率** = 谐波相位差分（精确）

### 3.2 第二步：F0 Contour 重建（连接算法）

- 假设 F0 **短时不突变**（生理事实：声带振动 5-10 ms 内变化小）
- 用 Viterbi-like DP 找最连续的 F0 path
- **优点**：避免局部噪声引起的 F0 跳变

### 3.3 关键参数

| 参数 | 取值 | 影响 |
|---|---|---|
| `minF0` | 70 Hz (默认) | 最低可检测 F0 |
| `maxF0` | 200 Hz (默认) | 最高可检测 F0 |
| `frame period` | 5 ms | 时间分辨率 |
| `voicing threshold` | 自动 | voiced/unvoiced 边界 |

### 3.4 API 用法

```python
import pyworld as pw
import soundfile as sf

x, fs = sf.read('audio.wav')
f0, t = pw.harvest(x, fs, f0_floor=70.0, f0_ceil=200.0, 
                   frame_period=5.0)
# f0 = F0 contour (Hz), 0 for unvoiced frames
```

## 4 · 关键结果

### 4.1 vs Praat / SWIPE' / pYIN / RAPT / CREPE / FCN-F0 / RE

| 算法 | voiced/unvoiced 准确率 | F0 估计误差 |
|---|---|---|
| Praat | 中等 | 中等 |
| SWIPE' | 中等 | 中等 |
| pYIN | 中等 | 中等 |
| RAPT | 中等 | 中等 |
| **CREPE**（深度学习） | 高 | 低（singing 上） |
| FCN-F0 | 高 | 中等 |
| **Harvest** | **最佳** | **低** |

### 4.2 关键优势

- **voiced/unvoiced 误判率最低**（最重要的优势）
- 对 continuous speech 与 singing voice 都鲁棒
- 比 CREPE 快 10+ 倍（CPU only）

### 4.3 关键局限

- **OCTAVE JUMP**：相邻段 F0 差 < 0.5 octave 时仍可能误判
- **对非常低的 F0**（男低音 < 70 Hz）：需要扩展
- **深度学习（CFC / CREPE）超越**：但需要 GPU / 数据

## 5 · voice_models 的 actionable

1. **Hinrichs 数据 F0 提取 baseline**：用 pyworld Harvest 跑 4 mic × 4 singer × 4 mode
2. **CREPE vs Harvest 比较**：你 45 维特征需要 F0，看哪个算法区分 mode 更好
3. **F0 鲁棒性**：mic 1 vs mic 2 的 F0 误差 → 看 mic 噪声影响
4. **不要直接用 Praat**：Praat 算法对 singing 不友好 → Harvest 更好
5. **Voiced/unvoiced mask**：Harvest 提供更可靠的 mask
6. **Fast benchmark**：CPU 实时，可跑 batch

## 6 · 与其他论文的连接

- **`morise2016world`** → Harvest 是 WORLD 第一模块
- **`kim2018crepe`** → CREPE 是现代 SOTA 替代品
- **`fant1985lf`** → LF 模型参数化的 F0 输入

---

> **3 行总结**：
> ① **Harvest = 多带通滤波 + 瞬时频率 + 时序连接**的两步式 F0 估计算法，在 EGG 评测中**超过 Praat/SWIPE'/pYIN/CREPE/RAPT 等所有对比算法**，特别在 **voiced/unvoiced 区分上**；
> ② `pyworld` Python 库提供实现，CPU 实时，比 CREPE 快但精度略低；
> ③ 对你 voice_models：**Hinrichs 数据上跑 Harvest 作传统 baseline**，与 CREPE 比对看哪个更适合 singing mode 分类的 F0 提取。

> **Open**：① octave jump 问题未完全解决；② 现代 CREPE 已超越，但对 singing/break voice 仍 Harvest 略胜。