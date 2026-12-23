import sys,re
src,dst=sys.argv[1],sys.argv[2]; s=open(src).read()
# old -> new order
order=[3,1,5,14,4,6,7,12,11,9,8,10,13,2]   # new position k+1 holds old section order[k]
o2n={old:k+1 for k,old in enumerate(order)}
toc={3:'추진배경',1:'기획의도',5:'사업 컨셉',14:'브랜드',4:'운영 원칙',6:'글로벌 레퍼런스',7:'국내 경쟁',12:'출점 위치',11:'론칭 방법',9:'초기 사업비',8:'수익성 추정',10:'투자 · 환급',13:'프랜차이즈',2:'목표 · 로드맵'}
h2={4:'사업의 주안점 · 운영 원칙',2:'사업의 목표 · 로드맵'}
parts={1:('PART 1','왜 지금인가'),3:('PART 2','무엇을 하나'),6:('PART 3','왜 될 수 있나'),8:('PART 4','어디서 · 어떻게 여나'),10:('PART 5','돈은 얼마나'),13:('PART 6','어떻게 키우나')}
# extract sections
secs={}
for n in range(1,15):
    a=s.index(f'<section id="s{n}">'); b=s.index('</section>',a)+len('</section>')
    secs[n]=s[a:b]
first=s.index('<section id="s1">'); last=s.index('</section>',s.index('<section id="s14">'))+len('</section>')
body=s[first:last]
# check nothing but whitespace between sections
rest=body
for n in range(1,15): rest=rest.replace(secs[n],'')
assert re.sub(r'<!--[^>]*-->','',rest).strip()=='', rest[:200]
def fixref(t): return re.sub(r'(\d{2})장',lambda m:f'{o2n[int(m.group(1))]:02d}장',t)
out=''
for k,old in enumerate(order):
    n=k+1; t=secs[old]
    t=t.replace(f'<section id="s{old}">',f'<section id="s{n}">',1)
    t=re.sub(r'<span class="no">\d+</span>',f'<span class="no">{n:02d}</span>',t,1)
    if old in h2: t=re.sub(r'<h2>[^<]*</h2>',f'<h2>{h2[old]}</h2>',t,1)
    t=fixref(t)
    if n in parts: out+=f'<div class="part"><span>{parts[n][0]}</span>{parts[n][1]}</div>\n'
    out+=t+'\n\n'
s=s[:first]+out+s[last:]
# rebuild toc
a=s.index('<nav class="toc">'); b=s.index('</nav>',a)+6
nav='<nav class="toc"><div class="t">CONTENTS</div>\n'
for k,old in enumerate(order):
    n=k+1
    if n in parts: nav+=f'  <div class="pt"><b>{parts[n][0]}</b> {parts[n][1]}</div>\n'
    nav+=f'  <a href="#s{n}"><b>{n:02d}</b>{toc[old]}</a>\n'
nav+='  <div class="sub">항목을 누르면 해당 섹션으로 이동합니다.</div>\n</nav>'
s=s[:a]+nav+s[b:]
css='''.toc .pt{font-size:10.5px;color:var(--mute);margin:12px 0 2px;letter-spacing:.5px}.toc .pt b{color:var(--green);font-weight:700;letter-spacing:1.5px;margin-right:4px}
.toc a{padding:5px 0 5px 8px;font-size:13px}
.part{margin:34px 0 -6px;padding-top:14px;border-top:3px solid var(--ink);font-family:'Noto Sans KR';font-weight:900;font-size:22px;color:var(--ink)}.part span{display:inline-block;font-size:11px;letter-spacing:2.5px;color:var(--green);font-weight:700;margin-right:10px;vertical-align:4px}
'''
s=s.replace('.toc .sub{',css+'.toc .sub{',1)
s=s.replace('기획서 v2.1 ·','기획서 v2.2 ·')
open(dst,'w').write(s); print('ok')
