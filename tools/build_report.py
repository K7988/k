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
.hb{display:flex;align-items:center}.hg{display:flex;align-items:center;gap:6px;padding:0 12px;border-left:1px solid #ffffff2e}
.hg>span{font-size:10.5px;color:#9fb3cc;letter-spacing:.3px;margin-right:2px}
.hg button{border:0;border-radius:6px;padding:5px 10px;font-weight:600;cursor:pointer;background:#e5e7eb;color:#17181c}
.hg button.hot{background:#66b565;color:#fff}.hg button.hot em{font-style:normal;background:#fff;color:#2f7d32;border-radius:99px;padding:0 6px;margin-left:6px;font-size:11px}
.hb .ver{padding-left:12px;border-left:1px solid #ffffff2e}
#news .nwrap{background:#fff;border-radius:12px;max-width:1100px;width:95%;max-height:90vh;overflow:auto;padding:18px 22px;font-size:13px;color:#17181c}
#news h2{font-size:18px;color:#0f2a4a}#news h3{font-size:14px;color:#0f2a4a;margin:16px 0 8px;border-left:4px solid #66b565;padding-left:8px}
#news .brief{background:#f3f8f2;border:1px solid #d7ead5;border-radius:10px;padding:10px 14px}#news .brief li{margin:4px 0 4px 16px;line-height:1.5}
#news .ib{display:grid;grid-template-columns:repeat(4,1fr);gap:8px}#news .ibg{border:1px solid #e5e7eb;border-radius:8px;padding:8px 10px}
#news .ibg h4{font-size:12.5px;color:#0f2a4a;margin-bottom:4px}#news .ii{font-size:12px;padding:4px 0;border-top:1px dashed #eef0f3;cursor:pointer}
#news .ii:first-of-type{border-top:0}#news .st{font-size:10.5px;padding:1px 6px;border-radius:99px;margin-left:4px;white-space:nowrap}
#news .st.반발{background:#fde2e2;color:#b91c1c}#news .st.환영{background:#dcfce7;color:#15803d}#news .st.동향.적음,#news .st.x{background:#f1f5f9;color:#64748b}
#news .chips button{border:1px solid #d1d5db;background:#fff;border-radius:99px;padding:3px 10px;margin:0 4px 6px 0;cursor:pointer;font-size:12px}
#news .chips button.on{background:#0f2a4a;color:#fff;border-color:#0f2a4a}
#news .day{font-weight:700;color:#475569;font-size:12px;margin:12px 0 4px}
#news .nv{display:flex;gap:10px;padding:8px 4px;border-bottom:1px solid #f1f2f4}
#news .nv .c{flex:none;font-size:10.5px;font-weight:700;border-radius:4px;padding:2px 6px;height:fit-content;color:#fff}
#news .nv a{color:#0f2a4a;font-weight:700;text-decoration:none}#news .nv a:hover{text-decoration:underline}
#news .nv .m{font-size:11.5px;color:#6b7280;margin-top:2px}#news .nv .s{font-size:12px;color:#374151;margin-top:2px;line-height:1.5}
'''

MODAL = '''<div id="news" style="display:none;position:fixed;inset:0;background:#0007;z-index:3000;align-items:center;justify-content:center"><div class="nwrap">
 <div style="display:flex;justify-content:space-between;align-items:flex-start"><div><h2>전북 이전 공공기관 뉴스 브리핑</h2><div id="nMeta" style="font-size:12px;color:#6b7280;margin-top:2px"></div></div>
 <button onclick="document.getElementById('news').style.display='none'" style="border:0;background:none;font-size:22px;cursor:pointer">×</button></div>
 <h3>① 핵심 요약</h3><ul class="brief" id="nBrief"></ul>
 <h3>② 기관별 동향 <small style="font-weight:400;color:#6b7280">— 기관을 누르면 해당 기사만 표시</small></h3><div class="ib" id="nInst"></div>
 <h3>③ 기사 타임라인</h3><div class="chips" id="nCat"></div><div class="chips" id="nKey"></div><div id="nList"></div>
 <p style="font-size:11px;color:#6b7280;margin-top:10px">※ 언론 보도를 매일 검색해 요약한 것으로, 노조·기관 주장 수치는 각 주체의 자체 추산입니다. 원문 링크로 확인하세요. 날짜가 ‘월’까지만 표시된 기사는 게재일 미확인.</p>
</div></div>
'''

JS = r'''
(function(){
 const N=NEWS,CAT={gov:['정부 발표','#0f2a4a'],local:['전북도·지자체','#2f7d32'],react:['기관·노조 반응','#b91c1c'],issue:['쟁점·분석','#b45309']};
 let fc='all',fk='all';
 document.getElementById('nMeta').textContent=`최종 갱신 ${N.updated} · 기사 ${N.items.length}건 · 매일 자동 검색·추가`;
 document.getElementById('nBrief').innerHTML=N.brief.map(x=>`<li>${x}</li>`).join('');
 const cnt=k=>N.items.filter(i=>i.insts.includes(k)).length;
 const G={};N.insts.forEach(i=>(G[i.g]=G[i.g]||[]).push(i));
 document.getElementById('nInst').innerHTML=Object.entries(G).map(([g,a])=>`<div class="ibg"><h4>${g}</h4>${a.map(i=>`<div class="ii" data-k="${i.key}"><b>${i.name}</b><span class="st ${i.status}">${i.status}</span> <small style="color:#6b7280">기사 ${cnt(i.key)}</small>${i.note?`<div style="color:#6b7280;font-size:11px">${i.note}</div>`:''}</div>`).join('')}</div>`).join('');
 const keys=[['all','전체 기관'],['전체','공통(15개 전체)'],...[...new Set(N.insts.map(i=>i.key))].map(k=>[k,k])];
 const draw=()=>{
  document.getElementById('nCat').innerHTML=[['all','전체 분류'],...Object.entries(CAT).map(([k,v])=>[k,v[0]])].map(([k,l])=>`<button data-c="${k}" class="${fc===k?'on':''}">${l} ${k==='all'?N.items.length:N.items.filter(i=>i.cat===k).length}</button>`).join('');
  document.getElementById('nKey').innerHTML=keys.map(([k,l])=>`<button data-k="${k}" class="${fk===k?'on':''}">${l}</button>`).join('');
  const a=N.items.filter(i=>(fc==='all'||i.cat===fc)&&(fk==='all'||i.insts.includes(fk))).sort((x,y)=>y.date.localeCompare(x.date));
  let last='',h='';
  a.forEach(i=>{const d=i.date.length===10?i.date.replace(/^(\d+)-(\d+)-(\d+)$/,'$1.$2.$3'):i.date.replace('-','.')+' (일자 미확인)';
   if(d!==last){h+=`<div class="day">${d}</div>`;last=d}
   h+=`<div class="nv"><span class="c" style="background:${CAT[i.cat][1]}">${CAT[i.cat][0]}</span><div><a href="${i.url}" target="_blank" rel="noopener">${i.title}</a><div class="m">${i.src} · ${i.insts.join(', ')}</div><div class="s">${i.sum}</div></div></div>`});
  document.getElementById('nList').innerHTML=h||'<div style="color:#6b7280;padding:10px">해당 기사 없음</div>';
  document.querySelectorAll('#nCat button').forEach(b=>b.onclick=()=>{fc=b.dataset.c;draw()});
  document.querySelectorAll('#nKey button').forEach(b=>b.onclick=()=>{fk=b.dataset.k;draw()});
 };
 document.querySelectorAll('#nInst .ii').forEach(e=>e.onclick=()=>{fk=e.dataset.k;fc='all';draw();document.getElementById('nList').scrollIntoView({behavior:'smooth'})});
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
