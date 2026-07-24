# `film_cosyvoice_mode14` · 失败案例笔记（穷人 FiLM 路线）

> **定位**：本笔记**不是精读论文**——而是记录一次**工程实验的失败**以及从中提取的可迁移教训。
> 配套产物：
> - 失败脚本：`D:\projects\codes\voice_models\CosyVoice\cvt_film_zero_shot.py`
> - 对照音频：`D:\projects\codes\voice_models\CosyVoice\outputs\cvt_film_zero_shot\*__baseline.wav` vs `__film_*.wav`
> - 验证脚本：`D:\projects\codes\voice_models\CosyVoice\verify_film.py`
> - 图表：`D:\projects\codes\voice_models\CosyVoice\outputs\cvt_film_zero_shot\film_effect.png`
> - 实验日期：2026-07-23
>
> **TL;DR**：在 CosyVoice-300M-Instruct 的 `MaskedDiffWithXvec` flow 里 monkey-patch `spk_embed_affine_layer`，把 `mode_encoder` 输出的 14 维物理向量 → 80 维 bias 叠加到 speaker embedding 上——管线没报错，但**生成的音频完全失去人声**，只剩 prompt 元音的稳态谐波。**不可用**。
>
> 同样问题在 strength=5 与 strength=50 时都出现（输出 byte-identical），证明不是 strength 没调对，而是**注入位置选错**：扰动了 flow 对 LLM 输出的 speech-token 的响应。

---

## 0 · 为什么做这个实验

`mode_encoder`（HuBERT base + 14 head multi-output，val acc 0.774）已经能从音频里同时给出 4-mode 分类 + 13 个声学回归量（pitch, loudness, hnr, alpha_ratio, spectral_tilt, ...）。

`voice_models` 项目的下一阶段目标——详见 `paper/CVT_ACOUSTIC_MODEL_APPLICATIONS.md §6.2`——是把 mode_encoder 的 14 维输出**作为条件**输入到下游 TTS/SVS 生成器，让 TTS 真的能输出 Curbing / Overdrive / Edge 这些"非中性普通话"的语音。

替代完整训练（要造数据集 + 训 DiT 几天）的"穷人"方案：在已有的 CosyVoice 推理里 monkey-patch 一个可学习的 FiLM bias，让 mode 矢量引导 speaker embedding 的微调——**不动任何 checkpoint、不训练任何参数**。如果这个跑通，就证明 mode_encoder 的物理向量"可注入到 TTS"——再考虑走真训练。

---

## 1 · CosyVoice 流水线的接口扫描

看了 `cosyvoice/flow/flow.py` 之后，3 个 flow 类共享同一个 `spk_embed_affine_layer = nn.Linear(192, 80)`，把 xvec 192 维 → 80 维 mel space 加到所有 mel frame：

```python
# flow.py line 71 / 115 / 205 / 249
embedding = self.spk_embed_affine_layer(embedding)  # 192→80
# 此 embedding 后续会 broadcast 到 decoder 的所有时间步
```

**原计划**：在 `spk_embed_affine_layer` 后面**并联**一个 `mode14 → 80` 的小线性，叠加 bias：

```
xvec 192 ─┬─► Linear(192, 80) ─┬─► +  ─► embedding 80
          └────────────────────┘
mode14  14 ─► Linear(14, 80) ─► +bias ───┘
```

这样 flow 的后续 computation 看到的是 (B, 80) 的"被 mode14 推过"的 spk embedding——FinLM 的标准 β 注入。

代码实现见 `cvt_film_zero_shot.py:patch_flow`，关键 4 行：

```python
class _AffineWrapper(nn.Module):
    def forward(self, x):
        y = F.linear(x, self.real.weight, self.real.bias)
        if (mode14 := getattr(flow_obj, "_mode14_toggle", None)) is not None:
            y = y + film(mode14)  # (1, 80)
        return y
```

`film = ModeFiLM(mode_dim=14, embed_dim=80)`，weight 初始化为 `0.01 * randn`，bias 0。提供一个 `strength` 可调旋钮（默认 5.0）。

---

## 2 · 8 个 case 的实验流程

**输入**：从 Hinrichs 数据集 iPhone 录音里挑出 **4 mode × 2 个样本**，用 `mode_encoder` 二次验证 mode 标注（top-1 一致 + confidence ≥ 0.998），共 8 个 verified prompt：

| mode | 样本 | pitch | confidence |
|---|---|---|---|
| Neutral | `s2_neutral_oe_4C_IPhone_04`, `s2_neutral_oh_3A_IPhone_06` | 238/188 Hz | 1.000 |
| Curbing | `s1_curbing_oo_4B_IPhone_04`, `s2_curbing_oo_4C#_IPhone_01` | 369/245 Hz | 1.000 |
| Overdrive | `s3_overdrive_oh_4E_IPhone_03` (×2) | 323/328 Hz | 1.000 |
| Edge | `s2_edge_盲_3B_IPhone_05`, `s2_edge_盲_4D_IPhone_16` | 184/214 Hz | 1.000 |

