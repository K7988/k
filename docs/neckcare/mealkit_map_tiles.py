import math,os,io,base64,urllib.request,time
from PIL import Image
UA='ReportBuilder/1.0 (business planning document)'
def deg2num(lat,lon,z):
    n=2**z; x=(lon+180)/360*n; y=(1-math.asinh(math.tan(math.radians(lat)))/math.pi)/2*n; return x,y
def tile(z,x,y):
    p=f'tiles/{z}_{x}_{y}.png'
    if not os.path.exists(p):
        req=urllib.request.Request(f'https://tile.openstreetmap.org/{z}/{x}/{y}.png',headers={'User-Agent':UA})
        open(p,'wb').write(urllib.request.urlopen(req,timeout=30).read()); time.sleep(0.3)
    return Image.open(p).convert('RGB')
def build(name,lat0,lon0,lat1,lon1,z):
    x0,y0=deg2num(lat1,lon0,z); x1,y1=deg2num(lat0,lon1,z)
    tx0,ty0,tx1,ty1=int(x0),int(y0),int(x1),int(y1)
    W=(tx1-tx0+1)*256; H=(ty1-ty0+1)*256
    im=Image.new('RGB',(W,H))
    for tx in range(tx0,tx1+1):
        for ty in range(ty0,ty1+1): im.paste(tile(z,tx,ty),((tx-tx0)*256,(ty-ty0)*256))
    L=int((x0-tx0)*256); T=int((y0-ty0)*256); R=int((x1-tx0)*256); B=int((y1-ty0)*256)
    im=im.crop((L,T,R,B))
    # desaturate + lighten for editorial look
    from PIL import ImageEnhance
    im=ImageEnhance.Color(im).enhance(0.25); im=ImageEnhance.Brightness(im).enhance(1.04)
    im.save(f'{name}.jpg',quality=82)
    meta=dict(z=z,x0=x0,y0=y0,w=R-L,h=B-T)
    return meta
import json
m1=build('map_seoul',37.455,126.86,37.585,127.10,13)
m2=build('map_gwanak',37.4755,126.9455,37.4855,126.9625,17)
json.dump({'seoul':m1,'gwanak':m2},open('mapmeta.json','w'))
print(m1,m2)
