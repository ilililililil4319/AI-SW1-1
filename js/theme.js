// theme.js — 다크 모드
// 이벤트(토글 클릭) → 상태(theme) 변경 → 화면(<html data-theme>) 변경 + localStorage 저장
// initTheme 함수 안의 const는 이 함수 안에서만 보인다 (다른 파일과 이름이 겹쳐도 괜찮다)
// 이 파일은 기능을 "정의"만 한다. 실제로 켜는 곳은 app.js (앱 시작점)
const initTheme = () => {
  const THEME_KEY = 'theme';
  const toggleButton = document.querySelector('#theme-toggle');
  const toggleIcon = toggleButton.querySelector('.theme-toggle__icon');
  const systemDark = window.matchMedia('(prefers-color-scheme: dark)');

  // 저장소를 못 쓰는 환경(시크릿 모드 일부 등)에서도 멈추지 않게 try/catch
  const loadSavedTheme = () => {
    try {
      const saved = localStorage.getItem(THEME_KEY);
      return saved === 'light' || saved === 'dark' ? saved : null;
    } catch {
      return null;
    }
  };

  const saveTheme = (theme) => {
    try {
      localStorage.setItem(THEME_KEY, theme);
    } catch {
      // 저장 실패해도 화면 전환은 계속한다
    }
  };

  // 처음 테마: 1) 저장한 값 → 2) 없으면 운영체제 설정(prefers-color-scheme)
  const getInitialTheme = () => loadSavedTheme() ?? (systemDark.matches ? 'dark' : 'light');

  // render: 상태 → 화면
  const renderTheme = ({ theme }) => {
    const isDark = theme === 'dark';
    document.documentElement.dataset.theme = theme;
    toggleIcon.textContent = isDark ? '☀️' : '🌙';
    toggleButton.setAttribute('aria-pressed', String(isDark));
    toggleButton.setAttribute('aria-label', isDark ? '라이트 모드로 바꾸기' : '다크 모드로 바꾸기');
  };

  store.subscribe((state, prev) => {
    if (state.theme !== prev.theme) renderTheme(state);
  });

  // 이벤트 → 상태 변경
  toggleButton.addEventListener('click', () => {
    const next = store.getState().theme === 'dark' ? 'light' : 'dark';
    saveTheme(next);
    store.setState({ theme: next }, '다크 모드 토글');
  });

  // 운영체제 테마가 바뀌면, 사용자가 직접 고른 적이 없을 때만 따라간다 (보너스 4)
  systemDark.addEventListener('change', ({ matches }) => {
    if (loadSavedTheme() === null) store.setState({ theme: matches ? 'dark' : 'light' }, '시스템 테마 변경');
  });

  const initialTheme = getInitialTheme();
  renderTheme({ theme: initialTheme });
  store.setState({ theme: initialTheme }, '처음 테마 결정');
};
