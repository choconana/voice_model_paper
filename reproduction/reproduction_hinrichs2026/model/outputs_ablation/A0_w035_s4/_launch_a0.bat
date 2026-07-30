@echo off
REM Detached launcher for A0 resume.
REM 用 cmd /c start /B 脱离 Cursor 的 job object，使 Cursor 重启不会杀掉训练。

setlocal
set "PYEXE=D:\conda\envs\rvc\python.exe"
set "CWD=D:\projects\codes\voice_models\paper\reproduction\reproduction_hinrichs2026\model"
set "STDOUT=%CWD%\outputs_ablation\A0_w035_s4\run_external.log"
set "STDERR=%CWD%\outputs_ablation\A0_w035_s4\run_external.err"

cd /d "%CWD%"

REM /B：不弹新窗口；脱离当前 console 的 job object；
REM 注意：start /B 仍与调用它的 cmd 在同一 session，下面的 schtasks 方案更彻底。
echo [%date% %time%] launching A0 resume >> "%STDOUT%"

"%PYEXE%" -u train.py ^
  --features ..\v3_1_features\outputs\features_hinrichs_v3_1.parquet ^
  --output-dir outputs_ablation\A0_w035_s4 ^
  --resume-from outputs_ablation\A0_w035_s4 ^
  --epochs 20 ^
  --batch-size 8 ^
  --lr 3e-5 ^
  --num-workers 2 ^
  --val-subjects s4 ^
  --mode-weight 0.35 ^
  --seed 42 ^
  >> "%STDOUT%" 2>> "%STDERR%"

echo [%date% %time%] exit_code=%ERRORLEVEL% >> "%STDOUT%"
endlocal