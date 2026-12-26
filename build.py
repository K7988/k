#!/usr/bin/env python3
"""config.js의 인증키를 index.html 안에 넣은 단일 파일을 dist/에 만든다.

저장소는 공개이므로 키가 든 결과물(dist/)은 커밋하지 않는다(.gitignore).
사용: python3 build.py  →  dist/Site-Socio-Cultural-Analysis_v<버전>.html (버전은 index.html의 app-version)
"""
import pathlib, re, sys

root = pathlib.Path(__file__).resolve().parent
cfg = root / 'config.js'
if not cfg.exists():
    sys.exit('config.js가 없습니다. config.example.js를 복사해 키를 넣으세요.')
html = (root / 'index.html').read_text(encoding='utf-8')
tag = '<script src="config.js" onerror="window.APP_CONFIG=window.APP_CONFIG||null"></script>'
if html.count(tag) != 1:
    sys.exit('index.html에서 config.js 태그를 찾지 못했습니다.')
js = cfg.read_text(encoding='utf-8').replace('</script', '<\\/script')
html = html.replace(tag, '<script>\n' + js + '\nwindow.APP_CONFIG.__embedded = true;\n</script>')
m = re.search(r'<meta name="app-version" content="([^"]+)">', html)
ver = m.group(1) if m else 'dev'
out = root / 'dist' / f'Site-Socio-Cultural-Analysis_v{ver}.html'
out.parent.mkdir(exist_ok=True)
out.write_text(html, encoding='utf-8')
print(out)
