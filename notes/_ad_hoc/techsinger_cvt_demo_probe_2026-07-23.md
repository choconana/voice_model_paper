# TechSinger demo → mode_encoder 反查 PoC（2026-07-23）

> **定位**：扩展实验（Extension），**不是** TechSinger 完整复现。  
> 本地缺 `checkpoints/` 与 `metadata.json`，无法当晚跑官方 `inference/techsinger.py` technique 扫描。  
> 改用作者 demo 页已发布的 **technique-controlled wav**，喂给项目 `mode_encoder`（Hinrichs 元音训，val acc 0.774）。

## 协议

- **Claim 被测**：TechSinger 的 technique 空间是否已在声学上投影到 CVT 4-mode（至少方向正确）。
- **映射先验**（来自 `guo2025techsinger.md`）：
  - breathy / mixed → Neutral | Curbing
  - mixed+strong / pharyngeal → Overdrive | Edge
- **成功规则（事前）**：prompt 组 hit-rate ≥ 0.75 **且** strong 条件相对 breathy 在 Overdrive/Edge 概率或 α-ratio 上可分。
- **产物**：
  - `TechSinger/outputs/cvt_demo_probe/results.csv`
  - `TechSinger/outputs/cvt_demo_probe/wavs/`
  - 脚本：`TechSinger/scripts/cvt_demo_mode_probe.py`

## 结果摘要

### A. Prompt-guided TechSinger（已知 technique）

| id | tech | pred mode | conf | pitch | HNR | α-ratio | 先验 |
|---|---|---|---:|---:|---:|---:|---|
| prompt_breathy_zh | breathy | **Neutral** | 0.99 | 235 | 13.5 | -32.8 | HIT |
| prompt_mixed_tenor_zh | mixed | **Neutral** | 1.00 | 214 | 18.2 | -37.2 | HIT |
| prompt_mixed_strong_zh | mixed+strong | **Neutral** | 0.98 | 195 | 13.9 | -34.6 | **MISS**（期望 OD/Edge） |
| prompt_vibrato_en | vibrato | Neutral | 0.64 | 196 | 10.8 | -27.2 | HIT（弱先验）；**p_Edge=0.33** |

**离散 4-mode hit-rate = 3/4 = 75%**，但几乎全是「落在 Neutral 宽先验」——**不能证明 technique→mode 可辨**。

### B. 同曲跨系统（GT section 0000，mix-heavy）

DiffSinger / VISinger2 / StyleSinger / TechSinger / GT **全部 Neutral，conf≈1.00**。α-ratio 仅在 -36～-40 间小幅差，**TechSinger 在 CVT mode 空间不突出**。

## 解释（失败归因）

1. **域偏移（主因）**：mode_encoder 训在 **Hinrichs sustained vowel**；demo 是 **乐句级歌声**。离散头塌到 Neutral 是预期风险，不是 TechSinger「没有 technique」。
2. **标签不对齐**：TechSinger `mixed/strong/breathy` ≠ CVT `Neutral/Curbing/Overdrive/Edge`；strong≠Overdrive 的物理定义。
3. **弱连续信号**：vibrato 样本出现 **p_Edge≈0.33**（其余样本 Edge≈0），说明连续/软标签也许比 argmax mode 更有用——但尚不足以当优化指标。

## 可行性门（对照 reproduce skill）

| 项 | 状态 |
|---|---|
| 官方 demo 音频 | ✅ 可用 |
| mode_encoder ckpt | ✅ 本地有 |
| TechSinger 本地推理权重 | ❌ 缺（已后台拉 `verstar/TechSinger`） |
| GTSinger metadata 推理输入 | ❌ 缺 |
| 本 PoC 判决 | **CONDITIONAL**：能跑反查；**不能**据此宣称「CVT 已优化 TechSinger」 |

## 下一步（按性价比）

1. **等 HF ckpt 下完** → 本地同歌词 technique 扫描（control/breathy/strong/pharyngeal）+ 同一反查。  
2. **用 GTSinger 伪标/子集微调 mode_encoder**（或只训 mode 头）→ 专治歌声域 Neutral 塌缩。  
3. 评测改报：**mode soft-prob + α/HNR 效应量**，不要只报 argmax Acc。

## Verdict

> **当晚可证伪的点**：拿「元音训的 CVT 分类器」直接当 TechSinger 技法裁判 → **不行（离散头全 Neutral）**。  
> **仍成立的产品叙事**：CVT 要优化 TechSinger，必须先解决 **歌声域 mode 监督**，再谈替换 Detector / 加 4-mode 条件；否则优化幅度测不出来。
