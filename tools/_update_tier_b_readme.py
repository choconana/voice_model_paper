"""Update Tier_B/README.md to add 03_conditioning_methods row + sync total counts."""
import re
from pathlib import Path

p = Path(r"d:\projects\codes\voice_models\paper\notes\Tier_B\README.md")
text = p.read_text(encoding="utf-8")

# Update total count
text = text.replace(
    "**总数**：20 篇（精读日期 2026-07-13）。",
    "**总数**：23 篇（精读日期 2026-07-21，新增 3 篇 conditioning 方法论通用方法：Perez 2018 FiLM / Houlsby 2019 Adapter / Pasad 2023 SSL layer-wise）。",
)

# Insert new subdirectory row right after 03_singing_technique_detection row.
# Match the original row template.
old_row = "| `03_singing_technique_detection/` | §19.G VocalSet ML | 1 | **歌唱技巧自动检测** — PrimaDNN' (J-POP 9 技巧) |\n"
new_block = (
    old_row
    + "| `05_conditioning_methods/` | §19.Y 新增 (conditioning 方法论) | 3 | **通用 conditioning 方法论** — FiLM 注入 / Adapter bottleneck / SSL layer-wise 诊断 (用于 CVT mode 注入 TechSinger / DiffSinger / HuBERT) |\n"
)
if old_row in text:
    text = text.replace(old_row, new_block, 1)
    print("Inserted 05_conditioning_methods row")
else:
    # try alternative spacing
    alt = re.search(r"\| `03_singing_technique_detection/` \| §19\.G VocalSet ML \| \d+ \|.*\|\n", text)
    if alt:
        text = text[:alt.end()] + "| `05_conditioning_methods/` | §19.Y 新增 (conditioning 方法论) | 3 | **通用 conditioning 方法论** — FiLM 注入 / Adapter bottleneck / SSL layer-wise 诊断 (用于 CVT mode 注入 TechSinger / DiffSinger / HuBERT) |\n" + text[alt.end():]
        print("Inserted via regex")
    else:
        print("WARNING: could not find 03 row", flush=1)

p.write_text(text, encoding="utf-8")
print("OK")
