#!/usr/bin/env python3
"""project.json + 이미지 폴더 → 공간별 대안 뷰어 HTML 한 장.

사용법:
    python3 tools/build.py projects/<이름>                 # 이미지까지 모두 넣은 단일 HTML (메일·메신저 전달용)
    python3 tools/build.py projects/<이름> --link          # 이미지는 파일로 두고 경로만 연결 (작업 중 빠른 확인용)
    python3 tools/build.py projects/<이름> -o dist/x.html

project.json 의 images / before / logo.src 값은 project.json 기준 상대 경로입니다.
"""
import argparse
import base64
import json
import mimetypes
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMPLATE = os.path.join(ROOT, "template", "viewer.html")


def data_uri(path):
    mime = mimetypes.guess_type(path)[0] or "application/octet-stream"
    with open(path, "rb") as f:
        return f"data:{mime};base64," + base64.b64encode(f.read()).decode("ascii")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("project_dir")
    ap.add_argument("-o", "--out", help="출력 HTML 경로 (기본: dist/<output 또는 폴더이름>.html)")
    ap.add_argument("--link", action="store_true", help="이미지를 넣지 않고 상대 경로로 연결")
    args = ap.parse_args()

    pdir = os.path.abspath(args.project_dir)
    with open(os.path.join(pdir, "project.json"), encoding="utf-8") as f:
        proj = json.load(f)

    out = args.out or os.path.join(ROOT, "dist", (proj.get("output") or os.path.basename(pdir)) + ".html")
    out = os.path.abspath(out)
    os.makedirs(os.path.dirname(out), exist_ok=True)

    missing = []

    def resolve(rel):
        path = os.path.join(pdir, rel)
        if not os.path.isfile(path):
            missing.append(rel)
            return ""
        if args.link:
            return os.path.relpath(path, os.path.dirname(out)).replace(os.sep, "/")
        return data_uri(path)

    proj["images"] = {k: resolve(v) for k, v in proj["images"].items()}
    proj["before"] = {k: resolve(v) for k, v in proj.get("before", {}).items()}
    if proj.get("logo"):
        proj["logo"] = dict(proj["logo"], src=resolve(proj["logo"]["src"]))

    # 데이터 검사: 공간에서 참조한 이미지 키가 실제로 있는지
    for s in proj["spaces"]:
        for a in s["alternatives"]:
            for p in a["pages"]:
                p = p if isinstance(p, dict) else {"a": p}
                if str(p["a"]) not in proj["images"]:
                    missing.append(f'{s["en"]} / {a["name"]}: images["{p["a"]}"]')
                if p.get("b") and p["b"] not in proj["before"]:
                    missing.append(f'{s["en"]} / {a["name"]}: before["{p["b"]}"]')
    if missing:
        sys.exit("찾을 수 없는 이미지:\n  " + "\n  ".join(missing))

    for k in ("output",):
        proj.pop(k, None)
    doc_title = proj.pop("docTitle", None) or f'{proj.get("project", "")} · {proj.get("title", "")}'

    with open(TEMPLATE, encoding="utf-8") as f:
        html = f.read()
    payload = json.dumps(proj, ensure_ascii=False).replace("</", "<\\/")
    html = html.replace("/*__PROJECT__*/", payload, 1)
    html = html.replace("/*__DOC_TITLE__*/", doc_title.replace("&", "&amp;").replace("<", "&lt;"), 1)

    with open(out, "w", encoding="utf-8") as f:
        f.write(html)
    n = sum(len(a["pages"]) for s in proj["spaces"] for a in s["alternatives"])
    print(f"{out}  ({len(proj['spaces'])}개 공간, 슬라이드 {n}장, {os.path.getsize(out)/1e6:.1f} MB)")


if __name__ == "__main__":
    main()
