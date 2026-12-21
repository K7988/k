import sys,re
# 03 세련된 모던 조합: 라임 #B8E83E · 올리브 #738038 · 플럼 #60345F · 차콜 #292A2D · 오프화이트 #F3F1E9
M={'#d6246e':'#60345F','#f9d4e3':'#e6d8e5','#fbe9f1':'#f0e7ef','#2b3448':'#292A2D','#b8952f':'#738038',
   '#f1e7cc':'#eef6d6','#f6efdc':'#f1f7dd','#9aa6b8':'#B8E83E','#c9ced8':'#cfd8a8',
   '#2f5f9e':'#738038','#eaf2fb':'#f6f8ec','#d6e5f6':'#e8eed3','#1d3f6e':'#4b5524','#eef1f6':'#efece2',
   '#f3f4f7':'#F3F1E9','#f5f5f8':'#F3F1E9','#f6f7fa':'#f7f5ef','#fafbfc':'#f9f8f3','#1e2330':'#292A2D'}
s=open(sys.argv[1]).read()
s=re.sub(r'#[0-9a-fA-F]{6}\b',lambda m:M.get(m.group(0).lower(),m.group(0)),s)
css='''.ct:before{background:#B8E83E!important}.bar{border-top:2pt solid #B8E83E!important}
.tile{border-top:1.6pt solid #B8E83E!important}.box{border-left:1.6pt solid #B8E83E!important}
.mean{border-top:1.6pt solid #B8E83E!important}.tg .tgh{border-bottom-color:#292A2D}</style>'''
s=s.replace('</style>',css,1)
open(sys.argv[2],'w').write(s)
