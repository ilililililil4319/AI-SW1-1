# 4. JavaScript 기초 (DOM, 이벤트)

- 실행 시각: 2026-12-10 17:59:29 KST
- 스크립트: `scripts/04_js_basics.sh`


## defer로 연결한 JS 파일 (순서대로 실행)

```text
$ grep -n '<script' index.html
14:  <script src="js/config.js" defer></script>
15:  <script src="js/utils.js" defer></script>
16:  <script src="js/store.js" defer></script>
17:  <script src="js/theme.js" defer></script>
18:  <script src="js/nav.js" defer></script>
19:  <script src="js/scroll.js" defer></script>
20:  <script src="js/reveal.js" defer></script>
21:  <script src="js/api.js" defer></script>
22:  <script src="js/projects.js" defer></script>
23:  <script src="js/form.js" defer></script>
24:  <script src="js/typing.js" defer></script>
25:  <script src="js/app.js" defer></script>
```


## var, onclick 이 없는지 (0줄이어야 정상)

```text
$ grep -n -E '\bvar |onclick' index.html js/api.js js/app.js js/config.js js/form.js js/nav.js js/projects.js js/reveal.js js/scroll.js js/store.js js/theme.js js/typing.js js/utils.js

```

(종료 코드 1 — 일부러 확인하는 실습이라 계속 진행)


## 이벤트 연결 (addEventListener)

```text
$ grep -n addEventListener js/api.js js/app.js js/config.js js/form.js js/nav.js js/projects.js js/reveal.js js/scroll.js js/store.js js/theme.js js/typing.js js/utils.js
js/form.js:55:  form.addEventListener('submit', async (event) => {
js/form.js:78:  form.addEventListener('input', () => {
js/nav.js:20:  hamburger.addEventListener('click', () => {
js/nav.js:25:  document.addEventListener('keydown', ({ key }) => {
js/nav.js:34:    link.addEventListener('click', (event) => {
js/projects.js:95:  statusBox.addEventListener('click', ({ target }) => {
js/projects.js:99:  filterBox.addEventListener('click', ({ target }) => {
js/projects.js:104:  moreBox.addEventListener('click', ({ target }) => {
js/scroll.js:26:  window.addEventListener(
js/scroll.js:37:  scrollTopButton.addEventListener('click', () => {
js/theme.js:46:  toggleButton.addEventListener('click', () => {
js/theme.js:53:  systemDark.addEventListener('change', ({ matches }) => {
```


## 자동 검사 (파일)

```text
$ python3 tests/static_check.py js
✅ 모든 <script>에 defer  (12개)
✅ var 사용 0번  (const 113번, let 3번)
✅ onclick 사용 0번 (HTML, JS)
✅ addEventListener 사용  (12번)
✅ querySelector 사용  (18번)
✅ querySelectorAll 사용  (2번)
✅ textContent 사용  (5번)
✅ innerHTML 사용  (7번)
✅ classList.add 사용  (4번)
✅ classList.remove 사용  (1번)
✅ classList.toggle 사용  (3번)
✅ 'click' 이벤트
✅ 'submit' 이벤트
✅ 'scroll' 이벤트
✅ 'input' 이벤트
✅ event.preventDefault()  (2번)
✅ JS에서 element.style 직접 수정 없음 (클래스로만)
✅ 외부 JS 라이브러리 없음 (React, Vue, jQuery)  (불러오는 외부 파일: Google Fonts만)

[결과] 18/18 통과
```


## 계산 함수 단위 테스트 (utils.js)

```text
$ ~/codyssey/AI-SW1-1/.venv/bin/python tests/e2e.py unit
브라우저: Chromium 159.0.8154.6, 주소: http://127.0.0.1:55499/

[utils.js 순수 함수]
✅ escapeHtml('<b>"안녕"</b>') → "&lt;b&gt;&quot;안녕&quot;&lt;/b&gt;"
✅ isValidEmail('you@example.com') → true
✅ isValidEmail('you@example') → false
✅ isValidEmail('you example@a.com') → false
✅ isValidEmail('  you@example.com  ') → true
✅ Object.keys(validateContact({name:'', email:'', message:''})) → ["name", "email", "message"]
✅ validateContact({name:'홍', email:'a@b', message:'1234567890'}).email → "이메일 형식이 올바르지 않습니다. 예) you@example.com"
✅ validateContact({name:'홍', email:'a@b.co', message:'짧아요'}).message → "메시지는 10자 이상 적어 주세요."
✅ validateContact({name:'홍', email:'a@b.co', message:'열 글자가 넘는 메시지'}) → {}
✅ validateContact({name:'   ', email:'a@b.co', message:'열 글자가 넘는 메시지'... → "이름을 입력해 주세요."
✅ getLanguages([{"name": "AI-SW1-1", "description": "\uc21c\uc218 HTM... → ["전체", "HTML", "Java", "JavaScript", "Python", "Shell"]
✅ filterRepos([{"name": "AI-SW1-1", "description": "\uc21c\uc218 HTML... → ["E1-3", "E1-2"]
✅ filterRepos([{"name": "AI-SW1-1", "description": "\uc21c\uc218 HTML... → 6
✅ ['AI-SW1-1', 'AI-SW1-2', 'E1-3', 'A1-3', 'AI-B1-1', 'M1-2', 'missio... → ["AI-SW1-1", "AI-SW1-2", "E1-3"]
✅ isShownRepo({name: 'E1-1', fork: true}, CONFIG.SHOW_REPO_PATTERN) → false
✅ getLanguages([]) → ["전체"]
✅ 페이지 스크립트 오류 0개

[결과] 17/17 통과
```


## 결과

- 확인 통과: 35개, 실패: 0개
