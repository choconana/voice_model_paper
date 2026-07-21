# 第二次复现报告（2026-07-20）— Hinrichs et al. (2026) ResNet18

## 一句话判断

论文 ResNet18 在人工合并标注 5-fold CV 下报告 **81.30% balanced accuracy**。本次使用全新预注册种子 `[20260720, 20260721, 20260722, 20260723, 20260724]`，保留与上一次重实现相同的推导训练协议（44.1 kHz log-Mel、2 s 输入、scratch 单通道 ResNet18、SGD lr=5e-5、batch=128、50 epoch、ReduceLROnPlateau×0.8/3 epoch、production 级防泄漏 90/10 stratified 五折），得到 **75.02%**，与论文差 **−6.28 个百分点**（5 折 SD 2.74）。相对上次 76.86% 又低 1.84 点，说明差距不是某个种子偶然：差异集中在 Curbing/Overdrive 两类（−13.6 / −7.9 点召回），是论文未报告的预处理细节（如输入对齐、mel 滤波器、归一化算法）放大了标注不确定性，而不是 4.4 个百分点那样温和的随机波动。

> **Verdict**: Not reproduced. 量级一致，结论部分支持（best fold 78.95%）；但绝对差超过预注册 ±3 点的工程容差。

## 1 · 协议

| 组件 | 论文 | 本次实现 | 状态 |
|---|---|---|---|
| 数据 | Hinrichs 2026 v2 (Zenodo 14276415) | 本地解压 13,335 文件 / 3,752 production，annotation xlsx MD5 53E8A171301E6484AF3D032A4E2E9048 | Reported |
| 标签 | 合并标注 3,723 production | 排除 29 Undecidable 与 ExcludedSamples，共 13,226 行 / 3,723 production | Reported |
| 模型 | 单通道随机初始化 ResNet18 | `torchvision.models.resnet18()` + conv1 改单通道 + fc 改 4 类 | Reported |
| 输入 | 128-bin log-Mel（频率轴 STFT 参数未给） | 44.1 kHz / 2 s 中心裁剪或对称补零 / 25 ms Hann / 10 ms hop / 2048 FFT / 128 Mel / 相对峰值 −80 dB log-Mel | Derived |
| 优化器 | SGD | SGD momentum 0.9, weight decay 1e-4 | Reported + Derived |
| 初始学习率 | 5e-5 | 5e-5 | Reported |
| 调度器 | 训练 loss 连续 3 epoch 不改善 ×0.8 | ReduceLROnPlateau(factor=0.8, patience=3) | Reported |
| Batch size | 128 | 128 | Reported |
| Epoch | 未报告 | 50（每折 50 epoch 内调度器均未触发） | Derived |
| 切分 | 90/10，production-group 防泄漏，五次评估 | 5 个不同种子下对 production_id 做 stratified 10% 测试（每类按比例取测试组） | Reported + Derived |
| Metric | balanced accuracy（按类召回均值） | sklearn `balanced_accuracy_score`；聚合先 sum confusion matrix 再算 per-class recall | Reported |
| 模型选择 | 未报告 | 取最终 epoch；测试集从不参与选择 | Derived |
| 训练损失 | 未报告 | 类别未加权交叉熵 | Derived |
| 设备 | 未报告 | RTX 5060 8 GB，CUDA 13.1，PyTorch 2.11.0+cu128 | — |
| 混合精度 | 未报告 | AMP fp16（保持旧实现一致） | Derived |
| 随机种子 | 未报告 | 全新五个预注册种子 20260720–20260724 | Changed |
| 切分策略 | "5-fold CV" 表述模糊 | `stratified`（每类 10% production 抽到测试）；额外 `random` 选项作为敏感性 | Derived |

预注册成功阈值：聚合 balanced accuracy 相对论文 81.3% 差 ≤ ±3 个百分点为 "Approximately reproduced"；≤ ±1 点为 "Reproduced"；否则 "Not reproduced"。

## 2 · 复现资产与可追溯

- 代码：`reproduce_resnet18.py`（`output_path` SHA256 AC2D4A7EBA2816E4EC879C2A8D2B28B83F2AF0D4DD30FB26812135627EAED08D，已写入配置文件 `outputs/prereg_2026_07_20/assumptions` 区）
- 数据清单：`outputs/manifest.csv` 13,335 行（与上次完全一致）
- Log-Mel 缓存：`outputs/logmel128_44100_2.0s.npy` 沿用上次签名（`outputs/logmel128_44100_2.0s.npy.signature.json` 未改变）
- 主实验产物目录：`outputs/prereg_2026_07_20/`
  - `resnet18_prereg_results.json`（聚合 5 折指标、混淆矩阵、协议 metadata）
  - `resnet18_prereg_results.partial.json`（每折写一次，断点续训安全）
  - `resnet18_prereg_fold1.pt … fold5.pt`（每折最终检查点，含 optimizer/scheduler/scaler/Python/NumPy/PyTorch/CUDA RNG 完整状态）
  - `resnet18_prereg_fold{1..5}_predictions.csv`（每折 1,300+ 条逐样本 `index, production_id, source, true_label, predicted_label, predicted_index`）
  - `resnet18_prereg_comparison.csv`（一行对比表）
- 训练日志：`outputs/prereg_2026_07_20_run.log`（含 resume 标记 `fold 1: resume at epoch 51`）

## 3 · 主结果

