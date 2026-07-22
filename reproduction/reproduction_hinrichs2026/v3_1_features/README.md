# v3.1 14 维算法 ground truth 抽取

为 mode_encoder v3.1 训练准备 ground truth。从 Hinrichs 2026 数据集 (13,335 WAV) 抽取 14 维算法 ground truth，不依赖任何人工标注。

## 文件

| 文件 | 用途 |
|---|---|
| `feature_extractors.py` | 14 个 head 的算法实现（pitch / HNR / α-ratio / WSN / MPS / SFFCC / 等） |
| `extract_features_v3_1.py` | 主入口：单进程 + GPU WSN + 断点续跑 + 中间结果保存 |
| `validate_features.py` | 验证脚本：覆盖率 + Kruskal-Wallis mode 区分度 + Spearman 物理一致性 |
| `benchmark_gpu.py` | GPU benchmark: WSN CPU vs GPU |
| `benchmark_gpu_torch.py` | GPU benchmark: ScatteringTorch1D |
| `benchmark_speed.py` | 单线程速度测试（10 WAVs） |
| `benchmark_speed_v2.py` | GPU 加速后单线程速度测试 |

## 14 维 head 对应表

| Head # | 字段 | 算法 | 论文溯源 | 加速 |
|---|---|---|---|---|
| 主任务 | mode_id | Hinrichs annotated label | Hinrichs §4.1 | - |
| 1 | pitch_Hz | parselmouth (Praat) | `kim2018crepe` 等 | - |
| 2 | loudness_dB | pyloudnorm / BS.1770 | Hinrichs §2.3 | - |
| 3 | duration_s | librosa | Hinrichs Fig.2b | - |
| 4 | hnr | parselmouth | `mcglashan2017` §5 | - |
| 5 | spectral_tilt | librosa pyin + FFT | `fant1985lf` | - |
| 6 | lt_high (4 bins) | scipy.signal LTAS | `mcglashan2017` §5, `thuesen2017` §5 | - |
| 7 | alpha_ratio | scipy.signal highpass/lowpass | `sol2023cvt_xgboost` | - |
| 8 | singer_formant | scipy.signal bandpass | `thuesen2017` §5 | - |
| 9 | wsn (64-dim) | **kymatio.torch.Scattering1D** | `reddy2024wsn_phonation` | **🚀 RTX 5060 GPU** |
| 10 | mps (32-dim) | 自定义 FFT | `access2023phonation_mps` | - |
| 11 | sffcc (13-dim) | librosa + scipy DCT | `kadiri2018phonation_sffcc` | - |
| 12 | vowel_ipa | 文件名解析 (MVP) | Hinrichs Tab.1 | - |
| 13 | mic_id | 文件名 mic token | 数据集自带 | - |
| 14 | singer_id | 文件名 s{1,2,3,4} | 数据集自带 | - |

## GPU 加速说明

只有 **WSN (kymatio.torch.Scattering1D)** 能用 GPU：

| 平台 | 单次 WSN | 速度 |
|---|---|---|
| numpy CPU | 295.7ms | 1.0x baseline |
| torch CPU | 510.5ms | 0.58x（更慢） |
| **torch GPU (RTX 5060)** | **181.5ms** | **1.63x vs numpy / 2.8x vs torch-CPU** |

其他 10 个 head 全部是 numpy / scipy / Praat 实现——audio feature extraction 的传统库没有 GPU 加速版本。

## 使用方法

### 1. 跑全量抽取（GPU）

```bash
conda run -n rvc python extract_features_v3_1.py \
  --manifest ../outputs/manifest.csv \
  --output-dir ./outputs \
  --checkpoint-every 500
```

预期时间：~2.7 小时（单进程 + GPU WSN）。

### 2. 断点续跑

如果中断，重新跑会自动检测 intermediate parquet：

```bash
conda run -n rvc python extract_features_v3_1.py \
  --manifest ../outputs/manifest.csv \
  --output-dir ./outputs \
  --checkpoint-every 500 \
  --resume
```

### 3. 验证

```bash
conda run -n rvc python validate_features.py \
  --features ./outputs/features_hinrichs_v3_1.parquet \
  --report ./outputs/validation_report.md
```

### 4. Speed benchmark

```bash
# CPU baseline
conda run -n rvc python benchmark_speed.py

# GPU accelerated
conda run -n rvc python benchmark_speed_v2.py

# WSN 单独 benchmark
conda run -n rvc python benchmark_gpu_torch.py
```

## 输出文件

- `features_hinrichs_v3_1.csv` — 13,335 行 × 131 列（mode + 11 reg + 64+32+13 deep + 3 discrete）
- `features_hinrichs_v3_1.parquet` — 同上 (binary)
- `failed_wavs.csv` — 失败的 WAV + 原因
- `validation_report.md` — 验证报告

## 下一步

mode_encoder 训练时直接读 `features_hinrichs_v3_1.parquet` 作 ground truth。