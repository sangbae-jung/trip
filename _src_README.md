# 우리 여행 · 원본 묶음

- `_src_nx.html` = 앱 원본(화면·동작 전체, 한 파일)
- `_src_build_pwa.py` = 게시 파일 만드는 스크립트(원본 + 저장 연결부 + 삽화 → index.html · manifest · sw.js)
- `_src_nx_art.json` = 분류·빈 화면 삽화(내장 그림)
- `_src_nx_seed2.json` = 장소 기본 자료
- 게시 파일 = index.html · manifest.webmanifest · sw.js · icon-192.png · icon-512.png

## 수정 절차
1. 이 저장소를 내려받아 `_src_nx.html` 수정 (판 번호 문자열 「우리 여행 N판」 함께 올림)
2. `_src_build_pwa.py` 의 입력·출력 경로를 작업 폴더에 맞춘 뒤 실행 → index.html 생성
3. 모의 화면 3종(384×832 · 470×752 · 932×696)에서 가로 넘침·40px 미만 단추·오류 점검
4. index.html 과 바뀐 `_src_*` 파일을 저장소 맨 위에 올림(Upload files → Commit changes) → 1~2분 뒤 반영
5. 아이콘·manifest 를 바꾼 경우 manifest 의 `?v=` 숫자와 sw.js 의 저장 이름 숫자를 함께 올림

## 지킬 점
- 일정·집 위치·부부 그림·표지 등 개인 자료는 이 저장소에 넣지 않음(가족 드라이브 보관)
- 추가 비용 0원 유지 · 유료 연결 금지
