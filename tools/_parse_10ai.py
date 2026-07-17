"""Parse the 10 AI PDFs with mineru pipeline."""
import sys
from pathlib import Path
sys.path.insert(0, r'D:/projects/codes/voice_models/paper')
from tools.mineru_parse import health_check, batch_parse

PDF_DIR = Path(r'D:/projects/codes/voice_models/paper/notes/_pdfs')
MD_DIR = Path(r'D:/projects/codes/voice_models/paper/notes/_md')

keys = ['engel2020ddsp','hsu2021hubert','lipman2023flowmatching','le2023voicebox',
        'song2023dspgan','zhang2024tcsinger','zhang2024stylesinger','zhang2024gtsinger',
        'shi2024ace','mert2023']

print('Health check:', health_check())
print()

pdfs = [PDF_DIR / f'{k}.pdf' for k in keys]
batch_parse(pdfs, MD_DIR, backend='pipeline', verbose=True)
