# 공간별 인테리어 대안 뷰어

공간(좌측 목록) → 대안(상단 탭) → 이미지(좌우 슬라이드) 구조로 렌더링을 보여 주는 단일 HTML 뷰어입니다.
`공간별_대안_ONE-R_S.html` 을 그대로 재현하고, 다른 프로젝트에도 다시 쓸 수 있도록 **틀(template)과 데이터(project.json)를 분리**했습니다.

## 기능 (원본과 동일)
- 다크 + 골드 톤, 좌측 270px 공간 목록, 정렬(자료순 / ABC / 가나다), 공간별 이미지 수 배지
- 상단 바: 공간 영문명, 국문명, 천장고(CH), 대안 탭
- 슬라이드: 좌우 버튼, 썸네일, `n / m` 카운터, 드래그로 넘기기
- BEFORE / AFTER 비교: 수직 바를 드래그하거나 사진 아무 곳이나 클릭해 경계 이동, `Shift + ←/→` 로 5%씩 이동
- BEFORE가 없는 이미지: "사진 넣기" 버튼이나 끌어다 놓기로 그 자리에서 비교 가능 (저장되지 않음)
- `noCompare` 공간: 각도가 다른 컷이라 비교 라벨 없이 슬라이드만 표시
- 키보드: `←/→` 이미지, `↑/↓` 공간
- 860px 이하에서는 모바일 레이아웃

## 구조
```
template/viewer.html      뷰어 틀 (CSS + JS). /*__PROJECT__*/ 자리에 데이터가 들어감
tools/build.py            project.json + 이미지 → 단일 HTML (dist/)
tools/extract.py          완성된 단일 HTML → project.json + 이미지 파일 (역변환)
tools/pdf_to_images.py    PDF 페이지 → 1800px JPEG
projects/demo/            예제 프로젝트 (생성한 더미 이미지)
projects/<이름>/          실제 프로젝트 (.gitignore: 공개 저장소에 올라가지 않음)
```

## 사용법
기존 HTML을 다시 만들거나 고칠 때:
```bash
python3 tools/extract.py 공간별_대안_ONE-R_S.html projects/one-r-samseong
```
```bash
python3 tools/build.py projects/one-r-samseong
```
→ `dist/공간별_대안_ONE-R_S.html` (원본과 화면이 픽셀 단위로 같음)

새 프로젝트를 만들 때:
```bash
cp -r projects/demo projects/새프로젝트
```
```bash
python3 tools/pdf_to_images.py 대안.pdf projects/새프로젝트/img
```
`project.json` 을 고친 뒤:
```bash
python3 tools/build.py projects/새프로젝트
```
작업 중에 빨리 보려면 `--link` 를 붙이세요. 이미지를 넣지 않고 경로로만 연결합니다.

## project.json
```jsonc
{
  "project": "ONE-R SAMSEONG",              // 좌측 상단 골드 글씨
  "title": "공간별 인테리어 대안",
  "docTitle": "ONE-R Samseong · 공간별 인테리어 대안",  // 브라우저 탭 제목
  "output": "공간별_대안_ONE-R_S",           // dist/ 파일 이름
  "labels": {"before": "BEFORE · 12.08", "after": "AFTER · 12.15"},
  "logo": {"src": "logo.png", "alt": "..."},   // 없으면 로고 영역 숨김
  "spaces": [
    {"en": "LOBBY", "ko": "로비", "ch": "7,000~7,200 / 3,500",
     "alternatives": [{"name": "12.15안", "pages": [1, 2, 3]}]},
    {"en": "SKY GARAGE", "ko": "스카이 개러지", "ch": "3,200", "noCompare": true,
     "alternatives": [{"name": "12.15안", "pages": [6, 7]}]},
    {"en": "STORAGE ROOM", "ko": "스토리지룸", "ch": "5,400",
     "alternatives": [
       {"name": "12.08 ALT_1 → 12.15", "pages": [{"a": 21, "b": "b1", "bl": "BEFORE · 12.08 ALT_1"}]}
     ]}
  ],
  "images": {"1": "img/1.jpg"},              // AFTER (키 = 페이지 번호)
  "before": {"b1": "before/b1.jpg"}          // BEFORE
}
```
`pages` 항목은 숫자(images 키)나 객체 `{a, b, bl, al, note}` 입니다. 객체에서 `a` 는 AFTER, `b` 는 BEFORE 키, `bl`·`al` 은 라벨을 바꿀 때, `note` 는 우측 상단 메모입니다.
