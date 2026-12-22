"""전국 대형 오피스(연면적 15,000평 이상 업무시설) 건축물대장 조사.
1) 대상 법정동 목록(office_dongs.json: [[법정동코드, 명칭, 고용규모], ...])의 표제부 전체 조회
2) 주용도 업무시설 & 연면적 >= 49,587㎡(15,000평) 건물 선별
3) 층별개요로 근린생활시설·판매시설 면적과 비율 계산
인증키는 환경변수 DATA_GO_KR_KEY에서만 읽는다. 사용: python3 office_scan.py office_dongs.json out.json [동 개수]"""
import json, os, sys, time, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor
KEY = os.environ["DATA_GO_KR_KEY"]; K = KEY if "%" in KEY else urllib.parse.quote(KEY, safe="")
BASE = os.environ.get("BLD_BASE", "https://apis.data.go.kr") + "/1613000/BldRgstHubService/"
CACHE = os.environ.get("BLD_CACHE", ".bld_cache"); os.makedirs(CACHE, exist_ok=True)
MIN = 15000 * 3.3058

def call(op, **p):
    q = urllib.parse.urlencode({**p, "numOfRows": 100, "_type": "json"})
    err = None
    for i in range(10):
        try:
            with urllib.request.urlopen(f"{BASE}{op}?serviceKey={K}&{q}", timeout=60) as r:
                b = json.load(r)["response"]["body"]
                it = b.get("items") or {}; it = it.get("item", []) if isinstance(it, dict) else []
                return (it if isinstance(it, list) else [it]), int(b.get("totalCount", 0))
        except Exception as e:
            err = e; time.sleep(min(30, 2 * (i + 1)))
    raise err

def allpages(op, tag, **p):
    fp = os.path.join(CACHE, f"{op}_{tag}.json")
    if os.path.exists(fp): return json.load(open(fp, encoding="utf-8"))
    out, page = [], 1
    while True:
        items, total = call(op, pageNo=page, **p); out += items
        if page * 100 >= total or not items: break
        page += 1
    json.dump(out, open(fp, "w", encoding="utf-8"), ensure_ascii=False)
    return out

def scan_dong(code):
    sg, bj = code[:5], code[5:]
    try: items = allpages("getBrTitleInfo", f"{sg}_{bj}", sigunguCd=sg, bjdongCd=bj)
    except Exception as e: print("FAIL", code, e, flush=True); return []
    hits = [b for b in items if "업무" in (b.get("mainPurpsCdNm") or "") and float(b.get("totArea") or 0) >= MIN]
    print(f"{code} 표제부 {len(items)}건, 대형 업무시설 {len(hits)}건", flush=True)
    return hits

def cat(p):
    p = p or ""
    if "근린생활" in p: return "neigh"
    if "판매" in p: return "retail"
    if "오피스텔" in p: return "officetel"
    if "업무" in p: return "office"
    if "주차" in p: return "parking"
    return "etc"

def floors(b):
    sg, bj = b["sigunguCd"], b["bjdongCd"]; bun, ji = b.get("bun") or "0000", b.get("ji") or "0000"
    try: fl = allpages("getBrFlrOulnInfo", f"{sg}_{bj}_{bun}_{ji}", sigunguCd=sg, bjdongCd=bj, bun=bun, ji=ji)
    except Exception as e: print("FLR FAIL", b.get("bldNm"), e, flush=True); return None
    fl = [f for f in fl if f.get("mgmBldrgstPk") == b.get("mgmBldrgstPk")]
    a = {}
    for f in fl:
        c = cat((f.get("mainPurpsCdNm") or "") + " " + (f.get("etcPurps") or "") if "근린" not in (f.get("mainPurpsCdNm") or "") and "판매" not in (f.get("mainPurpsCdNm") or "") else f.get("mainPurpsCdNm"))
        a[c] = a.get(c, 0) + float(f.get("area") or 0)
    return a, len(fl)

def main(src, dst, n=None):
    dongs = json.load(open(src, encoding="utf-8"))[: int(n) if n else None]
    with ThreadPoolExecutor(4) as ex: res = list(ex.map(lambda d: scan_dong(d[0]), dongs))
    blds = [b for r in res for b in r]
    print("대형 업무시설 후보", len(blds), flush=True)
    with ThreadPoolExecutor(4) as ex: fls = list(ex.map(floors, blds))
    out = []
    for b, f in zip(blds, fls):
        tot = float(b.get("totArea") or 0)
        rec = {k: b.get(k) for k in ("bldNm", "dongNm", "platPlc", "newPlatPlc", "sigunguCd", "bjdongCd", "bun", "ji", "mgmBldrgstPk",
                                      "totArea", "grndFlrCnt", "ugrndFlrCnt", "useAprDay", "mainPurpsCdNm", "etcPurps")}
        if f:
            a, nf = f; rec["floors"] = nf; rec["area_by_use"] = {k: round(v, 2) for k, v in a.items()}
            rec["neigh"] = round(a.get("neigh", 0), 2); rec["retail"] = round(a.get("retail", 0), 2)
            rec["ratio"] = round((rec["neigh"] + rec["retail"]) / tot * 100, 2) if tot else None
            rec["officetel_share"] = round(a.get("officetel", 0) / tot * 100, 1) if tot else None
        out.append(rec)
    json.dump(out, open(dst, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("완료", len(out), flush=True)

if __name__ == "__main__": main(*sys.argv[1:])
