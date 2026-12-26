# -*- coding: utf-8 -*-
"""Wikimedia Commons 분류 페이지(HTML)에서 가로 사진 후보 3장과 라이선스를 받는다(API·검색 미사용)."""
import html, json, re, sys, time, urllib.error, urllib.parse, urllib.request, pathlib
UA = "DataBriefingBuilder/1.0 (https://www.mediawiki.org/wiki/API:Etiquette) curl/8"
CATS = {
 "O1": ["Office pods", "Open-plan offices", "Coworking spaces"], "O2": ["Pantries", "Office kitchens"],
 "O3": ["Office buildings converted to residential use", "Adaptive reuse"], "O4": ["Standing desks", "Office chairs"],
 "O5": ["Lift lobbies of office buildings in Hong Kong", "Interiors of office buildings in the United States"], "O6": ["Green walls", "Green buildings"],
 "O7": ["Server rooms", "Data centers"], "O8": ["Coworking spaces"], "O9": ["Atriums", "Staircases in office buildings"],
 "O10": ["Conference rooms", "Meeting rooms"],
 "A1": ["Sleep pods", "Capsule hotels"], "A2": ["Airport carts", "Wheelchairs in airports"], "A3": ["Airport duty-free shops", "Duty-free shops"],
 "A4": ["Solar power at airports", "Photovoltaic power stations at airports", "Photovoltaic power stations"],
 "A5": ["Yoga rooms", "Moving walkways in airports", "Moving walkways"], "A6": ["Airport information desks", "Information desks"],
 "D1": ["Electrical substations"], "D2": ["Server racks", "Data centers"], "D3": ["Plate heat exchangers", "Heat exchangers"],
 "D4": ["Data center buildings", "Data centers"],
 "S1": ["Gymnastics for children", "Children's gymnastics", "Children's sport"], "S2": ["Hydrotherapy", "Hydrotherapy pools"],
 "S3": ["Physical therapy", "Physiotherapy"], "S4": ["Sports halls", "Sports centres"], "S5": ["Concession stands"],
 "S6": ["Indoor ice rinks", "Ice rinks"], "S7": ["Indoor swimming pools"], "S8": ["Seoul World Cup Stadium", "Football stadiums"],
 "S9": ["Bouldering gyms", "Climbing gyms", "Indoor climbing"], "S10": ["Outdoor gyms", "Senior citizens exercise grounds"],
 "S11": ["Exercise for the elderly", "Tai chi", "Elderly people"], "H1": ["Nursing homes", "Retirement homes"],
 "H2": ["Elderly day care centers", "Senior centers"], "H3": ["Waiting rooms"], "H4": ["Motion detectors", "Smoke detectors"],
}
CATS.update({
 "R1": ["Home offices"], "R2": ["Accessible bathrooms", "Grab bars"], "R3": ["Kitchenettes", "Small kitchens"],
 "R4": ["Charging stations in parking garages", "Electric vehicle charging stations"], "R5": ["Coworking spaces"],
 "R6": ["Gemeindebau", "Social housing in Vienna"], "R7": ["Home offices", "Desks"], "R8": ["Parcel lockers", "Packstation"],
 "R9": ["Passive houses", "Solar panels on residential buildings"], "R10": ["District heating pipes", "District heating"],
 "R11": ["Community fridge", "Food sharing"], "R12": ["Footpaths in parks", "Running tracks"], "R13": ["Co-living", "Common rooms"],
 "R14": ["Serviced apartments", "Hotel rooms"],
 "C1": ["Laundromats", "Self-service laundries"], "C2": ["Pharmacy interiors", "Hearing aid shops"], "C3": ["Food halls", "Food courts"],
 "C4": ["Supermarket interiors", "Grocery stores"], "C5": ["Click and collect", "Pickup points"], "C6": ["Packstation", "Parcel lockers"],
 "C7": ["Photovoltaic installations on roofs", "Rooftop solar power stations"], "C8": ["Left luggage", "Luggage storage"],
 "C9": ["Repair Cafés", "Repair cafés"], "C10": ["Rooftop running tracks", "Running tracks"], "C11": ["Ramen restaurants", "Ramen shops"],
})
OUT = pathlib.Path(sys.argv[1]); WORK = sys.argv[2] if len(sys.argv) > 2 else "all"
ONLY = sys.argv[3].split(",") if len(sys.argv) > 3 else None
mp = OUT / f"candidates_cat_{WORK}.json"
meta = json.loads(mp.read_text()) if mp.exists() else {}
OKLIC = re.compile(r"^(CC0|Public domain|PD|CC BY(-SA)? [0-9.]+)", re.I)


def get(url):
    for i in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=60) as r:
                return r.read()
        except urllib.error.HTTPError as ex:
            if ex.code == 404:
                raise
            err = ex; time.sleep(5 * (i + 1))
        except Exception as ex:
            err = ex; time.sleep(5 * (i + 1))
    raise err


def txt(s):
    return html.unescape(re.sub(r"<[^>]+>", "", s)).strip()


for iid, cats in CATS.items():
    if ONLY and iid not in ONLY:
        continue
    if meta.get(iid):
        continue
    cands = []
    for cat in cats:
        try:
            page = get("https://commons.wikimedia.org/wiki/Category:" + urllib.parse.quote(cat.replace(" ", "_"))).decode()
        except Exception:
            continue
        for m in re.finditer(r'<a href="/wiki/(File:[^"]+?\.(?:jpe?g|JPE?G))"[^>]*>\s*<img[^>]*?src="([^"]+)"[^>]*?data-file-width="(\d+)"[^>]*?data-file-height="(\d+)"', page):
            fname, src, w, h = m.group(1), m.group(2), int(m.group(3)), int(m.group(4))
            if w < h * 1.2:
                continue
            fpage = html.unescape(get("https://commons.wikimedia.org/wiki/" + fname).decode())
            lic = re.search(r'class="licensetpl_short"[^>]*>(.*?)</span>', fpage, re.S)
            lic = txt(lic.group(1)) if lic else ""
            if not OKLIC.match(lic):
                continue
            aut = re.search(r'id="fileinfotpl_aut"[^>]*>.*?</td>\s*<td[^>]*>(.*?)</td>', fpage, re.S)
            aut = txt(aut.group(1))[:60] if aut else ""
            thumb = re.sub(r"/(\d+)px-", "/960px-", html.unescape(src).split("?")[0]).replace("thumb.wikimedia.org", "upload.wikimedia.org")
            fn = OUT / f"{iid}_c{len(cands)}.jpg"
            try:
                fn.write_bytes(get(thumb))
            except Exception:
                continue
            cands.append({"file": fn.name, "title": urllib.parse.unquote(fname), "artist": aut.split("\n")[0], "license": lic,
                          "page": "https://commons.wikimedia.org/wiki/" + fname, "source": "Wikimedia Commons"})
            time.sleep(1)
            if len(cands) == 3:
                break
        if len(cands) == 3:
            break
        time.sleep(1)
    meta[iid] = cands
    mp.write_text(json.dumps(meta, ensure_ascii=False, indent=1))
    print(iid, len(cands), flush=True)
