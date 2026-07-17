# Hinrichs et al. (2026) classical-baseline reproduction

This directory reproduces the non-CNN baselines from **A Dataset for Automatic
Vocal Mode Classification** (EvoMUSART 2026; arXiv:2601.18339v2). The target
comparison is Table 3 of the paper, especially XGBoost with 40 temporally
averaged MFCCs:

- annotated vocal modes: 78.2% balanced accuracy;
- nominal vocal modes: 92.8% balanced accuracy.

The dataset is Zenodo record `10.5281/zenodo.14276415`, version v2, licensed
CC BY-NC 4.0. Do not use the audio commercially.

## Why this is a reimplementation, not an exact rerun

The paper does not publish its training code and does not specify the MFCC frame
settings, exact loudness/energy-normalization operators, random split seeds,
software versions, or the exact meaning of “5-fold cross validation” together
with a 90/10 split. This implementation makes each missing choice explicit and
keeps all microphone recordings of one vocal production in the same partition,
which enforces the paper's central anti-leakage requirement.

## Run

```powershell
python prepare_manifest.py `
  --data-root ..\..\..\data\v3_zenodo_14276415 `
  --output outputs\manifest.csv

python reproduce_classical.py `
  --manifest outputs\manifest.csv `
  --output-dir outputs `
  --jobs 4
```

Outputs:

- `comparison.csv`: paper value, reproduced value, difference, and fold scores;
- `run_metadata.json`: preprocessing, split seeds, versions, and confusion matrices;
- `mfcc40_features.npy`: resumable feature cache (plus path/state sidecars).

## ResNet18 conceptual reimplementation

The paper's 81.3% result can be approximated with `reproduce_resnet18.py`.
Because author training code and several settings are missing, this is explicitly
labelled a conceptual reimplementation. It uses the reported 128-bin log-Mel,
single-channel ResNet18, SGD at `5e-5`, batch 128, factor-0.8 plateau scheduler,
and leakage-safe grouped splits. The default keeps the paper-reported 44.1 kHz
dataset rate and derives a 2048-point FFT from a 25 ms window with a 10 ms hop.
Other derived defaults are a 2 s input, 50 epochs, momentum 0.9 and weight
decay `1e-4`.

```powershell
D:\conda\envs\rvc\python.exe -u reproduce_resnet18.py `
  --manifest outputs\manifest.csv `
  --output-dir outputs `
  --epochs 50 `
  --folds 5
```

The log-Mel cache is resumable. Model-only checkpoints are written at the
configured `--checkpoint-every` interval; resuming one restarts the optimizer,
so the reported five-fold comparison uses uninterrupted 50-epoch runs. Test
data is only evaluated after the final epoch and is never used to select a
checkpoint.

## Leakage rule

`production_id` is the filename with the microphone token removed. All versions
of a production (Behringer, measurement microphone, iPhone, Motorola One) are
assigned together to train or test. A naive file-level split would leak nearly
identical recordings across partitions and inflate accuracy.
