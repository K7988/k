"""건축물대장 표제부(건축HUB 건축물대장정보 서비스)에서 이전기관 본사 건물 연면적 조회.
인증키는 환경변수 DATA_GO_KR_KEY 에서만 읽고 출력하지 않는다.
사용: python3 tools/bld_lookup.py hq_codes.json out.json
"""
import json, os, sys, time, urllib.parse, urllib.request
KEY = os.environ.get("DATA_GO_KR_KEY")
if not KEY: sys.exit("DATA_GO_KR_KEY 환경변수가 없습니다")
URL = "https://apis.data.go.kr/1613000/BldRgstHubService/getBrTitleInfo"
ALIAS = {"한국토지주택공사(LH)": ["토지주택", "LH"], "한전KDN": ["KDN", "케이디엔"], "한국자산관리공사": ["BIFC", "국제금융센터"],
         "한국주택금융공사": ["BIFC", "국제금융센터"], "한국예탁결제원": ["BIFC", "국제금융센터"], "한국남부발전": ["BIFC", "국제금융센터", "남부발전"]}
# 통합특별시 출범으로 바뀐 법정동코드 → 기존 코드 후보 (조회 실패 시 대체)
OLD = {"12170": ["46170"]}

def call(sg, bj, page):
    q = urllib.parse.urlencode({"sigunguCd": sg, "bjdongCd": bj, "numOfRows": 100, "pageNo": page, "_type": "json"})
    k = KEY if "%" in KEY else urllib.parse.quote(KEY, safe="")
    req = urllib.request.Request(f"{URL}?serviceKey={k}&{q}")
    for i in range(12):
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                body = json.load(r)["response"]["body"]
                it = body.get("items") or {}
                it = it.get("item", []) if isinstance(it, dict) else []
                return (it if isinstance(it, list) else [it]), int(body.get("totalCount", 0))
        except Exception as e:
            err = e; time.sleep(min(30, 2 * (i + 1)))
    raise err

CACHE = os.environ.get("BLD_CACHE", ".bld_cache")
def dong(sg, bj, cache={}):
    if (sg, bj) in cache: return cache[(sg, bj)]
    fp = os.path.join(CACHE, f"{sg}_{bj}.json")
    if os.path.exists(fp):
        cache[(sg, bj)] = json.load(open(fp, encoding="utf-8")); return cache[(sg, bj)]
    out, page = [], 1
    while True:
        items, total = call(sg, bj, page); out += items
        if page * 100 >= total or not items: break
        page += 1
    os.makedirs(CACHE, exist_ok=True); json.dump(out, open(fp, "w", encoding="utf-8"), ensure_ascii=False)
    print(f"  {sg}-{bj}: {len(out)}건 수신", flush=True)
    cache[(sg, bj)] = out
    return out

def main(src, dst):
    hq = json.load(open(src, encoding="utf-8")); res = {}
    for name, (code, *_rest) in hq.items():
        sg, bj = code[:5], code[5:]
        items = []
        for s in [sg] + OLD.get(sg, []):
            items = dong(s, bj)
            if items: break
        keys = [name.replace("(LH)", ""), name.replace("한국", "")] + ALIAS.get(name, [])
        hit = [b for b in items if any(k and k in (b.get("bldNm") or "") for k in keys)]
        res[name] = [{k: b.get(k) for k in ("bldNm", "dongNm", "platPlc", "newPlatPlc", "totArea", "archArea", "grndFlrCnt", "ugrndFlrCnt", "useAprDay", "mainPurpsCdNm", "mgmBldrgstPk")} for b in hit]
        print(name, len(items), "건 중", len(hit), "건 일치", sum(float(b["totArea"] or 0) for b in res[name]), flush=True)
    json.dump(res, open(dst, "w", encoding="utf-8"), ensure_ascii=False, indent=1)

if __name__ == "__main__": main(*sys.argv[1:3])
