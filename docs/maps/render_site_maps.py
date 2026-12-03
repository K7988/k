# OSM 데이터로 삼성동 97-1 주변 평면 지도(map2d.svg)와 입체 지도(map3d.svg) 생성
import json, math
o = json.load(open('osm.json', encoding='utf-8')); N = o['nodes']; W = o['ways']
R = json.load(open('rels.json', encoding='utf-8'))
SITE = (37.51850, 127.06235)
KX, KY = 88200.0, 111000.0  # m per deg lon/lat
def m(lat, lon): return ((lon - SITE[1]) * KX, (lat - SITE[0]) * KY)  # 미터, 부지 중심 원점
def coords(nds): return [m(N[n][0], N[n][1]) for n in nds if n in N]

def rings(rel_id):  # 멀티폴리곤 외곽 조립
    mem, t = R[rel_id]; segs = [coords(W[r][0]) for ty, r, role in mem if ty == 'way' and role in ('outer', '') and r in W]
    segs = [s for s in segs if len(s) > 1]; out = []
    while segs:
        cur = segs.pop(0); changed = True
        while changed and cur[0] != cur[-1]:
            changed = False
            for i, s in enumerate(segs):
                if s[0] == cur[-1]: cur += s[1:]
                elif s[-1] == cur[-1]: cur += s[::-1][1:]
                elif s[-1] == cur[0]: cur = s + cur[1:]
                elif s[0] == cur[0]: cur = s[::-1] + cur[1:]
                else: continue
                segs.pop(i); changed = True; break
        out.append(cur)
    return out

LAND = [('한강', 37.5285, 127.0590, 1), ('탄천', 37.5150, 127.0700, 1), ('코엑스', 37.5117, 127.0597, 0), ('현대차 GBC(공사 중)', 37.5128, 127.0630, 0), ('봉은사', 37.5153, 127.0573, 0), ('경기고', 37.5160, 127.0559, 0),
        ('청담르엘', 37.5223, 127.0597, 0), ('영동대교', 37.5283, 127.0561, 0), ('청담대교', 37.5269, 127.0646, 0), ('잠실종합운동장', 37.5151, 127.0736, 0), ('청담근린공원', 37.5213, 127.0526, 0), ('뚝섬한강공원', 37.5298, 127.0693, 0)]
STA = [('삼성역 2호선', 37.50884, 127.06314), ('봉은사역 9호선', 37.51419, 127.06024), ('청담역 7호선', 37.51909, 127.05168), ('삼성중앙역 9호선', 37.5131, 127.05347), ('종합운동장역', 37.51106, 127.07372)]
def dist(lat, lon): x, y = m(lat, lon); return math.hypot(x, y)

def fmt(pts): return ' '.join(f'{x:.1f},{y:.1f}' for x, y in pts)

