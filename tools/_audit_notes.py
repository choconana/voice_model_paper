# -*- coding: utf-8 -*-
"""审计 Top25 笔记的'元信息卡 + 摘要 + 结构'完备性"""
import os, re

keys = ['engel2020ddsp','hsu2021hubert','lipman2023flowmatching','le2023voicebox','song2023dspgan','zhang2024tcsinger','zhang2024stylesinger','zhang2024gtsinger','shi2024ace','mert2023',
        'reddy2024wsn_phonation','liu2025vocal_strain','alku2011gif_review','kreiman2012voice_quality','garellek2016voice_quality',
        'aaen2017overdrive_edge_belting','thuesen2017curbing_metallic_inbetween','aaen2017rough_vocal_effects','aaen2019air_added','aaen2021extreme_effects','aaen2022extreme_vocals_health','aaen2024timbre_assessment','aaen2024density_tilt','aaen2024effects_taxonomy','access2023phonation_mps']

print('=== 笔记的元信息卡+摘要+结构 完备性审计 ===')
print()
print('%-40s | %-4s | %-4s | %-7s | %-6s' % ('key', 'title', 'src', 'abs_cn', 'struct'))
print('-'*80)
for k in keys:
    path = None
    for d in ['notes/Tier_A_core/', 'notes/Tier_B/02_glottal_source_fundamentals/', 'notes/_md/']:
        p = d + k + '.md'
        if os.path.exists(p):
            path = p; break
    if not path:
        print('%-40s | MISSING' % k)
        continue
    txt = open(path, encoding='utf-8').read()
    head = txt[:3000]
    has_title = bool(re.search(r'(?i)(Title)|## 0 ', head)) or 'Title' in head[:1500]
    has_source = bool(re.search(r'(Venue|Journal|DOI|arXiv|Source|来源)', head))
    has_abs_cn = bool(re.search(r'摘要|翻译', txt[:8000]))
    has_abs_en = bool(re.search(r'(?i)Abstract', head))
    has_struct = bool(re.search(r'(?i)(Structure|Outline|Sections|Paper organization|论文结构|本论文结构|论文组织)', head))
    m_t = 'OK' if has_title else 'XX'
    m_s = 'OK' if has_source else 'XX'
    m_a = 'OK' if has_abs_cn else ('PF' if has_abs_en else 'XX')
    m_o = 'OK' if has_struct else 'XX'
    print('%-40s | %-4s | %-4s | %-7s | %-6s' % (k, m_t, m_s, m_a, m_o))