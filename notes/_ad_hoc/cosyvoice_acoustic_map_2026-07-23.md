# CosyVoice Acoustic Capability Map（2026-07-23）

> 目标：搞清楚 CosyVoice-300M-Instruct 的 `instruct` 通道，到底能改变 wav 的哪些声学维度。这是在动手做 adapter/ControlNet 之前的必要前置——必须先知道"哪些已经免费、哪些必须自己训"。

## 1. 实验设计

- **模型**：`CosyVoice-300M-Instruct`（pre-trained，zero-shot）
- **方法**：`cosy.inference_instruct(TTS_TEXT, spk_id, INSTRUCT_TEXT)`
- **TTS 文本**：固定长句（声乐基础/共鸣腔），隔离 instruct 单一变量
- **spk**：默认 `中文男`（除 1 个 sanity check 用 `中文女`）
- **cases**：12 条，覆盖 prosody / quality / age / emotion
- **TTS 文本相同**：保证 F0/HNR/LUFS 差异**完全来自 instruct**

## 2. 12 条 instruct

| Case | Instruct |
|---|---|
| baseline_calm | The reader speaks in a calm, plain, conversational tone. |
| fast_high_energy | The reader speaks at a fast, energetic pace with high volume. |
| slow_low_pitch | The reader speaks very slowly at a low pitch, with measured phrasing. |
| whispery_soft | The reader whispers softly, breathy and airy, with intimate close-mic energy. |
| harsh_annoying | The reader sounds annoyed and a bit harsh, with a throaty gravelly texture. |
| gentle_warm | The reader speaks in a warm, gentle, intimate storytelling voice, soft and friendly. |
| child_high_pitch | The voice belongs to a small child speaking with a high pitch, bright and lively. |
| elderly_low_slow | The voice belongs to an elderly person speaking slowly with a low pitch, slightly hoarse. |
| angry_sharp | The reader is angry, with sharp emphasis on each word, aggressive and forceful. |
| sad_subdued | The reader speaks with a sad, subdued energy, gentle and restrained. |
| excited_upbeat | The reader is excited and upbeat, smiling while speaking, lively and bright. |
| baseline_female | 同 baseline_calm，换 spk = 中文女（sanity） |

## 3. 量化结果（vs male baseline）

| Case | ΔF0(Hz) | ΔHNR(dB) | ΔLUFS | 触动维度 |
|---|---:|---:|---:|---|
| baseline_calm | 0 | 0 | 0 | — |
| fast_high_energy | +2 | -1.2 | **+4.0** | 响度 ↑ |
| slow_low_pitch | -18 | +0.4 | **+3.7** | 响度 ↑（听感是慢而非低） |
| whispery_soft | **+108** | **+3.7** | +2.8 | **F0 + HNR + 响度 全部跳** |
| harsh_annoying | -7 | -1.1 | +2.9 | 仅响度 |
| gentle_warm | -22 | -0.8 | +1.8 | 几乎没动 |
| child_high_pitch | **+109** | **+4.0** | +3.3 | **F0 + HNR + 响度 全部跳** |
| elderly_low_slow | -20 | **-2.2** | +3.8 | HNR + 响度 |
| angry_sharp | **+98** | **+2.4** | +4.5 | **F0 + HNR + 响度 全部跳** |
| sad_subdued | **+108** | **+3.4** | +3.8 | **F0 + HNR + 响度 全部跳** |
| excited_upbeat | -11 | -1.9 | +2.7 | 几乎没动 |
| baseline_female | -16 | -0.6 | **+5.0** | 仅响度（男女） |

## 4. 核心结论

### ✅ CosyVoice 自身免费能 cover 的声学能力

1. **音高 +100 Hz 跳变**（不论 instruct 内容，只要触发强烈情绪/角色关键词）
   - whispery_soft / child / angry / sad 全部跳出 ~98–109 Hz
   - 这说明 CosyVoice-Instruct **把"强烈情绪/角色"映射到一条高 F0 基线**
2. **响度可控**（LUFS 范围 -20 ~ -15，几乎所有非 baseline 都抬 2–5 LUFS）
   - 这是 free lunch：任何"非平"指令都会让模型把音量抬一档
3. **HNR 跟随 F0 联动**：高 F0 → 高 HNR（更清亮），低 F0 → 低 HNR（更浑浊）
4. **音色变化**：spk 切换有效（female 听得出来）

### ❌ CosyVoice 自身**不能**精确覆盖的

