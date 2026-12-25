"""전북 이전 공공기관 분석 보고서 빌드: data/jeonbuk_analysis.json + data/jeonbuk_news.json → jeonbuk_report_vN.html(잠금)
사용: LOCK_PW=2026 python3 tools/build_jeonbuk_report.py [버전]"""
import json, os, re, sys, glob, subprocess, tempfile, html
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P=lambda *a: os.path.join(ROOT,*a)
E=html.escape

def nextv():
    vs=[int(m.group(1)) for f in glob.glob(P('jeonbuk_report_v*.html')) if (m:=re.search(r'_v(\d+)\.html$',f))]
    return max(vs)+1 if vs else 1

LV={'high':('높음','#EC3D8C','#FFF6FA'),'mid':('중간','#7B3FD0','#F3EDFC'),'low':('낮음','#8A90A2','#F4F5F9')}

def build(ver):
    A=json.load(open(P('data','jeonbuk_analysis.json'),encoding='utf-8'))
    N=json.load(open(P('data','jeonbuk_news.json'),encoding='utf-8'))
    R=A['attr']['rates']
    # 이탈 시나리오
    rows=[];tot=[0,0,0];known=0
    for i in A['insts']:
        st=i['staff']
        t=i['type']
        if i['name']=='9대 공제회': st=219; nm='건설근로자공제회(9대 공제회 중 공시분)'; t='general'  # 퇴직공제 급여 업무 중심
        else: nm=i['name']
        r=R[t]; v=[round(st*x) for x in r]
        tot=[a+b for a,b in zip(tot,v)]; known+=st
        rows.append((nm,t,st,v))
    nong=[round(460*x) for x in R['general']]
    mx=max(r[3][2] for r in rows)
    def bar(v,c):
        return ''.join(f'<div class="b" style="width:{v[k]/mx*100 if k==0 else (v[k]-v[k-1])/mx*100}%;background:{c[k]}"></div>' for k in range(3))
    attr_rows=''.join(f'<tr><td><b>{E(n)}</b><div class="sm">{"투자·운용 전문직 중심" if t=="invest" else "일반 사무직 중심"} · 적용 {int(R[t][0]*100)}/{int(R[t][1]*100)}/{int(R[t][2]*100)}%</div></td><td class="r">{s:,}</td><td class="r">{v[0]:,}</td><td class="r"><b>{v[1]:,}</b></td><td class="r">{v[2]:,}</td><td style="width:34%"><div class="sb">{bar(v,["#1C1F4A","#7B3FD0","#C9CCD8"])}</div></td></tr>' for n,t,s,v in rows)
    # 리스크 매트릭스
    F=A['factors']
    def cell(i,k):
        lv=i.get(k,'low');l,c,bg=LV[lv];note=i.get(k+'_note','')
        return f'<td class="hc" style="background:{bg};color:{c}" title="{E(note)}"><b>{l}</b>{"<i>●</i>" if note else ""}</td>'
    matrix=''.join(f'<tr><td><b>{E(i["name"])}</b><div class="sm">{E(i["g"])} · {("%s명"%format(i["staff"],",")) if i["staff"] else "인원 미확인"}</div></td>{"".join(cell(i,k) for k,_ in F)}<td class="hc" style="background:{LV[i["verdict"]][1]};color:#fff"><b>{LV[i["verdict"]][0]}</b></td></tr>' for i in A['insts'])
    notes=''.join(f'<li><b>{E(i["name"])}</b>: {E(i["one"])}{" — "+E(i["legal_note"]) if i.get("legal")!="low" and i.get("legal_note") else ""}{" — "+E(i["cost_note"]) if i.get("cost_note") else ""}</li>' for i in A['insts'])
    # 이해관계자
    pos={2:('적극 추진·환영','#7B3FD0'),1:('조건부 찬성·보완 요구','#9A8FC0'),-1:('우려','#8A90A2'),-2:('반대','#EC3D8C')}
    stake=''.join(f'<div class="col"><div class="ch" style="border-color:{pos[p][1]}">{pos[p][0]} <span>{sum(1 for s in A["stake"] if s["pos"]==p)}</span></div>'+''.join(f'<div class="sc"><b>{E(s["who"])}</b><p>{E(s["say"])}</p><small>{E(s["src"])}</small></div>' for s in A['stake'] if s['pos']==p)+'</div>' for p in (2,1,-1,-2))
    # 기사 분석
    cat={'react':('기관·노조 반응','#1C1F4A'),'local':('전북도·지자체','#7B3FD0'),'gov':('정부 발표','#4A4F63'),'issue':('쟁점·분석','#8A90A2')}
    n=len(N['items']);cc=[(k,sum(1 for x in N['items'] if x['cat']==k)) for k in cat]
    tone=''.join(f'<div style="width:{c/n*100}%;background:{cat[k][1]}">{cat[k][0]} {c}</div>' for k,c in cc if c)
    def kwn(q): return sum(1 for x in N['items'] if any(w in x['title']+x['sum'] for w in q))
    kws=sorted(((k['k'],k['tone'],kwn(k['q'])) for k in N.get('keywords',[])),key=lambda x:-x[2])
    kmx=max([c for *_,c in kws]+[1])
    cloud=''.join(f'<span class="tag {t}" style="font-size:{12+c/kmx*12}px">#{E(k)}<em>{c}</em></span>' for k,t,c in kws if c)
    inst_news=''.join(f'<tr><td><b>{E(i["name"])}</b></td><td class="r">{sum(1 for x in N["items"] if i["key"] in x["insts"])}</td><td class="r">{sum(1 for x in N["items"] if i["key"] in x["insts"] and x["cat"]=="react")}</td><td>{E(i.get("status",""))}</td><td class="sm">{E(i.get("headline",""))}</td></tr>' for i in N['insts'])
    latest=sorted(N['items'],key=lambda x:x['date'],reverse=True)[:8]
    lat=''.join(f'<li><span class="d">{E(x["date"])}</span> <a href="{E(x["url"])}" target="_blank" rel="noopener">{E(x["title"])}</a> <span class="sm">{E(x["src"])}</span></li>' for x in latest)
    basis=''.join(f'<div class="bs"><b>{E(b["k"])}</b><p>{E(b["v"])}</p><small>출처: {E(b["src"])}</small></div>' for b in A['attr']['basis'])
    watch=''.join(f'<li>{E(w)}</li>' for w in A['watch'])
    srcs=''.join(f'<li><a href="{E(u)}" target="_blank" rel="noopener">{E(t)}</a></li>' for t,u in A['sources'])
    hi=sum(1 for i in A['insts'] if i['verdict']=='high')
    doc=f'''<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{E(A["title"])} v{ver}</title>
<style>
*{{box-sizing:border-box;margin:0;padding:0}}body{{font-family:Pretendard,"Apple SD Gothic Neo","Malgun Gothic",sans-serif;background:#E9EAEF;color:#14172E;font-size:13.5px;line-height:1.55}}
.cover{{background:linear-gradient(135deg,#0E1433,#141A45 55%,#3A1F78);color:#fff;padding:34px 48px 28px}}
.cover h1{{font-size:28px;letter-spacing:-.6px}}.cover .sub{{color:rgba(255,255,255,.72);margin-top:4px}}.cover .ver{{display:inline-block;background:#fff;color:#1C1F4A;border-radius:99px;padding:1px 10px;font-size:12px;font-weight:800;margin-left:8px;vertical-align:middle}}
.kp{{display:flex;gap:34px;margin-top:22px}}.kp b{{display:block;font-size:30px;line-height:1.1}}.kp span{{font-size:12px;color:#7F84A8}}
main{{max-width:1180px;margin:0 auto;padding:22px 24px 40px}}
.card{{background:#fff;border:1px solid #E3E5EC;border-radius:14px;padding:20px 24px;margin-bottom:16px}}
h2{{font-size:18px;color:#1C1F4A;border-left:4px solid #1C1F4A;padding-left:10px;margin-bottom:12px;letter-spacing:-.3px}}h2 i{{font-style:normal;color:#8A90A2;font-size:13px;margin-right:6px}}
h3{{font-size:14px;color:#2F2A55;margin:14px 0 8px}}
.ans{{display:grid;grid-template-columns:1fr 1fr;gap:14px}}.ans>div{{background:#FBF9FF;border:1px solid #E3D8F7;border-radius:12px;padding:16px 18px}}
.ans .q{{font-size:12px;color:#7B3FD0;font-weight:800}}.ans .a{{font-size:18px;font-weight:800;color:#14172E;margin:4px 0 8px;letter-spacing:-.3px}}.ans li{{margin:4px 0 4px 16px}}
table{{width:100%;border-collapse:collapse;font-size:12.5px}}th{{background:#F4F5F9;color:#4A4F63;font-weight:700;padding:8px;text-align:left;border-bottom:1px solid #E3E5EC}}td{{padding:8px;border-bottom:1px solid #ECEEF3;vertical-align:middle}}
.r{{text-align:right;font-variant-numeric:tabular-nums}}.sm{{font-size:11.5px;color:#8A90A2}}
.hc{{text-align:center;font-size:12px;border:2px solid #fff;border-radius:6px}}.hc i{{font-style:normal;font-size:8px;margin-left:3px;vertical-align:super}}
.sb{{display:flex;height:14px;border-radius:4px;overflow:hidden;background:#F4F5F9}}.sb .b{{height:100%}}
.tot td{{font-weight:800;background:#F4F5F9}}
.bsw{{display:grid;grid-template-columns:repeat(2,1fr);gap:10px}}.bs{{background:#F4F5F9;border-radius:10px;padding:10px 14px}}.bs b{{color:#1C1F4A}}.bs p{{font-size:12.5px;color:#3A3F52;margin-top:3px}}.bs small{{color:#8A90A2;font-size:11px}}
.stk{{display:grid;grid-template-columns:repeat(4,1fr);gap:10px}}.ch{{font-weight:800;font-size:13px;border-top:4px solid;padding-top:6px;margin-bottom:8px;color:#1C1F4A}}.ch span{{float:right;color:#8A90A2}}
.sc{{background:#F4F5F9;border-radius:10px;padding:10px 12px;margin-bottom:8px}}.sc b{{font-size:13px}}.sc p{{font-size:12px;color:#3A3F52;margin:3px 0}}.sc small{{font-size:11px;color:#8A90A2}}
.tone{{display:flex;height:26px;border-radius:8px;overflow:hidden;font-size:11.5px;font-weight:700;color:#fff}}.tone div{{display:flex;align-items:center;justify-content:center;white-space:nowrap;overflow:hidden}}
.cloud{{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin-top:12px}}
.tag{{border-radius:99px;padding:3px 11px;font-weight:700;border:1px solid transparent}}.tag em{{font-style:normal;margin-left:4px;opacity:.7}}
.tag.neg{{background:#fff;color:#14172E;border-color:#E3E5EC}}.tag.neg:before{{content:"";display:inline-block;width:6px;height:6px;border-radius:50%;background:#EC3D8C;margin-right:5px;vertical-align:middle}}
.tag.pos{{background:#F3EDFC;color:#7B3FD0}}.tag.neu{{background:#ECEEF3;color:#4A4F63}}
ul.l li{{margin:5px 0 5px 18px}}.d{{font-size:11.5px;color:#4A4F63;font-weight:700}}a{{color:#14172E;font-weight:600;text-decoration:none}}a:hover{{color:#3C6DF0;text-decoration:underline}}
.memo{{background:#FFF8E6;border-top:3px solid #F0A800;border-radius:8px;padding:10px 14px;font-size:12px;color:#4A4F63;margin-top:12px}}
.lg{{display:flex;gap:14px;font-size:11.5px;color:#4A4F63;margin-top:8px}}.lg span:before{{content:"";display:inline-block;width:10px;height:10px;border-radius:2px;margin-right:4px;vertical-align:middle;background:var(--c)}}
@media print{{body{{background:#fff}}.card{{break-inside:avoid}}}}
</style></head><body>
<div class="cover"><h1>{E(A["title"])}<span class="ver">v{ver}</span></h1><div class="sub">제2차 공공기관 지방이전 계획(2026.12.23) 중 전북 배치 15개 기관 · 기준일 {A["asof"]} · 언론 보도 {n}건·알리오 공시·정부 발표 분석</div>
<div class="kp"><div><b>15</b><span>전북 이전 기관</span></div><div><b>{known:,}명</b><span>인원 확인분(공제회 8곳 제외)</span></div><div><b style="color:#FF4FA0">{tot[0]:,}~{tot[2]:,}명</b><span>3년 내 이탈 추정 범위</span></div><div><b>{hi}곳</b><span>이전 위험 '높음' 기관군</span></div></div></div>
<main>
<div class="card"><h2><i>00</i>핵심 답변</h2><div class="ans">
<div><div class="q">Q1. 전주로 옮기는 기관들은 아무 문제 없이 이동할 수 있는가?</div><div class="a">아니오 — 기관별로 다르며, 3개 기관군은 큰 장애가 있음</div><ul>
<li><b>농협중앙회</b>: 농협법 제114조(주사무소 서울)를 개정하지 않으면 이전 자체가 불가능. 노조·농업계 반발, 2,520억원대 비용.</li>
<li><b>KIC·9대 공제회</b>: 법적 장애는 상대적으로 작지만, 운용 인력 이탈이 최대 위험. 국민연금 기금운용본부에서 같은 일이 있었음.</li>
<li><b>소규모 4곳</b>(농금원·공간정보 2곳·번역원): LX 등 기존 이전기관과 연계되고 반발 보도도 적어 비교적 순조로울 전망.</li></ul></div>
<div><div class="q">Q2. 퇴직·이직으로 이탈할 인구를 예측할 수 있는가?</div><div class="a">선례 기반 범위 추정은 가능: 3년 내 약 {tot[0]:,}~{tot[2]:,}명(기준 {tot[1]:,}명)</div><ul>
<li>인원이 확인된 {known:,}명 기준이며, 공시가 없는 공제회 8곳은 제외. 농협을 노조 주장(이전 가능 460명) 기준으로 잡으면 농협 몫이 {nong[0]}~{nong[2]}명으로 줄어듦.</li>
<li>투자·운용 기관은 국민연금 선례로 15~35%, 일반 사무 기관은 1기 정착 실태로 5~15%를 가정.</li>
<li>노조 설문의 '이직 의향 86.9%'는 의향일 뿐이라 그대로 쓰지 않음. 확정 수치는 2027년 상반기 기관별 이전계획과 퇴사 공시로 확인해야 함.</li></ul></div>
</div></div>

<div class="card"><h2><i>01</i>이전 장애 요인 매트릭스 <span class="sm" style="font-weight:400">— ● 표시 칸에 마우스를 올리면 근거가 보입니다</span></h2>
<table><tr><th style="width:22%">기관</th>{"".join(f"<th style='text-align:center'>{E(l)}</th>" for _,l in F)}<th style="text-align:center">종합</th></tr>{matrix}</table>
<div class="lg"><span style="--c:#EC3D8C">높음</span><span style="--c:#7B3FD0">중간</span><span style="--c:#8A90A2">낮음</span></div>
<h3>기관별 판정</h3><ul class="l">{notes}</ul>
<div class="memo">평가 기준: 법·제도(소재지 법정 여부), 반발(노조·이해관계자 공식 반대 표명), 전문인력(시장 이직이 쉬운 전문직 비중), 업무 특성(서울·해외 대면 필요성), 비용(보도된 추산), 입주 공간(전북도 102곳 확보 기준). 보도와 공시를 바탕으로 한 정성 평가입니다.</div></div>

<div class="card"><h2><i>02</i>이탈 인구 추정 (이전 후 3년, 정상 이직 제외)</h2>
<table><tr><th>기관</th><th class="r">인원</th><th class="r">저</th><th class="r">기준</th><th class="r">고</th><th>범위</th></tr>{attr_rows}
<tr class="tot"><td>합계(인원 확인분)</td><td class="r">{known:,}</td><td class="r">{tot[0]:,}</td><td class="r">{tot[1]:,}</td><td class="r">{tot[2]:,}</td><td></td></tr></table>
<div class="lg"><span style="--c:#1C1F4A">저 시나리오</span><span style="--c:#7B3FD0">기준까지</span><span style="--c:#C9CCD8">고까지</span></div>
<h3>추정 근거</h3><div class="bsw">{basis}</div>
<div class="memo">{E(A["attr"]["note"])} 농협은 중앙본부 1,167명 전원 이전을 전제로 했고, 노조 주장(460명)대로라면 농협 몫은 {nong[0]}~{nong[2]}명입니다.</div></div>

<div class="card"><h2><i>03</i>이해관계자 입장 지도</h2><div class="stk">{stake}</div></div>

<div class="card"><h2><i>04</i>언론 보도 분석 <span class="sm" style="font-weight:400">— 기사 {n}건, 최종 갱신 {E(N["updated"])}</span></h2>
<div class="tone">{tone}</div><div class="cloud">{cloud}</div>
<h3>기관별 보도량</h3><table><tr><th>기관</th><th class="r">기사</th><th class="r">반발 보도</th><th>상태</th><th>쟁점</th></tr>{inst_news}</table>
<h3>최근 기사</h3><ul class="l">{lat}</ul></div>

<div class="card"><h2><i>05</i>향후 모니터링 지표</h2><ul class="l">{watch}</ul></div>
<div class="card"><h2><i>06</i>출처</h2><ul class="l" style="columns:2;font-size:12px">{srcs}</ul>
<div class="memo">노조·기관 수치는 각 주체의 자체 추산이며, 이탈 추정은 가정을 둔 시나리오로 확정 예측이 아닙니다. 인원은 알리오 2026 임직원 수(임원·정규직·무기계약·기간제 현원 합) 기준입니다.</div></div>
</main></body></html>'''
    plain=os.environ.get('PLAIN_OUT') or os.path.join(tempfile.gettempdir(),f'jeonbuk_v{ver}_plain.html')
    open(plain,'w',encoding='utf-8').write(doc)
    out=P(f'jeonbuk_report_v{ver}.html')
    env=dict(os.environ);env.setdefault('LOCK_PW','2026');env['LOCK_TITLE']=A['title']
    subprocess.run([sys.executable,P('tools','lock_html.py'),plain,out,P('tools','logo_heerim_dark.png')],check=True,env=env)
    return out,plain,tot,known,nong

if __name__=='__main__':
    v=int(sys.argv[1]) if len(sys.argv)>1 else nextv()
    print(build(v))
