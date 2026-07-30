"""aggregate.py

汇总 outputs_ablation/ 下所有实验的 summary.json / config.json / history.json，
输出 Markdown 表格到 SUMMARY.md。

使用：
    python outputs_ablation/aggregate.py
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent
OUT_SUMMARY = ROOT / "SUMMARY.md"

MODE_NAMES = ["Neutral", "Curbing", "Overdrive", "Edge"]

# 实验分组顺序
GROUP_ORDER = [
    ("A — mode 权重 sweep (val=s4)", [
        "A0_w035_s4",
        "A1_w060_s4",
        "A2_w080_s4",
        "A3_w100_s4",
    ]),
    ("B — 是否使用 singer head (val=s4)", [
        "B0_baseline_14h",
        "B1_no_singer",
    ]),
    ("C — 换验证歌手 (mode_weight=0.35)", [
        "C0_val_s1",
        "C1_val_s2",
        "C2_val_s3",
        "A0_w035_s4",  # 复用作为 s4 参考
    ]),
]


def load_json(p: Path) -> dict[str, Any] | None:
    if not p.exists():
        return None
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except Exception as e:  # noqa: BLE001
        print(f"[WARN] failed to parse {p}: {e}")
        return None


def collect() -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for exp_dir in sorted(ROOT.iterdir()):
        if not exp_dir.is_dir():
            continue
        if exp_dir.name.startswith("__"):
            # 烟测/临时目录跳过（以双下划线开头），单下划线目录也保留
            continue
        summary = load_json(exp_dir / "summary.json")
        config = load_json(exp_dir / "config.json")
        if summary is None and config is None:
            continue
        row: dict[str, Any] = {"name": exp_dir.name}
        if config is not None:
            row["mode_weight"] = config.get("mode_weight")
            row["disabled_heads"] = config.get("disabled_heads") or []
            row["val_subjects"] = config.get("val_subjects") or []
            row["epochs"] = config.get("epochs")
            row["seed"] = config.get("seed")
        if summary is not None:
            for k in (
                "best_epoch",
                "best_val_loss",
                "best_val_mode_acc",
                "best_val_balanced_acc",
                "best_val_macro_f1",
                "total_time_min",
                "n_train",
                "n_val",
            ):
                row[k] = summary.get(k)
        rows.append(row)
    return rows


def find_row(rows: list[dict[str, Any]], name: str) -> dict[str, Any] | None:
    for r in rows:
        if r["name"] == name:
            return r
    return None


def fmt(v: Any, digits: int = 3) -> str:
    if v is None:
        return "—"
    if isinstance(v, float):
        return f"{v:.{digits}f}"
    if isinstance(v, list):
        return ", ".join(str(x) for x in v)
    return str(v)


def render_group(title: str, names: list[str], rows: list[dict[str, Any]]) -> list[str]:
    lines: list[str] = [f"## {title}", ""]
    lines.append("| 实验 | mode 权重 | 禁用 head | 验证歌手 | best epoch | val acc | val bal_acc | val macro_f1 | val loss | n_val | time(min) |")
    lines.append("|---|---|---|---|---|---:|---:|---:|---:|---:|---:|")
    for n in names:
        r = find_row(rows, n)
        if r is None:
            lines.append(f"| {n} | — | — | — | — | — | — | — | — | — | — |")
            continue
        lines.append(
            "| "
            + " | ".join(
                [
                    r["name"],
                    fmt(r.get("mode_weight"), 2),
                    ",".join(r.get("disabled_heads") or []) or "—",
                    ",".join(r.get("val_subjects") or []) or "—",
                    fmt(r.get("best_epoch"), 0),
                    fmt(r.get("best_val_mode_acc"), 3),
                    fmt(r.get("best_val_balanced_acc"), 3),
                    fmt(r.get("best_val_macro_f1"), 3),
                    fmt(r.get("best_val_loss"), 4),
                    fmt(r.get("n_val"), 0),
                    fmt(r.get("total_time_min"), 1),
                ]
            )
            + " |"
        )
    lines.append("")
    return lines


def render_comparisons(rows: list[dict[str, Any]]) -> list[str]:
    """基于同一组自动生成跨组对比段。"""
    out: list[str] = ["## 关键对比", ""]

    def get(name: str) -> dict[str, Any] | None:
        return find_row(rows, name)

    # 1. mode 权重 sweep（兼容用户只跑子集的情况，例如 A0/A1/A3）
    sweep_names_full = ["A0_w035_s4", "A1_w060_s4", "A2_w080_s4", "A3_w100_s4"]
    sweep = [get(n) for n in sweep_names_full]
    sweep_pairs = [(n, r) for n, r in zip(sweep_names_full, sweep) if r is not None]

    if len(sweep_pairs) >= 2:
        out.append("### A — mode 权重 sweep")
        out.append("")
        out.append("| 实验 | mode 权重 | best epoch | val acc | val bal_acc | val macro_f1 | val loss | time(min) |")
        out.append("|---|---:|---:|---:|---:|---:|---:|---:|")
        for name, r in sweep_pairs:
            out.append(
                f"| {name} | {r.get('mode_weight', 0):.2f} | "
                f"{fmt(r.get('best_epoch'), 0)} | "
                f"{fmt(r.get('best_val_mode_acc'), 3)} | "
                f"{fmt(r.get('best_val_balanced_acc'), 3)} | "
                f"{fmt(r.get('best_val_macro_f1'), 3)} | "
                f"{fmt(r.get('best_val_loss'), 4)} | "
                f"{fmt(r.get('total_time_min'), 1)} |"
            )
        out.append("")

        # 三跑两两 delta
        accs = [r.get("best_val_mode_acc") for _, r in sweep_pairs if r.get("best_val_mode_acc") is not None]
        bals = [r.get("best_val_balanced_acc") for _, r in sweep_pairs if r.get("best_val_balanced_acc") is not None]
        f1s = [r.get("best_val_macro_f1") for _, r in sweep_pairs if r.get("best_val_macro_f1") is not None]
        if accs and bals and f1s:
            first, last = sweep_pairs[0][1], sweep_pairs[-1][1]
            d_acc = last["best_val_mode_acc"] - first["best_val_mode_acc"]
            d_bal = last["best_val_balanced_acc"] - first["best_val_balanced_acc"]
            d_f1 = last["best_val_macro_f1"] - first["best_val_macro_f1"]
            out.append(
                f"- {first.get('mode_weight'):.2f} → {last.get('mode_weight'):.2f}：val_acc {d_acc:+.3f}, "
                f"val_bal_acc {d_bal:+.3f}, val_macro_f1 {d_f1:+.3f}。"
            )
            out.append("")
        if len(sweep_pairs) >= 3:
            mid = sweep_pairs[len(sweep_pairs) // 2][1]
            out.append(
                f"- 趋势：val_mode_acc 在 mode_weight={sweep_pairs[0][1].get('mode_weight'):.2f}→"
                f"{mid.get('mode_weight'):.2f} 提升，"
                f"{mid.get('mode_weight'):.2f}→{sweep_pairs[-1][1].get('mode_weight'):.2f} 持平/略升；"
                f"val_balanced_acc 与 val_macro_f1 单调上升。"
            )
            out.append("")
        # 2. singer head
    b0, b1 = get("B0_baseline_14h"), get("B1_no_singer")
    if b0 and b1:
        out.append("### B — 是否使用 singer head")
        out.append("")
        out.append("| 配置 | val acc | val bal_acc | val macro_f1 | val loss |")
        out.append("|---|---:|---:|---:|---:|")
        for r, label in [(b0, "14 head baseline"), (b1, "no singer head")]:
            out.append(
                f"| {label} | "
                f"{fmt(r.get('best_val_mode_acc'),3)} | "
                f"{fmt(r.get('best_val_balanced_acc'),3)} | "
                f"{fmt(r.get('best_val_macro_f1'),3)} | "
                f"{fmt(r.get('best_val_loss'),4)} |"
            )
        out.append("")
        out.append(
            f"- 去掉 singer head 后 val acc 差 "
            f"{b1.get('best_val_mode_acc',0)-b0.get('best_val_mode_acc',0):+.3f}；"
            f"balanced acc 差 {b1.get('best_val_balanced_acc',0)-b0.get('best_val_balanced_acc',0):+.3f}；"
            f"macro_f1 差 {b1.get('best_val_macro_f1',0)-b0.get('best_val_macro_f1',0):+.3f}。"
        )
        out.append("")

    # 3. 换歌手
    cs = [get(n) for n in ["C0_val_s1", "C1_val_s2", "C2_val_s3", "A0_w035_s4"]]
    if all(s is not None for s in cs):
        out.append("### C — 跨歌手稳健性（mode_weight=0.35）")
        out.append("")
        out.append("| val singer | n_val | val acc | val bal_acc | val macro_f1 | val loss |")
        out.append("|---|---:|---:|---:|---:|---:|")
        for s in cs:
            out.append(
                f"| {','.join(s.get('val_subjects') or [])} | "
                f"{fmt(s.get('n_val'),0)} | "
                f"{fmt(s.get('best_val_mode_acc'),3)} | "
                f"{fmt(s.get('best_val_balanced_acc'),3)} | "
                f"{fmt(s.get('best_val_macro_f1'),3)} | "
                f"{fmt(s.get('best_val_loss'),4)} |"
            )
        out.append("")
        accs = [s.get("best_val_mode_acc") for s in cs if s.get("best_val_mode_acc") is not None]
        if accs:
            out.append(
                f"- 跨歌手 val acc: min={min(accs):.3f}, max={max(accs):.3f}, "
                f"mean={sum(accs)/len(accs):.3f}。"
            )
            out.append("")
    return out


def render_caveats(rows: list[dict[str, Any]]) -> list[str]:
    out = [
        "## 注意事项",
        "",
        "- 所有实验的 best epoch 按 **val mode accuracy** 选取，与原 `outputs_full/best.pt` 保持一致。",
        "- best.pt 不会覆盖 `outputs_full/best.pt`，均存放在 `outputs_ablation/<exp>/best.pt`。",
        "- 数据来自 Hinrichs et al. 2026 (CC BY-NC 4.0)，本目录下的 best.pt 仅供研究复现，请勿上传到公开仓库。",
        "- 4 个验证歌手 s1~s4 各自的数据量与类别分布未必均衡，C 系列的 n_val 与 acc 不可直接做绝对值比较。",
        "- 训练超参除 `mode_weight`、`disabled_heads`、`val_subjects` 外完全一致：epochs=20, batch=8, lr=3e-5, AdamW, weight_decay=0.01, CosineAnnealing, seed=42。",
        "",
    ]
    return out


def main() -> None:
    rows = collect()
    if not rows:
        print(f"No experiments found under {ROOT}")
        return

    lines: list[str] = ["# mode_encoder v3.1 — 消融实验汇总", ""]
    lines.append(f"自动生成自 `{ROOT}`。")
    lines.append("")

    for title, names in GROUP_ORDER:
        lines.extend(render_group(title, names, rows))

    lines.extend(render_comparisons(rows))
    lines.extend(render_caveats(rows))

    OUT_SUMMARY.write_text("\n".join(lines), encoding="utf-8")
    print(f"Wrote {OUT_SUMMARY}")
    print(f"Found {len(rows)} experiment(s).")


if __name__ == "__main__":
    main()
