# train_ablation.ps1
# 串行执行 mode_encoder v3.1 消融实验。
# 用法（在 PowerShell 中）：
#   cd paper\reproduction\reproduction_hinrichs2026\model
#   .\outputs_ablation\train_ablation.ps1 -Epochs 20 -SkipExisting
#
# 注意：
#   - 任何一跑失败会立即退出整个脚本（$ErrorActionPreference='Stop'）。
#   - 使用 -Smoke 只会跑 A0，1 epoch，用来验证脚本与新评估函数。
#   - 8 跑全部启用时，预计 20~26 小时（单 GPU）。

[CmdletBinding()]
param(
    [int]$Epochs = 20,
    [switch]$Smoke,
    [switch]$SkipExisting,
    [string]$Features = "..\v3_1_features\outputs\features_hinrichs_v3_1.parquet",
    [string]$PythonExe = "D:\conda\envs\rvc\python.exe"
)

$ErrorActionPreference = "Stop"
$ScriptRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location (Split-Path -Parent $ScriptRoot)  # 切到 model 目录

$OutputRoot = Join-Path (Get-Location) "outputs_ablation"
New-Item -ItemType Directory -Path $OutputRoot -Force | Out-Null

function Run-Experiment {
    param(
        [string]$Name,
        [string[]]$ValSubjects,
        [double]$ModeWeight,
        [string]$DisabledHeads = "",
        [int]$EpochsLocal
    )
    $expDir = Join-Path $OutputRoot $Name
    $bestPath = Join-Path $expDir "best.pt"
    $summaryPath = Join-Path $expDir "summary.json"

    if ($SkipExisting -and (Test-Path $summaryPath)) {
        Write-Host "[SKIP] $Name (summary.json exists)" -ForegroundColor Yellow
        return
    }
    if (Test-Path $bestPath) {
        Write-Host "[SAFE] removing stale best.pt at $bestPath" -ForegroundColor Yellow
        Remove-Item $bestPath -Force
    }

    New-Item -ItemType Directory -Path $expDir -Force | Out-Null

    Write-Host ""
    Write-Host "=== [RUN] $Name ===" -ForegroundColor Cyan
    Write-Host "  output_dir  : $expDir"
    Write-Host "  val_subjects: $($ValSubjects -join ' ')"
    Write-Host "  mode_weight : $ModeWeight"
    Write-Host "  disabled    : '$DisabledHeads'"
    Write-Host "  epochs      : $EpochsLocal"

    $argList = @(
        "-u", "train.py",
        "--features", $Features,
        "--output-dir", $expDir,
        "--epochs", "$EpochsLocal",
        "--batch-size", "8",
        "--lr", "3e-5",
        "--num-workers", "2",
        "--val-subjects", $ValSubjects,
        "--mode-weight", "$ModeWeight",
        "--seed", "42"
    )
    if ($DisabledHeads) {
        $argList += @("--disabled-heads", $DisabledHeads)
    }

    $t0 = Get-Date
    & $PythonExe @argList
    $exitCode = $LASTEXITCODE
    $elapsed = (Get-Date) - $t0
    Write-Host "[DONE] $Name exit=$exitCode elapsed=$([math]::Round($elapsed.TotalMinutes,1)) min" -ForegroundColor Green
    if ($exitCode -ne 0) {
        throw "Experiment $Name failed with exit code $exitCode"
    }
}

Write-Host "Ablation runner" -ForegroundColor Magenta
Write-Host "  Epochs    = $Epochs"
Write-Host "  Smoke     = $Smoke"
Write-Host "  SkipExist = $SkipExisting"
Write-Host "  Features  = $Features"
Write-Host "  Python    = $PythonExe"
Write-Host "  OutputRoot= $OutputRoot"

# === Smoke 模式：只跑 A0，1 epoch ===
if ($Smoke) {
    Run-Experiment -Name "A0_w035_s4" -ValSubjects @("s4") -ModeWeight 0.35 -EpochsLocal 1
    Write-Host ""
    Write-Host "Smoke run complete." -ForegroundColor Green
    exit 0
}

# === 完整 8 跑 ===
# A 系列：mode 权重 sweep
Run-Experiment -Name "A0_w035_s4"     -ValSubjects @("s4") -ModeWeight 0.35 -EpochsLocal $Epochs
Run-Experiment -Name "A1_w060_s4"     -ValSubjects @("s4") -ModeWeight 0.60 -EpochsLocal $Epochs
Run-Experiment -Name "A2_w080_s4"     -ValSubjects @("s4") -ModeWeight 0.80 -EpochsLocal $Epochs
Run-Experiment -Name "A3_w100_s4"     -ValSubjects @("s4") -ModeWeight 1.00 -EpochsLocal $Epochs

# B 系列：去掉 singer head
# B0 = A0 配置完全相同；B1 把 singer 置 0
Run-Experiment -Name "B0_baseline_14h" -ValSubjects @("s4") -ModeWeight 0.35 -EpochsLocal $Epochs
Run-Experiment -Name "B1_no_singer"    -ValSubjects @("s4") -ModeWeight 0.35 -DisabledHeads "singer" -EpochsLocal $Epochs

# C 系列：换验证歌手，mode_weight=0.35
Run-Experiment -Name "C0_val_s1" -ValSubjects @("s1") -ModeWeight 0.35 -EpochsLocal $Epochs
Run-Experiment -Name "C1_val_s2" -ValSubjects @("s2") -ModeWeight 0.35 -EpochsLocal $Epochs
Run-Experiment -Name "C2_val_s3" -ValSubjects @("s3") -ModeWeight 0.35 -EpochsLocal $Epochs

Write-Host ""
Write-Host "All 8 ablation runs complete." -ForegroundColor Green
