// store.js — 상태(state)를 한곳에 모아 두는 작은 저장소.
// 흐름: 사용자 이벤트 → setState(상태 변경) → 구독한 render 함수들이 화면 업데이트
// (React의 useState + 다시 그리기를 손으로 만든 것)

const createStore = (initialState) => {
  let state = initialState;
  const listeners = [];

  const getState = () => state;

  // patch: 바꿀 부분만 담은 객체, reason: 디버그용 설명 (예: '다크 모드 토글')
  const setState = (patch, reason = '') => {
    const prev = state;
    state = { ...prev, ...patch };
    if (DEBUG) {
      const changed = Object.keys(patch).map((key) => `${key}=${summarize(state[key])}`);
      console.log(`[state] ${reason} → ${changed.join(', ')}`);
    }
    listeners.forEach((listener) => listener(state, prev));
  };

  // 상태가 바뀔 때마다 부를 함수를 등록한다
  const subscribe = (listener) => {
    listeners.push(listener);
  };

  return { getState, setState, subscribe };
};

// 주소 끝에 ?debug=1 을 붙이면 상태 변화가 개발자 도구 Console에 찍힌다
const DEBUG = new URLSearchParams(window.location.search).has('debug');

// 로그를 짧게: 객체는 status만, 긴 배열은 개수만
const summarize = (value) => {
  if (Array.isArray(value)) return `[${value.length}개]`;
  if (value && typeof value === 'object') {
    const { status, items } = value;
    if (status) return `{status:${status}${items ? `, items:${items.length}` : ''}}`;
    return JSON.stringify(value);
  }
  return String(value);
};

// 앱 전체 상태 (처음 값)
const store = createStore({
  theme: 'light', // 'light' | 'dark'
  menuOpen: false, // 모바일 햄버거 메뉴 열림
  navScrolled: false, // 스크롤 60px 이상
  showScrollTop: false, // 스크롤 300px 이상
  projects: { status: 'idle', items: [], error: '' }, // idle | loading | success | error
  filter: ALL, // 선택한 언어
  visibleCount: CONFIG.PAGE_SIZE, // 보여 줄 카드 수
  form: { status: 'idle', errors: {} }, // idle | invalid | sending | success | fail
});
