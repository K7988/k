import sys,re
src,dst=sys.argv[1],sys.argv[2]; s=open(src).read()
nav=s[s.index('<nav class="toc"'):s.index('</nav>')+6]
items=re.findall(r'<div class="pt"><b>(.*?)</b>(.*?)</div>|<a href="#(s\w+)"><b>(.*?)</b>(.*?)</a>',nav)
rows=''
for pt,pl,h,no,t in items:
    if pt: rows+=f'<div class="pp"><b>{pt}</b>{pl}</div>'
    else: rows+=f'<div class="pi"><b>{no}</b>{t}</div>'
ptoc=f'<div class="ptoc"><div class="pt0">CONTENTS</div><div class="pcols">{rows}</div></div>'
css='''<style>
.ptoc{display:none}
@page{size:A4 landscape;margin:10mm 10mm 12mm}
@media print{
 html,body{-webkit-print-color-adjust:exact;print-color-adjust:exact}
 .wrap{max-width:none;padding:0}
 .grid{grid-template-columns:1fr!important;gap:0}
 nav.toc{display:none!important}
 aside.rail{position:static!important}
 #s5 .sbody,#s9 .sbody{display:block!important}
 #s5 aside.rail,#s9 aside.rail{columns:3;column-gap:28px;border-left:none!important;padding-left:0!important;border-top:1px solid #CDD3D2;margin-top:14px;padding-top:8px}
 #s5 .rt,#s9 .rt{column-span:all}
 #s5 figure{max-width:60%}
 main>.part{break-before:page} main>section{break-before:auto;margin-top:18px}
 main>.part+section{break-before:avoid}
 .ptoc{display:block;break-before:page;padding-top:10px}
 .hero{height:560px!important;margin-top:10px!important}
 .ptoc .pt0{font-size:12px;letter-spacing:3px;color:#7F8A88;border-top:2px solid #1B2A2F;padding-top:10px;margin-bottom:10px}
 .ptoc .pcols{columns:2;column-gap:60px}
 .ptoc .pp{font-size:12px;color:#7F8A88;margin:16px 0 4px;break-after:avoid}.ptoc .pp b{color:#D6246E;margin-right:8px}
 .ptoc .pi{font-family:'Noto Sans KR';font-size:17px;padding:8px 0;border-bottom:1px solid #E3E6E6;break-inside:avoid}.ptoc .pi b{display:inline-block;width:42px;color:#7F8A88;font-weight:900}
 figure,.card,.box,.kpis,svg,img,tr,.msg,h4,h3{break-inside:avoid}
 h4,h3,.sh{break-after:avoid}
 footer{break-before:page}
}
</style>'''
s=s.replace('</head>',css+'</head>',1)
# put print TOC right after header
if '<div class="hero"' in s:
    j=s.index('<div class="hero"'); i=s.index('</div>',s.index('class="cap"',j)); i=s.index('</div>',i+6)+6
else:
    i=s.index('<div class="grid">')
s=s[:i]+ptoc+s[i:]
open(dst,'w').write(s); print('ok')
