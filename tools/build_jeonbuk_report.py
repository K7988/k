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
    attr_rows=''.join(f'<tr><td><b>{E(n)}</b><div class="sm">{"투자·운용 전문직 중심" if t=="invest" else "일반 사무직 중심"} · 적용 {int(R[t][0]*100)}/{int(R[t][1]*100)}/{int(R[t][2]*100)}%</div></td><td class="r">{s:,}</td><td class="r">{v[0]:,}</td><td class="r"><b>{v[1]:,}</b></td><td class="r">{v[2]:,}</td><td style="width:30%"><div class="sb">{bar(v,["#1C1F4A","#7B3FD0","#C9CCD8"])}</div></td></tr>' for n,t,s,v in rows)
    def rk(s,v): return f'<td class="r">{s-v[2]:,}</td><td class="r"><b>{s-v[1]:,}</b></td><td class="r">{s-v[0]:,}</td><td class="r">{(s-v[1])/s*100:.0f}%</td>'
    def rbar(s,v):
        a=(s-v[2])/s*100;b=(v[2]-v[1])/s*100;c=(v[1]-v[0])/s*100;d=v[0]/s*100
        return f'<div class="sb"><div class="b" style="width:{a}%;background:#1C1F4A"></div><div class="b" style="width:{b}%;background:#7B3FD0"></div><div class="b" style="width:{c}%;background:#C9CCD8"></div><div class="b" style="width:{d}%;background:repeating-linear-gradient(45deg,#F3C2DA 0 3px,#fff 3px 6px)"></div></div>'
    rem_rows=''.join(f'<tr><td><b>{E(n)}</b></td><td class="r">{s:,}</td>{rk(s,v)}<td style="width:30%">{rbar(s,v)}</td></tr>' for n,t,s,v in rows)
    rem_tot=f'<tr class="tot"><td>합계(인원 확인분)</td><td class="r">{known:,}</td><td class="r">{known-tot[2]:,}</td><td class="r">{known-tot[1]:,}</td><td class="r">{known-tot[0]:,}</td><td class="r">{(known-tot[1])/known*100:.1f}%</td><td></td></tr>'
    def cbar(s,v):
        a=(s-v[2])/s*100;b=(v[2]-v[1])/s*100;c=(v[1]-v[0])/s*100;d=v[0]/s*100
        return f'<div class="sb"><div class="b" style="width:{a}%;background:#1C1F4A"></div><div class="b" style="width:{b}%;background:#C9CCD8"></div><div class="b" style="width:{c}%;background:#EC3D8C;opacity:.55"></div><div class="b" style="width:{d}%;background:#EC3D8C"></div></div>'
    def cbar2(s,v):
        k=(s-v[1])/s*100;lo=v[0]/s*100;hi=v[2]/s*100
        return f'<div class="sb" style="position:relative"><div class="b" style="width:{k}%;background:#1C1F4A"></div><div class="b" style="width:{100-k}%;background:#EC3D8C"></div><div style="position:absolute;top:-2px;bottom:-2px;left:{100-hi}%;width:{hi-lo}%;border:2px solid #8A90A2;border-radius:3px"></div></div>'
    comb_rows=''.join(f'<tr><td><b>{E(n)}</b><div class="sm">{"투자·운용 전문직 중심" if t=="invest" else "일반 사무직 중심"} · 이탈률 {int(R[t][0]*100)}/{int(R[t][1]*100)}/{int(R[t][2]*100)}%</div></td><td class="r">{s:,}</td><td class="r lo">{v[0]:,}</td><td class="r lo"><b>{v[1]:,}</b></td><td class="r lo">{v[2]:,}</td><td class="r rm">{s-v[2]:,}</td><td class="r rm"><b>{s-v[1]:,}</b></td><td class="r rm">{s-v[0]:,}</td><td class="r">{(s-v[1])/s*100:.0f}%</td><td>{cbar2(s,v)}</td></tr>' for n,t,s,v in rows)
    comb_tot=f'<tr class="tot"><td>합계(인원 확인분)</td><td class="r">{known:,}</td><td class="r">{tot[0]:,}</td><td class="r">{tot[1]:,}</td><td class="r">{tot[2]:,}</td><td class="r">{known-tot[2]:,}</td><td class="r">{known-tot[1]:,}</td><td class="r">{known-tot[0]:,}</td><td class="r">{(known-tot[1])/known*100:.1f}%</td><td></td></tr>'
    inv=[r for r in rows if r[1]=='invest'];gen=[r for r in rows if r[1]=='general']
    def grp(g):
        st=sum(r[2] for r in g);lo=sum(r[3][0] for r in g);md=sum(r[3][1] for r in g);hi=sum(r[3][2] for r in g);return st,lo,md,hi
    gi,gg=grp(inv),grp(gen)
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
.tot td{{font-weight:800;background:#F4F5F9}}.ar th.gh{{text-align:center;border-bottom:1px solid #E3E5EC}}.ar th{{white-space:nowrap}}.ar td.lo{{background:#FFF6FA}}.ar td.rm{{background:#F6F7FB}}.ar .tot td{{background:#ECEEF3}}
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
<div class="kp"><div><b>15</b><span>전북 이전 기관</span></div><div><b>{known:,}명</b><span>인원 확인분(공제회 8곳 제외)</span></div><div><b style="color:#FF4FA0">{tot[0]:,}~{tot[2]:,}명</b><span>3년 내 이탈 추정 범위</span></div><div><b>{known-tot[1]:,}명</b><span>3년 후 잔여 인력(기준)</span></div><div><b>{hi}곳</b><span>이전 위험 '높음' 기관군</span></div></div></div>
<main>
<div class="card"><h2><i>00</i>핵심 답변</h2><div class="ans">
<div><div class="q">Q1. 전주로 옮기는 기관들은 아무 문제 없이 이동할 수 있는가?</div><div class="a">원활한 이전은 어려울 것으로 판단됨 — 3개 기관군에 중대한 장애 요인 존재</div><ul>
<li><b>농협중앙회</b>: 농협법 제114조(주된 사무소 서울 규정)의 개정이 선결 요건으로, 입법이 지연될 경우 이전 일정 전체가 순연될 수밖에 없음. 노조·농업계의 조직적 반대와 2,500억원대 비용 부담이 중첩됨.</li>
<li><b>KIC·9대 공제회</b>: 법적 제약은 상대적으로 경미하나, 운용 전문인력 유출이 최대 위험 요인임. 국민연금 기금운용본부의 전주 이전 과정에서 동일한 양상이 이미 관측된 바 있음.</li>
<li><b>소규모 4개 기관</b>(농금원·공간정보 2곳·번역원): LX 등 기존 이전기관과의 기능적 연계가 가능하고 반대 여론도 미약하여, 비교적 순조로운 이전이 예상됨.</li></ul></div>
<div><div class="q">Q2. 퇴직·이직으로 이탈할 인구를 예측할 수 있는가?</div><div class="a">선례에 근거한 범위 추정은 가능 — 3년 내 {tot[0]:,}~{tot[2]:,}명 이탈, 잔여 {known-tot[2]:,}~{known-tot[0]:,}명</div><ul>
<li>인원이 확인된 {known:,}명을 모집단으로 하며, 기준 시나리오상 {tot[1]:,}명이 이탈하고 {known-tot[1]:,}명(잔류율 {(known-tot[1])/known*100:.1f}%)이 잔류할 것으로 추산됨. 인원 공시가 없는 공제회 8곳은 제외됨.</li>
<li>투자·운용 기관에는 국민연금 기금운용본부 선례를 근거로 15~35%, 일반 사무 기관에는 1차 이전기관 정착 실태를 근거로 5~15%의 이탈률을 가정함.</li>
<li>노조 설문의 이직 의향(86.9%)은 실제 이탈을 상회하는 경향이 있어 직접 반영하지 않았으며, 확정치는 2027년 상반기 기관별 이전계획과 퇴사 공시를 통해 검증되어야 함.</li></ul></div>
</div></div>

<div class="card"><h2><i>01</i>이전 장애 요인 매트릭스 <span class="sm" style="font-weight:400">— ● 표시 칸에 커서를 올리면 판단 근거가 표시됨</span></h2>
<table><tr><th style="width:22%">기관</th>{"".join(f"<th style='text-align:center'>{E(l)}</th>" for _,l in F)}<th style="text-align:center">종합</th></tr>{matrix}</table>
<div class="lg"><span style="--c:#EC3D8C">높음</span><span style="--c:#7B3FD0">중간</span><span style="--c:#8A90A2">낮음</span></div>
<h3>기관별 판정</h3><ul class="l">{notes}</ul>
<div class="memo">평가 기준: 법·제도(소재지의 법정 여부), 반발(노조·이해관계자의 공식 반대 표명), 전문인력(외부 노동시장 이동성이 높은 전문직 비중), 업무 특성(서울·해외 대면 수요), 비용(보도된 추산치), 입주 공간(전북도 확보 공간 102곳 기준). 언론 보도와 공시 자료에 기초한 정성 평가임.</div></div>

<div class="card"><h2><i>02</i>이탈 인력 및 잔여 인력 추정 <span class="sm" style="font-weight:400">— 이전 후 3년, 통상 이직 제외 · 결원 보충이 없다는 전제</span></h2>
<table class="ar"><tr><th rowspan="2">기관</th><th rowspan="2" class="r">현원</th><th colspan="3" class="gh">이탈 인력</th><th colspan="3" class="gh">잔여 인력</th><th rowspan="2" class="r">기준<br>잔류율</th><th rowspan="2" style="width:22%">현원 구성(기준)</th></tr>
<tr><th class="r">저</th><th class="r">기준</th><th class="r">고</th><th class="r">고 이탈 시</th><th class="r">기준</th><th class="r">저 이탈 시</th></tr>{comb_rows}{comb_tot}</table>
<div class="lg"><span style="--c:#1C1F4A">기준 잔여 인력</span><span style="--c:#EC3D8C">기준 이탈 인력</span><span style="--c:#C9CCD8">저~고 시나리오 변동폭</span></div>
<div class="memo">{E(A["attr"]["note"])} 농협은 중앙본부 1,167명 전원 이전을 전제로 하였으며, 노조 주장(460명)을 적용할 경우 농협의 이탈 규모는 {nong[0]}~{nong[2]}명으로 축소됨.</div>
<h3>추정 근거</h3><div class="bsw">{basis}</div>
<h3>시사점</h3><ul class="l">
<li><b>투자·운용 기관군</b>(현원 {gi[0]:,}명): 기준 시나리오상 {gi[0]-gi[2]:,}명(범위 {gi[0]-gi[3]:,}~{gi[0]-gi[1]:,}명)이 잔류하여 잔류율은 {(gi[0]-gi[3])/gi[0]*100:.0f}~{(gi[0]-gi[1])/gi[0]*100:.0f}% 수준으로 추산됨. 유출이 시니어 운용역에 편중될 경우 인원 감소율 이상의 운용 역량 저하가 우려되며, 국민연금 기금운용본부에서 이전 후 결원이 장기화된 전례가 있음.</li>
<li><b>일반 사무 기관군</b>(현원 {gg[0]:,}명): 기준 {gg[0]-gg[2]:,}명이 잔류하여 잔류율 {(gg[0]-gg[3])/gg[0]*100:.0f}~{(gg[0]-gg[1])/gg[0]*100:.0f}%로 조직 기능 유지에는 지장이 크지 않을 것으로 판단됨. 다만 단신부임 비중 확대에 따른 정주 효과 약화가 예상됨.</li>
<li><b>결원 보충 여력</b>: 지역인재 의무채용(30% 이상)과 경력직 채용으로 결원을 메울 수 있으나, 운용역 등 전문직은 지역 내 인력 풀이 얕아 충원에 상당한 시차가 발생할 것으로 보임.</li>
<li><b>농협 범위 변수</b>: 실이전 인원이 노조 주장대로 460명에 그칠 경우 잔여 인력은 기준 {460-nong[1]:,}명(범위 {460-nong[2]:,}~{460-nong[0]:,}명)으로, 이전 효과 자체가 크게 축소됨.</li></ul></div>

<div class="card"><h2><i>03</i>이해관계자 입장 지도</h2><div class="stk">{stake}</div></div>

<div class="card"><h2><i>04</i>언론 보도 분석 <span class="sm" style="font-weight:400">— 기사 {n}건, 최종 갱신 {E(N["updated"])}</span></h2>
<div class="tone">{tone}</div><div class="cloud">{cloud}</div>
<h3>기관별 보도량</h3><table><tr><th>기관</th><th class="r">기사</th><th class="r">반발 보도</th><th>상태</th><th>쟁점</th></tr>{inst_news}</table>
<h3>최근 기사</h3><ul class="l">{lat}</ul></div>

<div class="card"><h2><i>05</i>향후 모니터링 지표</h2><ul class="l">{watch}</ul></div>
<div class="card"><h2><i>06</i>출처</h2><ul class="l" style="columns:2;font-size:12px">{srcs}</ul>
<div class="memo">노조·기관이 제시한 수치는 각 주체의 자체 추산이며, 이탈 및 잔여 인력 추정은 명시된 가정에 따른 시나리오로서 확정 예측이 아님. 인원은 알리오 2026년 임직원 수(임원·정규직·무기계약직·기간제 현원 합계) 기준임.</div></div>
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
