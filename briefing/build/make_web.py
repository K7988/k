"""인쇄용 브리핑 HTML → 웹(화면)용 단일 HTML. 사용: python3 make_web.py in.html out.html"""
import re, sys, pathlib
src, dst = map(pathlib.Path, sys.argv[1:3])
h = src.read_text(encoding="utf-8")
h = re.sub(r"@import url\(fonts/[^)]*\);", "", h)
m = re.search(r"<title>(.*?)</title>", h)
title = m.group(1)
head = ('<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><meta name="format-detection" content="telephone=no"><meta name="theme-color" content="#141a45"><meta name="apple-mobile-web-app-capable" content="yes"><meta name="mobile-web-app-capable" content="yes">'
 f'<title>{title}</title>'
 '<meta name="claude:search" content="경제·부동산 통계 기사에서 뽑은 데일리 트렌드 브리핑. A4 가로 페이지를 차례로 넘겨 읽는 보고서 형식으로, 기사 요약·차트·뉴 키워드·용도별 설계 아이디어·용도 융합 아이디어를 담았다. 데일리 리포트, 트렌드 리포트.">'
 '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
 '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800&family=Noto+Sans+KR:wght@300;400;500;700;800&family=Noto+Serif+KR:wght@600;700&display=swap">')
h = h.replace(m.group(0), head, 1)
screen = """
@media screen{
 :root{color-scheme:light dark}
 html{background:#e9eaef}
 body{margin:0;padding:24px 0 48px;display:flex;flex-direction:column;align-items:center;gap:20px}
 .page{flex:none;box-shadow:0 2px 14px rgba(20,23,46,.18);zoom:var(--z,1)}
 .nav{position:sticky;top:0;z-index:5;display:flex;gap:6px;flex-wrap:nowrap;overflow-x:auto;justify-content:safe center;padding:8px 12px;margin:-24px 0 0;width:100%;background:rgba(233,234,239,.94);backdrop-filter:blur(6px);font:600 13px/1 'Noto Sans KR',sans-serif}
 .nav a{flex:none;color:#1c1f4a;text-decoration:none;padding:9px 10px;border-radius:6px;min-height:36px;display:flex;align-items:center}
 .nav a:hover,.nav a:focus-visible{background:#fff;outline:2px solid #7b3fd0;outline-offset:-2px}
}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
"""+r'''
@media screen{
 .kwp{position:fixed;right:16px;top:64px;width:min(360px,calc(100vw - 32px));max-height:calc(100vh - 88px);overflow:auto;z-index:9;background:#fff;color:#14172e;border-radius:12px;box-shadow:0 10px 40px rgba(10,12,30,.28);padding:16px 18px;font:14px/1.55 'Noto Sans KR',sans-serif;transform:translateX(calc(100% + 24px));transition:transform .35s cubic-bezier(.2,.8,.2,1);visibility:hidden}
 .kwp.open{transform:none;visibility:visible}
 .kwp,.kwp>*,.kwp h3,.kwp h4,.kwp p,.kwp ul,.kwp li{display:block;writing-mode:horizontal-tb}
 .kwp h4::before{content:none}
 .kwp .all{display:flex}
 .kwp h3{margin:0 28px 2px 0;font-size:19px;line-height:1.3;color:#7b3fd0}
 .kwp .en{font:600 12px Inter,sans-serif;color:#9a8fc0;margin-bottom:8px}
 .kwp .df{margin:0 0 10px;color:#3a3f52}
 .kwp .x{position:absolute;right:10px;top:10px;width:36px;height:36px;border:0;border-radius:8px;background:transparent;color:inherit;font-size:20px;cursor:pointer}
 .kwp .x:hover,.kwp .x:focus-visible{background:#f1eefa}
 .kwp h4{font-size:12px;color:#ec3d8c;margin:12px 0 6px;font-weight:700}
 .kwp ul{list-style:none;margin:0;padding:0}
 .kwp li button{all:unset;box-sizing:border-box;display:block;width:100%;padding:8px 10px;border-radius:8px;cursor:pointer;font-size:13px;line-height:1.45}
 .kwp li button:hover,.kwp li button:focus-visible{background:#f4f0fc;outline:2px solid #c9b6ef}
 .kwp li b{color:#ec3d8c;font-family:Inter,sans-serif;margin-right:6px}
 .kwp .all{display:flex;flex-wrap:wrap;gap:6px}
 .kwp .all button{all:unset;padding:7px 10px;border-radius:16px;background:#f1eefa;font-size:13px;cursor:pointer}
 .kwp .all button:hover,.kwp .all button:focus-visible{background:#7b3fd0;color:#fff}
 .nav .kb{all:unset;flex:none;padding:9px 12px;border-radius:6px;background:#7b3fd0;color:#fff;cursor:pointer;min-height:18px}
 .nav .kb:focus-visible{outline:2px solid #ec3d8c}
 mark.kwm{background:none;color:inherit;border-bottom:1.5px dotted #a47be6;cursor:pointer;transition:background .2s}
 mark.kwm:hover{background:#efe6fd}
 .kwn{cursor:pointer;transition:color .2s}
 .kwn:hover{color:#ec3d8c}
 body.kon mark.kwm.on{background:#ffe1ef;border-bottom-color:#ec3d8c}
 body.kon .kw.kc.on{box-shadow:0 0 0 2px #ec3d8c}
 .kw.kc,.fx,.dv,.kpi,.ug,.three>div{transition:transform .25s,box-shadow .25s}
 .kw.kc:hover,.fx:hover{transform:translateY(-2px);box-shadow:0 6px 18px rgba(123,63,208,.16)}
 .fxm td a{color:inherit;text-decoration:none;display:inline-block;padding:1px 2px;border-radius:3px}
 .fxm td a:hover{background:#7b3fd0;color:#fff}
 .idx.km tbody tr{cursor:pointer}
 .idx.km tbody tr:hover td{background:#f7f3fe}
 .flash{animation:fl 1.6s ease}
 @keyframes fl{0%,40%{box-shadow:0 0 0 3px #ec3d8c;background-color:#fff0f7}100%{box-shadow:0 0 0 0 transparent}}
 /* motion */
 .bt i{transition:width 1.1s cubic-bezier(.2,.8,.2,1)}
 .js .page:not(.in) .bt i{width:0!important}
 .page .bar{transition:opacity .5s,transform .5s}
 .js .page:not(.in) .bar{opacity:0;transform:translateX(-8px)}
 .js .page:not(.in) .kpi,.js .page:not(.in) .kw.kc,.js .page:not(.in) .fx,.js .page:not(.in) .dv,.js .page:not(.in) .uses .ug,.js .page:not(.in) .three>div,.js .page:not(.in) .fxm td.on{opacity:0;transform:translateY(10px)}
 .kpi,.uses .ug,.fxm td.on{transition:opacity .6s,transform .6s}
 .kw.kc,.fx,.dv,.three>div{transition:opacity .6s,transform .6s,box-shadow .25s}
 .page.in .fxm td.on{transition-delay:calc(var(--d,0) * 25ms)}
 .page.in [style*="--i"]{transition-delay:calc(var(--i) * 70ms)}
}
@media (prefers-reduced-motion:reduce){*{transition:none!important;animation:none!important}.page .bar,.page .kpi,.page .kw.kc,.page .fx,.page .dv,.page .ug,.page .three>div,.page td.on{opacity:1!important;transform:none!important}.page .bt i{width:revert}}
@media print{.kwp,.nav{display:none}mark.kwm{border:0}}
'''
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
nav = '<nav class="nav">' + "".join(f'<a href="#p{i}">{t}</a>' for i, t in labels) + '<button class="kb" id="kb" type="button">키워드</button></nav><aside class="kwp" id="kp" aria-live="polite"></aside>'
h = h.replace("<body>", "<body>" + nav, 1)
script = r'''<script>{
const D=document,R=D.documentElement,$$=(q,r=D)=>[...r.querySelectorAll(q)];
R.classList.add('js');$$('table.idx,table.fxm').forEach(t=>{const w=D.createElement('div');w.className='tw';t.replaceWith(w);w.append(t)});const fit=()=>{const cw=R.clientWidth,m=cw<1000;R.classList.toggle('m',m);if(m){const mz=cw<480?1.3:1.45;R.style.setProperty('--mz',mz);R.style.setProperty('--pw',((cw-20)/mz).toFixed(1)+'px');R.style.setProperty('--z',1)}else{R.style.setProperty('--z',Math.min(1,(cw-24)/1123).toFixed(4))}};addEventListener('resize',fit);addEventListener('orientationchange',fit);fit();
const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
const pages=$$('.page');
/* 순서 지연 */
pages.forEach(pg=>{['.kpi','.dv','.fx','.uses .ug','.three>div','.bar'].forEach(q=>$$(q,pg).forEach((el,i)=>el.style.setProperty('--i',i)));$$('.fxm td.on',pg).forEach((td,i)=>td.style.setProperty('--d',i))});
/* 숫자 카운트업 */
const num=/^([+−-]?)(\d[\d,]*\.?\d*)([^\d]*)$/;
const count=el=>{const t=el.dataset.t??(el.dataset.t=el.textContent.trim()),m=t.match(num);if(!m||reduce)return;const v=parseFloat(m[2].replace(/,/g,'')),dec=(m[2].split('.')[1]||'').length,comma=m[2].includes(',');const t0=performance.now(),dur=1000;const step=n=>{const k=Math.min(1,(n-t0)/dur),e=1-Math.pow(1-k,3);let x=(v*e).toFixed(dec);if(comma)x=Number(x).toLocaleString('en-US',{minimumFractionDigits:dec});el.textContent=m[1]+x+m[3];if(k<1)requestAnimationFrame(step)};requestAnimationFrame(step)};
const io=new IntersectionObserver(es=>es.forEach(en=>{if(en.isIntersecting){const pg=en.target;if(!pg.classList.contains('in')){pg.classList.add('in');$$('.kpi b,.bv',pg).forEach(count)}}}),{threshold:.18});
pages.forEach(pg=>io.observe(pg));
/* 키워드 사전 */
const K=new Map();
$$('.kw.kc').forEach(c=>{const n=c.querySelector('.kwn')?.textContent.trim();if(!n)return;const pg=c.closest('.page');if(!K.has(n))K.set(n,{en:c.querySelector('.kwe')?.textContent||'',df:c.querySelector('.kwd')?.textContent||'',card:c,page:pg})});
$$('.idx.km tbody tr').forEach(tr=>{const td=tr.querySelector('td.k');if(!td)return;const sm=td.querySelector('small')?.textContent||'';const n=td.firstChild.textContent.replace(/★/g,'').split('→')[0].trim();tr.dataset.k=n;if(!K.has(n))K.set(n,{en:sm,df:tr.children[2]?.textContent||'',card:null,page:null})});
const names=[...K.keys()].sort((a,b)=>b.length-a.length);
const esc=s=>s.replace(/[.*+?^${}()|[\]\\]/g,'\\$&');
const re=new RegExp(names.map(esc).join('|'),'g');
const walk=D.createTreeWalker(D.body,NodeFilter.SHOW_TEXT,{acceptNode:n=>{const p=n.parentElement;if(!p||p.closest('.nav,.kwp,script,style,.kwn,.kwh,mark,.idx.km td.k,.cover,h2'))return 2;re.lastIndex=0;return re.test(n.nodeValue)?1:2}});
const tn=[];while(walk.nextNode())tn.push(walk.currentNode);
tn.forEach(n=>{const f=D.createDocumentFragment();let last=0,t=n.nodeValue;re.lastIndex=0;for(const m of t.matchAll(re)){f.append(t.slice(last,m.index));const mk=D.createElement('mark');mk.className='kwm';mk.dataset.k=m[0];mk.textContent=m[0];mk.tabIndex=0;f.append(mk);last=m.index+m[0].length}f.append(t.slice(last));n.replaceWith(f)});
$$('.kwn').forEach(el=>{el.dataset.k=el.textContent.trim();el.tabIndex=0;el.setAttribute('role','button')});
/* F번호 링크 */
$$('.fx').forEach(c=>{const n=c.querySelector('.fxn')?.textContent.trim();if(n)c.id='fx-'+n});
$$('.fxm td.on').forEach(td=>{td.innerHTML=td.innerHTML.replace(/F\d+/g,m=>D.getElementById('fx-'+m)?`<a href="#fx-${m}">${m}</a>`:m)});
const go=el=>{if(!el)return;el.scrollIntoView({behavior:reduce?'auto':'smooth',block:'center'});el.classList.remove('flash');void el.offsetWidth;el.classList.add('flash')};
D.addEventListener('click',e=>{const a=e.target.closest('.fxm td a');if(a){e.preventDefault();go(D.querySelector(a.getAttribute('href')))}});
/* 패널 */
const kp=D.getElementById('kp');
const pgNo=el=>{const pg=el.closest('.page');const lb=pg?.querySelector('.num')?.childNodes[0]?.textContent.trim();return lb||'표지'};
const close=()=>{kp.classList.remove('open');D.body.classList.remove('kon');$$('.on').forEach(x=>x.classList.remove('on'))};
const listAll=()=>{kp.innerHTML=`<button class="x" aria-label="닫기">×</button><h3>오늘의 키워드</h3><p class="df">이름을 누르면 정의와 이 자료 안에서 등장하는 곳을 보여 줍니다.</p><div class="all">${names.slice().sort((a,b)=>a.localeCompare(b,'ko')).map(n=>`<button data-k="${n}">${n}</button>`).join('')}</div>`;kp.classList.add('open')};
const open=k=>{const d=K.get(k);if(!d)return;close();D.body.classList.add('kon');const ms=$$(`mark.kwm[data-k="${k}"]`);ms.forEach(m=>m.classList.add('on'));d.card?.classList.add('on');
 const items=[];if(d.card)items.push({el:d.card,t:'키워드 카드'});const row=D.querySelector(`.idx.km tr[data-k="${k}"]`);if(row)items.push({el:row,t:'키워드 지도'});
 ms.forEach(m=>{const box=m.closest('.fx,.dv')||m.closest('.ug,tr,.sum,.nt,.three>div,p,li')||m;const t=(box.tagName==='TR'?[...box.cells].map(c=>c.textContent.trim()).filter(Boolean).join(' · '):(box.querySelector('h5,h4')?.textContent||box.textContent)).trim().replace(/\s+/g,' ').slice(0,46);items.push({el:m,t})});
 kp.innerHTML=`<button class="x" aria-label="닫기">×</button><h3>${k}</h3><div class="en">${d.en}</div><p class="df">${d.df}</p><h4>등장 위치 ${items.length}곳</h4><ul>${items.map((it,i)=>`<li><button data-i="${i}"><b>${pgNo(it.el)}</b>${it.t}</button></li>`).join('')}</ul><h4>다른 키워드</h4><div class="all">${names.filter(n=>n!==k).slice(0,40).map(n=>`<button data-k="${n}">${n}</button>`).join('')}</div>`;
 kp._items=items;kp.classList.add('open')};
kp.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;if(b.classList.contains('x'))return close();if(b.dataset.k)return open(b.dataset.k);if(b.dataset.i)go(kp._items[+b.dataset.i].el)});
D.getElementById('kb').addEventListener('click',()=>kp.classList.contains('open')?close():listAll());
const hit=e=>{const t=e.target.closest('mark.kwm,.kwn,.idx.km tbody tr');if(!t)return false;const k=t.dataset.k;if(t.tagName==='TR'){const d=K.get(k);if(d?.card){go(d.card)}open(k);return true}open(k);return true};
D.addEventListener('click',e=>{hit(e)});
D.addEventListener('keydown',e=>{if(e.key==='Escape')close();if((e.key==='Enter'||e.key===' ')&&e.target.matches('mark.kwm,.kwn')){e.preventDefault();hit(e)}});
}</script>'''
h = h.replace("</body>", script + "</body>", 1)
h = h.replace("</style>", pathlib.Path(__file__).with_name("web_device.css").read_text(encoding="utf-8") + "</style>", 1)
dst.write_text(h, encoding="utf-8")
print(dst, len(h))
