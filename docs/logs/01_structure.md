# 1. 프로젝트 기본 구성

- 실행 시각: 2026-12-10 17:59:23 KST
- 스크립트: `scripts/01_structure.sh`


## 폴더 구조 (index.html, css/, js/, images/)

```text
$ find index.html css js images -type f | sort
css/style.css
images/favicon.svg
images/profile.jpg
index.html
js/api.js
js/app.js
js/config.js
js/form.js
js/nav.js
js/projects.js
js/reveal.js
js/scroll.js
js/store.js
js/theme.js
js/typing.js
js/utils.js
```


## HTML이 CSS, JS를 어떻게 부르는지

```text
$ grep -n -E '<link rel="stylesheet"|<script ' index.html
11:  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;700&display=swap">
12:  <link rel="stylesheet" href="css/style.css">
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


## 파일 내용 검사

```text
$ python3 tests/static_check.py structure
✅ index.html 있음
✅ css 있음
✅ js 있음
✅ images 있음
✅ css/style.css 있음
✅ js/ 안 파일  (api.js, app.js, config.js, form.js, nav.js, projects.js, reveal.js, scroll.js, store.js, theme.js, typing.js, utils.js)
✅ images/ 안 파일  (favicon.svg, profile.jpg)
✅ 외부 스타일시트 연결 <link href="css/style.css">
✅ HTML이 부르는 JS 파일이 모두 존재  (12개)
✅ js/ 안 파일을 모두 HTML에 연결
✅ Live Server 설정 (.vscode)
✅ 앱 시작점 js/app.js 있음
✅ app.js를 맨 마지막에 부름 (다른 파일이 모두 준비된 뒤)  (js/app.js)
✅ 기능 파일의 init 함수를 app.js가 모두 호출  (initForm, initNav, initProjects, initReveal, initScroll, initTheme, initTyping)

[결과] 14/14 통과
```


## 로컬 서버로 열어 보기 (Live Server와 같은 역할을 python으로)

VS Code Live Server 화면은 직접 캡처(📸 live-server.png). 여기서는 같은 일을 python3 -m http.server 로 확인한다.

```text
$ curl -s -o /dev/null -w '%{http_code} %{content_type}  /\n' http://127.0.0.1:5599/
200 text/html  /
```

```text
$ curl -s -o /dev/null -w '%{http_code} %{content_type}  /css/style.css\n' http://127.0.0.1:5599/css/style.css
200 text/css  /css/style.css
```

```text
$ curl -s -o /dev/null -w '%{http_code} %{content_type}  /js/store.js\n' http://127.0.0.1:5599/js/store.js
200 text/javascript  /js/store.js
```

```text
$ curl -s -o /dev/null -w '%{http_code} %{content_type}  /images/profile.jpg\n' http://127.0.0.1:5599/images/profile.jpg
200 image/jpeg  /images/profile.jpg
```

- ✅ index.html 200
- ✅ css/style.css 200

## 결과

- 확인 통과: 16개, 실패: 0개
