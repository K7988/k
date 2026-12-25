"""지방이전 공공기관 DB 빌드: src/report_base.html + data/jeonbuk_news.json → relocation_report_vN.html(잠금)
사용: LOCK_PW=2026 python3 tools/build_report.py [버전번호]   (생략 시 기존 최고 버전+1)
"""
import json, os, re, sys, glob, subprocess, datetime, tempfile
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def P(*a): return os.path.join(ROOT, *a)

def next_ver():
    vs = [int(m.group(1)) for f in glob.glob(P('relocation_report_v*.html')) if (m := re.search(r'_v(\d+)\.html$', f))]
    return max(vs) + 1 if vs else 1

HEADER = '''<div class="sub hb">
 <div class="hg"><span>1기 분석</span><button id="btnCmp">인원 비교표</button><button id="btnMig" onclick="document.getElementById('mig').style.display='flex'">이주·주거 현황</button></div>
 <div class="hg"><span>2기 동향</span><button id="btnNews" class="hot">전북 이전 뉴스{{NEWBADGE}}</button></div>
 <div class="hg"><span>참고</span><button id="btnRet">근생·상업 비율</button></div>
 <div class="ver">{{VER}} · {{DATE}}</div>
</div>'''

CSS = '''
/* 데이터 기사 브리핑 팔레트: 네이비 #1C1F4A · 퍼플 #7B3FD0 · 핑크 #EC3D8C · 밝은핑크 #FF4FA0 */
.hb{display:flex;align-items:center}.hg{display:flex;align-items:center;gap:6px;padding:0 12px;border-left:1px solid #ffffff2e}
.hg>span{font-size:10.5px;color:#9fb3cc;letter-spacing:.3px;margin-right:2px}
.hg button{border:0;border-radius:6px;padding:5px 10px;font-weight:600;cursor:pointer;background:#e5e7eb;color:#14172E}
.hg button.hot{background:#7B3FD0;color:#fff}.hg button.hot em{font-style:normal;background:#FF4FA0;color:#fff;border-radius:99px;padding:0 6px;margin-left:6px;font-size:11px}
.hb .ver{padding-left:12px;border-left:1px solid #ffffff2e}
#news .nwrap{background:#E9EAEF;border-radius:14px;max-width:1220px;width:96%;max-height:92vh;overflow:auto;color:#14172E;font-size:13px}
#news .nhead{position:sticky;top:0;z-index:2;background:linear-gradient(135deg,#0E1433,#141A45 55%,#3A1F78);color:#fff;padding:16px 22px;display:flex;justify-content:space-between;align-items:center;border-radius:14px 14px 0 0}
#news .nhead h2{font-size:19px;letter-spacing:-.3px}#news .nhead small{color:rgba(255,255,255,.72);font-size:12px}
#news .nhead .nkpi{display:flex;gap:18px;margin-left:24px}#news .nhead .nkpi b{display:block;color:#fff;font-size:22px;line-height:1.1}#news .nhead .nkpi span{font-size:11px;color:#7F84A8}
#news .nbody{padding:16px 22px 20px}
#news .sec{display:flex;align-items:baseline;gap:8px;margin:20px 0 10px;border-left:4px solid #1C1F4A;padding-left:8px}
#news .sec b{font-size:15px;color:#1C1F4A}#news .sec span{font-size:12px;color:#8A90A2}
#news .sec i{font-style:normal;background:#1C1F4A;color:#fff;border-radius:6px;padding:1px 7px;font-size:12px;font-weight:700}
#news .tonebox{background:#fff;border:1px solid #E3E5EC;border-radius:12px;padding:10px 14px}
#news .tone{display:flex;height:26px;border-radius:8px;overflow:hidden;font-size:11.5px;font-weight:700;color:#fff;margin-top:6px}
#news .tone div{display:flex;align-items:center;justify-content:center;white-space:nowrap;overflow:hidden}
#news .hot3{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}
#news .ic{background:#FBF9FF;border-radius:12px;border:1px solid #E3E5EC;overflow:hidden;display:flex;flex-direction:column;box-shadow:0 1px 3px rgba(28,31,74,.06)}
#news .ic .top{padding:10px 14px;color:#fff;display:flex;justify-content:space-between;align-items:center}
#news .ic .top b{font-size:16px}#news .ic .top small{opacity:.85;font-size:11px;display:block}
#news .ic .pill{background:#fff;border-radius:99px;padding:2px 10px;font-size:12px;font-weight:800}
#news .ic .hl{padding:10px 14px 4px;font-size:14px;font-weight:700;line-height:1.45;color:#2F2A55}
#news .ic .figs{display:flex;gap:8px;padding:6px 14px}
#news .ic .fig{flex:1;background:#fff;border:1px solid #ECEEF3;border-radius:8px;padding:6px 8px}#news .ic .fig b{display:block;font-size:22px;letter-spacing:-.5px;color:#1C1F4A}#news .ic .fig span{font-size:11px;color:#8A90A2}
#news .tags{padding:6px 14px;display:flex;flex-wrap:wrap;gap:5px}
#news .tag{border-radius:99px;padding:2px 9px;font-size:12px;font-weight:700;cursor:pointer;border:1px solid transparent}
#news .tag em{font-style:normal;font-weight:800;margin-left:4px;opacity:.7}
#news .tag.neg{background:#fff;color:#14172E;border-color:#E3E5EC}#news .tag.neg:before{content:'';display:inline-block;width:6px;height:6px;border-radius:50%;background:#EC3D8C;margin-right:5px;vertical-align:middle}#news .tag.pos{background:#F3EDFC;color:#7B3FD0;border-color:#DCCBF5}#news .tag.neu{background:#ECEEF3;color:#4A4F63}
#news .tag.on{box-shadow:0 0 0 2px #1C1F4A}
#news .ic .foot{margin-top:auto;padding:8px 14px 12px;font-size:12px;color:#4A4F63;border-top:1px solid #E3E5EC;background:#fff}
#news .ic .foot a{color:#3C6DF0;font-weight:600;text-decoration:none}#news .ic .foot button{float:right;border:0;background:#7B3FD0;color:#fff;border-radius:6px;padding:3px 9px;font-size:11.5px;cursor:pointer}
#news .quiet{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin-top:12px}
#news .qc{background:#F4F5F9;border:1px dashed #C9CCD8;border-radius:10px;padding:10px 14px;font-size:12px;color:#3A3F52;cursor:pointer}
#news .qc b{color:#14172E;font-size:13px}#news .qc .pill{float:right;background:#ECEEF3;border-radius:99px;padding:1px 8px;font-size:11px;font-weight:700;color:#8A90A2}
#news .cloud{background:#fff;border-radius:12px;border:1px solid #E3E5EC;padding:14px;display:flex;flex-wrap:wrap;gap:8px;align-items:center}
#news .cloud .tag{padding:4px 12px}
#news .brief{background:#F3EDFC;border-radius:12px;border:1px solid #E3D8F7;padding:10px 16px;color:#2F2A55}#news .brief li{margin:5px 0 5px 16px;line-height:1.55}
#news .chips button{border:1px solid #E3E5EC;background:#fff;border-radius:99px;padding:3px 10px;margin:0 4px 6px 0;cursor:pointer;font-size:12px;color:#3A3F52}
#news .chips button.on{background:#1C1F4A;color:#fff;border-color:#1C1F4A}
#news .tl{background:#fff;border-radius:12px;border:1px solid #E3E5EC;padding:6px 14px}
#news .day{font-weight:800;color:#1C1F4A;font-size:12px;margin:12px 0 2px}
#news .nv{display:flex;gap:10px;padding:8px 2px;border-bottom:1px solid #ECEEF3}
#news .nv .c{flex:none;font-size:10.5px;font-weight:700;border-radius:4px;padding:1px 6px;height:fit-content;background:#fff;border:1px solid currentColor;width:92px;text-align:center;white-space:nowrap}
#news .nv a{color:#14172E;font-weight:700;text-decoration:none}#news .nv a:hover{color:#3C6DF0;text-decoration:underline}
#news .nv .m{font-size:11.5px;color:#4A4F63;margin-top:2px}#news .nv .m b{color:#14172E}#news .nv .s{font-size:12px;color:#3A3F52;margin-top:2px;line-height:1.5}
#news mark{background:#F3EDFC;color:#14172E;padding:0 1px;border-radius:2px}
#news .memo{background:#FFF8E6;border-top:3px solid #F0A800;border-radius:8px;padding:8px 12px;font-size:11.5px;color:#4A4F63;margin-top:12px}
'''