# ---------- 평면 지도 ----------
def map2d(Wpx=760, Hpx=620, half_w=1450, half_h=1180):
    sx = Wpx / (2 * half_w); P = lambda p: (Wpx / 2 + p[0] * sx, Hpx / 2 - p[1] * sx)
    inb = lambda p: abs(p[0]) < half_w * 1.3 and abs(p[1]) < half_h * 1.3
    s = [f'<svg viewBox="0 0 {Wpx} {Hpx}" width="{Wpx}" height="{Hpx}" font-family="IBM Plex Sans KR"><defs><clipPath id="cl"><rect width="{Wpx}" height="{Hpx}"/></clipPath>'
         f'<pattern id="hs" width="5" height="5" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="5" height="5" fill="#D6246E" fill-opacity=".12"/><line x1="0" y1="0" x2="0" y2="5" stroke="#D6246E" stroke-width="2"/></pattern></defs><g clip-path="url(#cl)"><rect width="{Wpx}" height="{Hpx}" fill="#F7F6F3"/>']
    for rid in ('152336', '9035438'):
        if rid in R:
            for rg in rings(rid):
                if len(rg) > 2: s.append(f'<polygon points="{fmt(P(p) for p in rg)}" fill="#CFE0F0" stroke="#A9C4DE" stroke-width=".8"/>')
    for wid, (nds, t) in W.items():
        if t.get('leisure') == 'park' or t.get('landuse') in ('grass', 'forest') or t.get('leisure') == 'garden':
            c = coords(nds)
            if len(c) > 2 and inb(c[0]): s.append(f'<polygon points="{fmt(P(p) for p in c)}" fill="#DCE8D2"/>')
    for wid, (nds, t) in W.items():
        if 'building' in t:
            c = coords(nds)
            if len(c) > 2 and inb(c[0]): s.append(f'<polygon points="{fmt(P(p) for p in c)}" fill="#E1E0DC"/>')
    RW = {'motorway': (5.5, '#F2C46D'), 'trunk': (5, '#F2C46D'), 'primary': (4.2, '#FFFFFF'), 'secondary': (3.2, '#FFFFFF'), 'tertiary': (2.2, '#FFFFFF'), 'residential': (1.2, '#FFFFFF'), 'unclassified': (1.2, '#FFFFFF')}
    for lvl in ('residential', 'unclassified', 'tertiary', 'secondary', 'primary', 'trunk', 'motorway'):
        for wid, (nds, t) in W.items():
            if t.get('highway') == lvl or t.get('highway') == lvl + '_link':
                c = coords(nds)
                if len(c) > 1 and any(inb(p) for p in c):
                    w, col = RW[lvl]
                    s.append(f'<polyline points="{fmt(P(p) for p in c)}" fill="none" stroke="#C9C6BF" stroke-width="{w + 1.4}" stroke-linecap="round"/><polyline points="{fmt(P(p) for p in c)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>')
    cx, cy = P((0, 0))
    for r_, lab in ((500, '500m'), (1000, '1km')):
        s.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r_ * sx:.1f}" fill="none" stroke="#D6246E" stroke-width="1" stroke-dasharray="5 4" stroke-opacity=".7"/><text x="{cx + r_ * sx * .71 + 4:.1f}" y="{cy - r_ * sx * .71:.1f}" font-size="10" fill="#D6246E" font-weight="600">{lab}</text>')
    for n, la, lo in STA:
        x, y = P(m(la, lo)); s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="6" fill="#fff" stroke="#2F3E55" stroke-width="2.2"/><text x="{x + 9:.1f}" y="{y + 4:.1f}" font-size="10.5" font-weight="600" fill="#2F3E55" paint-order="stroke" stroke="#fff" stroke-width="3">{n}</text>')
    for n, la, lo, water in LAND:
        x, y = P(m(la, lo)); s.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{13 if water else 10.5}" font-weight="{700 if water else 600}" fill="{"#4F7FB0" if water else "#3A3F46"}" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="{0 if water else 3}" {"font-style=\"italic\"" if water else ""}>{n}</text>')
    s.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="16" fill="url(#hs)" stroke="#D6246E" stroke-width="2.4"/><circle cx="{cx:.1f}" cy="{cy:.1f}" r="4" fill="#D6246E"/><text x="{cx:.1f}" y="{cy - 22:.1f}" font-size="13" font-weight="900" fill="#D6246E" text-anchor="middle" font-family="Noto Sans KR" paint-order="stroke" stroke="#fff" stroke-width="4">삼성동 97-1</text>')
    # 축척 · 방위
    s.append(f'<g transform="translate({Wpx - 130},{Hpx - 26})"><rect width="{500 * sx:.1f}" height="5" fill="#1E232B"/><text x="0" y="-5" font-size="9">0</text><text x="{500 * sx:.1f}" y="-5" font-size="9" text-anchor="end">500m</text></g>')
    s.append(f'<g transform="translate({Wpx - 30},34)"><path d="M0,-18 L7,6 L0,1 L-7,6z" fill="#1E232B"/><text y="20" font-size="10" text-anchor="middle" font-weight="700">N</text></g>')
    s.append(f'<text x="8" y="{Hpx - 8}" font-size="8" fill="#7A818B">© OpenStreetMap contributors (ODbL) · 부지 위치는 인접 지번(97-2) 도로명 주소 기준 추정</text></g></svg>')
    return ''.join(s)

