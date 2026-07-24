# TechSinger 本地 technique 扫描 → mode_encoder（2026-07-24）

> **定位**：扩展实验。本地跑通 `stage1+stage2+HiFiGAN_NSF`，**同歌词/同音符/同歌手**扫 9 种 technique，再用 Hinrichs 训的 `mode_encoder` 反查。  
> 承接：`techsinger_cvt_demo_probe_2026-07-23.md`（官方 demo 反查，全 Neutral）。

## 协议

- **曲目**：`Chinese#ZH-Tenor-1#Mixed_Voice_and_Falsetto#听海#Control_Group#0012`（12 ph，短句）
- **spk_id**：34（ZHEN bilingual 默认表）
- **cfg_scale**：1.0（官方默认）
- **成功规则（事前）**：
  1. 离散 argmax hit-rate 不作主结论（已知域偏移）
  2. **主指标**：相对 `control` 的 `Δp_metal`（Overdrive+Edge）与 `ΔHNR` / `Δα`
  3. 期望方向：breathy → p_metal↓ / HNR↑；pharyngeal / mixed_strong → p_metal↑

## 资产与修复

| 项 | 状态 |
|---|---|
| stage1 / stage2 | ✅ `checkpoints/{stage1,stage2}` |
| HiFi-GAN NSF | ✅ `checkpoints/hifigan`（TCSinger） |
| metadata | ✅ 从 GTSinger Chinese 筛短句并去 `_zh` |
| phone_set | ✅ `ZHEN_checkpoint_phone_set.json` |
| Windows vocoder glob | ✅ 修 `hifigan_nsf.py` basename 解析 |

脚本：`TechSinger/scripts/technique_sweep_cvt.py`  
产物：`TechSinger/outputs/cvt_local_tech_sweep/`

## 结果

### 离散 4-mode（argmax）

**9/9 → Neutral**。argmax hit-rate=0.67 仅因先验宽，**不能当优化证据**。

### 相对 control 的软标签 / 连续量（主结论）

| tech | pred | conf | p_metal | Δp_metal | ΔHNR | Δα | Δpitch |
|---|---|---:|---:|---:|---:|---:|---:|
| control | Neutral | 0.83 | 0.148 | 0 | 0 | 0 | 0 |
| mixed | Neutral | 0.80 | 0.185 | +0.037 | -0.1 | +0.0 | +17 |
| falsetto | Neutral | 0.88 | 0.106 | -0.042 | -0.3 | +0.8 | +18 |
| **breathy** | Neutral | **1.00** | **0.002** | **-0.146** | **+4.0** | **-6.2** | +52 |
| pharyngeal | Neutral | 0.73 | 0.248 | **+0.100** | -0.5 | +1.4 | +9 |
| vibrato | Neutral | 0.65 | 0.330 | **+0.182** | -0.3 | -0.5 | -21 |
| strong | Neutral | 0.94 | 0.047 | -0.101 | -0.2 | +0.7 | +26 |
| **mixed_strong** | Neutral | **0.54** | **0.421** | **+0.273** | -0.8 | +0.3 | -1 |
| breathy_weak | Neutral | 0.99 | 0.002 | -0.146 | +3.7 | -6.2 | +49 |

## 解释

1. **argmax 仍塌缩**：歌声域 vs 元音域，离散头不可用——与 demo PoC 一致。  
2. **软标签有可分结构（新发现）**：
   - breathy / breathy_weak：p_metal≈0，HNR↑，α↓ → **气声方向可测**
   - mixed_strong：p_metal **0.42**（相对 control +0.27），Neutral conf 降到 0.54 → **金属/用力方向可测**
   - pharyngeal：p_metal +0.10，方向对但弱于 mixed_strong
3. **strong 单独反而 p_metal↓**：说明 TechSinger `strong` ≠ CVT Overdrive；或单标签编码弱于 `mixed+strong` 组合。  
4. **因此**：CVT 不是“测不出 TechSinger”，而是 **必须用 soft-prob / 连续头，不能用 argmax Acc**。

## Verdict（对「CVT 能优化到什么程度」）

| 问题 | 本地扫描后的答案 |
|---|---|
| TechSinger technique 是否在声学上动得到？ | **是**（breathy / mixed_strong 效应清晰） |
| 现成 mode_encoder 能否当裁判？ | **离散头否；软标签/HNR/α 可以作代理指标** |
| 优化幅度现在能量化吗？ | **代理量可量化**；真 MOS-C / technique Acc 仍要歌声域 mode 头或人工听评 |
| 下一步最高杠杆 | 用 GTSinger 伪标微调 mode 头，或把 `p_metal`/`HNR` 当 TechSinger 训练辅助损失做小对照 |

## 听感文件

`TechSinger/outputs/cvt_local_tech_sweep/wavs/{control,breathy,mixed_strong,...}.wav`
