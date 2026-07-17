import io, sys
sys.stdout.reconfigure(encoding='utf-8')
p1 = r'd:\projects\codes\voice_models\paper\notes\Tier_A_core\sol2023cvt_xgboost.md'
p2 = r'd:\projects\codes\voice_models\paper\notes\Tier_A_core\proutskova2013phonation_detection.md'

# Sol: add cross-link to aaen 2017 after the proutskova link
with io.open(p1, 'r', encoding='utf-8') as f:
    t = f.read()
old1 = '8. **↔ 早期奠基对照**：见 `paper/notes/Tier_A_core/proutskova2013phonation_detection.md` §5.4（phonation detection 鼻祖, 2013 JNMR）：**Sol 76.6% 比 Proutskova 2013 的 65% 进步了 11 个百分点**——但**数据集 + 输入表示 + 模型**全换过（4 模式 32 歌手 14k 样本 vs 1 歌手 763 wavs；手工 α-ratios/26 特征 vs IAIF 6 维；XGBoost vs SVM）—— 进步不是单点突破。详见 proutskova2013 §5.4 cross-paper Table。'
if old1 not in t:
    raise SystemExit('sol anchor not found')
add1 = '\n9. **↔ OD vs Edge 喉镜真值**：见 `paper/notes/Tier_A_core/aaen2017overdrive_edge_belting.md`（CVT OD/Edge 学术化起点, 2017 J Voice）：**paired within-subject 20 歌手，5 维评估 4 H 全 reject**——证明 OD 和 Edge 在**声门上结构（supraglottic）**系统性渐进收紧：Edge ventricular folds 覆盖声带 52/72 vs OD 29/72，larynx height 66 vs 38。**重要启示 for Sol**: Sol 报告 OD-Edge 可能 23% 误识率——本文证明 OD-Edge 在**声门上结构上确实不同**——Sol 的误识不是"标签混淆"，而是**声学特征 F1 重合 + 缺少 LTAS 2.5-5.1 kHz 频段**导致——下一步 Sol 补 α-ratios/LTAS 频段特征预计可降误识 5-8%。详见 aaen2017 §5.4 + §6.2 #11.'
t = t.replace(old1, old1 + add1)
with io.open(p1, 'w', encoding='utf-8') as f:
    f.write(t)
print('sol: injected, size=', len(t))

# Proutskova: add cross-link to aaen 2017 at the very end (after §9)
with io.open(p2, 'r', encoding='utf-8') as f:
    t = f.read()
add2 = '\n\n### 9.6 Cross-link to CVT 实证\n\n- **↔ OD vs Edge 喉镜真值**：见 `paper/notes/Tier_A_core/aaen2017overdrive_edge_belting.md`（CVT OD/Edge 学术化起点, 2017 J Voice）：本文 Proutskova 2013 用 **Sundberg 4-mode (breathy/neutral/flow/pressed)**—— aaen2017 是 **CVT 4-mode (Neutral/Curbing/Overdrive/Edge)**——**mode 体系不同**——但**结论同向**：phonation mode 在**声门上结构（supraglottic）**上确实有可测量的物理差异。**方法学差异**: Proutskova 2013 用 **IAIF + 6 维 glottal 参数 + SVM**（**手工特征 + 经典 ML**）；aaen2017 用 **5 维（audio+lar+LTAS+EGG+MDVP）+ paired t-test**（**多模态 + 经典统计**）。详见 aaen2017 §5.4 + §6.2 #11。\n'
t = t + add2
with io.open(p2, 'w', encoding='utf-8') as f:
    f.write(t)
print('proutskova: appended, size=', len(t))