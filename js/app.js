// app.js — 앱 시작점(엔트리). 이 파일 하나만 보면 앱이 어떤 순서로 켜지는지 알 수 있다.
// index.html이 맨 마지막에 defer로 부른다 → 이때는 HTML과 다른 JS 파일이 모두 준비된 상태.
//
// 순서가 중요한 이유
//   1) 테마를 가장 먼저: 화면 색이 늦게 바뀌어 번쩍이는 시간을 줄인다
//   2) 메뉴, 스크롤, 애니메이션: 화면을 움직이는 기능
//   3) Projects: GitHub API를 부르는(시간이 걸리는) 일은 화면 준비가 끝난 뒤
//   4) 폼, 타이핑 효과
const startApp = () => {
  initTheme(); // js/theme.js   다크 모드 + localStorage
  initNav(); // js/nav.js      햄버거 메뉴, 부드러운 스크롤
  initScroll(); // js/scroll.js   네비 배경(60px), 맨 위로 버튼(300px)
  initReveal(); // js/reveal.js   스크롤 애니메이션 (IntersectionObserver)
  initProjects(); // js/projects.js GitHub API → 카드, 로딩/에러/빈 상태
  initForm(); // js/form.js     문의 폼 유효성 검사
  initTyping(); // js/typing.js   Hero 타이핑 효과
  if (DEBUG) console.log('[app] 시작 완료: 기능 7개');
};

startApp();
