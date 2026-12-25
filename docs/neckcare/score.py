import json
W=dict(A=.25,B=.20,C=.15,D=.15,E=.10,F=.15)
#            A 경쟁 B 단지 C 방문 D 생존 E 매출 F 진입
S={'반찬 · 델리':(3,5,2,5,4,3),'과일 · 청과':(4,5,2,5,5,3),'국밥 · 탕 (하산객)':(3,3,4,3,3,2),'김밥 · 도시락 테이크아웃':(3,4,5,2,2,4),
'샌드위치 · 샐러드 · 브런치':(5,3,4,2,2,4),'베이커리':(2,4,3,3,2,2),'카페':(1,4,4,2,2,4),'아이스크림 · 디저트 (무인)':(4,3,5,2,1,5),
'무인 세탁':(2,4,1,5,1,4),'정육':(1,4,1,5,5,2),'반려동물 용품':(1,3,2,3,1,3),'등산 · 아웃도어 용품':(2,1,4,5,3,3),'요리 주점':(1,2,3,3,3,3),'치킨':(2,3,2,1,3,3)}
out=[]
for k,v in S.items():
    sc=sum(x*w for x,w in zip(v,W.values()))/5*100
    out.append((k,round(sc,1),v))
out.sort(key=lambda x:-x[1])
for r in out: print(r)
json.dump(out,open('score.json','w'),ensure_ascii=False)
# sensitivity: drop weight on 생존/매출(서울 proxy) -> redistribute
W2=dict(A=.30,B=.25,C=.20,D=.05,E=.05,F=.15)
o2=sorted([(k,round(sum(x*w for x,w in zip(v,W2.values()))/5*100,1)) for k,v in S.items()],key=lambda x:-x[1])
print('W2',o2[:6]); json.dump(o2,open('score2.json','w'),ensure_ascii=False)
