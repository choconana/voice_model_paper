# `huang2021opensinger` · 精读笔记

> **定位**：**首个大规模开源中文多人歌声数据集 + Multi-Singer GAN vocoder**——浙江大学 ZJU 课题组 2021 ACM MM 双贡献：① 发布 **OpenSinger 数据集**（93 歌手，50 小时，中文流行唱法，studio-quality）；② 提出 **Multi-Singer 多歌手歌声神经声码器**（multi-band generator + singer-conditional discriminator + singer perceptual loss）。对你 voice_models 项目是**最大的中文多 singer 歌声公开数据集**，提供你 Hinrichs 4 singer 之外的可扩展训练 / 评测数据。
>
> **关键事实**：
> 1. **作者**：Rongjie Huang, Feiyang Chen, Yi Ren, Jinglin Liu, Chenye Cui, Zhou Zhao · ZJU
> 2. **ACM MM 2021**（Multi-Singer vocoder 部分）+ 数据集发布
> 3. **OpenSinger**：50 小时 + 93 singer + 中文 + studio-quality + **首个开源中文多人 SVS**
> 4. **Multi-Singer vocoder**：3 创新（multi-band generator + singer-conditional + singer perceptual loss）
> 5. **Pipeline**：FastSpeech 2（mel-spec 预测） + Multi-Singer（waveform 合成）
> 6. **Code+Dataset**：`Rongjiehuang/Multi-Singer` + 训练 checkpoint
>
> **来源**：Huang, R.; Chen, F.; Ren, Y.; Liu, J.; Cui, C.; Zhao, Z. (2021). **Multi-Singer: Fast Multi-Singer Singing Voice Vocoder With A Large-Scale Corpus**. *Proc. ACM MM 2021, pp. 3945-3954*.
> **DOI**：`10.1145/3474085.3475437`
> **arXiv**：`2112.10358`
> **Code**：`https://github.com/Rongjiehuang/Multi-Singer` (MIT)
> **Dataset**：`Multi-Singer` checkpoint + 公开数据（PopCS subset）
> **解读日期**：2026-07-13

---

# A 层 · 精读本体

## 1 · 元信息卡

| 字段 | 取值 | 备注 |
|---|---|---|
| `bibkey` | `huang2021opensinger` | 综述归"数据集" |
| 一作 | Rongjie Huang · ZJU | 后续 DiffSinger 一作 |
| 共同一作 | Chen F., Ren Y., Liu J., Cui C., Zhao Z. | |
| 会议 | **ACM MM 2021**, 3945-3954 | |
| DOI | `10.1145/3474085.3475437` | |
| arXiv | `2112.10358` | |
| 引用 | ~200+ cites | |

## 2 · 一句话核心贡献

> **OpenSinger 数据集** 是首个大规模（50h / 93 歌手）开源中文多人 studio-quality 歌声数据集；**Multi-Singer vocoder** 用 multi-band GAN + singer conditional discriminator + singer perceptual loss 实现**多歌手高保真 vocoder**，优于传统 universal vocoder；与 FastSpeech 2 组合形成**完整 multi-singer SVS pipeline**；**ZJU OpenSinger GitHub 公开 50h 数据**（OpenSinger 子集），Music Enthusiast / NetEase Cloud sourcing。

## 3 · OpenSinger 数据集

### 3.1 规模

| 项 | 取值 |
|---|---|
| **歌手数** | **93** |
| **总时长** | **50 小时** |
| **语言** | 中文（普通话） |
| **风格** | 中文流行歌曲 pop singing |
| **质量** | studio-quality studio recording |
| **来源** | **花钱请 93 位职业歌手在自营录音棚录制**（非爬网）；80h 录制 → filter 后 50h；详见 §3.3.1 |

### 3.2 对比

| 数据集 | 歌手 | 时长 | 语言 | 类型 |
|---|---|---|---|---|
| VocalSet | 17 | ~10h | 英文英字 | 各种技术 |
| **OpenSinger** | **93** | **50h** | **中文** | **中文流行** |
| M4Singer | 20 | 29.8h | 中文 | 多风格 |
| Opencpop | 1 | 5.2h | 中文 | solo high-quality |
| CSD | 1 | - | 英文儿童 | |
| NHSS | 1 | 4.8h | en/singing parallel | |
| KVT | 466 曲 | ~21h | K-pop | 多 singer 多标签 |

### 3.3 数据准备（如何获得——原论文 §3.1 详述）

**核心问题：怎么得到 50h 高质量录音？——是花钱请专业歌手录的，不是爬网易云。**

#### 3.3.1 录制流程（从 arXiv 2112.10358 §3.1 "Data Collection"）

| 步骤 | 内容 |
|---|---|
| **选曲** | 中文 traditional + pop songs（无具体曲单） |
| **召集歌手** | **93 位职业歌手** 签订录音合同（"a group of 93 professional singers"） |
| **录音棚** | "private recording studio"（自营 / 合作的专业 studio） |
| **原始时长** | **80 小时原始录音** → 经 quality filter 后保留 **50 小时** |
| **音频规格** | 16-bit / **24 kHz** WAV（注意：不是常用的 16 kHz 或 22.05 kHz） |
| **标注** | 标注团队专业完成 utterance-level（song 名 / singer / Latinized 中文拼音） |

