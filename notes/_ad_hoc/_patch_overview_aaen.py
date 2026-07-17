import io, re
p = r'd:\projects\codes\voice_models\paper\CVT_EVT_LITERATURE_SURVEY.md'
with io.open(p, 'r', encoding='utf-8') as f:
    t = f.read()

# Patch 1: §2 必读核心表格 #8 mcglashan2017overdrive_edge 行
old1 = "| 8 | `mcglashan2017overdrive_edge` | McGlashan et al., *Overdrive/Edge as Belting Refiners* | Edge/OD 声学/喉镜/EGG 实证 |"
new1 = "| 8 | `mcglashan2017overdrive_edge` | McGlashan, Aaen Thuesen & Sadolin (2017), *Overdrive/Edge as Belting Refiners* | **5 维 (audio+lar+LTAS+EGG+MDVP) 4 H 全 reject**; Edge ventricular 覆盖声带 52/72 vs OD 29/72; LTAS 男 2.5-5.1 kHz p≈0.00 + 女 2.4-3.2 kHz p≈0.00-0.005; F1 不区分 (coincide); 详见 `notes/Tier_A_core/aaen2017overdrive_edge_belting.md` |"
assert old1 in t, 'patch1 anchor not found'
t = t.replace(old1, new1)

# Patch 2: §6 表格中 mcglashan 行
old2 = "| `mcglashan2017overdrive_edge` | 2017 | Edge 比 Overdrive 更紧；LTAS 第 9 谐波后能量差异显著 |"
new2 = "| `mcglashan2017overdrive_edge` | 2017 | **paired within-subject**: 20 歌手 (10M+10F) × 2 mode × 1 vowel [ɛ] × 1 pitch (C4/B4); **4 H 全 reject** (4 维均显著); 喉部 7 解剖位点 Edge 全 > OD (29-66/72); LTAS 男 2531-5094Hz / 女 2375-3219Hz; Shimmer/Jitter/HNR/NNE/SPL 全 p<0.05; F1 频率重合（不区分特征）；CVI funding bias 已作者自评 |"
assert old2 in t, 'patch2 anchor not found'
t = t.replace(old2, new2)

with io.open(p, 'w', encoding='utf-8') as f:
    f.write(t)
print('patched, size:', len(t))