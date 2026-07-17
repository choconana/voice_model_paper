from pathlib import Path

pdfs_dir = Path('d:/projects/codes/voice_models/paper/notes/_pdfs')
target_pdfs = [
    'aaen2017overdrive_edge_belting.pdf',  # = mcglashan2017overdrive_edge task #1
    'aaen2017curbing_metallic_inbetween.pdf',  # = thuesen2017curbing task #2
    'access2023phonation_mps.pdf',  # task #10
    'aaen2017rough_effects.pdf',
    'aaen2019air_added.pdf',
    'aaen2021extreme_effects.pdf',
    'aaen2022extreme_vocals_health.pdf',
    'aaen2024timbre_assessment.pdf',
    'aaen2024density_tilt.pdf',
    'aaen2024effects_taxonomy.pdf',
]
print('PDF status:')
print('-' * 70)
total_size = 0
success_count = 0
for n in target_pdfs:
    p = pdfs_dir / n
    if p.exists():
        size_kb = p.stat().st_size / 1024
        total_size += size_kb
        success_count += 1
        print(f'  OK     {n:<55} {size_kb:>8.1f} KB')
    else:
        print(f'  MISS   {n:<55}        -- KB')
print('-' * 70)
print(f'PDFs found: {success_count} / {len(target_pdfs)}')
print(f'Total PDF size: {total_size/1024:.2f} MB')

# also list any other PDFs in dir
all_pdfs = sorted(pdfs_dir.glob('*.pdf'))
print(f'\nAll PDFs in _pdfs/ ({len(all_pdfs)}):')
for p in all_pdfs:
    size_kb = p.stat().st_size / 1024
    print(f'  {p.name:<60} {size_kb:>8.1f} KB')
