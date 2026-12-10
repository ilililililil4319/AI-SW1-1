// nav.js — 햄버거 메뉴 토글 + 부드러운 스크롤
// 이 파일은 기능을 "정의"만 한다. 실제로 켜는 곳은 app.js (앱 시작점)
const initNav = () => {
  const hamburger = document.querySelector('#hamburger');
  const navMenu = document.querySelector('#nav-menu');
  const anchorLinks = document.querySelectorAll('a[href^="#"]');

  // render: menuOpen 상태 → .active 클래스, 버튼 안내 문구
  const renderMenu = ({ menuOpen }) => {
    navMenu.classList.toggle('active', menuOpen);
    hamburger.setAttribute('aria-expanded', String(menuOpen));
    hamburger.setAttribute('aria-label', menuOpen ? '메뉴 닫기' : '메뉴 열기');
  };

  store.subscribe((state, prev) => {
    if (state.menuOpen !== prev.menuOpen) renderMenu(state);
  });

  // 햄버거 클릭 → 열림/닫힘 뒤집기
  hamburger.addEventListener('click', () => {
    store.setState({ menuOpen: !store.getState().menuOpen }, '햄버거 클릭');
  });

  // Esc 키로 닫기
  document.addEventListener('keydown', ({ key }) => {
    if (key === 'Escape' && store.getState().menuOpen) {
      store.setState({ menuOpen: false }, 'Esc 키');
      hamburger.focus();
    }
  });

  // 앵커(#about 등) 클릭 → 기본 이동을 막고 부드럽게 스크롤, 모바일 메뉴는 닫기
  anchorLinks.forEach((link) => {
    link.addEventListener('click', (event) => {
      const id = link.getAttribute('href');
      const target = id.length > 1 ? document.querySelector(id) : null;
      if (!target) return;
      event.preventDefault();
      target.scrollIntoView({ behavior: 'smooth', block: 'start' });
      history.pushState(null, '', id); // 주소창에 #about 남기기 (뒤로 가기 가능)
      if (store.getState().menuOpen) store.setState({ menuOpen: false }, '메뉴 링크 클릭');
    });
  });
};