# ---------- 입체 지도 (등각 투영) ----------
def height(t):
    if 'building:levels' in t:
        try: return float(t['building:levels'].split(';')[0]) * 3.3
        except ValueError: pass
    b = t.get('building', 'yes')
    return {'apartments': 45, 'residential': 15, 'commercial': 18, 'office': 40, 'hotel': 60, 'school': 13, 'house': 8}.get(b, 9)
def map3d(Wpx=900, Hpx=560, R_=850, zs=1.0):
    a = math.radians(30); ang = math.radians(-35)  # 북동쪽에서 바라보는 회전
    def rot(p): x, y = p; return (x * math.cos(ang) - y * math.sin(ang), x * math.sin(ang) + y * math.cos(ang))
    def iso(p, z=0):
        x, y = rot(p); return ((x - y) * math.cos(a), -(x + y) * math.sin(a) - z * zs)
    items = []
    for wid, (nds, t) in W.items():
        if 'building' not in t: continue
        c = coords(nds)
        if len(c) < 3: continue
        cxm = sum(p[0] for p in c) / len(c); cym = sum(p[1] for p in c) / len(c)
        if math.hypot(cxm, cym) > R_: continue
        h = height(t); name = t.get('name', '')
        if 'GBC' in name or '글로벌비즈니스센터' in name: continue
        rx, ry = rot((cxm, cym)); items.append((rx + ry, c, h, name, t))
    gb = [(n, la, lo) for n, la, lo, w in LAND if 'GBC' in n]
    items.sort(key=lambda i: -i[0])
    allp = [iso(p, 0) for _, c, _, _, _ in items for p in c]
    minx = min(p[0] for p in allp); maxx = max(p[0] for p in allp); miny = min(p[1] for p in allp) - 220; maxy = max(p[1] for p in allp)
    sc = min((Wpx - 20) / (maxx - minx), (Hpx - 20) / (maxy - miny))
    S = lambda q: (10 + (q[0] - minx) * sc, 10 + (q[1] - miny) * sc)
    s = [f'<svg viewBox="0 0 {Wpx} {Hpx}" width="{Wpx}" height="{Hpx}" font-family="IBM Plex Sans KR"><defs><linearGradient id="sk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#F3F2EE"/></linearGradient></defs><rect width="{Wpx}" height="{Hpx}" fill="url(#sk)"/>']
    # 지면: 물 · 공원 · 도로
    for rid in ('152336', '9035438'):
        for rg in rings(rid):
            pts = [S(iso(p)) for p in rg if math.hypot(*p) < R_ * 1.6]
            if len(pts) > 2: s.append(f'<polygon points="{fmt(pts)}" fill="#D3E3F2" stroke="#B4CDE4" stroke-width=".6"/>')
    for wid, (nds, t) in W.items():
        if t.get('leisure') == 'park':
            c = coords(nds)
            if len(c) > 2 and math.hypot(*c[0]) < R_ * 1.2: s.append(f'<polygon points="{fmt(S(iso(p)) for p in c)}" fill="#DDE9D3"/>')
    for wid, (nds, t) in W.items():
        hw = t.get('highway')
        if hw in ('motorway', 'trunk', 'primary', 'secondary'):
            c = [p for p in coords(nds) if math.hypot(*p) < R_ * 1.15]
            if len(c) > 1: s.append(f'<polyline points="{fmt(S(iso(p)) for p in c)}" fill="none" stroke="{"#F0C878" if hw in ("motorway", "trunk") else "#FFFFFF"}" stroke-width="{4 if hw in ("motorway", "trunk") else 3}" stroke-linecap="round" stroke-opacity=".95"/>')
    site_poly = [(-38, -30), (38, -30), (38, 30), (-38, 30)]
    def prism(c, h, top, side1, side2, stroke='#9A9790', op=1, dash=''):
        out = []
        n = len(c)
        for i in range(n):
            p1, p2 = c[i], c[(i + 1) % n]
            q = [S(iso(p1)), S(iso(p2)), S(iso(p2, h)), S(iso(p1, h))]
            r1, r2 = rot(p1), rot(p2); nx = (r2[1] - r1[1]); ny = -(r2[0] - r1[0])
            if nx + ny < 0: continue  # 보이는 면만
            col = side1 if nx > ny else side2
            out.append(f'<polygon points="{fmt(q)}" fill="{col}" fill-opacity="{op}" stroke="{stroke}" stroke-width=".35" {dash}/>')
        out.append(f'<polygon points="{fmt(S(iso(p, h)) for p in c)}" fill="{top}" fill-opacity="{op}" stroke="{stroke}" stroke-width=".35" {dash}/>')
        return ''.join(out)
    placed_site = False
    for depth, c, h, name, t in items:
        sd = rot((0, 0));
        if not placed_site and depth < sd[0] + sd[1]:
            s.append(prism(site_poly, 140, '#F4B8CF', '#D6246E', '#B81E5E', '#8E1749', .92)); placed_site = True
        if math.hypot(*c[0]) < 45: continue  # 부지 안 기존 저층 건물은 생략
        tall = h > 60
        s.append(prism(c, h, '#FFFFFF' if not tall else '#EEF2F7', '#D9D7D1' if not tall else '#C7D3E2', '#C5C2BA' if not tall else '#AFC0D5'))
    if not placed_site: s.append(prism(site_poly, 140, '#F4B8CF', '#D6246E', '#B81E5E', '#8E1749', .92))
    for n, la, lo in gb:
        p = m(la, lo); c = [(p[0] - 70, p[1] - 70), (p[0] + 70, p[1] - 70), (p[0] + 70, p[1] + 70), (p[0] - 70, p[1] + 70)]
        s.append(prism(c, 230, 'none', 'none', 'none', '#6F98C8', 1, 'stroke-dasharray="4 3" stroke-width="1.2"'))
    def lab(t, p, z, col='#1E232B', fs=11, w=700, dy=-8):
        x, y = S(iso(p, z)); return f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{x:.1f}" y2="{y + dy:.1f}" stroke="{col}" stroke-width=".8"/><text x="{x:.1f}" y="{y + dy - 4:.1f}" font-size="{fs}" font-weight="{w}" fill="{col}" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="3">{t}</text>'
    s.append(lab('삼성동 97-1 · 계획 볼륨(예시)', (0, 0), 140, '#D6246E', 13, 900, -18))
    for n, la, lo, w in LAND:
        p = m(la, lo)
        if math.hypot(*p) < R_ * 1.05: s.append(lab(n, p, 240 if 'GBC' in n else (0 if w else 30), '#4F7FB0' if w else '#2F3E55', 12 if w else 10.5, 700, -6 if w else -14))
    for n, la, lo in STA:
        p = m(la, lo)
        if math.hypot(*p) < R_ * 1.05:
            x, y = S(iso(p)); s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="#fff" stroke="#2F3E55" stroke-width="2"/><text x="{x + 8:.1f}" y="{y + 4:.1f}" font-size="10" font-weight="600" fill="#2F3E55" paint-order="stroke" stroke="#fff" stroke-width="3">{n}</text>')
    s.append(f'<text x="10" y="{Hpx - 8}" font-size="8" fill="#7A818B">© OpenStreetMap contributors (ODbL) · 건물 높이는 OSM 층수(없으면 용도별 추정) · 부지 볼륨과 GBC 외형은 예시</text></svg>')
    return ''.join(s)

open('map2d.svg', 'w', encoding='utf-8').write(map2d())
open('map3d.svg', 'w', encoding='utf-8').write(map3d())
D = {n: round(dist(la, lo)) for n, la, lo in STA}
D.update({n: round(dist(la, lo)) for n, la, lo, w in LAND})
# 한강 · 탄천 최근접 거리
for rid, n in (('152336', '한강 수면'), ('9035438', '탄천 수면')):
    best = min((math.hypot(*p) for rg in rings(rid) for p in rg), default=None); D[n] = round(best) if best else None
D['청담사거리(명품거리)'] = round(dist(37.52422, 127.04735)); D['대치 학원가(은마 사거리)'] = round(dist(37.4995, 127.0634))
json.dump(D, open('dist.json', 'w'), ensure_ascii=False, indent=1); print(D)