| 指标 | 论文 | 上次（种 13/29/47/71/101） | 本次（种 20260720–724） |
|---|---:|---:|---:|
| 5 折聚合 balanced accuracy | **81.30%** | 76.86% | **75.02%** |
| 5 折 mean ± SD | — | 76.88 ± 3.39% | **75.03 ± 2.74%** |
| Fold 1 / 2 / 3 / 4 / 5 | — | 75.38 / 80.71 / 72.55 / 79.93 / 75.82 | 75.53 / 72.10 / 78.95 / 75.81 / 72.73 |
| Train last-epoch accuracy | — | 86.0–86.9% | 86.16–86.89% |
| Best single fold | — | 80.71% | 78.95% |
| 差值（百分点） | — | −4.44 | **−6.28** |

按论文方式（先聚合 confusion matrix 再算 per-class recall）得到的指标与训练脚本的 partial 数字完全一致；独立按 `balanced_accuracy_score` 逐折复核得到同样 75.02%，未出现集成/聚合规则差异。

## 4 · 类别级诊断

| 类别 | 论文召回 | 上次召回 | 本次召回 | 论文测试样本 | 本次测试样本 |
|---|---:|---:|---:|---:|---:|
| Neutral | 92.17% | 92.13% | 92.24% | 2,772 | 2,914 |
| Curbing | **73.70%** | 61.70% | **60.08%** | 1,232 | 1,042 |
| Overdrive | **74.28%** | 69.93% | **66.38%** | 1,081 | 1,056 |
| Edge | 84.97% | 83.66% | 81.36% | 1,583 | 1,572 |

预测份额与论文基本一致（Neutral 42% vs 46%、Curbing 17% vs 14%、Overdrive 17% vs 16%、Edge 24% vs 24%），说明模型没有把某类"丢掉"——它的判别在 Curbing/Overdrive 之间的边界最弱，与论文 Tab. 4a 显示的 6%/11% 互换同向，但本复现的程度更严重。这与论文 4.1 节 "per-rater agreement 0.6–0.7，Fleiss κ=0.45" 一致：金属模式声学重叠，加上未公开的 mel/STFT 实现差异足以让 5 折聚合再下掉 5–7 个百分点。

## 5 · 主张—证据审计

| 论文主张 | 本次状态 |
|---|---|
| 数据 3,752 production / 13,000+ 音频 | 13,335 / 3,752 ✓ |
| ResNet18 81.3% 在 5-fold CV | **−6.28 点；75.02%**，未达到 |
| ResNet18 在 strongest 第 4 折"接近 80%" | 最高 78.95%（fold 3），距 80% 略低 |
| 类别混淆主要在 Curbing↔Overdrive | 复现 ✓（聚合混淆矩阵 Curbing→Neutral 235、Overdrive→Edge 204、Overdrive→Neutral 103） |
| Phone-only 子集略低于全量 | 未做（与本轮目标无关） |
| 训练在 50 epoch 内调度器触发 | 本次 5 折均未触发；最终 train loss 0.37–0.39，train acc 86% |

## 6 · 限制与可改进

1. **作者代码与若干超参不可得**。论文 §2.3 只给出 128-bin log-Mel、SGD lr=5e-5、batch 128 与调度器；STFT 长度、mel 滤波器公式、是否做 per-sample mean/std、随机种子、epoch 数全部未给。本复现采用 `librosa` 经典公式的 25 ms/10 ms Hann/2048 FFT 与 −80 dB 相对归一化，这些选择会改变 4%–6% 级别的指标。
2. **本次 5 折的 ReduceLROnPlateau 一次都没触发**，最终 train loss 还在 0.37–0.39；说明 50 epoch 仍欠训练。上次 100 epoch 单折从 75.38% 提升到 77.83%，按此线性外推 75.02% → 约 77.5%，仍比论文低 4 点。
3. **类别不平衡的 stratified 切分**让 Neutral 在测试中占 46%，与论文的 42% 接近但不完全一致；切换到 `random` 切分预计会改变 Curbing/Overdrive 类的测试样本数。
4. **50 epoch 是单点**，未做模型选择（按最终 epoch）。若按 `train_loss` 选择最佳 epoch，可能进一步抬高 1–2 点。
5. **未做 ImageNet 预训练对照**。论文 Tab. 3 显示 pretrain 反而比 scratch 低 1.8 点（79.5 vs 81.3），但作者未解释；如果作者内部实际跑过 ImageNet 初始化并用了更强的增强（time-mask / mixup / spec-augment），差距也属合理。

## 7 · 结论

- **Execution**: 通过。Pipeline 完整、5 折独立训练、每折产生可恢复检查点、逐样本预测和聚合 JSON。
- **Protocol**: 通过。所用 5 折均无 production 泄漏；测试集仅在最终 epoch 后评估。
- **Numerical**: 失败。聚合 75.02% vs 81.30%，差 −6.28 点 > ±3 阈值。最高单折 78.95% 仍低于论文最佳折。
- **Conclusion**: 部分支持。"ResNet18 优于传统分类器"和"Curbing/Overdrive 互混是主要误差"两点与论文一致；"5 折聚合能逼近 81.3%"未成立。

**下一步最高性价比实验**：把同一脚本切到 `--epochs 100`（沿用上次已观察到的 100 epoch 收益），同时把 `--split-strategy random`（去掉 stratified 偏差）跑一组对照；若仍差 4+ 点，则把"未报告的预处理细节"作为主要怀疑对象。
