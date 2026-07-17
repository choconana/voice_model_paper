"""Check if the Voicebox PDF is valid (header %PDF- or HTML redirect)."""
from pathlib import Path
p = Path(r'D:/projects/codes/voice_models/paper/notes/_pdfs/le2023voicebox.pdf')
b = p.read_bytes()
print('size:', len(b))
print('first 20 bytes:', b[:20])
print('starts with %PDF:', b.startswith(b'%PDF'))
# Try grep for title
import re
for line in b.decode('latin-1').split('\n')[:5]:
    print('first line:', line[:200])
