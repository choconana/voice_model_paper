from pathlib import Path

notes = [
    'aaen2017overdrive_edge_belting.md',  # task list mcglashan2017overdrive_edge — project uses aaen naming
    'thuesen2017curbing_metallic_inbetween.md',
    'aaen2017rough_vocal_effects.md',
    'aaen2019air_added.md',
    'aaen2021extreme_effects.md',
    'aaen2022extreme_vocals_health.md',
    'aaen2024timbre_assessment.md',
    'aaen2024density_tilt.md',
    'aaen2024effects_taxonomy.md',
    'access2023phonation_mps.md',
]
base = Path('d:/projects/codes/voice_models/paper/notes/Tier_A_core')
total_lines = 0
total_bytes = 0
print('File                                                  Lines    Bytes  Status')
print('-' * 80)
for n in notes:
    p = base / n
    if p.exists():
        lines = len(p.read_text(encoding='utf-8').splitlines())
        bytes_ = p.stat().st_size
        if lines >= 200:
            ok = 'OK'
        elif lines >= 5:
            ok = 'PARTIAL'
        else:
            ok = 'FAIL'
        total_lines += lines
        total_bytes += bytes_
        print(f'{n:<55} {lines:>6} {bytes_:>8}  {ok}')
    else:
        print(f'{n:<55}      -        -  MISSING')
print('-' * 80)
print(f'TOTAL: {total_lines} lines, {total_bytes/1024:.1f} KB across {len(notes)} files')