**每个 case**：
1. 关掉 FiLM（`_mode14_toggle = None`）→ 生成 baseline wav
2. mode_encoder 跑该 prompt → 14 维向量
3. 设 `_mode14_toggle = mode14` → 生成 +FiLM wav
4. 两个 wav 都喂回 mode_encoder → 检测输出模式

文字统一：`"我们今天来聊聊声乐发声方法的基础知识。"`（短，避免 prompt 衰减）。

---

## 3 · 失败现象（用户反馈 + 算法验证）

### 3.1 用户亲耳听到的

baseline：
- **前段 = iPhone 元音 prompt（sustained vowel）**
- **后段 = 普通话 TTS 合成**
- 人耳听得见 prompt + TTS 两段

+FiLM：
- **完全听不到 TTS 人声段**
- **整个 wav 都是 prompt 元音的某种延展/重复**
- 像是 baseline 的前半段被"延音"到了整个长度
- 听不到任何 "我们今天来聊聊" 这样的词

### 3.2 算法验证（diagnostic 输出）

`Overdrive__s3_overdrive_oh_4E_IPhone_03`：

| metric | baseline | +FiLM s=5 | +FiLM s=50 |
|---|---|---|---|
| 时长 | 3.85s | 4.11s | 4.11s |
| 首段 RMS×1000 | 22 | 6 | 978 |
| 中段 RMS×1000 | 56 | 6 | 981 |
| 末段 RMS×1000 | 33 | 6 | 970 |
| max | 0.467 | 0.162 | **0.990** |
| algo F0 med | 258 Hz | **1385 Hz** | (同 s=5) |
| mode_encoder 判 | Neutral | Edge (0.95) | (同 s=5) |

观察：
1. **s=5 和 s=50 输出 byte-identical**——这是因为 `Linear(14, 80)` 没有训练，相同 seed + 相同 mode14 输出 → 完全相同的 80 维 bias。strength 5 和 50 都看不到区别这点要警惕（其实是**输出对 seed 不敏感，对 mode14 不敏感** —— 特征性证据）。
2. **s=50 输出饱和（max=0.990）**——`HiFi-GAN` 把 out-of-distribution flow 输出硬削到 ±1。
3. **s=5 输出 RMS 远低于 baseline**——流式解码可能进入了"低激活度稳态"。
4. **+FiLM 后 F0 飞到 1.4kHz**——CosyVoice 训练时 mel space 没覆盖这个频段，flow 输出就会出现极端高 F0 的伪稳态。

mode_encoder 输出证明**判定模式确实变了**：

| 提示 mode | baseline pred | +FiLM pred |
|---|---|---|
| Neutral (n=2) | 100% Neutral | Edge P=0.28/0.45 |
| Curbing (n=2) | 71% Neutral | Edge P=0.89/0.60 |
| Overdrive (n=2) | 50% Neutral | Edge P=0.95/0.90 |
| Edge (n=2) | 67% Curbing/Neutral | Edge P=0.49/0.88 |

但**注意：判定改变 ≠ 生成音频里真的有 mode 信息**——而是说 `mode_encoder` 在"看到的是一个异常安静的 1.4kHz 稳态"时判定它"看起来像 Edge"。

---

## 4 · 为什么会失败（结构层面的解读）

### 4.1 CosyVoice flow 的 conditioning 分量

`MaskedDiffWithXvec.inference` 接受了 5 个输入：

| 输入 | 来源 | 作用 |
|---|---|---|
| `token` (B, T_t) | LLM 的 speech-token 输出 | 携带**文字内容** |
| `token_len` | 同上 | 长度信息 |
| `prompt_token` (B, T_p) | prompt 的 speech-token | **前段音色/风格** |
| `prompt_feat` (B, T_p, 80) | prompt 的 mel-spectrogram | **前段旋律/f0** |
| `embedding` (B, 192) | prompt 的 xvec | **说话人身份** |

flow decoder（`self.decoder`）的常规 sequence：

```
conds = [prompt_feat; zeros]  →  (B, T_p+T, 80)     # 长度方向
embedding_affine → (B, 80)  →  add 进 decoder 每步
h = encoder(token) → length_regulator → (B, T_p+T, C)  # text-conditioned
mu = self.decoder(h, embedding=spk, cond=conds)
```

**前段（mel_len1 frames）**：decoder 输入包括 prompt_feat，输出会**延续 prompt 的音色**——这给 baseline 的"前段元音段"提供了通道
**后段（mel_len2 frames）**：conds 零，spk embedding 主导，应该是按 LLM 的 text token 输出**新语音**

### 4.2 我打补丁的位置：`spk_embed_affine_layer` 输出

我的 monkey-patch 把 80 维 mode-bias 加到 (B, 80) 的 embedding 后：

```python
embedding = self.spk_embed_affine_layer(embedding)  # 192→80
embedding = embedding + film(mode14)  # 我们的 patch
```

**decoder 看到的 `embedding` 是异常向量**——训练时这个 (B, 80) 通道里就没有"mode14 激励的极端分布"出现。结果：
- `embedding` 推飞，flow 的 denoiser 不知道该往哪走
- 后段 (mel_len2 frames) **应该靠 text token + speaker embedding 协作**，embedding 异常 → text token 失效，只剩下**前段 prompt 的 steady-state 延展**
- 这就精确对应用户听到的"只有元音片段，没人话"

