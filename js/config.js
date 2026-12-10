// config.js — 바꿀 수 있는 값(기준값)을 한곳에 모은다.
// 다른 파일은 이 값을 읽기만 한다. (README 15장 "환경 변수 및 설정"과 같은 표)
const CONFIG = Object.freeze({
  GITHUB_USER: 'ilililililil4319', // Projects에 불러올 GitHub 아이디
  // 보여 줄 저장소 이름 규칙: 올인원 과정(E1-1 같은 E숫자-, AI-SW로 시작)만. 네이티브 과정 저장소는 숨긴다
  SHOW_REPO_PATTERN: /^(E\d+-|AI-SW)/,
  CACHE_MINUTES: 10, // GitHub API 응답을 브라우저에 보관하는 시간 (시간당 60회 제한 대비)
  PAGE_SIZE: 9, // Projects 카드를 한 번에 보여 줄 개수 ("더 보기"로 늘어남)
  NAV_SCROLL_THRESHOLD: 60, // 이만큼(px) 내리면 네비게이션 배경색 변경
  SCROLL_TOP_THRESHOLD: 300, // 이만큼(px) 내리면 맨 위로 버튼 표시
  REVEAL_THRESHOLD: 0.2, // 섹션이 20% 보이면 나타나는 애니메이션 시작
  MESSAGE_MIN_LENGTH: 10, // 문의 메시지 최소 글자 수
  TYPING_SPEED_MS: 90, // 타이핑 효과: 한 글자 간격(밀리초)
  FORMSPREE_ID: '', // Formspree 폼 ID (비어 있으면 전송 흉내만 낸다)
});
