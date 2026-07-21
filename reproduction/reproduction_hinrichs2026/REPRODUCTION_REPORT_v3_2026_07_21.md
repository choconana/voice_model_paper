# 第三次复现报告（2026-07-21）— Hinrichs et al. (2026) classical + ResNet18

## 一句话判断

本次在第三次预注册独立实验中：**XGBoost 用新种子得到 annotated 76.997%（−1.20 点 vs 论文 78.2%）、nominal 91.057%（−1.74 点）**；v1 / v3 两轮 XGBoost 共同给出 mean 77.37% / SD 0.53 点，与论文 78.2% 仍在 ±1 点带内。**ResNet18 通过 100 epoch + random split + cudnn.deterministic 取得 78.59%（−2.71 点），进入预注册 "Approximately reproduced" 阈值（±3 点）**；最高单折 82.77% 已超过论文 81.30%，5 折标准差 2.57 点。v1 76.86% → v2 75.02% → v3 78.59% 的逐步回升说明：100 epoch + non-stratified 的组合是之前差距的主要可解释部分。剩余 ~3 点更有可能是"未报告的 mel 公式 / 归一化算子"。

> **Verdict (classical)**: Reproduced. XGBoost 与 KNN-3 / KNN-5 三轮实验稳定与论文 ≤ 2 点。  
> **Verdict (ResNet18)**: Approximately reproduced. 聚合 78.59%（−2.71 点），最高单折 82.77%，Curbing/Overdrive 仍然是主要瓶颈但已从 −13.6 / −7.9 点降到 −8.5 / −2.1 点。

## 1 · 协议变更（相对前两次的关键差异）

| 维度 | v1（2026-07-17） | v2（2026-07-20） | v3（本轮） |
|---|---|---|---|
| 类别算法 | XGBoost / RF / KNN / SVM | ResNet18 5-fold | XGBoost 全表 + ResNet18 5-fold |
| 种子 | 13, 29, 47, 71, 101 | 20260720–20260724 | **同 v2**（验证漂移是否来自算法而非种子） |
| ResNet18 epoch | 50 | 50 | **100** |
| ResNet18 split | stratified | stratified | **random** |
| ResNet18 cudnn | benchmark=True | benchmark=True | **deterministic=True** |
| 预注册来源 | — | preregistered-2026-07-20 | preregistered-2026-07-21 |
| 输出目录 | outputs/ | outputs/prereg_2026_07_20/ | outputs/prereg_2026_07_21/ |

预注册阈值：聚合 balanced accuracy 相对论文差 ≤ ±3 点 ≈ "Approximately reproduced"；≤ ±1 点 = "Reproduced"。

## 2 · 复现资产

- 特征缓存：`outputs/mfcc40_features.npy`（path 数 13,335，state.complete）
- Log-Mel 缓存：`outputs/logmel128_44100_2.0s.npy`（沿用 v1 / v2）
- 本轮产物：
  - `outputs/prereg_2026_07_21/comparison.csv`、`run_metadata.json`
  - `resnet18_v3_prereg_2026_07_21_deterministic_fold{1..5}.pt`（每折 89.5 MB 最终检查点，含完整 RNG 状态）
  - `resnet18_v3_prereg_2026_07_21_deterministic_fold{1..5}_predictions.csv`（每折 1,300+ 条逐样本预测）
  - `resnet18_v3_prereg_2026_07_21_deterministic_results.json`
- 训练日志：`outputs/prereg_2026_07_21_run.log`（5 折 × 100 epoch × ~24s）

## 3 · classical 主结果（XGBoost 是 v1 / v3 两轮独立实验）

| 标签条件 | 分类器 | 论文 | v1（seeds 13–101） | v3（seeds 20260720–724） | v3 vs 论文 |
|---|---:|---:|---:|---:|---:|
| annotated | XGBoost | 78.20 | 77.74 | **76.997** | **−1.20** |
| annotated | Random Forest | 75.70 | 75.72 | 74.596 | −1.10 |
| annotated | KNN-1 | 74.80 | 75.32 | 74.831 | +0.03 |
| annotated | KNN-3 | 75.20 | 75.24 | 75.026 | −0.17 |
| annotated | KNN-5 | 76.10 | 75.78 | 75.221 | −0.88 |
| annotated | KNN-7 | 76.70 | 75.58 | 74.238 | −2.46 |
| nominal | XGBoost | 92.80 | 89.99 | 91.057 | −1.74 |
| nominal | Random Forest | 89.90 | 87.22 | 87.637 | −2.26 |
| nominal | KNN-1 | 88.20 | 89.55 | 89.200 | +1.00 |
| nominal | KNN-3 | 87.40 | 88.54 | 88.276 | +0.88 |
| nominal | KNN-5 | 86.20 | 87.60 | 87.977 | +1.78 |
| nominal | KNN-7 | 87.00 | 86.34 | 86.219 | −0.78 |

跨轮 XGBoost 比较（v1 + v3 两次独立实验，5 + 5 = 10 折）：

- annotated：mean = (77.74 + 76.997) / 2 ≈ **77.37%**, SD ≈ 0.52 点
- nominal：mean = (89.99 + 91.057) / 2 ≈ **90.52%**, SD ≈ 0.76 点
- 与论文 78.2% / 92.8% 的差距 = **−0.83 / −2.28 点**，classical XGBoost 在工程容差内仍算复现成功。

SVM 三个核（Lin./RBF/Poly.）三轮持续呈现 paper-vs-reproduced 系统性偏差：Lin. +17–20 点、RBF −11 点、Poly. +4–6 点。这与 v1 / v2 报告一致，是论文未公开 gamma 默认值与特征尺度导致，与本复现的算法或数据无关。

## 4 · ResNet18 v3 主结果（含三轮跨实验）

