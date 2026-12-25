import csv,glob,json,math,collections
f=glob.glob('/tmp/claude-0/s/469348410141/scratchpad/ay/raw/gg/*.csv')[0]
C=(37.41596,126.91807)
def d(p): return 6371000*math.hypot(math.radians(p[0]-C[0]),math.radians(p[1]-C[1])*math.cos(math.radians(C[0])))
CAND={'반찬':lambda s:'반찬' in s,'국밥·탕':lambda s:'국/탕' in s or '국밥' in s,'백반·한정식':lambda s:'백반' in s,'김밥·분식':lambda s:'김밥' in s,
'카페':lambda s:s=='카페','베이커리':lambda s:'빵' in s,'아이스크림·디저트':lambda s:'아이스크림' in s or '디저트' in s,'샌드위치·샐러드':lambda s:'샌드위치' in s,
'과일·채소':lambda s:'채소' in s or '과일' in s,'정육':lambda s:'정육' in s,'세탁':lambda s:'세탁' in s,'키즈카페·실내놀이':lambda s:'키즈' in s or '놀이' in s,
'반려동물용품·미용':lambda s:'애완' in s or '반려' in s,'운동용품(등산)':lambda s:'운동용품' in s,'요리 주점':lambda s:s=='요리 주점','치킨':lambda s:s=='치킨','스터디카페':lambda s:'독서실' in s,'떡·한과':lambda s:'떡' in s,'편의점':lambda s:s=='편의점','미용실':lambda s:s=='미용실'}
tot=collections.Counter(); r1=collections.Counter(); r5=collections.Counter(); N=0;N1=0;N5=0
for r in csv.DictReader(open(f,encoding='utf-8')):
    if not r['시군구명'].startswith('안양시'): continue
    s=r['상권업종소분류명']; N+=1
    try: dist=d((float(r['위도']),float(r['경도'])))
    except: dist=9e9
    if dist<=1000: N1+=1
    if dist<=500: N5+=1
    for k,fn in CAND.items():
        if fn(s):
            tot[k]+=1
            if dist<=1000: r1[k]+=1
            if dist<=500: r5[k]+=1
out={}
for k in CAND:
    share_a=tot[k]/N; share_1=r1[k]/N1 if N1 else 0
    lq=share_1/share_a if share_a else 0
    out[k]=dict(anyang=tot[k],r1=r1[k],r5=r5[k],lq=round(lq,2))
    print(f'{k:12s} 안양 {tot[k]:5d}  1km {r1[k]:3d}  500m {r5[k]:3d}  LQ {lq:.2f}')
print('N',N,N1,N5)
json.dump({'N':N,'N1':N1,'N5':N5,'c':out},open('/tmp/claude-0/s/469348410141/scratchpad/ayw/lq.json','w'),ensure_ascii=False)
