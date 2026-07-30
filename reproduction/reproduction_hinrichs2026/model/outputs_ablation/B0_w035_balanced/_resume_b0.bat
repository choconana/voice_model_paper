@echo off
REM B0 resume: 从 best.pt 续起, 跑 epoch 4-5
setlocal
cd /d "%~dp0"
set PARQUET=D:\projects\codes\voice_models\paper\reproduction\reproduction_hinrichs2026\v3_1_features\outputs\features_hinrichs_v3_1.parquet
set TRAIN_PY=D:\projects\codes\voice_models\paper\reproduction\reproduction_hinrichs2026\model\train.py
set OUT=%CD%

echo [B0 resume] out = %OUT%
echo [B0 resume] start time: %date% %time%

D:\conda\envs\rvc\python.exe "%TRAIN_PY%" ^
  --features "%PARQUET%" ^
  --output-dir "%OUT%" ^
  --epochs 5 ^
  --batch-size 8 ^
  --num-workers 2 ^
  --split-strategy stratified ^
  --val-frac 0.10 ^
  --balanced-sampler ^
  --mode-weight 0.35 ^
  --seed 42 ^
  --device cuda ^
  --resume-from "%OUT%"

echo [B0 resume] done at: %date% %time%
endlocal