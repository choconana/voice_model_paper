@echo off
REM B1 best.pt 在歌曲上跑滑窗推理 + 输出时序概率图
setlocal
cd /d "%~dp0"
set SCRIPT=%CD%\infer_song.py

echo [song] launching, start time: %date% %time%

D:\conda\envs\rvc\python.exe "%SCRIPT%"

echo [song] done at: %date% %time%
endlocal