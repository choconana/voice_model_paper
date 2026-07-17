import sys
from pathlib import Path
sys.path.insert(0, r'D:/projects/codes/voice_models/paper')
from tools.mineru_parse import parse_pdf_sync, extract_md

PDF_DIR = Path(r'D:/projects/codes/voice_models/paper/notes/_pdfs')
MD_DIR = Path(r'D:/projects/codes/voice_models/paper/notes/_md')

pdf = PDF_DIR / 'zhang2024gtsinger.pdf'
out = MD_DIR / 'zhang2024gtsinger.md'
if out.exists():
    out.unlink()
print('Re-parsing GTSinger...')
parsed = parse_pdf_sync(pdf)
md = extract_md(parsed)
print(f'Got {len(md)} chars')
out.write_text(md, encoding='utf-8')
print(f'Saved to {out}')
