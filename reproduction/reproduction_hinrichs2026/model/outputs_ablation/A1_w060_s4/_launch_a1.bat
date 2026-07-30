@echo off
REM Detached launcher for A1: mode_weight=0.60, val=s4, 14 head, 20 epochs.
setlocal
set "PYEXE=D:\conda\envs\rvc\python.exe"
set "CWD=D:\projects\codes\voice_models\paper\reproduction\reproduction_hinrichs2026\model"
set "STDOUT=%CWD%\outputs_ablation\A1_w060_s4\run_external.log"
set "STDERR=%CWD%\outputs_ablation\A1_w060_s4\run_external.err"

cd /d "%CWD%"

echo [%date% %time%] launching A1 (mode_weight=0.60) >> "%STDOUT%"

"%PYEXE%" -u train.py ^
  --features ..\v3_1_features\outputs\features_hinrichs_v3_1.parquet ^
  --output-dir outputs_ablation\A1_w060_s4 ^
  --epochs 20 ^
  --batch-size 8 ^
  --lr 3e-5 ^
  --num-workers 2 ^
  --val-subjects s4 ^
  --mode-weight 0.60 ^
  --seed 42 ^
  >> "%STDOUT%" 2>> "%STDERR%"

echo [%date% %time%] exit_code=%ERRORLEVEL% >> "%STDOUT%"
endlocal