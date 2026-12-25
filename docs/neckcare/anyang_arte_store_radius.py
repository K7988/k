import csv,glob,math,json,collections,sys
f=glob.glob('/tmp/claude-0/s/469348410141/scratchpad/ay/raw/gg/*.csv')[0]
C=(37.41614,126.91841)
def d(a,b):
    return 6371000*math.hypot(math.radians(b[0]-a[0]),math.radians(b[1]-a[1])*math.cos(math.radians(a[0])))
rows=[]
for r in csv.DictReader(open(f,encoding='utf-8')):
    if r['시군구명']!='안양시 만안구': continue
    try: p=(float(r['위도']),float(r['경도']))
    except: continue
    dist=d(C,p)
    if dist<=1000: rows.append({k:r[k] for k in ['상호명','지점명','상권업종대분류명','상권업종중분류명','상권업종소분류명','행정동명','도로명주소','건물명','층정보','위도','경도']}|{'dist':round(dist)})
json.dump(rows,open('/tmp/claude-0/s/469348410141/scratchpad/ayw/near.json','w'),ensure_ascii=False)
print(len(rows))
for R in (300,500,1000):
    s=[r for r in rows if r['dist']<=R]
    print(R,len(s),collections.Counter(r['상권업종대분류명'] for r in s).most_common())
s=[r for r in rows if r['dist']<=500]
print(collections.Counter(r['상권업종소분류명'] for r in s if r['상권업종대분류명']=='음식').most_common(30))
print(collections.Counter(r['상권업종소분류명'] for r in s if r['상권업종대분류명']!='음식').most_common(30))
a=[r for r in rows if '아르테' in (r['건물명']+r['도로명주소'])]
print('arte bldg',len(a)); 
for r in a: print(r['상호명'],r['상권업종소분류명'],r['도로명주소'],r['층정보'])
