# mode_encoder v3.1 — 消融实验汇总

自动生成自 `D:\projects\codes\voice_models\paper\reproduction\reproduction_hinrichs2026\model\outputs_ablation`。

## A — mode 权重 sweep (val=s4)

| 实验 | mode 权重 | 禁用 head | 验证歌手 | best epoch | val acc | val bal_acc | val macro_f1 | val loss | n_val | time(min) |
|---|---|---|---|---|---:|---:|---:|---:|---:|---:|
| A0_w035_s4 | 0.35 | — | s4 | 1 | 0.775 | 0.616 | 0.632 | 0.4797 | 1965 | 235.2 |
| A1_w060_s4 | 0.60 | — | s4 | 1 | 0.788 | 0.629 | 0.636 | 0.6651 | 1965 | 168.5 |
| A2_w080_s4 | — | — | — | — | — | — | — | — | — | — |
| A3_w100_s4 | 1.00 | — | s4 | 1 | 0.788 | 0.641 | 0.645 | 0.7819 | 1965 | 186.5 |

## B — 是否使用 singer head (val=s4)

| 实验 | mode 权重 | 禁用 head | 验证歌手 | best epoch | val acc | val bal_acc | val macro_f1 | val loss | n_val | time(min) |
|---|---|---|---|---|---:|---:|---:|---:|---:|---:|
| B0_baseline_14h | — | — | — | — | — | — | — | — | — | — |
| B1_no_singer | — | — | — | — | — | — | — | — | — | — |

## C — 换验证歌手 (mode_weight=0.35)

| 实验 | mode 权重 | 禁用 head | 验证歌手 | best epoch | val acc | val bal_acc | val macro_f1 | val loss | n_val | time(min) |
|---|---|---|---|---|---:|---:|---:|---:|---:|---:|
| C0_val_s1 | — | — | — | — | — | — | — | — | — | — |
| C1_val_s2 | — | — | — | — | — | — | — | — | — | — |
| C2_val_s3 | — | — | — | — | — | — | — | — | — | — |
| A0_w035_s4 | 0.35 | — | s4 | 1 | 0.775 | 0.616 | 0.632 | 0.4797 | 1965 | 235.2 |

## 关键对比

### A — mode 权重 sweep

| 实验 | mode 权重 | best epoch | val acc | val bal_acc | val macro_f1 | val loss | time(min) |
|---|---:|---:|---:|---:|---:|---:|---:|
| A0_w035_s4 | 0.35 | 1 | 0.775 | 0.616 | 0.632 | 0.4797 | 235.2 |
| A1_w060_s4 | 0.60 | 1 | 0.788 | 0.629 | 0.636 | 0.6651 | 168.5 |
| A3_w100_s4 | 1.00 | 1 | 0.788 | 0.641 | 0.645 | 0.7819 | 186.5 |

- 0.35 → 1.00：val_acc +0.013, val_bal_acc +0.025, val_macro_f1 +0.014。

- 趋势：val_mode_acc 在 mode_weight=0.35→0.60 提升，0.60→1.00 持平/略升；val_balanced_acc 与 val_macro_f1 单调上升。

## 注意事项

- 所有实验的 best epoch 按 **val mode accuracy** 选取，与原 `outputs_full/best.pt` 保持一致。
- best.pt 不会覆盖 `outputs_full/best.pt`，均存放在 `outputs_ablation/<exp>/best.pt`。
- 数据来自 Hinrichs et al. 2026 (CC BY-NC 4.0)，本目录下的 best.pt 仅供研究复现，请勿上传到公开仓库。
- 4 个验证歌手 s1~s4 各自的数据量与类别分布未必均衡，C 系列的 n_val 与 acc 不可直接做绝对值比较。
- 训练超参除 `mode_weight`、`disabled_heads`、`val_subjects` 外完全一致：epochs=20, batch=8, lr=3e-5, AdamW, weight_decay=0.01, CosineAnnealing, seed=42。
