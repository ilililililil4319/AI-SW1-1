// utils.js — 화면(DOM)을 건드리지 않는 "계산만 하는" 함수 모음.
// 입력이 같으면 결과도 늘 같으므로 테스트하기 쉽다. (tests/e2e.py가 직접 불러 확인)

// innerHTML에 넣기 전에 <, > 같은 글자를 바꿔 HTML로 해석되지 않게 한다 (XSS 방지)
const escapeHtml = (text = '') =>
  String(text)
    .replaceAll('&', '&amp;')
    .replaceAll('<', '&lt;')
    .replaceAll('>', '&gt;')
    .replaceAll('"', '&quot;')
    .replaceAll("'", '&#39;');

// 이메일 형식: "글자@글자.글자" (공백 없음)
const EMAIL_PATTERN = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
const isValidEmail = (email) => EMAIL_PATTERN.test(email.trim());

// 문의 폼 값 → 에러 객체 { name: '...', email: '...' } (에러가 없으면 빈 객체)
const validateContact = ({ name = '', email = '', message = '' }, minLength = 10) => {
  const errors = {};
  if (!name.trim()) errors.name = '이름을 입력해 주세요.';
  if (!email.trim()) errors.email = '이메일을 입력해 주세요.';
  else if (!isValidEmail(email)) errors.email = '이메일 형식이 올바르지 않습니다. 예) you@example.com';
  if (!message.trim()) errors.message = '메시지를 입력해 주세요.';
  else if (message.trim().length < minLength) errors.message = `메시지는 ${minLength}자 이상 적어 주세요.`;
  return errors;
};

// 화면에 보여 줄 저장소인지: 포크가 아니고, 이름이 규칙(pattern)에 맞으면 true
const isShownRepo = ({ name, fork }, pattern) => !fork && pattern.test(name);

// GitHub 저장소 목록 → 필터 버튼에 쓸 언어 목록 (중복 제거, 가나다순, 맨 앞은 '전체')
const ALL = '전체';
const getLanguages = (repos) => [
  ALL,
  ...[...new Set(repos.map(({ language }) => language).filter(Boolean))].sort(),
];

// 선택한 언어의 저장소만 남긴다 ('전체'면 그대로)
const filterRepos = (repos, language) =>
  language === ALL ? repos : repos.filter((repo) => repo.language === language);

// "2026-12-08T02:35:00Z" → "2026. 12. 8."
const formatDate = (isoText) => new Date(isoText).toLocaleDateString('ko-KR');
