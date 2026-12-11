# AI-SW1-1 · 나를 소개하는 웹페이지 처음부터 만들기

라이브러리 없이 **순수 HTML, CSS, JavaScript**로 만든 반응형 포트폴리오입니다. GitHub API로 제 저장소를 불러오고, GitHub Pages로 배포했습니다.

- 🔗 배포 사이트: https://ilililililil4319.github.io/AI-SW1-1/
- 📦 GitHub 저장소: https://github.com/ilililililil4319/AI-SW1-1
- 📄 미션: 코디세이 AI/SW 기초 · 웹 기초와 프론트엔드 "나를 소개하는 웹페이지 처음부터 만들기"
- 🤖 실행 로그: [docs/logs/](docs/logs/)
- 📸 스크린샷: [docs/screenshots/](docs/screenshots/)
- 🛠 환경 세팅: [docs/SETUP.md](docs/SETUP.md)

[![데스크톱 화면](docs/screenshots/auto/desktop-top.png)](docs/screenshots/auto/desktop.png)

## 목차

1. [프로젝트 소개](#1-프로젝트-소개)
2. [핵심 질문](#2-핵심-질문)
3. [프로젝트 개요 및 산출물 구성](#3-프로젝트-개요-및-산출물-구성)
4. [폴더 구조 (파일 구조)](#4-폴더-구조-파일-구조)
5. [용어 설명 (초보자를 위한 참고)](#5-용어-설명-초보자를-위한-참고)
6. [기술 스택 및 실행 환경](#6-기술-스택-및-실행-환경)
7. [사용 자료·이미지 및 출처](#7-사용-자료이미지-및-출처)
8. [검증 방법 및 핵심 개념 요약](#8-검증-방법-및-핵심-개념-요약)
9. [전체 작업 순서 (STEP)](#9-전체-작업-순서-step)
10. [작업 흐름도](#10-작업-흐름도)
11. [구조도](#11-구조도)
12. [핵심 실습 결과](#12-핵심-실습-결과)
13. [보너스 과제](#13-보너스-과제)
14. [로컬 실행 방법](#14-로컬-실행-방법)
15. [환경 변수 및 설정](#15-환경-변수-및-설정)
16. [실습 중 발생한 오류와 해결](#16-실습-중-발생한-오류와-해결)
17. [AI(Claude) 사용 로그 요약](#17-aiclaude-사용-로그-요약)
18. [기능요구사항 대비 결과](#18-기능요구사항-대비-결과)
19. [결론 및 한계점](#19-결론-및-한계점)
20. [보안 유의사항](#20-보안-유의사항)
21. [출처 및 라이선스 유의사항](#21-출처-및-라이선스-유의사항)
22. [기타](#22-기타)

---

## 1. 프로젝트 소개

**미션 목표**: 브라우저가 이해하는 세 가지 언어(HTML, CSS, JavaScript)만으로 포트폴리오 사이트를 끝까지 만들고, **"사용자 이벤트 → 상태 변경 → 화면 변화"**가 어떻게 이어지는지 직접 구현해 확인한다.

| 구분 | 내용 |
| --- | --- |
| 핵심 도구 | HTML5, CSS3, JavaScript(ES6+),<br>GitHub API, GitHub Pages |
| 사용하지 않은 것 | React, Vue, jQuery, Bootstrap,<br>Tailwind (미션 제약) |
| 핵심 가치 | 화면을 바꾸는 코드를 **상태 한곳**으로 모아<br>React의 상태-렌더링 흐름을 손으로 이해 |

**기능 목록**

| 섹션·기능 | 하는 일 |
| --- | --- |
| Hero | 인사말(Haha), 한 줄 소개 타이핑 효과,<br>CTA 버튼 2개 |
| About | 자기소개, 프로필 일러스트 |
| Skills | 기술 스택 카드 3개 |
| Projects | GitHub API로 **올인원 과정** 저장소 카드,<br>로딩/에러/빈 상태, 언어 필터, 더 보기 |
| Contact | 이름, 이메일, 메시지 유효성 검사 |
| Footer | 저작권, GitHub 링크 |
| 인터랙션 | 햄버거 메뉴, 부드러운 스크롤, 맨 위로 버튼,<br>네비 배경 변경, 다크 모드, 스크롤 애니메이션 |

## 2. 핵심 질문

### 2-1. 스스로 질문하고 설명하기

미션의 "스스로 설명할 수 있어야 한다" 6개와 한 줄 답입니다.

**Q1. 시맨틱 태그를 왜 쓰고, 어떤 기준으로 구조를 짰나?**
→ `div`는 "상자"라는 뜻밖에 없지만 `header`, `nav`, `main`, `section`, `article`, `footer`는 **역할**을 알려 줘서 화면 낭독기·검색엔진·다른 개발자가 구조를 바로 안다. 기준은 "페이지에 한 번(header, main, footer) → 주제 묶음(section) → 혼자 떼어 내도 뜻이 통하는 조각(article: 카드)".

**Q2. Flexbox와 Grid의 차이, 언제 무엇을?**
→ Flexbox는 **한 줄(1차원)** 정렬(네비: 로고 왼쪽, 메뉴 오른쪽), Grid는 **행과 열(2차원)** 배치(프로젝트 카드 바둑판). 이 사이트도 네비는 Flex, 카드는 Grid.

**Q3. querySelector로 DOM을 고르고 addEventListener로 이벤트를 연결하는 흐름은?**
→ ① `document.querySelector('#hamburger')`로 요소를 찾아 변수에 담고 → ② `addEventListener('click', 함수)`로 "눌리면 이 함수" 약속을 걸고 → ③ 함수 안에서 상태를 바꾸면 → ④ render 함수가 `classList`, `textContent`로 화면을 고친다.

**Q4. 화살표 함수, 구조분해 할당, map/filter가 왜 필요하고 어떻게 썼나?**
→ 짧고 읽기 쉬운 데이터 변환 때문. `repos.filter(({ fork }) => !fork)`로 포크를 빼고, `shown.map(toCard).join('')`으로 저장소 배열을 카드 HTML로 바꾼다. 구조분해 `({ name, language })`는 객체에서 필요한 값만 꺼낸다.

**Q5. fetch와 async/await로 데이터를 가져오고 로딩/성공/실패를 UI로 어떻게 보였나?**
→ 요청 전에 `status: 'loading'`(스피너) → `await fetch` 성공이면 `'success'`(카드) → `try/catch`로 잡은 실패는 `'error'`(이유 + 다시 시도 버튼), 배열이 비면 "표시할 프로젝트가 없습니다". **상태만 바꾸고 화면은 render 함수 하나가** 그린다.

**Q6. "하나의 기능"에서 이벤트 → 상태 변경 → DOM 업데이트는 어떻게 이어지나?**
→ 다크 모드 예: 버튼 `click` → `store.setState({ theme: 'dark' })` → 구독 중인 `renderTheme`이 `<html data-theme="dark">`로 바꿈 → CSS 변수가 바뀌어 전체 색 변경. React의 `useState` + 다시 그리기를 직접 만든 셈.

### 2-2. 동료평가 시 참고사항

기능 하나하나보다 **"이 과제를 왜 하는가"**를 묻는 질문과 짧은 답입니다. 답은 **결론 → 이유 → 증거** 순서입니다.

**Q7. 이 과제를 왜 냈을까?**
- **결론**: React 같은 도구를 쓰기 전에, 웹이 실제로 어떻게 움직이는지(**이벤트 → 상태 → 화면**)를 손으로 이해하게 하려고.
- **이유**: 라이브러리는 이 흐름을 대신 처리해서 보이지 않게 숨긴다. 직접 만들어 보면 React의 `useState`와 다시 그리기가 왜 필요한지 알게 된다. 또 "만들기 → 배포하기 → 다른 사람이 보기"까지 한 바퀴를 경험하게 하려는 것.
- **증거**: 상태 저장소 [js/store.js](js/store.js), React와 비교한 19-5장 표, 배포 주소 https://ilililililil4319.github.io/AI-SW1-1/

**Q8. 앞으로 나의 업무(창업, 업무자동화 등)에 어떻게 활용할 것인가?**
- **결론**: 반복 업무를 줄이는 **작은 웹 도구**와, 창업 아이디어를 보여 줄 **첫 화면(랜딩 페이지)**을 직접 만드는 데 쓴다.
- **이유**

| 이번에 배운 것 | 업무·창업에서 쓰는 곳 |
| --- | --- |
| `fetch`로 API 데이터를<br>불러와 카드로 보여 주기 | 매일 엑셀을 손으로 정리하는 대신,<br>데이터를 불러와 표·현황판으로 자동 표시 |
| 폼 유효성 검사와 전송 | 고객 문의, 신청서, 설문 받기<br>(Formspree ID 한 줄이면 실제 접수) |
| GitHub Pages 무료 배포 | 창업 아이디어를 바로 공개해<br>사람들 반응 확인 (작은 시제품, MVP) |
| 설정값을 `config.js` 한 곳에 | 회사·상품이 바뀌어도<br>코드 대신 설정 한 줄만 수정 |
| 스크립트로 자동 검사·기록 | 반복 확인 작업을 사람 대신<br>프로그램이 하게 만드는 업무자동화 습관 |

- **증거**: [js/api.js](js/api.js)(데이터 불러오기), [js/form.js](js/form.js)(문의 받기), [js/config.js](js/config.js)(설정 한 곳), [scripts/](scripts/)(자동 검사)

**Q9. 왜 라이브러리 없이 만들었나? (평가자가 자주 묻는 질문)**
- **결론**: 미션 제약이기도 하지만, 기초를 알아야 도구가 고장 났을 때 고칠 수 있다.
- **이유**: 버튼 하나가 눌렸을 때 일어나는 일을 끝까지 따라가 본 경험이 있으면, 나중에 React를 써도 "어디서 화면이 바뀌는지" 찾을 수 있다.
- **증거**: `?debug=1`로 Console에 찍히는 상태 변화 로그(12-9장)

**Q10. 다음에 더 한다면?**
- **결론**: 같은 화면을 React로 옮겨 보고, 폼을 실제 이메일 접수로 연결한다.
- **이유**: 직접 만든 `store`·`render`가 React의 무엇과 같은지 비교하면 배운 것이 확실해진다. 폼 실제 전송은 코드와 테스트가 이미 있어 연결만 하면 된다(보너스 3 🔶).
- **증거**: 19-5장(React 대응표), 13장(보너스 표)

## 3. 프로젝트 개요 및 산출물 구성

| 최종 결과물 (미션 2장) | 저장소 위치 |
| --- | --- |
| 1. 반응형 웹사이트,<br>섹션 6개 | [index.html](index.html), [css/style.css](css/style.css) |
| 0. 앱 시작점 (엔트리) | [js/app.js](js/app.js) |
| 2. 인터랙티브 UI,<br>폼 유효성 검사 | [js/nav.js](js/nav.js), [js/scroll.js](js/scroll.js),<br>[js/reveal.js](js/reveal.js), [js/theme.js](js/theme.js),<br>[js/form.js](js/form.js) |
| 3. GitHub API 연동,<br>로딩/에러/빈 상태 | [js/api.js](js/api.js), [js/projects.js](js/projects.js) |
| 4. 다크 모드 유지<br>(localStorage) | [js/theme.js](js/theme.js) |
| 5. GitHub Pages 배포 | https://ilililililil4319.github.io/AI-SW1-1/ |
| 증거 (자동 검사, 로그) | [tests/](tests/), [scripts/](scripts/),<br>[docs/logs/](docs/logs/) |

## 4. 폴더 구조 (파일 구조)

```text
AI-SW1-1/
├── index.html              # 메인 페이지 (시맨틱 태그, 섹션 6개, JS는 defer로 연결)
├── css/
│   └── style.css           # 변수 → 기본 → 부품 → 섹션 → 반응형(768px, 1024px)
├── js/                     # 기능별로 나눈 파일 12개 (HTML이 이 순서로 부른다)
│   ├── config.js           # 바꿀 수 있는 기준값 (60px, 300px, 0.2 …)
│   ├── utils.js            # 계산만 하는 함수 (검증, 필터, HTML 이스케이프)
│   ├── store.js            # 상태 저장소: setState → 구독한 render 호출
│   ├── theme.js            # 다크 모드 + localStorage + 시스템 설정 감지
│   ├── nav.js              # 햄버거 메뉴, 부드러운 스크롤
│   ├── scroll.js           # 맨 위로 버튼, 네비 배경 변경
│   ├── reveal.js           # 스크롤 애니메이션 (IntersectionObserver)
│   ├── api.js              # GitHub API 호출 (fetch, 캐시, 에러 이유)
│   ├── projects.js         # 카드 렌더링, 상태별 UI, 필터, 더 보기
│   ├── form.js             # 문의 폼 검사, 에러 문구, 전송
│   ├── typing.js           # Hero 타이핑 효과
│   └── app.js              # 앱 시작점: 위 기능들을 정해진 순서로 켠다 (맨 마지막에 로드)
├── images/
│   ├── profile.jpg         # 프로필 일러스트 (AI로 만든 그림, 480px)
│   └── favicon.svg         # 브라우저 탭 아이콘
├── tests/
│   ├── static_check.py     # 파일 내용 검사 (태그, CSS, var 금지 …)
│   └── e2e.py              # 진짜 브라우저로 클릭·입력·스크롤 검사
├── scripts/
│   ├── lib.sh              # 공통 함수: 명령+출력 자동 기록, 마스킹, [중단]
│   ├── setup_test.sh       # 테스트 도구(playwright) 설치
│   ├── 00_env.sh ~ 14_git.sh  # 요구사항 순서대로 실습
│   └── run_all.sh          # 전부 실행 → "완료!"
├── docs/
│   ├── SETUP.md            # 환경 세팅
│   ├── logs/               # 스크립트 출력 (내 PC 실행분)
│   └── screenshots/        # 직접 캡처 + auto/(자동 캡처)
└── .vscode/                # Live Server 추천 확장, 포트 5500
```

## 5. 용어 설명 (초보자를 위한 참고)

이 과제에서 처음 나온 용어·명령만 모았습니다. 터미널, Git 기본, Python, Docker는 앞 과제 README에 있습니다.
([E1-1](https://github.com/ilililililil4319/E1-1) · [E1-2](https://github.com/ilililililil4319/E1-2) · [E1-3](https://github.com/ilililililil4319/E1-3))

**보는 법**: `[ ]` 안은 읽는 법, 붉은 $`\color{red}{\vee}`$ = 띄어쓰기 한 칸, 예) `git add .` → `git` $`\color{red}{\vee}`$ `add` $`\color{red}{\vee}`$ `.`

### 5-1. 웹의 세 가지 언어

| 용어<br>[읽는 법] | 뜻 |
| --- | --- |
| `HTML`<br>`[에이치티엠엘]` | 화면의 **뼈대와 내용**. 제목, 문단, 버튼, 입력칸 |
| `CSS`<br>`[씨에스에스]` | 화면의 **모양**. 색, 크기, 배치, 움직임 |
| `JavaScript`<br>`[자바스크립트]` | 화면의 **동작**. 클릭하면 무엇을 할지 |
| `DOM`<br>`[돔]` | 브라우저가 HTML을 읽어 만든 **나무 모양 객체**.<br>JS는 DOM을 고쳐서 화면을 바꾼다 |
| `렌더링`<br>`[렌더링]` | 상태(데이터)를 보고 화면을 그리는 일 |
| `상태 (state)`<br>`[스테이트]` | 지금 화면이 어떤지 기억하는 값.<br>예) `theme: 'dark'`, `menuOpen: true` |

### 5-2. HTML

| 용어<br>[읽는 법] | 뜻 |
| --- | --- |
| `시맨틱 태그`<br>`[시맨틱 태그]` | 역할이 이름에 담긴 태그.<br>`header` `nav` `main` `section` `article` `footer` |
| `<a` $`\color{red}{\vee}`$ `href="#about">`<br>`[에이 에이치레프 샵 어바웃]` | 앵커 링크. 같은 페이지의 `id="about"`으로 이동 |
| `alt`<br>`[알트]` | 이미지 대신 읽어 주는 설명.<br>이미지가 안 보일 때, 화면 낭독기가 읽음 |
| `<label` $`\color{red}{\vee}`$ `for="email">`<br>`[레이블 포 이메일]` | 입력칸 이름표. `for`와 입력칸 `id`가 같아야<br>글자를 눌러도 입력칸에 커서가 간다 |
| `novalidate`<br>`[노 밸리데이트]` | 브라우저 기본 검사 풍선을 끄고<br>내가 만든 에러 문구를 쓰겠다는 표시 |
| `aria-expanded`<br>`[아리아 익스팬디드]` | 메뉴가 열렸는지 화면 낭독기에 알려 주는 속성 |
| `defer`<br>`[디퍼]` | "HTML을 다 읽은 뒤 순서대로 실행해".<br>그래서 JS가 버튼을 못 찾는 일이 없다 |

### 5-3. CSS

| 용어<br>[읽는 법] | 뜻 |
| --- | --- |
| `:root`<br>`[콜론 루트]` | 문서 맨 위(html).<br>CSS 변수를 여기에 모은다 |
| `--color-bg`<br>`[대시대시 컬러 비지]` | CSS 변수. `var(--color-bg)`로 꺼내 쓴다 |
| `[data-theme="dark"]`<br>`[데이터 테마 다크]` | html에 이 속성이 붙으면 변수 값을<br>어두운 색으로 덮어쓴다 |
| `display:` $`\color{red}{\vee}`$ `flex`<br>`[디스플레이 플렉스]` | 한 줄로 늘어놓고 정렬 (1차원) |
| `display:` $`\color{red}{\vee}`$ `grid`<br>`[디스플레이 그리드]` | 행과 열 바둑판 배치 (2차원) |
| `repeat(auto-fit,` $`\color{red}{\vee}`$ <br>`minmax(260px,` $`\color{red}{\vee}`$ `1fr))`<br>`[리피트 오토핏 민맥스]` | "260px 이상 카드를 들어가는 만큼 한 줄에".<br>화면이 좁으면 열 수가 저절로 줄어든다 |
| `@media` $`\color{red}{\vee}`$ `(min-width:` $`\color{red}{\vee}`$ `768px)`<br>`[미디어 민 위드]` | 화면 폭이 768px **이상**일 때만 적용 |
| `모바일 퍼스트`<br>`[모바일 퍼스트]` | 작은 화면 스타일을 먼저 쓰고,<br>`min-width`로 큰 화면 스타일을<br>덧붙이는 방식 |
| `:hover`<br>`[콜론 호버]` | 마우스를 올렸을 때 |
| `transition`<br>`[트랜지션]` | 값이 바뀔 때 0.25초 동안 부드럽게 |
| `box-shadow`<br>`[박스 섀도]` | 상자 그림자 |

### 5-4. JavaScript

| 용어<br>[읽는 법] | 뜻 |
| --- | --- |
| `const` / `let`<br>`[콘스트 / 렛]` | 변수 만들기. `const`는 다시 대입 불가,<br>`let`은 가능. 옛날 `var`는 쓰지 않는다 |
| `document.querySelector('#menu')`<br>`[다큐먼트 쿼리 셀렉터]` | CSS 선택자로 요소 **하나** 찾기<br>(`querySelectorAll`은 전부) |
| `addEventListener('click',` $`\color{red}{\vee}`$ `fn)`<br>`[애드 이벤트 리스너]` | "클릭되면 fn 실행" 약속 걸기 |
| `textContent` / `innerHTML`<br>`[텍스트 콘텐트 / 이너 에이치티엠엘]` | 글자만 바꾸기 / HTML째로 바꾸기 |
| `classList.toggle('active')`<br>`[클래스 리스트 토글]` | 클래스가 없으면 붙이고, 있으면 뗀다<br>(`add` 붙이기, `remove` 떼기) |
| `event.preventDefault()`<br>`[이벤트 프리벤트 디폴트]` | 브라우저 기본 동작(새로고침, 링크 이동) 막기 |
| `()` $`\color{red}{\vee}`$ `=>` $`\color{red}{\vee}`$ `{}`<br>`[화살표 함수]` | `function`을 짧게 쓰는 방법 |
| `` `${name}님` ``<br>`[템플릿 리터럴]` | 백틱 안에 `${}`로 값 끼워 넣은 문자열 |
| `const` $`\color{red}{\vee}`$ `{` $`\color{red}{\vee}`$ `name` $`\color{red}{\vee}`$ `}` $`\color{red}{\vee}`$ `=` $`\color{red}{\vee}`$ `repo`<br>`[구조분해 할당]` | 객체에서 `name`만 꺼내 변수로 |
| `map` / `filter` / `forEach`<br>`[맵 / 필터 / 포이치]` | 바꾼 새 배열 / 고른 새 배열 / 하나씩 실행만 |
| `fetch(url)`<br>`[페치]` | 서버에 데이터 요청.<br>결과는 나중에 온다(Promise) |
| `async` / `await`<br>`[어싱크 / 어웨이트]` | "결과가 올 때까지 이 줄에서 기다려"를<br>쉽게 쓰는 문법 |
| `try` $`\color{red}{\vee}`$ `{` $`\color{red}{\vee}`$ `}` $`\color{red}{\vee}`$ `catch` $`\color{red}{\vee}`$ `{` $`\color{red}{\vee}`$ `}`<br>`[트라이 캐치]` | 실패해도 멈추지 않고 catch에서 처리 |
| `localStorage`<br>`[로컬 스토리지]` | 브라우저에 글자를 저장. 새로고침, 껐다 켜도 남음 |
| `IntersectionObserver`<br>`[인터섹션 옵저버]` | 요소가 화면에 들어왔는지 지켜보는 도구 |
| `threshold:` $`\color{red}{\vee}`$ `0.2`<br>`[스레숄드]` | 요소가 20% 보이면 알림 |
| `이벤트 위임`<br>`[이벤트 위임]` | 버튼마다가 아니라 바깥 상자 하나에<br>이벤트를 걸고, 누른 버튼을 찾아 처리 |

### 5-5. 웹 서비스와 배포

| 용어<br>[읽는 법] | 뜻 |
| --- | --- |
| `API`<br>`[에이피아이]` | 프로그램끼리 데이터를 주고받는 창구 |
| `JSON`<br>`[제이슨]` | `{ "name": "E1-1" }` 모양의 데이터 글자 |
| `레이트 리밋 (403)`<br>`[레이트 리밋]` | 요청 횟수 제한. GitHub은 로그인 없이<br>시간당 60번, 넘으면 403 응답 |
| `캐시`<br>`[캐시]` | 받아 둔 결과를 잠시 보관해 다시 요청 안 하기 |
| `XSS`<br>`[엑스에스에스]` | 데이터 속 `<script>`가 실행되는 공격.<br>`escapeHtml`로 글자로 바꿔 막는다 |
| `CORS`<br>`[코스]` | 다른 사이트의 데이터를 읽어도 되는지<br>서버가 허락하는 규칙 |
| `GitHub` $`\color{red}{\vee}`$ `Pages`<br>`[깃허브 페이지스]` | 저장소 파일을 무료 웹사이트로 띄워 주는 기능 |
| `Live` $`\color{red}{\vee}`$ `Server`<br>`[라이브 서버]` | VS Code 확장. 저장하면 브라우저 자동 새로고침 |
| `playwright`<br>`[플레이라이트]` | 코드로 브라우저를 조종하는 테스트 도구 |
| `mock`<br>`[목]` | 진짜 대신 쓰는 가짜 응답 |
| `prefers-color-scheme`<br>`[프리퍼스 컬러 스킴]` | 운영체제가 다크 모드인지 알려 주는 미디어 쿼리 |

### 5-6. 이번 과제에서 새로 쓴 명령

| 명령<br>[읽는 법] | 뜻 |
| --- | --- |
| `python3` $`\color{red}{\vee}`$ `-m` $`\color{red}{\vee}`$ `http.server` $`\color{red}{\vee}`$ `5500`<br>`[파이썬쓰리 대시 엠`<br>`에이치티티피 닷 서버]` | 지금 폴더를 웹 서버로 띄우기<br>(포트 5500) |
| `python3` $`\color{red}{\vee}`$ `-m` $`\color{red}{\vee}`$ `venv` $`\color{red}{\vee}`$ `.venv`<br>`[파이썬쓰리 대시 엠`<br>`브이엔브이 닷 브이엔브이]` | 이 저장소 전용<br>파이썬 환경 만들기 |
| `pip` $`\color{red}{\vee}`$ `install` $`\color{red}{\vee}`$ `playwright==1.65.3`<br>`[핍 인스톨 플레이라이트]` | 버전을 고정해 패키지 설치 |
| `curl` $`\color{red}{\vee}`$ `-s` $`\color{red}{\vee}`$ `-o` $`\color{red}{\vee}`$ `/dev/null` $`\color{red}{\vee}`$ <br>`-w` $`\color{red}{\vee}`$ `"%{http_code}"` $`\color{red}{\vee}`$ `주소`<br>`[컬 대시 에스 대시 오 대시 더블유]` | 내용은 버리고<br>응답 번호(200, 404)만 보기 |
| `grep` $`\color{red}{\vee}`$ `-n` $`\color{red}{\vee}`$ `-E` $`\color{red}{\vee}`$ `'패턴'` $`\color{red}{\vee}`$ `파일`<br>`[그렙 대시 엔 대시 이]` | 줄 번호와 함께, 여러 패턴(`a\|b`) 찾기 |
| `git` $`\color{red}{\vee}`$ `switch` $`\color{red}{\vee}`$ `-c` $`\color{red}{\vee}`$ `feature/bonus`<br>`[깃 스위치 대시 씨]` | 새 브랜치를 만들고 옮겨 가기 |
| `git` $`\color{red}{\vee}`$ `merge` $`\color{red}{\vee}`$ `--no-ff` $`\color{red}{\vee}`$ `feature/bonus`<br>`[깃 머지 대시대시 노 에프에프]` | 병합 커밋을 꼭 남기며 합치기<br>(브랜치 흔적이 그래프에 남는다) |
| `git` $`\color{red}{\vee}`$ `log` $`\color{red}{\vee}`$ `--graph` $`\color{red}{\vee}`$ <br>`--oneline` $`\color{red}{\vee}`$ `--all`<br>`[깃 로그 대시대시 그래프]` | 브랜치 갈라짐·합침을 그림으로 |
| `git` $`\color{red}{\vee}`$ `restore` $`\color{red}{\vee}`$ `docs/logs`<br>`[깃 리스토어]` | 고친 파일을<br>마지막 커밋 상태로 되돌리기 |
| `sudo` $`\color{red}{\vee}`$ `apt` $`\color{red}{\vee}`$ `install` $`\color{red}{\vee}`$ <br>`-y` $`\color{red}{\vee}`$ `python3-venv`<br>`[수도 앱트 인스톨 대시 와이]` | 관리자 권한으로 우분투 프로그램 설치 |

### 5-7. 헷갈리기 쉬운 명령·개념

| 비교 | 차이 |
| --- | --- |
| `textContent`<br>`innerHTML` | 글자 그대로 넣기 (안전)<br>HTML로 해석해 넣기 (데이터는 꼭 이스케이프) |
| `const`<br>`let` | 다시 대입 못 함 (기본으로 쓴다)<br>다시 대입함 (`ticking = true`처럼 바뀌는 값) |
| `display:` $`\color{red}{\vee}`$ `flex`<br>`display:` $`\color{red}{\vee}`$ `grid` | 한 줄 정렬 (네비)<br>행과 열 배치 (카드) |
| `map`<br>`forEach` | 새 배열을 **돌려준다** (카드 HTML 만들기)<br>돌려주는 것 없음 (하나씩 실행만) |
| `defer`<br>`async` | HTML 다 읽고 **순서대로** 실행<br>받는 대로 **아무 순서**로 실행 |
| `min-width`<br>`max-width` | 그 폭 **이상**에서 (모바일 퍼스트)<br>그 폭 **이하**에서 (데스크톱 퍼스트) |
| `click`<br>`submit` | 버튼을 눌렀을 때<br>폼이 제출될 때 (Enter 키 포함) |
| `localStorage`<br>`sessionStorage` | 브라우저를 꺼도 남음 (다크 모드, 캐시)<br>탭을 닫으면 지워짐 |
| `Live` $`\color{red}{\vee}`$ `Server`<br>`python3` $`\color{red}{\vee}`$ `-m` $`\color{red}{\vee}`$ `http.server` | 저장하면 자동 새로고침 (개발용)<br>자동 새로고침 없음 (스크립트 확인용) |
| `git` $`\color{red}{\vee}`$ `switch` $`\color{red}{\vee}`$ `-c` $`\color{red}{\vee}`$ `이름`<br>`git` $`\color{red}{\vee}`$ `checkout` $`\color{red}{\vee}`$ `-b` $`\color{red}{\vee}`$ `이름` | 새 브랜치 만들고 이동 (새 명령)<br>같은 일 (옛 명령) |
| `git` $`\color{red}{\vee}`$ `merge`<br>`git` $`\color{red}{\vee}`$ `merge` $`\color{red}{\vee}`$ `--no-ff` | 가능하면 병합 커밋 없이 앞으로 당김<br>항상 병합 커밋을 남김 |

## 6. 기술 스택 및 실행 환경

| 도구 | 버전 (내 노트북, [00_env.md](docs/logs/00_env.md)) |
| --- | --- |
| 운영체제 | Windows + WSL2<br>Ubuntu 26.04.1 LTS |
| Git | 2.53.0 |
| Python | 3.14.4 (로컬 서버, 테스트) |
| playwright | 1.65.3 (버전 고정) |
| 테스트 브라우저 | Chromium 159.0.8154.6<br>(playwright가 받은 것) |
| 확인 브라우저 | Chrome 최신 (미션 제약) |
| 편집기 | VS Code + Live Server 확장 |
| 웹 기술 | HTML5, CSS3, JavaScript ES2022<br>(외부 라이브러리 없음) |
| 글꼴 | Google Fonts Noto Sans KR (미션 허용) |
| 배포 | GitHub Pages (main 브랜치 / root) |

## 7. 사용 자료·이미지 및 출처

| 자료 | 출처, 이유 |
| --- | --- |
| 프로필 일러스트 | GPT로 만든 그림을 480px로 잘라 씀<br>(`images/profile.jpg`, 실제 사진 아님) |
| 파비콘 | 직접 그린 SVG (`images/favicon.svg`) |
| 글꼴 | Google Fonts Noto Sans KR<br>(SIL Open Font License) |
| 저장소 데이터 | GitHub REST API<br>`/users/ilililililil4319/repos` |
| playwright 1.65.3 | 테스트 전용. `latest` 대신 고정해<br>다시 설치해도 같은 결과 |

## 8. 검증 방법 및 핵심 개념 요약

**검증 원칙**

1. **파일 검사**: `tests/static_check.py`가 HTML·CSS·JS 파일을 읽어 태그, 변수, 금지 문법(var, onclick, inline style)을 센다.
2. **브라우저 검사**: `tests/e2e.py`가 진짜 Chromium을 열어 사람처럼 클릭·입력·스크롤하고 결과를 확인한다.
3. **API는 가짜 응답으로**: 로딩·403·404·500·끊김·빈 목록을 **원할 때 만들 수 있고**, 시간당 60회 제한도 쓰지 않는다. 진짜 API는 `08_api.sh`(curl 1번)와 `10_deploy.sh`(배포 주소)에서만 부른다.
4. **경계값**: 기준값 바로 아래·위를 둘 다 본다 (299px/300px, 59px/60px, 767px/768px).
5. **기록**: 모든 명령과 출력이 `docs/logs/*.md`에 자동 저장된다.

| 질문 | 확인 결과 | 증거 |
| --- | --- | --- |
| Q1 시맨틱 | 6종 태그 사용,<br>섹션 6개, alt, label 짝 | [02_html.md](docs/logs/02_html.md) |
| Q2 Flex, Grid | 네비 flex, 카드 auto-fit grid,<br>폭별 1→2→3열 | [03_css.md](docs/logs/03_css.md) |
| Q3 DOM, 이벤트 | addEventListener만, var 0개,<br>click, submit, scroll, input | [04_js_basics.md](docs/logs/04_js_basics.md) |
| Q4 ES6, 배열 | 화살표, 템플릿, 구조분해,<br>map, filter, forEach | [07_es6.md](docs/logs/07_es6.md) |
| Q5 비동기 | 로딩, 성공, 에러 4종,<br>빈 상태, 다시 시도 | [08_api.md](docs/logs/08_api.md) |
| Q6 상태 흐름 | [state] 로그 4흐름 | [09_state.md](docs/logs/09_state.md) |

## 9. 전체 작업 순서 (STEP)

| STEP | 작업 | 증빙 |
| --- | --- | --- |
| 1 | 저장소 생성, 폴더 구조,<br>시맨틱 HTML 뼈대 | 커밋 `Feat: 시맨틱 HTML 뼈대`<br>[01_structure.md](docs/logs/01_structure.md) |
| 2 | CSS 변수, 모바일 퍼스트,<br>다크 모드 변수 | [03_css.md](docs/logs/03_css.md) |
| 3 | 상태 저장소(store)와 설정값 | [09_state.md](docs/logs/09_state.md) |
| 4 | 브랜치 `feature/interaction`:<br>다크 모드, 메뉴, 스크롤, 애니메이션 | [05_interaction.md](docs/logs/05_interaction.md) |
| 5 | 브랜치 `feature/github-api`:<br>fetch, 상태별 UI, 필터 | [08_api.md](docs/logs/08_api.md) |
| 6 | 브랜치 `feature/contact-form`:<br>폼 유효성 검사 | [06_form.md](docs/logs/06_form.md) |
| 7 | 브랜치 `feature/bonus`:<br>타이핑 효과 | [11_bonus.md](docs/logs/11_bonus.md) |
| 8 | 브랜치 `test/e2e`:<br>자동 검사, 실습 스크립트 | [14_git.md](docs/logs/14_git.md) |
| 9 | GitHub Pages 배포,<br>배포 주소 검사 | [10_deploy.md](docs/logs/10_deploy.md)<br>📸 pages-settings.png |
| 10 | 대량 데이터 측정, 자동 캡처,<br>README | [12_scale.md](docs/logs/12_scale.md)<br>[13_screenshots.md](docs/logs/13_screenshots.md) |

## 10. 작업 흐름도

```mermaid
%%{init: {'flowchart': {'htmlLabels': false, 'padding': 24}}}%%
flowchart TB
    subgraph R1["① 뼈대와 모양 (main)"]
        direction LR
        A["폴더 구조<br/>시맨틱 HTML"] --> B["CSS 변수<br/>모바일 퍼스트"] --> C["설정값과<br/>상태 저장소"]
    end
    subgraph R2["② 기능 (feature 브랜치 4개)"]
        direction LR
        D["인터랙션<br/>다크 모드"] --> E["GitHub API<br/>상태별 화면"] --> F["문의 폼<br/>타이핑 효과"]
    end
    subgraph R3["③ 검증과 배포 (test/e2e)"]
        direction LR
        G["자동 검사<br/>실습 스크립트"] --> H["GitHub Pages<br/>배포 확인"] --> I["성능 측정<br/>README"]
    end
    R1 --> R2 --> R3
```

## 11. 구조도

**이벤트 → 상태 → 화면** 한 방향으로만 흐릅니다. 화면을 고치는 코드는 render 함수에만 있습니다.

```mermaid
%%{init: {'flowchart': {'htmlLabels': false, 'padding': 24}}}%%
flowchart LR
    U["사용자<br/>클릭, 입력, 스크롤"] -->|"이벤트"| H["이벤트 함수<br/>각 기능 파일"]
    API["GitHub API<br/>api.js"] -->|"데이터, 에러"| H
    H -->|"setState"| S["상태 저장소<br/>store.js"]
    S -->|"구독 알림"| R["render 함수<br/>각 기능 파일"]
    R -->|"classList<br/>innerHTML"| D["화면 DOM"]
    H -->|"저장"| L["localStorage<br/>테마, 캐시"]
```

**설계 노트**

| 결정 | 이유 |
| --- | --- |
| 상태를 `store` 하나에 모음 | 무엇이 화면을 바꾸는지 한곳에서 보인다.<br>`?debug=1`로 모든 변화를 로그로 볼 수 있다 |
| render는 "바뀐 상태만" 다시 그림 | `if (state.theme !== prev.theme)`처럼 비교해<br>필요 없는 DOM 작업을 줄인다 |
| 기능 파일 7개<br>+ 시작점 `app.js` | 기능 파일은 `initTheme` 같은 함수를<br>**정의만** 하고, `app.js`가 정해진 순서로<br>**켠다** (시작 순서가 한 파일에 보임).<br>함수 안 `const`는 다른 파일과<br>이름이 겹쳐도 됨 |
| `type="module"` 대신 일반 `defer` | 파일을 더블클릭(file://)으로 열어도 동작.<br>module은 서버 없이 열면 CORS 오류 |
| 계산 함수는 `utils.js`에 분리 | 화면 없이 입력 → 결과만 테스트 가능 |

## 12. 핵심 실습 결과

이 장의 결과는 두 가지 방식으로 남겼습니다.

| 표시 | 무엇인가 | 숫자가 다를 수 있는 이유 |
| --- | --- | --- |
| 🤖 자동 실행<br>로그 | 스크립트가 브라우저를<br>조종해 남긴 출력<br>(`docs/logs/`) | 가짜 API 데이터<br>(저장소 4개)를 쓰고,<br>측정 시간은 매번<br>조금 다르다 |
| 📸 직접 실행<br>화면 | 내가 Live Server,<br>배포 주소에서<br>직접 누르며 캡처 | 진짜 GitHub<br>저장소 목록이 보인다 |

### 12-1. 프로젝트 기본 구성

🤖 [01_structure.md](docs/logs/01_structure.md) — `index.html`, `css/`, `js/`(12개, 시작점 `app.js`), `images/` 역할 분리, 로컬 서버에서 모든 파일 200 응답.

```text
✅ 외부 스타일시트 연결 <link href="css/style.css">
✅ HTML이 부르는 JS 파일이 모두 존재  (12개)
✅ app.js를 맨 마지막에 부름 (다른 파일이 모두 준비된 뒤)
✅ 기능 파일의 init 함수를 app.js가 모두 호출  (initForm, initNav, initProjects, …)
✅ js/ 안 파일을 모두 HTML에 연결
```

📸 VS Code Live Server: ![Live Server](docs/screenshots/live-server.png)

### 12-2. HTML 구조

🤖 [02_html.md](docs/logs/02_html.md)

```text
✅ div만으로 감싸지 않음 (시맨틱 태그가 있음)  (시맨틱 12개, div 17개)
✅ 네비게이션 앵커 링크가 실제 섹션을 가리킴  (#hero #about #skills #projects #contact)
✅ 폼 <label for>와 입력칸 id가 모두 짝  (name↔name, email↔email, message↔message)
```

### 12-3. CSS와 반응형

🤖 [03_css.md](docs/logs/03_css.md) — 기준 폭 바로 아래·위(767/768, 1023/1024)에서 레이아웃이 바뀌는지 확인.

```text
✅  375px: 햄버거 보임, 메뉴 접힘, Skills 1열, Projects 1열, 가로 넘침 없음
✅  767px: 햄버거 보임, 메뉴 접힘, Skills 1열, Projects 2열, 가로 넘침 없음
✅  768px: 햄버거 숨김, 메뉴 가로, Skills 2열, Projects 2열, 가로 넘침 없음
✅ 1024px: 햄버거 숨김, 메뉴 가로, Skills 3열, Projects 3열, 가로 넘침 없음
```

| 태블릿 768px | 모바일 390px | 모바일 다크 |
| --- | --- | --- |
| [![태블릿](docs/screenshots/auto/tablet-top.png)](docs/screenshots/auto/tablet.png) | [![모바일](docs/screenshots/auto/mobile-top.png)](docs/screenshots/auto/mobile.png) | [![모바일 다크](docs/screenshots/auto/mobile-dark-top.png)](docs/screenshots/auto/mobile-dark.png) |

표 안 사진은 **첫 화면**만 잘랐다. 사진을 누르면 페이지 전체가 열린다.

📸 휴대폰에서 배포 주소를 직접 연 화면 (햄버거 버튼, 사진 위·글 아래 1열 배치):

<img src="docs/screenshots/phone-about.jpg" alt="휴대폰에서 연 About 화면" width="260">

### 12-4. JavaScript 기초

🤖 [04_js_basics.md](docs/logs/04_js_basics.md) — `var`·`onclick` 0개, 모든 script `defer`, 계산 함수 단위 테스트 14개.

```text
✅ 모든 <script>에 defer  (12개)
✅ var 사용 0번  (const 113번, let 3번)
✅ isValidEmail('you@example') → false
✅ escapeHtml('<b>"안녕"</b>') → "&lt;b&gt;&quot;안녕&quot;&lt;/b&gt;"
```

### 12-5. 인터랙션 a~f

🤖 [05_interaction.md](docs/logs/05_interaction.md)

```text
✅ 햄버거 클릭 → 메뉴 보임 (.active, aria-expanded=true)
✅ Contact 클릭 0.12초 뒤 → 아직 이동 중 (한 번에 점프하지 않음)
✅ 299px → 버튼 숨김 / ✅ 300px → 버튼 보임
✅ 59px → 기본 배경 / ✅ 60px → 배경색 변경 (.is-scrolled)
✅ 새로고침 후에도 dark 유지
✅ Contact로 스크롤 → .is-visible, opacity 1
```

| 모바일 메뉴 열림 | 데스크톱 다크 모드 |
| --- | --- |
| ![모바일 메뉴](docs/screenshots/auto/mobile-menu.png) | [![다크 모드](docs/screenshots/auto/desktop-dark-top.png)](docs/screenshots/auto/desktop-dark.png) |

### 12-6. 폼 UX

🤖 [06_form.md](docs/logs/06_form.md)

```text
✅ preventDefault → 페이지 이동/새로고침 없음
✅ 에러 문구가 입력칸 바로 아래  (입력칸과 4px 차이)
✅ hong@example → 이메일 형식 에러
✅ 이메일을 고치는 순간 이메일 에러 사라짐 (제출 전)
✅ 보내는 중... + 버튼 잠금 (두 번 클릭 방지)
```

📸 직접 빈 칸으로 Send를 누른 화면 (세 칸 모두 바로 아래에 에러 문구): ![폼 에러](docs/screenshots/form-errors-manual.png)

### 12-7. ES6+ 문법

🤖 [07_es6.md](docs/logs/07_es6.md) — 화살표 함수, 템플릿 리터럴, 구조분해, `map`(카드 만들기), `filter`(포크 제외·언어 필터), `forEach`.

### 12-8. 비동기 처리와 API

🤖 [08_api.md](docs/logs/08_api.md) — 진짜 API를 curl로 한 번 부른 뒤, 가짜 응답으로 7가지 상황을 만들어 확인.

```text
x-ratelimit-limit: 60
x-ratelimit-remaining: 26
저장소 14개 (포크 제외 14개)
```

```text
✅ 스피너 + '로딩 중...'
✅ 카드 렌더링 (포크 제외)  (응답 6개 → 카드 4개)
✅ 올인원 과정이 아닌 저장소(A1-3)는 숨김
✅ 설명 속 <script>는 글자로만 보임 (XSS 차단)
✅ 새로고침 → 캐시(10분) 사용, API 다시 안 부름
✅ 이유: 요청 한도 + 다시 시도할 시각
✅ 다시 시도 클릭 → API 다시 호출 → 카드 표시
✅ '표시할 프로젝트가 없습니다'
```

| 로딩 | 에러 (403) | 빈 상태 |
| --- | --- | --- |
| ![로딩](docs/screenshots/auto/state-loading.png) | ![에러](docs/screenshots/auto/state-error.png) | ![빈 상태](docs/screenshots/auto/state-empty.png) |

📸 API 주소를 브라우저로 직접 연 화면 (진짜 응답 JSON, 저장소마다 이름·설명·언어·fork 값이 들어 있다): ![API 응답](docs/screenshots/api-response.png)

📸 올인원 과정 저장소만 보이는 Projects (진짜 데이터 5개, GitHub에 적은 저장소 설명이 카드에 그대로 나옴): ![올인원 저장소](docs/screenshots/projects-allinone.png)

### 12-9. 상태 관리 패턴

🤖 [09_state.md](docs/logs/09_state.md) — 주소에 `?debug=1`을 붙이면 상태가 바뀔 때마다 Console에 찍힌다.

```text
[state] 처음 테마 결정 → theme=light
[state] API 호출 시작 → projects={status:loading, items:0}
[state] API 성공 4개 → projects={status:success, items:4}, filter=전체, visibleCount=9
[state] 다크 모드 토글 → theme=dark
[state] 필터 Python → filter=Python, visibleCount=9
[state] 제출 실패: name, email, message → form={status:invalid}
```

📸 Console 화면: ![상태 로그](docs/screenshots/devtools-state.png)

### 12-10. 배포

🤖 [10_deploy.md](docs/logs/10_deploy.md) — 배포 주소에서 진짜 GitHub API로 다크 모드, 스크롤, 폼, 모바일 메뉴를 다시 확인.

```text
HTTP 200  https://ilililililil4319.github.io/AI-SW1-1/
<title>Haha | 포트폴리오</title>
HTTP 200  /css/style.css   HTTP 200  /js/projects.js   HTTP 200  /images/profile.jpg
✅ GitHub API → 카드 표시 (진짜 데이터)  (5개: AI-SW1-2, AI-SW1-1, E1-3, E1-2, E1-1)
✅ 다크 모드 → 새로고침 후 유지
✅ 모바일: 햄버거 → 메뉴 열림
```

📸 GitHub Pages 설정: ![Pages](docs/screenshots/pages-settings.png)

## 13. 보너스 과제

| 과제 | 수행 내용 | 확인 결과 |
| --- | --- | --- |
| ✅ 1. 프로젝트<br>필터링 | 응답의 언어로 버튼 생성,<br>`filterRepos`<br>(array.filter) | Python 클릭 →<br>Python 카드만<br>[11_bonus.md](docs/logs/11_bonus.md) |
| ✅ 2. 타이핑<br>효과 | `setTimeout` 재귀로<br>한 글자씩 | 처음엔 일부 →<br>시간 지나 완성 |
| 🔶 3. 폼<br>실제 전송 | `FORMSPREE_ID`를 넣으면<br>formspree.io로 POST<br>(지금은 데모 모드) | 가짜 ID로<br>보낸 내용 확인 |
| ✅ 4. 시스템<br>다크 모드 | `prefers-color-scheme`<br>감지, 저장값이 우선 | 시스템 dark →<br>dark로 시작 |
| ➕ 더 보기 | 카드를 9개씩<br>(대량 데이터 대비) | 20개 →<br>9, 18, 20 |

## 14. 로컬 실행 방법

```bash
cd ~/codyssey
git clone git@github.com:ilililililil4319/AI-SW1-1.git
code AI-SW1-1
```

1. VS Code에서 `index.html` 열기 → 오른쪽 아래 **Go Live** → `http://127.0.0.1:5500/`
2. (Live Server가 없으면) 터미널에서 `python3 -m http.server 5500` → 브라우저에서 `http://localhost:5500`
3. 자동 검사: `bash scripts/setup_test.sh` (처음 한 번) → `bash scripts/run_all.sh` → `완료!`

**개인 PC 의존성 주의**

- 테스트 도구는 저장소 안 `.venv`에만 설치되어 다른 파이썬 프로그램에 영향이 없다.
- Chromium이 리눅스 라이브러리를 요구하면 `setup_test.sh`가 sudo 명령 한 줄을 안내한다. ([SETUP.md](docs/SETUP.md) 4장)
- `08_api.sh`, `10_deploy.sh`는 인터넷과 GitHub API 남은 횟수가 필요하다.

## 15. 환경 변수 및 설정

모든 기준값은 [js/config.js](js/config.js) 한 곳에 있습니다. 미션이 "자유 변경 가능하나 README에 명시"라고 한 값은 ⭐입니다.

| 설정 | 값 | 뜻 |
| --- | --- | --- |
| ⭐ `SCROLL_TOP_THRESHOLD` | 300 | 300px 이상 내리면<br>맨 위로 버튼 표시 |
| ⭐ `NAV_SCROLL_THRESHOLD` | 60 | 60px 이상 내리면<br>네비 배경색 변경 |
| ⭐ `REVEAL_THRESHOLD` | 0.2 | 섹션이 20% 보이면<br>나타나는 애니메이션 |
| `GITHUB_USER` | ilililililil4319 | 불러올 GitHub 아이디 |
| `SHOW_REPO_PATTERN` | `/^(E\d+-\|AI-SW)/` | 보여 줄 저장소 이름 규칙<br>(올인원 과정만) |
| `CACHE_MINUTES` | 10 | API 응답 보관 시간 |
| `PAGE_SIZE` | 9 | 한 번에 보여 줄 카드 수 |
| `MESSAGE_MIN_LENGTH` | 10 | 메시지 최소 글자 수 |
| `TYPING_SPEED_MS` | 90 | 타이핑 한 글자 간격(ms) |
| `FORMSPREE_ID` | (비어 있음) | 넣으면 실제 이메일 전송 |

| 브라우저 저장 (localStorage) | 내용 |
| --- | --- |
| `theme` | `light` 또는 `dark` (직접 고른 경우만) |
| `github-repos:ilililililil4319` | `{ savedAt, repos }` API 캐시 |

| 기타 | 값 |
| --- | --- |
| 반응형 기준 | 768px (태블릿), 1024px (데스크톱) |
| Live Server 포트 | 5500 (`.vscode/settings.json`) |
| 디버그 | 주소 끝 `?debug=1` → Console에 상태 로그 |
| 테스트 브라우저 | `BROWSER_CHANNEL=chrome`이면 설치된 Chrome 사용 |

## 16. 실습 중 발생한 오류와 해결

### 16-1. 메뉴를 눌렀는데 About 제목이 헤더에 32px 가려짐

| 단계 | 내용 |
| --- | --- |
| 문제 | 브라우저 테스트에서 About 링크 클릭 뒤<br>`About 위치 32px, 헤더 높이 64px` ❌ |
| 원인 가설 | 스크롤 애니메이션이 섹션을 `translateY(32px)` 내려 둔 채로<br>스크롤 위치를 계산해, 애니메이션이 끝나면 32px 어긋난다 |
| 확인 | 숫자가 정확히 `translateY` 값(32px)과 같았다 |
| 해결 | `.reveal`을 `section`이 아니라 안쪽 `.container`에 붙였다.<br>섹션 위치는 그대로라 도착 위치가 맞는다 → ✅ |

### 16-2. 403 에러인데 "다시 시도할 시각"이 안 나옴

| 단계 | 내용 |
| --- | --- |
| 문제 | 가짜 403 응답에 `x-ratelimit-reset` 헤더를 넣었는데<br>화면에 시각이 없었다 ❌ |
| 원인 가설 | 다른 사이트 응답 헤더는 서버가 공개(`Expose`)한 것만<br>JS가 읽을 수 있다 (CORS 규칙) |
| 확인 | 진짜 GitHub 응답에는 `Access-Control-Expose-Headers`에<br>`X-RateLimit-Reset`이 있다 |
| 해결 | 가짜 응답에도 같은 헤더를 넣어 진짜와 같게 → ✅<br>`오후 12:15 이후에 다시 시도해 주세요` |

### 16-3. 중간 커밋에서 없는 파일을 부름 (404)

| 단계 | 내용 |
| --- | --- |
| 문제 | 커밋을 기능별로 나누는 중, API 커밋의 `index.html`이<br>아직 없는 `js/typing.js`를 부르고 있었다 |
| 원인 가설 | 최종 HTML에서 script 순서가 typing → api였는데,<br>typing은 마지막(보너스) 커밋에 넣었다 |
| 확인 | 모든 커밋에서 "HTML이 부르는 JS가 그 커밋에 있는지" 검사 |
| 해결 | typing.js를 script 맨 끝으로 옮기고 커밋을 다시 만듦.<br>모든 커밋이 "동작하는 상태"(22장 규칙) |

## 17. AI(Claude) 사용 로그 요약

| 사용 작업 | 이유 | 검증 방법 |
| --- | --- | --- |
| 코드 초안<br>(HTML, CSS, JS) | 구조를 빨리 잡고<br>주석으로 공부하려고 | 브라우저 테스트,<br>코드를 열어<br>내 말로 설명 |
| 테스트,<br>실습 스크립트 | 요구사항마다<br>증거를 자동으로 | 내 PC에서<br>실행한 로그만 제출 |
| README,<br>학습 자료 | 기록 형식 통일 | 로그의<br>실제 숫자로 채움 |
| 오류 원인 분석<br>(16장) | 원인 가설 세우기 | 숫자(32px)로<br>직접 확인 |

- 사이트 내용(닉네임 Haha, 한 줄 소개 "업무자동화와 창업을 꿈꾸고 있어요", 관심 분야, 프로필 이미지)은 내가 정했다.
- 코드 초안은 Claude가 썼다. 커밋은 내 이름으로 Claude가 올렸고, 실행 로그와 캡처는 내가 직접 만들었다.

## 18. 기능요구사항 대비 결과

**자체 체크리스트**입니다. 시연 끝에 이 표를 같이 봅니다. (네이토 사전평가: 1차 93% → 보완 → 2차 **100%**, 19-6장)

| 요구사항 | 구현 위치 | 결과 |
| --- | --- | --- |
| 1. 폴더 역할 분리, 외부 파일 연결 | `index.html`, `css/`, `js/`, `images/` | ✅ [01](docs/logs/01_structure.md) |
| 1. JS 시작점(엔트리) 파일 | `js/app.js` | ✅ [01](docs/logs/01_structure.md) |
| 1. Live Server 개발 환경 | `.vscode/` | ✅ 📸 |
| 2. 시맨틱 태그 6종 | `index.html` | ✅ [02](docs/logs/02_html.md) |
| 2. 섹션 6개 | Hero, About, Skills,<br>Projects, Contact, Footer | ✅ [02](docs/logs/02_html.md) |
| 2. 앵커, alt, label for-id | `index.html` | ✅ [02](docs/logs/02_html.md) |
| 3. 외부 CSS, :root 변수,<br>다크 모드 변수 | `css/style.css` 1장 | ✅ [03](docs/logs/03_css.md) |
| 3. 네비 Flex, 카드 Grid | `.nav`, `.projects__grid` | ✅ [03](docs/logs/03_css.md) |
| 3. 모바일 퍼스트, 768/1024px,<br>햄버거 | `@media (min-width)` | ✅ [03](docs/logs/03_css.md) |
| 3. hover, transition,<br>box-shadow | `.btn`, `.project-card` | ✅ [03](docs/logs/03_css.md) |
| 4. defer, const/let,<br>addEventListener | 모든 JS | ✅ [04](docs/logs/04_js_basics.md) |
| 4. querySelector, textContent,<br>innerHTML, classList | 모든 JS | ✅ [04](docs/logs/04_js_basics.md) |
| 4. click, submit, scroll, input,<br>preventDefault | nav, form, scroll | ✅ [04](docs/logs/04_js_basics.md) |
| 5a. 햄버거 `classList.toggle('active')` | `js/nav.js` | ✅ [05](docs/logs/05_interaction.md) |
| 5b. 부드러운 스크롤 | `js/nav.js` | ✅ [05](docs/logs/05_interaction.md) |
| 5c. 스크롤 탑 300px | `js/scroll.js` | ✅ [05](docs/logs/05_interaction.md) |
| 5d. 네비 배경 60px | `js/scroll.js` | ✅ [05](docs/logs/05_interaction.md) |
| 5e. 다크 모드 + localStorage | `js/theme.js` | ✅ [05](docs/logs/05_interaction.md) |
| 5f. IntersectionObserver 0.2 | `js/reveal.js` | ✅ [05](docs/logs/05_interaction.md) |
| 6. 폼 필수값, 이메일,<br>에러 위치, 성공 메시지 | `js/form.js`, `js/utils.js` | ✅ [06](docs/logs/06_form.md) |
| 7. 화살표, 템플릿, 구조분해,<br>map, filter, forEach | 모든 JS | ✅ [07](docs/logs/07_es6.md) |
| 8. fetch, async/await,<br>try/catch | `js/api.js` | ✅ [08](docs/logs/08_api.md) |
| 8. 로딩, 성공, 에러+다시 시도,<br>빈 상태, 403 | `js/projects.js` | ✅ [08](docs/logs/08_api.md) |
| 9. 상태 → 렌더링 흐름 4개 | `js/store.js` + 각 render | ✅ [09](docs/logs/09_state.md) |
| 10. GitHub Pages,<br>배포 주소에서 전체 동작 | Settings → Pages | ✅ [10](docs/logs/10_deploy.md) |
| 10. README: 설명, 기술,<br>배포 URL, 스크린샷 | 이 문서 | ✅ |
| 제약: 외부 라이브러리,<br>인라인 스타일 없음 | 모든 파일 | ✅ [03](docs/logs/03_css.md), [04](docs/logs/04_js_basics.md) |

## 19. 결론 및 한계점

**결론**: 버튼 하나를 누를 때 일어나는 일을 "이벤트 → 상태 → 화면" 세 단계로 나누니, 기능이 12개 파일로 늘어도 흐름은 하나로 유지됐다. React에서 `useState`가 하는 일을 `store.setState` + `subscribe`로 직접 만들어 본 것이 이번 과제의 가장 큰 배움이다.

### 19-1. 설계 결정과 다른 선택지

| 결정 | 다른 선택지와 안 고른 이유 |
| --- | --- |
| 상태 저장소 하나 (`store`) | 기능마다 변수 따로: 어디서 화면이 바뀌는지<br>추적하기 어렵고 React로 옮기기 어렵다 |
| 카드는 `innerHTML` + `map` | `createElement`로 하나씩: 코드가 3배 길다.<br>대신 데이터는 `escapeHtml`로 안전하게 |
| 버튼 이벤트는 바깥 상자에<br>한 번 (이벤트 위임) | 카드·필터 버튼마다 연결: 다시 그릴 때마다<br>연결을 또 해야 해서 빠뜨리기 쉽다 |
| API 결과 10분 캐시 | 매번 호출: 새로고침 몇 번이면<br>시간당 60회 제한에 걸린다 |
| 올인원 과정 저장소만<br>이름 규칙으로 고름 | 이름 목록을 적어 두기: 새 과제를 만들 때마다<br>코드를 고쳐야 한다 (규칙이면 자동 포함) |
| 폼 `novalidate` + 직접 검사 | 브라우저 기본 검사: 풍선 위치·문구를<br>바꿀 수 없고 요구사항(입력칸 근처)과 다름 |
| 테스트는 가짜 API 응답 | 진짜 API만: 403, 빈 목록, 끊김을<br>원할 때 만들 수 없다 |

### 19-2. 대량 데이터 성능 분석 (1,000 / 10,000 / 100,000건)

GitHub API는 한 번에 최대 100개라 실제로는 생기지 않지만, 저장소가 아주 많을 때 어디가 느려지는지 **실제로 측정**했습니다. 🤖 [12_scale.md](docs/logs/12_scale.md)

| 저장소 수 | 9개만 그리기<br>(더 보기) | 전체 카드 그리기 | 필터 계산 |
| --- | --- | --- | --- |
| 1,000 | 2.3 ms | 194.7 ms | 0.1 ms |
| 10,000 | 2.9 ms | 1,946.8 ms | 3.6 ms |
| 100,000 | 12.2 ms | 생략 (너무 느림) | 28.0 ms |

**분석**

- 느린 곳은 **계산(필터)이 아니라 화면 그리기(DOM)**다. 배열 10만 개를 거르는 데는 28 ms지만, 카드 1만 개를 DOM에 넣고 배치하는 데는 **1.9초**가 걸렸다(9개만 그릴 때의 671배).
- 카드 1천 개 → 1만 개(10배)에 전체 그리기는 195 ms → 1,947 ms(약 10배)로, **카드 수에 비례해** 느려진다. 반대로 9개만 그리면 저장소 수와 거의 상관없다.
- 같은 노트북에서도 실행마다 시간이 달랐다(1만 개 전체: 1차 5.5초, 2차 2.2초, 3차 1.9초). 그래서 절대 시간보다 **"9개만 그리기가 수백 배 빠르다"는 차이**로 판단했다(3번 모두 600배 이상).
- 그래서 카드는 `PAGE_SIZE`(9개)만 그리고 "더 보기"로 늘린다. 저장소가 10만 개여도 화면 카드는 9개라 12 ms면 끝난다. (측정: 내 노트북, Chromium 159)

**한계와 대처**

| 한계 | 대처 |
| --- | --- |
| API가 100개 넘으면<br>1페이지만 받음 | `Link` 헤더의 `next`를 따라 여러 번 요청<br>(단, 60회 제한을 같이 고려) |
| "더 보기"를 많이 누르면<br>다시 느려짐 | 화면에 보이는 카드만 그리는 가상 스크롤 |
| 필터를 누를 때마다<br>전체 다시 그림 | 바뀐 카드만 고치기 → React의 가상 DOM이 하는 일 |

### 19-3. 그 밖의 동작 기준 (지난 평가 보완 포인트)

| 질문 | 답 |
| --- | --- |
| 언제 저장하나? | 다크 모드: 토글을 **누르는 순간** `localStorage`에.<br>API 캐시: 응답을 **받은 순간**. 페이지를 열 때 읽는다 |
| 저장값을 지우려면? | 개발자 도구 Console에서<br>`localStorage.clear()` → 새로고침 |
| 저장이 막힌 환경이면? | 읽기·쓰기를 `try/catch`로 감싸 저장만 건너뛴다<br>(화면 전환은 계속 됨) |
| 전송 중에 새로고침하면? | 데모 모드는 아무 일 없음. 실제 전송은<br>요청이 끊겨 이메일이 안 갈 수 있다 → 버튼 잠금으로 줄임 |
| 응답이 안 오면? | 10초 뒤 `AbortController`로 끊고<br>"응답이 너무 늦습니다" + 다시 시도 |

### 19-4. 요구가 바뀌면 고칠 곳

| 바뀌는 요구 | 고칠 파일 |
| --- | --- |
| 기준값(300px, 60px, 0.2) | `js/config.js` 한 줄 |
| 색, 글꼴, 간격 | `css/style.css` 1장 `:root`, 다크 모드 |
| 다른 사람의 저장소 | `js/config.js`의 `GITHUB_USER` |
| 보여 줄 저장소 바꾸기 | `js/config.js`의 `SHOW_REPO_PATTERN` |
| 카드에 포크 수 추가 | `js/api.js` `pickRepo`, `js/projects.js` `toCard` |
| 폼에 전화번호 칸 | `index.html` 입력칸, `js/utils.js` `validateContact`,<br>`js/form.js` `FIELDS` |
| 섹션 추가 | `index.html` section + nav 링크 |

**파일별 책임 예시**: `api.js`는 데이터를 가져오기만 하고 화면을 모른다 / `projects.js`는 상태를 보고 그리기만 하고 주소를 모른다 / `utils.js`는 계산만 하고 DOM을 모른다.

### 19-5. 이 과제가 실제 분야와 이어지는 곳

| 이번에 만든 것 | 실무에서 부르는 이름 |
| --- | --- |
| `store` + `subscribe` | React `useState`, Redux 스토어 |
| render 함수가 상태를 보고 그림 | React 컴포넌트 (UI = f(상태)) |
| 로딩/성공/에러 상태 | React Query, SWR의 `isLoading`, `error` |
| 이벤트 위임 | React가 내부에서 쓰는 방식 |
| 가짜 API로 테스트 | MSW(Mock Service Worker), Playwright 테스트 |

### 19-6. 사전평가에서 받은 보완 제안과 답

| 차수 | 결과 | 내용 |
| --- | --- | --- |
| 1차 | 93%<br>(14/15) | JS 시작점 `app.js`가 없어 1개 FAIL,<br>나머지는 PASS + 보완 제안 13개 |
| 보완 | | `js/app.js` 추가, 아래 표처럼<br>보완 제안마다 답을 정리 |
| 2차 | **100%**<br>(15/15) | 모든 기준 충족 |

[![네이토 사전평가 2차 100%](docs/screenshots/naito-result.png)](docs/screenshots/naito-result.png)


| 제안 | 이 프로젝트의 답 |
| --- | --- |
| JS 시작점 `app.js` 필요<br>(유일한 FAIL) | `js/app.js` 추가. 기능 파일은 init 함수만 정의하고<br>`app.js`가 순서대로 켠다. 검사 3개 추가(01 로그) |
| 브레이크포인트별<br>예상 레이아웃 | 아래 표 (03 로그에서 폭마다 확인) |
| 처음 열 때 테마가<br>번쩍이는 문제 | 저장된 테마를 `app.js`에서 **가장 먼저** 적용.<br>더 줄이려면 head에 짧은 스크립트가 필요하지만<br>미션의 "JS는 외부 파일 + defer" 규칙을 지켰다 |
| 움직임 줄이기 설정 | `prefers-reduced-motion`이면 스크롤 애니메이션,<br>타이핑, 부드러운 스크롤을 끄고 바로 보여 준다 |
| 다시 시도 정책 | **자동 재시도는 하지 않는다.** 시간당 60회 한도를<br>자동 재시도가 금방 써 버리기 때문. 사람이 버튼을<br>누를 때만 1번, 403이면 풀리는 시각을 안내 |
| 서버 쪽 검증 오류 | Formspree가 4xx로 거절하면 "전송에 실패했습니다"<br>(fail 상태). 입력칸별 서버 오류는 응답의<br>`errors[].field`를 같은 `errors` 상태에 넣으면 된다 |
| 화면 낭독기 흐름 | Tab 첫 번째 = "본문으로 건너뛰기" 링크 → 메뉴를<br>건너뛰고 main으로. 메뉴 버튼은 `aria-expanded`,<br>Projects는 `aria-live`로 로딩·에러를 읽어 준다 |
| CSS 변수 분류 | `--color-*` 색, `--font-*`·`--fs-*` 글꼴,<br>`--space-*` 간격, 그 밖(`--radius` 등).<br>다크 모드는 `--color-*`와 그림자만 덮어쓴다 |
| 이벤트 리스너 관리 | 모든 리스너는 init에서 **한 번만** 등록하고<br>해제하지 않는다(페이지가 하나라서). 다시 그려지는<br>버튼은 이벤트 위임이라 중복 등록이 생기지 않는다 |
| 상태 비교와 중첩 상태 | `setState`는 얕은 병합. 중첩 객체(`projects`, `form`)는<br>**통째로 새 객체로 바꾼다**(불변성). 그래서 render는<br>`state.projects !== prev.projects` 한 번 비교로 충분 |
| 카드 템플릿 분리 | 카드 HTML은 `toCard` 함수 하나가 만든다<br>(저장소 1개 → 문자열). 입력이 같으면 결과가 같다 |
| Flex와 Grid의 실무 차이 | 메뉴처럼 개수가 적은 한 줄은 Flex가 단순하고,<br>카드처럼 줄이 늘어나는 목록은 Grid가 열 맞춤을<br>자동으로 해 준다. 둘 다 성능 차이는 거의 없다 |
| 모바일 성능 | 프로필 이미지는 480px, 32KB로 줄이고<br>`width`/`height`(자리 미리 잡기),<br>`loading="lazy"`(보일 때 받기)를 붙였다 |

| 화면 폭 | 메뉴 | Skills | Projects |
| --- | --- | --- | --- |
| 375~767px | 햄버거 | 1열 | 1~2열 (auto-fit) |
| 768~1023px | 가로 | 2열 | 2~3열 |
| 1024px 이상 | 가로 | 3열 | 3열 |

**한계**: 내용(소개 문구)은 아직 짧고, 폼은 Formspree ID가 없으면 데모 모드다. 저장한 테마가 dark이고 시스템이 light면 처음 한순간 밝게 보였다가 바뀔 수 있다(JS가 `defer`라 HTML 뒤에 실행).

## 20. 보안 유의사항

- **XSS 방지**: API에서 받은 글자(저장소 이름, 설명)는 `escapeHtml`로 `<`, `>` 등을 바꾼 뒤 `innerHTML`에 넣는다. 테스트로 `<script>`가 글자로만 보이는 것을 확인했다.
- **외부 링크**: `target="_blank"`에는 `rel="noopener noreferrer"` (새 탭이 원래 페이지를 조종하지 못하게).
- **토큰 없음**: GitHub API는 공개 정보만 인증 없이 읽는다. 토큰을 코드에 넣으면 누구나 볼 수 있으므로 넣지 않는다.
- **로그 마스킹**: `scripts/lib.sh`가 사용자 이름, 컴퓨터 이름, 홈 경로를 지운다.
- **`.gitignore`**: `.venv/`, `.env`, `*.pem`, `*.key` 제외.
- **개인정보**: 실명 대신 닉네임(Haha), 프로필은 실제 사진 대신 AI 일러스트, 이메일 주소는 페이지에 쓰지 않음.

## 21. 출처 및 라이선스 유의사항

| 자료 | 출처 |
| --- | --- |
| GitHub REST API | docs.github.com/rest/repos |
| GitHub Pages | docs.github.com/pages |
| MDN Web Docs | developer.mozilla.org (HTML, CSS, JS 문법) |
| Noto Sans KR | fonts.google.com (SIL OFL 1.1) |
| playwright | playwright.dev (Apache 2.0, 테스트 전용) |
| 이미지 | 프로필: GPT 생성 그림, 파비콘: 직접 만든 SVG |

## 22. 기타

### 22-1. 커밋 규칙 (메시지와 커밋 단위)

| 규칙 | 내용 |
| --- | --- |
| 한 커밋 = 한 목적 | 기능 하나 (예: 다크 모드만) |
| 동작하는 상태로만 | 모든 커밋에서 HTML이 부르는 파일이 존재<br>(16-3에서 검사) |
| 크기 기준 | 파일 1~3개, 200줄 안팎<br>(CSS 첫 커밋, 테스트는 예외) |
| 브랜치 | 기능마다 `feature/이름` → `main`에<br>`--no-ff` 병합 (그래프에 흔적) |

| 접두어 | 언제 | 실제 예 |
| --- | --- | --- |
| `Feat` | 기능 추가 | `Feat: 다크 모드 토글과 localStorage 저장` |
| `Style` | CSS, 모양 | `Style: CSS 변수, 다크 모드 변수,`<br>`모바일 퍼스트 레이아웃` |
| `Test` | 검사 코드 | `Test: 브라우저 테스트 (playwright)` |
| `Chore` | 스크립트, 설정 | `Chore: 요구사항별 실습 스크립트 01~14` |
| `Docs` | 문서, 로그 | `Docs: README 22장` |
| `Merge` | 브랜치 병합 | `Merge: feature/github-api` |

브랜치 그래프와 접두어별 개수: 🤖 [14_git.md](docs/logs/14_git.md)

### 22-2. 참고 링크

- 환경 세팅: [docs/SETUP.md](docs/SETUP.md)
- 앞 과제: [E1-1](https://github.com/ilililililil4319/E1-1), [E1-2](https://github.com/ilililililil4319/E1-2), [E1-3](https://github.com/ilililililil4319/E1-3)
- MDN: https://developer.mozilla.org/ko/
