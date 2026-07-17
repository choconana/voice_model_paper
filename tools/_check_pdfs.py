"""Quick sanity check: list all 10 PDFs and their sizes."""
from pathlib import Path
PDF_DIR = Path(r'D:/projects/codes/voice_models/paper/notes/_pdfs')
keys = ['engel2020ddsp','hsu2021hubert','lipman2023flowmatching','le2023voicebox',
        'song2023dspgan','zhang2024tcsinger','zhang2024stylesinger','zhang2024gtsinger',
        'shi2024ace','mert2023']
total_bytes = 0
for k in keys:
    p = PDF_DIR / f'{k}.pdf'
    if p.exists():
        sz = p.stat().st_size
        total_bytes += sz
        marker = ' OK' if sz > 50_000 else ' SMALL'
        print(f'  [{marker}] {k}: {sz/1024:.1f} KB')
    else:
        print(f'  [MISSING] {k}')
print(f'\nTotal: {total_bytes/1024/1024:.2f} MB across {len(keys)} PDFs')
