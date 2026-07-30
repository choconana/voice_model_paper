@echo off
REM B1 best.pt 泛化能力测试: 全部 IPhone wav
setlocal
cd /d "%~dp0"
set SCRIPT=%CD%\generalize_iphone.py

echo [gen] launching, start time: %date% %time%

D:\conda\envs\rvc\python.exe "%SCRIPT%"

echo [gen] done at: %date% %time%
endlocal