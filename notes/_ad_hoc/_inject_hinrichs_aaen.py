import io, sys
p = r'd:\projects\codes\voice_models\paper\notes\Tier_A_core\hinrichs2026cvt_dataset.md'
sys.stdout.reconfigure(encoding='utf-8')
with io.open(p, 'r', encoding='utf-8') as f:
    t = f.read()
old = '- **↔ 早期奠基**：见 `paper/notes/Tier_A_core/proutskova2013phonation_detection.md`（phonation detection 鼻祖, 2013 JNMR）：**63% 是 phonation 检测在 2013 年的"上界"**——你的 81% 用了 18× 数据 + 端到端 mel-spec + ResNet，进步是真实的。详见 proutskova2013 §5.4 cross-paper baseline 对照表。'
if old not in t:
    sys.stderr.write('anchor not found, t len=' + str(len(t)) + '\n')
    raise SystemExit(1)
add = '\n- **↔ OD vs Edge 喉镜真值**：见 `paper/notes/Tier_A_core/aaen2017overdrive_edge_belting.md`（CVT OD/Edge 学术化起点, 2017 J Voice）：**paired within-subject 20 歌手，5 维评估 4 H 全 reject**——证明 OD 和 Edge 在**声门上结构（supraglottic）**系统性渐进收紧：Edge ventricular folds 覆盖声带 52/72 vs OD 29/72，larynx height 66 vs 38。**重要启示**：OD-Edge 区分**F1 频率重合**（male ~250Hz / female ~500Hz）——所以 **F1 是 OD/Edge 分类的"无用特征"**，必须用 F2-F4 或 EGG/CPP。详见 aaen2017 §5.2 + §6.2 #11.'
t = t.replace(old, old + add)
with io.open(p, 'w', encoding='utf-8') as f:
    f.write(t)
print('injected, size:', len(t))