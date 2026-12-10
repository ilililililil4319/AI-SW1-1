// typing.js — Hero 타이핑 효과 (보너스 2): 문장이 한 글자씩 나타난다
// 이 파일은 기능을 "정의"만 한다. 실제로 켜는 곳은 app.js (앱 시작점)
const initTyping = () => {
  const typingTarget = document.querySelector('#typing-text');
  const fullText = typingTarget.textContent.trim();
  const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // 글자 수만큼 setTimeout을 이어 부른다 (재귀)
  const typeNext = (index) => {
    typingTarget.textContent = fullText.slice(0, index);
    if (index < fullText.length) {
      window.setTimeout(() => typeNext(index + 1), CONFIG.TYPING_SPEED_MS);
    }
  };

  // 움직임 줄이기 설정이면 효과 없이 전체 문장을 그대로 둔다
  if (!reduceMotion) typeNext(0);
};
