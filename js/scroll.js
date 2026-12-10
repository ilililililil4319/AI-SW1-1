// scroll.js — 스크롤 위치에 따라 네비게이션 배경(60px), 맨 위로 버튼(300px)
// 이 파일은 기능을 "정의"만 한다. 실제로 켜는 곳은 app.js (앱 시작점)
const initScroll = () => {
  const header = document.querySelector('.header');
  const scrollTopButton = document.querySelector('#scroll-top');
  let ticking = false;

  // 스크롤 위치(숫자) → 상태(참/거짓). 값이 실제로 바뀔 때만 setState
  const updateScrollState = () => {
    const y = window.scrollY;
    const navScrolled = y >= CONFIG.NAV_SCROLL_THRESHOLD;
    const showScrollTop = y >= CONFIG.SCROLL_TOP_THRESHOLD;
    const state = store.getState();
    if (state.navScrolled !== navScrolled || state.showScrollTop !== showScrollTop) {
      store.setState({ navScrolled, showScrollTop }, `스크롤 ${Math.round(y)}px`);
    }
    ticking = false;
  };

  store.subscribe((state, prev) => {
    if (state.navScrolled !== prev.navScrolled) header.classList.toggle('is-scrolled', state.navScrolled);
    if (state.showScrollTop !== prev.showScrollTop) scrollTopButton.classList.toggle('is-visible', state.showScrollTop);
  });

  // scroll 이벤트는 1초에 수십 번 온다 → 화면 그리기 1번에 1번만 계산 (requestAnimationFrame)
  window.addEventListener(
    'scroll',
    () => {
      if (!ticking) {
        ticking = true;
        window.requestAnimationFrame(updateScrollState);
      }
    },
    { passive: true },
  );

  scrollTopButton.addEventListener('click', () => {
    window.scrollTo({ top: 0, behavior: 'smooth' });
  });

  updateScrollState(); // 새로고침했을 때 이미 중간이면 바로 반영
};
