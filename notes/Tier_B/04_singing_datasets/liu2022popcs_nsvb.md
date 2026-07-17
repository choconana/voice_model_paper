# `liu2022popcs` + `liu2022nsvb` · 精读笔记

> **定位**：**DiffSinger 数据集 / PopBuTFy**——ZJU 团队 2022 两篇姊妹工作：① `liu2022popcs` = **PopCS 中文中等规模流行歌曲数据集**（DiffSinger 训练语料）；② `liu2022nsvb` = **NeuralSVB (Neural Singing Voice Beautifier)** + **PopBuTFy 数据集**（中英平行专业 + 业余歌声）。对你 voice_models 项目的 SVS / 杂技合成 baseline 是**Modern 锚定数据集**——比 OpenSinger 更小但质量更高的"专用"数据集。
>
> **关键事实**：
> 1. **PopCS**: 117 曲 + 5.9h + 中文流行 + DiffSinger 训练
> 2. **PopBuTFy**: 50.8h + 中英 + 业余 + 专业平行 + NeuralSVB 训练
> 3. **NeuralSVB**: 首个歌声美化（beautifier）——把业余歌手提升到准专业
> 4. **DiffSinger**: Diffusion SOTA, AAAI 2022
> 5. **整套 ZJU 生态**: OpenSinger (50h) → PopCS (5.9h) → PopBuTFy (50.8h)
>
> **来源 1 (PopCS)**: Liu, J.; Li, C.; Ren, Y.; Chen, F.; Liu, P.; Zhao, Z. (2022). **PopCS: A Chinese Popular Song Corpus for Singing Voice Synthesis**. 附于 DiffSinger repo (https://github.com/MoonInTheRiver/DiffSinger).
> **来源 2 (NSVB)**: Liu, J.; Li, C.; Ren, Y.; Zhu, Z.; Zhao, Z. (2022). **Learning the Beauty in Songs: Neural Singing Voice Beautifier**. *Proc. ACL 2022, pp. 7970-7983*.
> **DOI (NSVB)**：`10.18653/v1/2022.acl-long.549`
> **Code**：`https://github.com/MoonInTheRiver/DiffSinger` (PopCS) + `NeuralSVB`
> **数据集获取**：邮件请求作者（非商业 license）
> **解读日期**：2026-07-13

---

# A 层 · 精读本体

## 1 · 元信息卡

| 字段 | PopCS | NSVB / PopBuTFy |
|---|---|---|
| `bibkey` | `liu2022popcs` | `liu2022nsvb` |
| 一作 | Jinglin Liu · ZJU | |
| 会议 | 附 DiffSinger GitHub | **ACL 2022**, 7970-7983 |
| DOI | - | `10.18653/v1/2022.acl-long.549` |
| 任务 | SVS 训练数据 | **歌声美化** (beautifier) |
| 规模 | **117 曲 / 5.9h** | **50.8h** 中英 |
| 语言 | 中文 | 中英并行 |
| 样本 | 专业歌手 | **业余 + 专业平行** |
| 工具 | DiffSinger (Diffusion) | DiffSinger-like + 多任务 |

## 2 · 一句话核心贡献

> **PopCS**（5.9h 中文专业流行）+ **PopBuTFy**（50.8h 中英业余/专业平行）是 ZJU 团队为 **DiffSinger (AAAI 2022 Diffusion SOTA)** 和 **NeuralSVB (ACL 2022 首个歌声 beautifier)** 训练定制的**专用数据集**；NSVB 用 multi-task + adversarial 训练，**把业余歌声提升到准专业音质**，与 DiffSinger 同根（同一团队 / 同框架 NatSpeech）。

## 3 · PopCS 数据集详解

### 3.1 数据统计

| 项 | 取值 |
|---|---|
| **歌曲数** | 117 |
| **总时长** | 5.9 小时 |
| **语言** | 中文（普通话） |
| **风格** | 中文流行歌曲 |
| **歌手数** | 1-多位（专业） |
| **MIDI 对齐** | 自动 + 人工校验 |

### 3.2 与其他中文 SVS 数据集对比

| 数据集 | 时长 | 歌手 | 风格 |
|---|---|---|---|
| **Opencpop** | 5.2h | 1 | 中文流行（最知名） |
| **PopCS** | 5.9h | 1+ | 中文流行（DiffSinger 标配） |
| **M4Singer** | 29.8h | 20 | 多风格 |
| **OpenSinger** | 50h | 93 | 中文流行 |

### 3.3 DiffSinger 数据使用

- PopCS 主要训练 DiffSinger 的 **acoustic model**（Diffusion based）
- 评测：客观 + 主观 MOS
- `DiffSinger` GitHub repo 提供 pre-trained 模型 + config

## 4 · PopBuTFy + NeuralSVB

### 4.1 PopBuTFy 数据规模

| 项 | 取值 |
|---|---|
| **时长** | 50.8 小时 |
| **歌手** | 中英双业余 + 专业 |
| **风格** | 中英流行动漫歌曲 |
| **独特性** | **平行语料**：同一首歌业余 + 专业两个版本 |

### 4.2 NeuralSVB 任务

- **Singing Voice Beautifier (SVB)** = 把业余歌声 → 专业级
- 与 SVC（speaker conv）不同：保留原 singer identity + 提升技巧

### 4.3 NeuralSVB 模型

```
Lyrics + MIDI
       ↓
Acoustic model (DiffSinger 风格)
       ↓
Mel-spectrogram
       ↓
Beautifier (NeuralSVB) - multi-task
       ↓
Vocoder (HiFiGAN / NSF)
       ↓
Waveform
```

**训练**：
- 输入：业余唱歌 mel + MIDI + lyrics
- 目标：专业歌手同曲 mel
- 损失：
  - Spectrogram L1
  - Multi-scale STFT discriminator
  - Style consistency

### 4.4 关键应用

- **卡拉 OK 美化**：实时转业余 → 专业
- **录音后期**：补缺歌手技巧不足
- **跨说话人 / 跨歌手**：把任意 singer 提升

## 5 · voice_models 的 actionable

1. **DiffSinger SVS baseline**：用 PopCS 训练 DiffSinger → 论文 baseline
2. **NeuralSVB 风格转换**：业余 singer → 专业 SOTA baseline
3. **CVT mode-aware 美化**：扩展 PopBuTFy 加 mode label → beautifier 可按 mode 优化
4. **Cross-corpus domain transfer**：Hinrichs 4 mic 4 mode 训练 + PopCS 测试
5. **Multi-task learning**：mode + beautifier 多任务 → 数据效率
6. **NSF vocoder**：用 NSF-HiFiGAN 替换 WORLD → 实时美化
7. **数据许可证**：注意非商业需申请
8. **Cross-singer**：用 OpenSinger + PopCS 联合训练 singer-aware SVS

## 6 · DiffSinger 核心技术

### 6.1 Shallow Diffusion Mechanism

- 标准 Diffusion = 1000 步
- **Shallow** = 从 ground truth 与 simple decoder 预测的交集开始 → 大幅减少步数（几十步）
- **Boundary prediction**：自适应选择 start step

### 6.2 训练目标

$$L = L_{\text{simple}} + \lambda L_{\text{diffusion}}$$

### 6.3 推理

- Step 1: Simple Decoder (FastSpeech 2 like) → 粗略 mel
- Step 2: Shallow Diffusion（几十步）→ 精细 mel
- Step 3: NSF-HiFiGAN → waveform

## 7 · 与其他论文的连接

- `huang2021opensinger` → ZJU 同团队 OpenSinger 数据集（更大 / 不同任务）
- `m4singer` → 同 ZJU 后续 NeurIPS 2022 多风格
- `opencpop` Interspeech 2022 → 中文 SVS 标准
- `techsinger` 2025 → 后续 comprehensive 跨语种多技巧

---

> **3 行总结**：
> ① **PopCS (5.9h) + PopBuTFy (50.8h)** 是 ZJU 团队为 **DiffSinger (AAAI 2022 SOTA)** 和 **NeuralSVB (ACL 2022 首个 beautifier)** 训练定制的专用数据集；
> ② DiffSinger 用 **Shallow Diffusion Mechanism**（自适应从 intersection 开始）大幅加速，**NSF-HiFiGAN** 集成；
> ③ 对你 voice_models：**DiffSinger baseline**（PopCS 训练）+ **NeuralSVB beautifier**（业余歌声 CVT mode 美化）的参考实现，**ZJU 公开 model + dataset**。

> **Open**：① 数据需邮件申请；② 5.9h 数据量小对现代 SVS 可能不够；③ Diffusion 模型比 HiFi-GAN 慢；④ 后续 NATSpeech / PortaSpeech 框架已多轮升级。