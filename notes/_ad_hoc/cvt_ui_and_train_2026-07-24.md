# CVT 词控 UI + 训练质地约束（2026-07-24）

## 做了什么

### 1. UI：用 CVT 词控 TechSinger（桥接，不改主干权重）

| CVT | → TechSinger tech | 默认 cfg |
|---|---|---|
| Neutral | `0` control | 1.0 |
| Curbing | `3` breathy | 2.0 |
| Overdrive | `18` mix+strong | 1.0 |
| Edge | `4` pharyngeal | 1.0 |

- 映射：`TechSinger/cvt_bridge.py`
- Gradio：`scripts/cvt_ui_gradio.py` → http://127.0.0.1:7865
- 批导出：`outputs/cvt_ui_and_train_listen/{Mode}_bridge.wav`

### 2. 训练：CVT 约束质地（轻量 mel filter，不重训 TechSinger）

- 模块：`modules/cvt_mel_filter.py`
- 训练：`scripts/train_cvt_mel_filter.py`（80 step，自生成 bank）
- 权重：`checkpoints/cvt_mel_filter.pt`
- 损失：mode_encoder 软标签 KL + `p_metal` MSE + mel 重建 L1
- 听感：`outputs/cvt_train_filter/listen/{Mode}_before/after.wav`

## 导出对照（bridge vs filter）

目录：`outputs/cvt_ui_and_train_listen/`

| CVT | bridge pred | bridge p_metal | filter pred | filter p_metal |
|---|---|---:|---|---:|
| Neutral | Neutral | 0.191 | Neutral | 0.021 |
| Curbing | Neutral | 0.003 | Neutral | 0.186 |
| Overdrive | Neutral | 0.457 | Neutral | 0.411 |
| Edge | Neutral | 0.266 | **Edge** | **0.514** |

**可读结论**：短训滤器对 **Edge** 方向有效（argmax 从 Neutral→Edge）；Curbing/Overdrive 仍受歌声域 mode_encoder 塌缩限制，但 bridge 的 `p_metal` 已按映射拉开。

## 怎么用

```bash
# UI
cd TechSinger
set PYTHONPATH=.
D:\conda\envs\rvc\python.exe scripts\cvt_ui_gradio.py
# 浏览器打开 http://127.0.0.1:7865

# 只听文件
# bridge: outputs/cvt_ui_and_train_listen/Edge_bridge.wav
# filter: outputs/cvt_ui_and_train_listen/Edge_filter.wav
# train before/after: outputs/cvt_train_filter/listen/
```

## 边界

- 这是 **A 方案**：CVT 作映射 + 旁路滤器，不是原生 4-mode TechSinger。
- 滤器只在短句自举数据上训了 80 step；要更强效果需加长训 / 更多曲目 / 歌声域 mode 头。
