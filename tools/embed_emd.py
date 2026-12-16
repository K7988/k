#!/usr/bin/env python3
"""법정동 중심 좌표표(data/emd_centroids.json)를 market-analysis.html에 내장한다.

data/emd_centroids.json 형식: [[법정동코드, 읍면동명, 위도, 경도], ...]
"""
import json, pathlib, re
root = pathlib.Path(__file__).resolve().parent.parent
rows = json.loads((root / 'data' / 'emd_centroids.json').read_text(encoding='utf-8'))
html_path = root / 'market-analysis.html'
html = html_path.read_text(encoding='utf-8')
blob = json.dumps(rows, ensure_ascii=False, separators=(',', ':'))
html, n = re.subn(r'/\*EMD_START\*/.*?/\*EMD_END\*/', lambda m: '/*EMD_START*/' + blob + '/*EMD_END*/', html, flags=re.S)
assert n == 1
html_path.write_text(html, encoding='utf-8')
print(f'{len(rows)}개 법정동 내장 ({len(blob)//1024} KB)')
