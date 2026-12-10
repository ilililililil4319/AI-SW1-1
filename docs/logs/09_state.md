# 9. 상태 관리 패턴

- 실행 시각: 2026-12-10 17:52:17 KST
- 스크립트: `scripts/09_state.sh`


## 상태 저장소 (js/store.js): 상태 목록

```text
$ grep -n -A9 '^const store = createStore' js/store.js
45:const store = createStore({
46-  theme: 'light', // 'light' | 'dark'
47-  menuOpen: false, // 모바일 햄버거 메뉴 열림
48-  navScrolled: false, // 스크롤 60px 이상
49-  showScrollTop: false, // 스크롤 300px 이상
50-  projects: { status: 'idle', items: [], error: '' }, // idle | loading | success | error
51-  filter: ALL, // 선택한 언어
52-  visibleCount: CONFIG.PAGE_SIZE, // 보여 줄 카드 수
53-  form: { status: 'idle', errors: {} }, // idle | invalid | sending | success | fail
54-});
```


## 상태가 바뀌면 다시 그리는 곳 (subscribe)

```text
$ grep -n store.subscribe js/api.js js/app.js js/config.js js/form.js js/nav.js js/projects.js js/reveal.js js/scroll.js js/store.js js/theme.js js/typing.js js/utils.js
js/form.js:37:  store.subscribe((state, prev) => {
js/nav.js:15:  store.subscribe((state, prev) => {
js/projects.js:73:  store.subscribe((state, prev) => {
js/scroll.js:20:  store.subscribe((state, prev) => {
js/theme.js:41:  store.subscribe((state, prev) => {
```


## 사용자 행동 → [state] 로그 → 화면 (?debug=1)

```text
$ ~/codyssey/AI-SW1-1/.venv/bin/python tests/e2e.py state
브라우저: Chromium 159.0.8154.6, 주소: http://127.0.0.1:50355/

[?debug=1 로 연 뒤 사용자 행동 → Console에 찍힌 상태 변화]
   [state] 처음 테마 결정 → theme=light
   [state] API 호출 시작 → projects={status:loading, items:0}
   [state] API 성공 4개 → projects={status:success, items:4}, filter=전체, visibleCount=9
   [state] 다크 모드 토글 → theme=dark
   [state] 필터 Python → filter=Python, visibleCount=9
   [state] 스크롤 1630px → navScrolled=true, showScrollTop=true
   [state] 제출 실패: name, email, message → form={status:invalid}
   [state] 입력 중 다시 검사 → form={status:invalid}
✅ 1. 다크 모드: 토글 클릭 → theme 상태 → 전체 색 변경
✅ 2. API: 호출 → loading → success → 카드
✅ 3. 폼: 제출/입력 → errors 상태 → 에러 문구 표시/숨김
✅ 4. 필터: 버튼 클릭 → filter 상태 → 목록 변경
✅ API 흐름 순서: loading 다음에 success

[결과] 5/5 통과
```


## 결과

- 확인 통과: 5개, 실패: 0개
