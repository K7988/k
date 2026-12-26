# ============ 쟁점 검토 블록 (용어 교체)
def jbh(j,b,h):
    row=lambda t,c,x: f'<div style="display:grid;grid-template-columns:54px 1fr;gap:10px;padding:8px 0;border-top:1px solid #E3E6E6"><div style="font-weight:800;color:{c};font-size:13.5px">{t}</div><div style="font-size:12.8px;line-height:1.65">{x}</div></div>'
    return f'<div style="border:1.5px solid {INK};padding:6px 14px 4px;margin:14px 0 4px;background:#fff"><div style="font-size:11px;letter-spacing:.12em;color:{DG};font-weight:700;padding:4px 0">쟁점 검토 — 가설 · 반증 · 결정</div>'+row('가설',INK,j)+row('반증',DG,b)+row('결정',M,h)+'</div>'
