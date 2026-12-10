// reveal.js — 스크롤 애니메이션 (Intersection Observer)
// .reveal 요소가 화면에 20%(threshold 0.2) 들어오면 .is-visible을 붙여 서서히 나타나게 한다.
// 이 파일은 기능을 "정의"만 한다. 실제로 켜는 곳은 app.js (앱 시작점)
const initReveal = () => {
  const targets = document.querySelectorAll('.reveal');

  if ('IntersectionObserver' in window) {
    const observer = new IntersectionObserver(
      (entries) => {
        entries.forEach(({ isIntersecting, target }) => {
          if (!isIntersecting) return;
          target.classList.add('is-visible');
          observer.unobserve(target); // 한 번 나타나면 더 볼 필요 없음
        });
      },
      { threshold: CONFIG.REVEAL_THRESHOLD },
    );
    targets.forEach((target) => observer.observe(target));
  } else {
    // 아주 오래된 브라우저: 애니메이션 없이 바로 보이기
    targets.forEach((target) => target.classList.add('is-visible'));
  }
};
