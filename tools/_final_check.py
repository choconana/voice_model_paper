import sys
from pathlib import Path

PDF_DIR = Path(r'D:/projects/codes/voice_models/paper/notes/_pdfs')
MD_DIR = Path(r'D:/projects/codes/voice_models/paper/notes/_md')
NOTE_DIR = Path(r'D:/projects/codes/voice_models/paper/notes/Tier_A_core')

keys = ['engel2020ddsp','hsu2021hubert','lipman2023flowmatching','le2023voicebox',
        'song2023dspgan','zhang2024tcsinger','zhang2024stylesinger','zhang2024gtsinger',
        'shi2024ace','mert2023']

with open(r'D:\projects\codes\voice_models\paper\tools\_final_out.txt','w',encoding='utf-8') as f:
    f.write(f'{"KEY":<28} {"PDF(KB)":>9} {"MD(L)":>6} {"NOTE(L)":>8}  STATUS\n')
    f.write('-'*80+'\n')
    pdf_total = 0
    md_total = 0
    note_total = 0
    succ = 0
    for k in keys:
        pdf = PDF_DIR / f'{k}.pdf'
        md = MD_DIR / f'{k}.md'
        note = NOTE_DIR / f'{k}.md'

        pdf_sz = pdf.stat().st_size if pdf.exists() else 0
        md_lines = len(md.read_text(encoding='utf-8').split('\n')) if md.exists() else 0
        note_lines = len(note.read_text(encoding='utf-8').split('\n')) if note.exists() else 0

        pdf_total += pdf_sz
        md_total += md_lines
        note_total += note_lines

        ok_pdf = 'OK' if pdf_sz > 50_000 else 'MISS'
        ok_md = 'OK' if md_lines > 100 else 'MISS'
        ok_note = 'OK' if note_lines >= 250 else 'SHORT'
        status = f'{ok_pdf} {ok_md} {ok_note}'
        if ok_pdf == 'OK' and ok_note == 'OK':
            succ += 1

        f.write(f'{k:<28} {pdf_sz/1024:>9.1f} {md_lines:>6} {note_lines:>8}  {status}\n')

    f.write('-'*80+'\n')
    f.write(f'{"TOTAL":<28} {pdf_total/1024/1024:>8.2f}MB {md_total:>6} {note_total:>8}\n')
    f.write(f'\nSuccess rate (PDF+Note complete): {succ}/10 = {succ*10}%\n')
    f.write(f'Average PDF size: {pdf_total/10/1024:.1f} KB\n')
    f.write(f'Total MD lines: {md_total}\n')
    f.write(f'Total Note lines: {note_total} ({note_total/10:.0f} avg per note)\n')

print('WROTE final_out.txt')