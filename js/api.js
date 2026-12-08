// api.js — GitHub API 호출 (fetch + async/await)
// 화면은 건드리지 않고 "데이터를 가져오거나, 이유를 담은 에러를 던지는" 일만 한다.

const API_URL = `https://api.github.com/users/${CONFIG.GITHUB_USER}/repos?sort=updated&per_page=100`;
const CACHE_KEY = `github-repos:${CONFIG.GITHUB_USER}`;
const TIMEOUT_MS = 10000;

// 에러에 "사람이 읽을 설명"을 담아 던진다 → projects.js가 그대로 화면에 보여 준다
class ApiError extends Error {
  constructor(message, status = 0) {
    super(message);
    this.name = 'ApiError';
    this.status = status;
  }
}

// 카드에 필요한 값만 남긴다 (구조분해 할당) → 저장 용량과 실수 줄이기
const pickRepo = ({ name, description, html_url, language, stargazers_count, updated_at, fork }) => ({
  name,
  description,
  html_url,
  language,
  stargazers_count,
  updated_at,
  fork,
});

// 캐시: 10분 안에 다시 열면 API를 부르지 않는다 (인증 없는 호출은 시간당 60회 제한)
const readCache = () => {
  try {
    const { savedAt, repos } = JSON.parse(localStorage.getItem(CACHE_KEY)) ?? {};
    const fresh = Date.now() - savedAt < CONFIG.CACHE_MINUTES * 60 * 1000;
    return fresh && Array.isArray(repos) ? repos : null;
  } catch {
    return null;
  }
};

const writeCache = (repos) => {
  try {
    localStorage.setItem(CACHE_KEY, JSON.stringify({ savedAt: Date.now(), repos }));
  } catch {
    // 저장 공간이 없으면 캐시 없이 계속
  }
};

// 403/429 응답 헤더의 X-RateLimit-Reset(초) → "오후 3:12" 같은 시각
const resetTimeText = (response) => {
  const reset = Number(response.headers.get('x-ratelimit-reset'));
  if (!reset) return '';
  const time = new Date(reset * 1000).toLocaleTimeString('ko-KR', { hour: '2-digit', minute: '2-digit' });
  return ` ${time} 이후에 다시 시도해 주세요.`;
};

const fetchRepos = async ({ useCache = true } = {}) => {
  if (useCache) {
    const cached = readCache();
    if (cached) return cached;
  }

  // 10초 안에 응답이 없으면 요청을 끊는다
  const controller = new AbortController();
  const timer = window.setTimeout(() => controller.abort(), TIMEOUT_MS);

  let response;
  try {
    response = await fetch(API_URL, {
      headers: { Accept: 'application/vnd.github+json' },
      signal: controller.signal,
    });
  } catch (error) {
    const reason = error.name === 'AbortError' ? '응답이 너무 늦습니다(10초 초과).' : '인터넷 연결을 확인해 주세요.';
    throw new ApiError(reason);
  } finally {
    window.clearTimeout(timer);
  }

  if (response.status === 403 || response.status === 429) {
    throw new ApiError(`GitHub API 요청 한도(시간당 60회)를 넘었습니다.${resetTimeText(response)}`, response.status);
  }
  if (response.status === 404) {
    throw new ApiError(`GitHub 사용자 "${CONFIG.GITHUB_USER}"를 찾을 수 없습니다.`, 404);
  }
  if (!response.ok) {
    throw new ApiError(`서버 응답 오류 (HTTP ${response.status})`, response.status);
  }

  const data = await response.json();
  if (!Array.isArray(data)) throw new ApiError('응답 형식이 예상과 다릅니다.');

  const repos = data.map(pickRepo);
  writeCache(repos);
  return repos;
};