MODAL = '''<div id="news" style="display:none;position:fixed;inset:0;background:#0008;z-index:3000;align-items:center;justify-content:center"><div class="nwrap">
 <div class="nhead"><div style="display:flex;align-items:center"><div><h2>전북 이전 공공기관 동향</h2><small id="nMeta"></small></div><div class="nkpi" id="nKpi"></div></div>
  <button onclick="document.getElementById('news').style.display='none'" style="border:0;background:none;font-size:24px;cursor:pointer;color:#fff">×</button></div>
 <div class="nbody">
  <div class="tonebox" id="nTone"></div>
  <div class="sec"><i>1</i><b>기관별 동향</b><span>핵심 쟁점 · 주요 수치 · 키워드(기사 수) — 키워드나 ‘기사 보기’를 누르면 아래 기사만 표시</span></div>
  <div class="hot3" id="nHot"></div><div class="quiet" id="nQuiet"></div>
  <div class="sec"><i>2</i><b>키워드로 본 이슈</b><span>● 핑크 점=반발·우려 · 퍼플=기대·지원 · 회색=중립 / 크기=언급 기사 수</span></div>
  <div class="cloud" id="nCloud"></div>
  <div class="sec"><i>3</i><b>한 줄 요약</b></div><ul class="brief" id="nBrief"></ul>
  <div class="sec"><i>4</i><b>기사 타임라인</b><span id="nFilt"></span></div>
  <div class="chips" id="nCat"></div><div class="tl" id="nList"></div>
  <p class="memo">※ 언론 보도를 매일 검색해 요약·분류한 것입니다. 노조·기관 수치는 각 주체의 자체 추산이며, 키워드 빈도는 기사 제목·요약에서 자동 집계합니다. 날짜가 ‘월’까지만 표시된 기사는 게재일 미확인.</p>
 </div></div></div>
'''