1. **细致 F0 控制**：跳变是 +100/-20 等级别，**做不到"我要 175 Hz 准确输出"**——这是离散角色迁移，不是连续控制
2. **音色质量（breathy / harsh / 沙哑 / 气声）**：所有"非情绪跳变"都基本 collapse 到 baseline_calm 附近
   - `whispery_soft` 跳到高 F0，但听感上是"高亮孩子声"，**不是气声 whisper**
   - `harsh_annoying` 只有响度变化，**没有沙哑质感**
   - `gentle_warm` / `excited_upbeat` 几乎没动
3. **P90 离散控制**：delta 范围 ±100 Hz，但内部音高曲线完全是 TTS 默认的，看不到"我要 flat / monotone"这种精细指令
4. **HNR 单方向控制**：无法"我要声带强抖但保持低音"

### 🔑 这一发现决定了下一步

**CosyVoice-Instruct 是一台「开关机」而非「旋钮」**：  
它能做"我要这个角色（小孩/老人/愤怒）"——一次跳一档；但做不到"我要 mode=Overdrive 且 pitch=180Hz 且 hnr=8dB"这种**任意点**控制。

## 5. 路线图（按这条结论收敛）

| 路线 | 是否还需要 | 理由 |
|---|---|---|
| A. CosyVoice-Instruct 自带能力 | ✅ **已用尽**，归档 | 我们画完了 capability map |
| B. ControlNet-style adapter（多任务回归 head + FiLM/CFG） | ✅ **这是唯一办法** | 见 §6 |
| C. fine-tune 整个 LLM | ⚠️ 暂缓 | 数据不够（无 mode 标注 spoken corpus） |

## 6. B 路线的最小数据需求

要做 mode_encoder 14-dim 向量 → CosyVoice 风格的可控注入，**必须**有：
- **1–10 小时 mode 标注的普通话 spoken sentence 语料**（不要 sustained vowel）
- 模式覆盖 4 模式都有，每个 mode ≥ 50 句
- 标注者具备 CVT/发声基础

**目前 Hinrichs 数据全是 sustained vowel + 4 名歌手**，**不能直接喂 B 路线**。必须：

### 选项 B1：用 Hinrichs 音频作为 CosyVoice 的 `prompt_audio`（zero-shot）

- 已知 Hinrichs 4-mode 标注 + 验证过 mode_encoder 一致
- CosyVoice 用其作为 `speaker prompt` 时能不能继承 mode？  
- **之前我们已经测过：答案是 mode collapse 到 Neutral**（见 §xxx）
- 失败原因：CosyVoice 的 speaker prompt 只吸收 timbre，不吸收 laryngeal posture

### 选项 B2：fine-tune CosyVoice

- 需要 mode 标注 spoken corpus → 没有 → ❌

### 选项 B3：训练一个 "mode → instruct text" 的中间模型

- 把 mode_encoder 输出映射到自然语言指令（"以明亮鼻音高调说话"）
- 让 CosyVoice-Instruct 走它熟悉的 instruct 通道
- **不修改 CosyVoice 权重**，训一个 small mapping model
- 数据需求：1k–10k 对（mode vector, instruct text）→ 可合成

### 选项 B4：放弃 TTS 路线，换 SVS（DiffSinger/TechSinger）

- TechSinger 有 Technique Detector，类似 mode_encoder 的下游
- 数据需求：score + lyrics + technique label → DiffSinger 已经有这种数据
- 见 `paper/notes/Tier_A_core/guo2025techsinger.md`

## 7. 文件清单

- `CosyVoice/cvt_acoustic_map.py`：12 个 wav 一次性生成
- `CosyVoice/audit_acoustic_map.py`：算法审计（F0 / HNR / LUFS / spectral tilt）
- `CosyVoice/plot_acoustic_map.py`：画 4 维 bar 图
- `CosyVoice/outputs/cvt_acoustic_map/audit.csv`：原始数字
- `CosyVoice/outputs/cvt_acoustic_map/acoustic_map.png`：可视化

## 8. 参考与下一步

- **下一步**：把 mode_encoder 14-dim + 文本 → CosyVoice 自然语言 instruct 的小映射模型做出来（B3 路线）
- 这条路线可以让 mode_encoder 真正"驱动"已有 TTS，**不修改 CosyVoice 权重**
- 训练数据：用 Hinrichs 4-mode 标注 → 用 LLM 生成 1k 句（mode, instruct text）对
- 这是 B 路线里数据需求**最低**、验证**最快**的路径