#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
统计两个 .bib 库的 bibkey 前缀分布。
"""
import re
from collections import defaultdict
import io

libs = {
    'core (声学核心)': r'd:\projects\codes\voice_models\paper\cvt_evt_literature.bib',
    'ai (AI 扩展)':    r'd:\projects\codes\voice_models\paper\cvt_evt_literature_ai.bib',
}

grand_total = 0
grand_buckets = defaultdict(int)

for label, path in libs.items():
    with io.open(path, 'r', encoding='utf-8') as f:
        content = f.read()
    entries = re.findall(r'@(\w+)\{([^,]+),', content)
    print(f'=== {label} ({path}) ===')
    print(f'Total entries: {len(entries)}')

    # bucket by first underscore-separated word (lowercased)
    buckets = defaultdict(int)
    for etype, key in entries:
        first = key.split('_')[0].lower() if '_' in key else key.lower()
        buckets[first] += 1
        grand_buckets[first] += 1
    for prefix in sorted(buckets.keys(), key=lambda x: -buckets[x]):
        print(f'  {prefix:20s} : {buckets[prefix]}')
    grand_total += len(entries)
    print()

print('=== GRAND TOTAL ===')
print(f'Combined entries: {grand_total}')
print(f'Distinct bibkey prefixes: {len(grand_buckets)}')
for prefix in sorted(grand_buckets.keys(), key=lambda x: -grand_buckets[x]):
    print(f'  {prefix:20s} : {grand_buckets[prefix]}')