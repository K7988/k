#!/usr/bin/env python3
"""배포본 생성: 환경변수의 API 키를 넣은 dist/market-analysis.html을 만든다.

  DATA_GO_KR_KEY=... [VWORLD_KEY=...] [KAKAO_KEY=...] python3 build.py

dist/ 는 .gitignore 대상이다 (키가 들어 있으므로 저장소에 올리지 않는다).
"""
import os, pathlib, sys

src = pathlib.Path(__file__).with_name('market-analysis.html')
html = src.read_text(encoding='utf-8')
used = []
for name in ('DATA_GO_KR_KEY', 'VWORLD_KEY', 'KAKAO_KEY', 'VWORLD_DOMAIN', 'NAVER_KEY_ID'):
    val = os.environ.get(name, '').strip()
    if val:
        if "'" in val or '\\' in val or '\n' in val:
            sys.exit(f'{name} 값에 허용되지 않는 문자가 있습니다.')
        html = html.replace(f"'__{name}__'", f"'{val}'")
        used.append(name)
if 'DATA_GO_KR_KEY' not in used:
    sys.exit('DATA_GO_KR_KEY 환경변수가 필요합니다.')
out = src.with_name('dist') / 'market-analysis.html'
out.parent.mkdir(exist_ok=True)
out.write_text(html, encoding='utf-8')
print(f'{out} 생성 (포함된 키: {", ".join(used)})')
