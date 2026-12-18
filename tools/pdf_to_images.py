#!/usr/bin/env python3
"""PDF 페이지 → JPEG (원본 뷰어와 같은 1800px 폭). project.json 의 images 키 = 페이지 번호.

사용법:
    python3 tools/pdf_to_images.py 대안.pdf projects/<이름>/img            # 모든 페이지
    python3 tools/pdf_to_images.py 대안.pdf projects/<이름>/img --pages 3-25 --start 1

poppler 의 pdftoppm 이 필요합니다 (macOS: brew install poppler, Ubuntu: apt install poppler-utils).
"""
import argparse
import glob
import json
import os
import shutil
import subprocess
import sys
import tempfile


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("pdf")
    ap.add_argument("out_dir")
    ap.add_argument("--pages", help="예: 3-25 (PDF 페이지 범위)")
    ap.add_argument("--start", type=int, default=1, help="첫 이미지 번호 (기본 1)")
    ap.add_argument("--width", type=int, default=1800)
    ap.add_argument("--quality", type=int, default=82)
    args = ap.parse_args()
    if not shutil.which("pdftoppm"):
        sys.exit("pdftoppm 이 없습니다. poppler 를 설치하세요.")

    cmd = ["pdftoppm", "-jpeg", "-jpegopt", f"quality={args.quality}", "-scale-to-x", str(args.width), "-scale-to-y", "-1"]
    if args.pages:
        first, _, last = args.pages.partition("-")
        cmd += ["-f", first, "-l", last or first]
    os.makedirs(args.out_dir, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run(cmd + [args.pdf, os.path.join(tmp, "p")], check=True)
        files = sorted(glob.glob(os.path.join(tmp, "p-*.jpg")), key=lambda p: int(p.rsplit("-", 1)[1][:-4]))
        images = {}
        for n, f in enumerate(files, args.start):
            dst = os.path.join(args.out_dir, f"{n}.jpg")
            shutil.move(f, dst)
            images[str(n)] = os.path.join(os.path.basename(os.path.normpath(args.out_dir)), f"{n}.jpg")
    print(f"{len(images)}장 → {args.out_dir}")
    print('project.json 의 "images" 에 붙여 넣기:')
    print(json.dumps(images, ensure_ascii=False))


if __name__ == "__main__":
    main()