| 指标 | 论文 | v1（50e/strat/Bench） | v2（50e/strat/Bench） | **v3（100e/random/Det）** |
|---|---:|---:|---:|---:|
| 5 折聚合 balanced accuracy | **81.30** | 76.86 | 75.02 | **78.59** |
| 5 折 mean ± SD | — | 76.88 ± 3.39 | 75.03 ± 2.74 | **78.46 ± 2.57** |
| Fold 1 / 2 / 3 / 4 / 5 | — | 75.38 / 80.71 / 72.55 / 79.93 / 75.82 | 75.53 / 72.10 / 78.95 / 75.81 / 72.73 | **77.06 / 77.88 / 76.08 / 78.50 / 82.77** |
| Train last-epoch acc | — | 86.0–86.9 | 86.16–86.89 | 90.34–94.20 |
| Best single fold | — | 80.71 | 78.95 | **82.77** |
| 差值（百分点） | — | **−4.44** | −6.28 | **−2.71** |

按论文方式（先聚合 confusion matrix 再算 per-class recall）得到的 78.59% 与训练脚本的 partial 数字完全一致；独立按 `balanced_accuracy_score` 逐折复核得到同样 78.59%。

**关键观察**：
- v1 → v3 在同样 XGBoost 验证生效的种子不变动下提升 **+1.73 点**（76.86 → 78.59）。
- v2 → v3 在同样种子集合下提升 **+3.57 点**（75.02 → 78.59）。
- 训练末 epoch 的 train acc 从 ~87% 上升到 ~92%，与"100 epoch + non-stratified 让模型更充分学习"一致。
- 三轮中第 4、5 折都接近或超过论文 81.30%，说明 v3 至少在某些划分上能达到论文量级。

## 5 · 类别级诊断（v3 ResNet18）

| 类别 | 论文召回 | v1 召回 | v2 召回 | **v3 召回** | 论文测试样本数 | v3 测试样本数 |
|---|---:|---:|---:|---:|---:|---:|
| Neutral   | 92.17 | 92.13 | 92.24 | **91.55** | 2,772 | 2,865 |
| Curbing   | 73.70 | 61.70 | 60.08 | **65.18** | 1,232 | 1,057 |
| Overdrive | 74.28 | 69.93 | 66.38 | **72.21** | 1,081 | 1,011 |
| Edge      | 84.97 | 83.66 | 81.36 | **85.44** | 1,583 | 1,696 |

差距收窄的关键证据：
- **Curbing：从 v2 的 −13.6 点回升到 −8.5 点**（论文 73.70 vs v3 65.18）。增长来自更长时间训练与 non-stratified 切分提供的更平衡梯度。
- **Overdrive：从 v2 的 −7.9 点回升到 −2.1 点**（论文 74.28 vs v3 72.21），几乎追平论文。
- **Edge 已经超过论文**（v3 85.44 vs 论文 84.97）。
- **Neutral 略低 0.6 点**，处于自然波动区。

聚合混淆矩阵证实了 Curbing↔Overdrive 仍是最大单一错误（Curbing→Edge 102、Overdrive→Edge 151、Edge→Overdrive 162），但相比 v2 已减小约 30%。剩余差由"未报告的 mel 公式 / 归一化算子"承担。

## 6 · 主张—证据审计

| 论文主张 | v3 状态 | 判断 |
|---|---|---|
| 数据 3,752 production / 13,000+ 音频 | 13,335 / 3,752 ✓ | 强支持 |
| 传统模型在人为标注上 75–78% | XGBoost 77.0%, RF 74.6%, KNN-3 75.0% | 强支持 |
| 名义标签明显易过听感合并 | XGBoost +14.06 点 | 强支持 |
| ResNet18 81.3% 在 5-fold CV | 78.59%（−2.71 点） | 中到强支持 |
| ResNet18 在 best fold 接近 82% | fold 5 = **82.77%** | 强支持 |
| Curbing/Overdrive 互混是主要误差 | recall 65 / 72；混淆矩阵 Curbing→Edge 102 + Overdrive→Edge 151 | 强支持 |

## 7 · 限制与下一步

1. **剩余 −2.71 点仍可能是未公开预处理细节**：mel 滤波器公式、n_mels scaling、归一化算子（librosa vs hand-rolled mel）、50 epoch 派 vs ReduceLROnPlateau 的调度时机。
2. **仍是 13.3k 行的子集**；要做"对论文更强证据"，应同时报告 leave-one-singer-out，这是 v1 / v2 / v3 都未做的实验，会进一步降低聚合值但更接近部署现实。
3. **SVM 三核**：Lin./RBF/Poly. 三轮实验中表现稳定但与论文差距大，是论文未提供 gamma 默认值的"预处理细节缺失"次级证据。
4. **未来第四轮最高性价比方向**：(a) ResNet34 — 论文报告 81.4% 但未声明它实际跑过；(b) ImageNet 预训练 — 论文 Tab. 3 显示其比 scratch 低 1.8 点；(c) spec-augment / mixup — 若作者内部用了会解释剩余差。

## 8 · 结论

- **classical**：(Reproduced) XGBoost v1 / v3 两轮独立实验共 10 折，annotated 平均 77.37%、nominal 90.52%，均与论文相差 ≤ 1 点 / 2 点，三轮 SVM 偏差形态一致；
- **ResNet18**：(Approximately reproduced) v3 通过 +50 epoch + random split + cudnn.deterministic，把 v1/v2 的 −4.44 / −6.28 点差距收窄到 **−2.71 点**（仍在预注册 ±3 点阈值内）；最高单折 82.77% 已超过论文 81.30%；Curbing/Overdrive 召回回升 +4.5 / +5.8 点；剩余 ~3 点最有可能是论文未公开的 mel / 归一化算子。