JS = r'''
(function(){
 const N=NEWS,CAT={react:['기관·노조 반응','#1C1F4A'],local:['전북도·지자체','#7B3FD0'],gov:['정부 발표','#4A4F63'],issue:['쟁점·분석','#8A90A2']};
 const TC={neg:'#1C1F4A',pos:'#7B3FD0',neu:'#4A4F63'};
 const txt=i=>i.title+' '+i.sum, hit=(i,q)=>q.some(w=>txt(i).includes(w));
 let fc='all',fk=null,fw=null;
 const ofInst=k=>N.items.filter(i=>i.insts.includes(k));
 document.getElementById('nKpi').innerHTML=`<div><b>${N.items.length}</b><span>수집 기사</span></div><div><b style="color:#FF4FA0">${N.items.filter(i=>i.cat==='react').length}</b><span>반발 보도</span></div><div><b>15</b><span>전북 이전 기관</span></div>`;
 document.getElementById('nMeta').textContent=`최종 갱신 ${N.updated} · 기사 ${N.items.length}건 · 매일 자동 검색`;
 // 전체 논조 바
 const tot=N.items.length,cc=Object.keys(CAT).map(k=>[k,N.items.filter(i=>i.cat===k).length]);
 document.getElementById('nTone').innerHTML=`<div style="font-size:12px;color:#1C1F4A;font-weight:700">보도 지형 (${tot}건)</div><div class="tone">${cc.map(([k,n])=>n?`<div style="width:${n/tot*100}%;background:${CAT[k][1]}">${CAT[k][0]} ${n}</div>`:'').join('')}</div>`;
 const tagH=(t,tone,scope)=>{const n=(scope||N.items).filter(i=>hit(i,t.q)).length;if(!n)return '';return `<span class="tag ${tone}" data-w="${encodeURIComponent(JSON.stringify(t.q))}" data-l="${t.k}" title="${t.q.join(', ')}">#${t.k}<em>${n}</em></span>`};
 const card=i=>{const a=ofInst(i.key),last=[...a].sort((x,y)=>y.date.localeCompare(x.date))[0],neg=a.filter(x=>x.cat==='react').length;
  return `<div class="ic"><div class="top" style="background:${TC[i.tone]}"><div><small>${i.g}</small><b>${i.name}</b></div><span class="pill" style="color:${i.tone==='neg'?'#EC3D8C':TC[i.tone]}">${i.status}</span></div>
   <div class="hl">${i.headline}</div>
   ${i.figs.length?`<div class="figs">${i.figs.map(f=>`<div class="fig"><b>${f[0]}</b><span>${f[1]}</span></div>`).join('')}</div>`:''}
   <div class="tags">${i.kw.map(t=>tagH(t,i.tone==='neg'?'neg':'neu',a)).join('')}</div>
   <div class="foot">기사 <b>${a.length}</b>건 · 반발 보도 <b style="color:#EC3D8C">${neg}</b>건<button data-k="${i.key}">기사 보기</button>${last?`<div style="margin-top:4px">최근: <a href="${last.url}" target="_blank" rel="noopener">${last.title}</a></div>`:''}</div></div>`};
 const hot=N.insts.filter(i=>i.tone!=='neu'),quiet=N.insts.filter(i=>i.tone==='neu');
 document.getElementById('nHot').innerHTML=hot.map(card).join('');
 document.getElementById('nQuiet').innerHTML=quiet.map(i=>`<div class="qc" data-k="${i.key}"><span class="pill">${i.status} · 기사 ${ofInst(i.key).length}</span><b>${i.name}</b><div style="margin-top:3px">${i.headline}</div></div>`).join('');
 const mx=Math.max(1,...N.keywords.map(t=>N.items.filter(i=>hit(i,t.q)).length));
 document.getElementById('nCloud').innerHTML=[...N.keywords].map(t=>[t,N.items.filter(i=>hit(i,t.q)).length]).filter(x=>x[1]).sort((a,b)=>b[1]-a[1]).map(([t,n])=>`<span class="tag ${t.tone}" style="font-size:${12+n/mx*12}px" data-w="${encodeURIComponent(JSON.stringify(t.q))}" data-l="${t.k}">#${t.k}<em>${n}</em></span>`).join('');
 document.getElementById('nBrief').innerHTML=N.brief.map(x=>`<li>${x}</li>`).join('');
 const esc=s=>s.replace(/[.*+?^${}()|[\]\\]/g,'\\$&');
 const draw=()=>{
  const a=N.items.filter(i=>(fc==='all'||i.cat===fc)&&(!fk||i.insts.includes(fk))&&(!fw||hit(i,fw.q))).sort((x,y)=>y.date.localeCompare(x.date));
  document.getElementById('nCat').innerHTML=[['all','전체'],...Object.entries(CAT).map(([k,v])=>[k,v[0]])].map(([k,l])=>`<button data-c="${k}" class="${fc===k?'on':''}">${l} ${k==='all'?N.items.length:N.items.filter(i=>i.cat===k).length}</button>`).join('');
  document.getElementById('nFilt').innerHTML=(fk||fw)?`필터: ${fk?'<b>'+fk+'</b> ':''}${fw?'<b>#'+fw.l+'</b> ':''}· ${a.length}건 <a href="#" id="nClr" style="color:#3C6DF0;font-weight:700">해제</a>`:`${a.length}건`;
  const re=fw?new RegExp('('+fw.q.map(esc).join('|')+')','g'):null,hl=s=>re?s.replace(re,'<mark>$1</mark>'):s;
  let last='',h='';
  a.forEach(i=>{const d=i.date.length===10?i.date.replace(/^(\d+)-(\d+)-(\d+)$/,'$1.$2.$3'):i.date.replace('-','.')+' (일자 미확인)';
   if(d!==last){h+=`<div class="day">${d}</div>`;last=d}
   h+=`<div class="nv"><span class="c" style="color:${CAT[i.cat][1]}">${CAT[i.cat][0]}</span><div><a href="${i.url}" target="_blank" rel="noopener">${hl(i.title)}</a><div class="m"><b>${i.src}</b> · ${i.insts.join(', ')}</div><div class="s">${hl(i.sum)}</div></div></div>`});
  document.getElementById('nList').innerHTML=h||'<div style="color:#6b7280;padding:10px">해당 기사 없음</div>';
  document.querySelectorAll('#nCat button').forEach(b=>b.onclick=()=>{fc=b.dataset.c;draw()});
  const c=document.getElementById('nClr');if(c)c.onclick=e=>{e.preventDefault();fk=null;fw=null;fc='all';mark();draw()};
 };
 const mark=()=>document.querySelectorAll('#news .tag').forEach(t=>t.classList.toggle('on',!!fw&&t.dataset.l===fw.l));
 const go=()=>{mark();draw();document.getElementById('nList').scrollIntoView({behavior:'smooth',block:'start'})};
 document.querySelectorAll('#news .tag').forEach(t=>t.onclick=()=>{const k=t.closest('.ic');fw={q:JSON.parse(decodeURIComponent(t.dataset.w)),l:t.dataset.l};fk=k?k.querySelector('button[data-k]').dataset.k:null;fc='all';go()});
 document.querySelectorAll('#news .ic button[data-k],#news .qc').forEach(b=>b.onclick=()=>{fk=b.dataset.k;fw=null;fc='all';go()});
 document.getElementById('btnNews').onclick=()=>{draw();document.getElementById('news').style.display='flex'};
})();
'''