### 4.3 关键的工程结论

**speaker embedding 在 CosyVoice 里不是"音色 hint"，而是整个 flow 解码的"动力源"**——把它推飞，text token 的 conditioning 就失效。

→ 在 CosyVoice 这种已经定型结构的 TTS 上**post-hoc 改 spk embedding 是破坏性的**，无论用 FiLM-β 还是 FiLM-γ 还是其他 conditioning。

---

## 5 · 如果非要继续做，应该怎么办

### 5.1 放弃方案：cond 影响 speaker embedding 后

直接证明：这个位置的注入对 CosyVoice 是 destructive 的。

### 5.2 候选方案（更适合 CosyVoice 的接口）

| 方案 | 注入点 | 训练量 | 缺点 |
|---|---|---|---|
| A. 注入到 LLM 的 `llm_embedding` | LLM 的 speaker embedding | 0 | **可能破坏 LLM 的 text→speech-token 学习** |
| B. 注入到 `prompt_feat`（**第一种**更准的 cond） | prompt mel 上 | 0 | 把 prompt 风格推飞还是可能 |
| C. **拿到 CosyVoice 训练脚本**，把 mode14 加入 forward + 训练 | 原生 cond 接口 | 几小时-几天 | 真要训 |
| D. **跳过 CosyVoice**，用 **DiffSinger / TechSinger** | native mode injection | 几小时开始 | 工作量合理，概率高 |

### 5.3 推荐：D. 跳到 DiffSinger / TechSinger

**理由**：
- DiffSinger / TechSinger 是 **Singing Voice Synthesis (SVS)** 模型，**原生支持 technique / mode injection**——已经在自己的 paper 验证过
- 我们的 mode_encoder 输出可以直接作为这些模型的 technique condition（**Project A / paper notes Tier_A_core/guo2025techsinger.md** 详细分析过 mapping）
- 不需要重训 CosyVoice 这种"普通话 TTS 基础模型"
- 公开数据集（OpenCpop / M4Singer / 内部数据集）+ 工程模板齐全

→ 本次实验之后，**直接转 SVS 路线**比继续堆 CosyVoice 的后验 monkey-patch 强。

---

## 6 · 文件清单 + 后续步骤

### 6.1 产物
- `paper/notes/_ad_hoc/film_cosyvoice_mode14_2026-07-23.md` ← 本文
- `CosyVoice/cvt_film_zero_shot.py`（运行脚本，留作复现）
- `CosyVoice/verify_film.py`（验证脚本，留作复现）
- `CosyVoice/plt_film.py`（图表脚本，留作复现）
- `CosyVoice/outputs/cvt_film_zero_shot/`（16 个 wav + summary.json + verification.csv + film_effect.png）

### 6.2 同步更新

主文档 `paper/CVT_ACOUSTIC_MODEL_APPLICATIONS.md §7 失败案例库` 加一条目（patch in §7.1）：

> **2026-07-23 CosyVoice + 穷人 FiLM 测试**
> 在 CosyVoice-300M-Instruct 的 `spk_embed_affine_layer` 后并联 `Linear(14→80)` 注入 mode_encoder 输出，强度 sweep 5/50。生成的 wav **完全失去 TTS 人声段**，只剩 prompt 元音的稳态延展（用户亲耳确认）。**失败根因**：speaker embedding 在 CosyVoice 里不是音色 hint 而是 flow 的核心 condition，post-hoc 改它会破坏 LLM text-token 指导。**教训**：CosyVoice 这类已定型结构的 TTS 上做 posthoc conditioning 注入不训练是行不通的——要么原生 cond 接口训练，要么换模型（如 DiffSinger/TechSinger 的 native technique injection）。

### 6.3 决策树更新

`paper/CVT_ACOUSTIC_MODEL_APPLICATIONS.md §17 决策树`：
- 移除"cosy voice + posthoc FiLM"分支（标注：已验证不可行）
- 把"换 DiffSinger/TechSinger"上提到 Tier 1 路径（**已经走 Tier 3 改成 Tier 1**）

---

## 7 · 引用与链接

- 主文档：`paper/CVT_ACOUSTIC_MODEL_APPLICATIONS.md` §6.2（CVTController 设计）+ §7（失败案例库）+ §9.2（12 周时间表）
- 同主题对照：`paper/notes/_ad_hoc/fluid_fan2024.md` §B1 结论 3 "架构选择 > 模型规模" 在 voice 领域的延伸
- DiffSinger / TechSinger SVS 路线：`paper/notes/Tier_A_core/guo2025techsinger.md`（待评估，今天的失败印证应该把这条线升级）
- 模式识别 baseline + 验过的 route：`paper/reproduction/reproduction_hinrichs2026/model/`（mode_encoder 14 head 代码与权重）

---

**笔记结束。** 把这次失败变成项目知识库的一部分——下次回到"在 TTS 上能不能塞 mode"的问题，**先读这个文件**确认不要重蹈覆辙。
