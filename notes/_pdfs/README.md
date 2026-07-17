# `notes/_pdfs/` — 论文 PDF 集合

本目录的 **PDF 文件本身不通过 git 仓库分发**（总大小约 95 MB，受 GitHub 单文件 100 MB 限制且不利于 clone）。

## 下载方式

### 方式 A：从 GitHub Release 下载压缩包（推荐）

```bash
# 下载最新的 PDF 压缩包（解压到本目录）
python ../tools/download_pdfs.py --release v1.0.0
# 或解压到指定目录
python ../tools/download_pdfs.py --release v1.0.0 --output .
```

### 方式 B：从原始来源重新下载

所有论文都从 arXiv / OpenAccess / 各期刊官方页面获取，URL 列表见 `tools/download_pdfs.py` 里的 `SOURCES` dict。

```bash
python ../tools/download_pdfs.py --from-sources
```

## 文件清单（45 个 PDF/HTML，含 Hinrichs2026 等核心论文）

| bibkey | 文件名 | 大小 |
|---|---|---|
| `aaen2017curbing_metallic_inbetween` | `aaen2017curbing_metallic_inbetween.pdf` | 2.3 MB |
| `aaen2017overdrive_edge_belting` | `aaen2017overdrive_edge_belting.pdf` | 2.2 MB |
| `engel2020ddsp` | `engel2020ddsp.pdf` | 7.4 MB |
| `fluid_fan2024` | `fluid_fan2024.pdf` | 4.3 MB |
| `hinrichs2026cvt_dataset` | `hinrichs2026cvt_dataset.pdf` | 0.6 MB |
| `hsu2021hubert` | `hsu2021hubert.pdf` | 0.4 MB |
| `lipman2023flowmatching` | `lipman2023flowmatching.pdf` | 25.1 MB |
| ... | ... | ... |

完整清单见 `download_pdfs.py` 里的 `SOURCES` dict（约 45 项，合计 95 MB）。

## 校验

下载完成后建议跑 `tools/_verify_pdfs.py` 检查 md5（脚本在 `tools/` 下）。

## 为什么不直接 git add

- 单个文件最大 100 MB，lipman2023flowmatching.pdf 已经 25 MB，未来如有更大文件有超限风险
- 仓库 clone 时间随仓库大小线性增长，95 MB PDF 会让 fresh clone 慢 10×
- 论文 PDF 是"只读参考"，不需要版本控制——git 只跟踪笔记（`.md`）即可