def build(ver, date=None):
    date = date or datetime.date.today().strftime('%Y.%m.%d')
    s = open(P('src', 'report_base.html'), encoding='utf-8').read()
    news = json.load(open(P('data', 'jeonbuk_news.json'), encoding='utf-8'))
    upd = news.get('updated', '')
    recent = sum(1 for i in news['items'] if len(i['date']) == 10 and i['date'] >= (datetime.date.fromisoformat(upd) - datetime.timedelta(days=2)).isoformat()) if upd else 0
    s = s.replace('{{HEADER_BUTTONS}}', HEADER.replace('{{NEWBADGE}}', f'<em>NEW {recent}</em>' if recent else ''))
    s = s.replace('{{VER}}', f'v{ver}').replace('{{DATE}}', date)
    s = s.replace('</style>', CSS + '</style>', 1)
    s = s.replace('<footer>', MODAL + '<footer>', 1)
    i = s.rindex('</script>')
    s = s[:i] + 'const NEWS=' + json.dumps(news, ensure_ascii=False) + ';\n' + JS + s[i:]
    out_plain = os.environ.get('PLAIN_OUT') or os.path.join(tempfile.gettempdir(), f'report_v{ver}_plain.html')
    open(out_plain, 'w', encoding='utf-8').write(s)
    out = P(f'relocation_report_v{ver}.html')
    env = dict(os.environ); env.setdefault('LOCK_PW', '2026')
    subprocess.run([sys.executable, P('tools', 'lock_html.py'), out_plain, out, P('tools', 'logo_heerim_dark.png')], check=True, env=env)
    return out, out_plain

if __name__ == '__main__':
    ver = int(sys.argv[1]) if len(sys.argv) > 1 else next_ver()
    out, plain = build(ver)
    print('built', out, '| plain', plain)