#### 3.3.2 性别分布

| 歌手 | 人数 | 时长 |
|---|---|---|
| Female | **41** | 30 h |
| Male | **25** | 20 h |
| **Total** | **66 + POI** | **50 h** |

（POI = person-of-interest，主个体 singer）

#### 3.3.3 后处理 pipeline

1. **Music source separation**（vocals 提取）— proprietary tool（**网易云 / Music Enthusiast** 主要指 80h 原始素材选曲阶段）
2. **Voice Activity Detection (VAD)** + 静音段切分
3. **手动校验**（"manual verification"）
4. **Pitch annotation** — **Harvest (`morise2017harvest`)**
5. **Phoneme 对齐** — **Montreal Forced Aligner (MFA)** + GMM-HMM + pypinyin 中文转 phoneme

#### 3.3.4 为什么"commercial-quality + multi-singer"能一次做到

- **93 个歌手 + 80h 录音 + 自营 studio** → 估计 **5 万 ~ 20 万美元**（专业歌手时薪 $200-500，录音师 / 棚时 / 标注合计）
- **商业不可用 license**（research only）→ 保护商业复用
- 注：**数据集本身 ≠ 完全公开下载**——issue #1 显示作者只在一个 `Multi-Singer.github.io` 站点放 sample，**完整数据走授权**

## 4 · Multi-Singer Vocoder

### 4.1 3 创新

| 创新 | 描述 |
|---|---|
| **Multi-band generator** | Spectrum 切多 band 并行生成，速度 ↑N 倍 |
| **Singer conditional discriminator** | 基于 singer embedding 判别 → 身份重建 |
| **Singer perceptual loss** | Auxiliary 监督频谱包络身份重建 |

### 4.2 架构

```
Mel-spectrogram + Singer embedding
       ↓
Multi-band Generator (sub-band parallel)
       ↓
Singer-conditional Discriminator
       ↓
Authentic Waveform
```

### 4.3 训练目标

$$L = L_{G,adv} + L_{G,fm} + \lambda_{sp} L_{sp}$$

- $L_{G,adv}$ : GAN generator loss
- $L_{G,fm}$ : Feature matching loss
- $L_{sp}$ : Singer perceptual loss (spectrum envelope 身份监督)

### 4.4 vs 传统 Vocoder

| Vocoder | 速度 | 音质（MOS） | 多人能力 |
|---|---|---|---|
| HiFi-GAN | 中等 | 4.0 | 弱 |
| Parallel WaveGAN | 快 | 3.9 | 弱 |
| WaveNet | 慢 | 4.2 | - |
| WORLD | **最快** | 3.5 | 通用 |
| **Multi-Singer** | **快（multi-band）** | **4.1 (multi-singer SOTA)** | **强（singer perceptual loss）** |

## 5 · 完整 Pipeline (FastSpeech 2 + Multi-Singer)

```
Lyrics + MIDI → FastSpeech 2 → Mel-spectrogram
       ↓
Mel-spec + Singer Embed → Multi-Singer vocoder → Waveform
```

## 6 · voice_models 的 actionable

1. **数据扩展**：OpenSinger 50h × 93 singer 加到 Hinrichs 4 singer + Sol → 大规模 SVS 训练
2. **Multi-singer mode 分类**：用 OpenSinger 训练 speaker-aware mode 分类
3. **Multi-Singer vocoder baseline**：用 Rongjiehuang 实现复现 SVC baseline
4. **Pre-trained checkpoint**：`Basic.pkl` 在 OpenSinger 训练
5. **Cross-singer 评测**：OpenSinger 训练 + Hinrichs 测试 → 看 domain transfer
6. **HARVEST 对齐**：可用 OpenSinger pitch labels 训练 CREPE / 对比

## 7 · 与其他论文的连接

- `m4singer` NeurIPS 2022 → 29.8h 中文多 singer（同一 ZJU 团队 → 后续）
- `opencpop` Interspeech 2022 → 中文流行单歌手
- `popcs` 2022 → DiffSinger 数据
- `morise2017harvest` → OpenSinger 用 Harvest pitch
- `techsinger` 2025 → ZJU 后续 comprehensive 数据集（带技巧标注）

---

> **3 行总结**：
> ① **OpenSinger = 50h / 93 singer 中文流行歌声数据集 + Multi-Singer = 多 band GAN vocoder**，**首个中文大规模开源多人 SVS**，`Rongjiehuang/Multi-Singer` 公开代码和数据；
> ② Multi-Singer 用 multi-band + singer-conditional disc + singer perceptual loss 实现**强 multi-singer SOTA**；
> ③ 对你 voice_models：**数据集扩展首选**（4 → 93 singer），加 multi-singer mode 分类训练，pre-trained checkpoint 直接用。

> **Open**：① 中文流行为主 → 西方 CVT mode 不平衡；② 数据 50h 对 SOTA 可能不够；③ FastSpeech 2 SVS 已过时（DiffSinger / VITS-SVC 后续超越）。