"""인쇄용 브리핑 HTML → 웹(화면)용 단일 HTML. 사용: python3 make_web.py in.html out.html"""
import re, sys, pathlib
src, dst = map(pathlib.Path, sys.argv[1:3])
h = src.read_text(encoding="utf-8")
h = re.sub(r"@import url\(fonts/[^)]*\);", "", h)
m = re.search(r"<title>(.*?)</title>", h)
title = m.group(1)
head = ('<meta name="viewport" content="width=device-width,initial-scale=1">'
 f'<title>{title}</title>'
 '<meta name="claude:search" content="경제·부동산 통계 기사에서 뽑은 데일리 트렌드 브리핑. A4 가로 페이지를 차례로 넘겨 읽는 보고서 형식으로, 기사 요약·차트·뉴 키워드·용도별 설계 아이디어·용도 융합 아이디어를 담았다. 데일리 리포트, 트렌드 리포트.">'
 '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
 '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800&family=Noto+Sans+KR:wght@300;400;500;700;800&family=Noto+Serif+KR:wght@600;700&display=swap">')
h = h.replace(m.group(0), head, 1)
screen = """
@media screen{
 :root{color-scheme:light dark}
 html{background:light-dark(#e9eaef,#15161c)}
 body{margin:0;padding:24px 0 48px;display:flex;flex-direction:column;align-items:center;gap:20px}
 .page{flex:none;box-shadow:0 2px 14px rgba(20,23,46,.18);zoom:var(--z,1)}
 .nav{position:sticky;top:0;z-index:5;display:flex;gap:6px;flex-wrap:nowrap;overflow-x:auto;justify-content:safe center;padding:8px 12px;margin:-24px 0 0;width:100%;background:light-dark(rgba(233,234,239,.92),rgba(21,22,28,.92));backdrop-filter:blur(6px);font:600 13px/1 'Noto Sans KR',sans-serif}
 .nav a{flex:none;color:light-dark(#1c1f4a,#d9dbf0);text-decoration:none;padding:9px 10px;border-radius:6px;min-height:36px;display:flex;align-items:center}
 .nav a:hover,.nav a:focus-visible{background:light-dark(#fff,#262838);outline:2px solid #7b3fd0;outline-offset:-2px}
}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
@media print{.nav{display:none}}
"""
h = h.replace("</style>", screen + "</style>", 1)
# 페이지 id + 내비게이션
n = [0]
labels = []
def tag(mt):
    n[0] += 1
    return f'<section id="p{n[0]}" class="page'
h = re.sub(r'<section class="page', tag, h)
for i, sec in enumerate(re.findall(r'<section id="p\d+" class="page[^"]*">(.*?)</section>', h, re.S), 1):
    k = re.search(r'<div class="num">(.*?)<small>', sec)
    labels.append((i, "표지" if i == 1 else (k.group(1) if k else str(i))))
nav = '<nav class="nav">' + "".join(f'<a href="#p{i}">{t}</a>' for i, t in labels) + "</nav>"
h = h.replace("<body>", "<body>" + nav, 1)
script = """<script>{const fit=()=>{const w=Math.min(1,(document.documentElement.clientWidth-24)/1123);document.documentElement.style.setProperty('--z',w.toFixed(4))};addEventListener('resize',fit);fit()}</script>"""
h = h.replace("</body>", script + "</body>", 1)
dst.write_text(h, encoding="utf-8")
print(dst, len(h))
