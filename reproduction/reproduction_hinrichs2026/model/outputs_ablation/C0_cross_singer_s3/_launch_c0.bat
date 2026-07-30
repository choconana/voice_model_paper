@echo off
REM C0: 跨说话人实验. val=s3 整个歌手, train=s1+s2+s4
REM mode_weight=0.60 + balanced sampler + subject split
setlocal
cd /d "%~dp0"
set PARQUET=D:\projects\codes\voice_models\paper\reproduction\reproduction_hinrichs2026\v3_1_features\outputs\features_hinrichs_v3_1.parquet
set TRAIN_PY=D:\projects\codes\voice_models\paper\reproduction\reproduction_hinrichs2026\model\train.py
set OUT=%CD%

echo [C0] launching, out = %OUT%
echo [C0] start time: %date% %time%

D:\conda\envs\rvc\python.exe "%TRAIN_PY%" ^
  --features "%PARQUET%" ^
  --output-dir "%OUT%" ^
  --epochs 8 ^
  --batch-size 8 ^
  --num-workers 2 ^
  --split-strategy subject ^
  --val-subjects s3 ^
  --balanced-sampler ^
  --mode-weight 0.60 ^
  --seed 42 ^
  --device cuda

echo [C0] done at: %date% %time%
endlocal