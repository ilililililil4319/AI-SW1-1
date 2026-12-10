// projects.js — Projects 섹션
// 이벤트(페이지 열림, 다시 시도, 필터, 더 보기) → 상태(projects, filter, visibleCount) → 화면(카드, 안내 문구)
// 이 파일은 기능을 "정의"만 한다. 실제로 켜는 곳은 app.js (앱 시작점)
const initProjects = () => {
  const statusBox = document.querySelector('#projects-status');
  const grid = document.querySelector('#projects-grid');
  const filterBox = document.querySelector('#project-filter');
  const moreBox = document.querySelector('#projects-more');

  // 저장소 1개(객체) → 카드 HTML 1개(문자열). 구조분해 할당 + 템플릿 리터럴
  const toCard = ({ name, description, html_url, language, stargazers_count, updated_at }) => `
    <article class="project-card">
      <h3 class="project-card__title">
        <a href="${escapeHtml(html_url)}" target="_blank" rel="noopener noreferrer">${escapeHtml(name)}</a>
      </h3>
      <p class="project-card__desc">${escapeHtml(description ?? '설명이 아직 없습니다.')}</p>
      <ul class="project-card__meta">
        <li class="project-card__lang">${escapeHtml(language ?? '기타')}</li>
        <li aria-label="스타 ${stargazers_count}개">★ ${stargazers_count}</li>
        <li>${formatDate(updated_at)} 업데이트</li>
      </ul>
    </article>`;

  // 상태별 안내 상자
  const loadingView = () => `
    <div class="state state--loading">
      <div class="spinner" aria-hidden="true"></div>
      <p class="state__title">로딩 중...</p>
    </div>`;

  const errorView = (message) => `
    <div class="state state--error">
      <p class="state__title">프로젝트를 불러올 수 없습니다</p>
      <p class="state__detail">${escapeHtml(message)}</p>
      <button class="btn btn--outline btn--small" type="button" data-action="retry">다시 시도</button>
    </div>`;

  const emptyView = () => `
    <div class="state state--empty">
      <p class="state__title">표시할 프로젝트가 없습니다</p>
    </div>`;

  const filterButton = (language, selected) => `
    <button class="filter__btn${language === selected ? ' is-active' : ''}" type="button"
      data-lang="${escapeHtml(language)}" aria-pressed="${language === selected}">${escapeHtml(language)}</button>`;

  // render: 상태 하나를 보고 네 곳(상태 상자, 필터, 카드, 더 보기)을 다시 그린다
  const renderProjects = ({ projects, filter, visibleCount }) => {
    const { status, items, error } = projects;
    const filtered = filterRepos(items, filter);
    const shown = filtered.slice(0, visibleCount);

    grid.setAttribute('aria-busy', String(status === 'loading'));

    if (status === 'loading') statusBox.innerHTML = loadingView();
    else if (status === 'error') statusBox.innerHTML = errorView(error);
    else if (status === 'success' && filtered.length === 0) statusBox.innerHTML = emptyView();
    else statusBox.innerHTML = '';

    filterBox.innerHTML =
      status === 'success' && items.length > 0
        ? getLanguages(items).map((language) => filterButton(language, filter)).join('')
        : '';

    grid.innerHTML = status === 'success' ? shown.map(toCard).join('') : '';

    moreBox.innerHTML =
      status === 'success' && filtered.length > shown.length
        ? `<button class="btn btn--outline" type="button" data-action="more">더 보기 (${shown.length} / ${filtered.length})</button>`
        : '';
  };

  store.subscribe((state, prev) => {
    if (state.projects !== prev.projects || state.filter !== prev.filter || state.visibleCount !== prev.visibleCount) {
      renderProjects(state);
    }
  });

  // 비동기: 로딩 → (성공 | 실패) 상태로 바꾸기만 하면 화면은 render가 알아서 바꾼다
  const loadProjects = async ({ useCache = true } = {}) => {
    store.setState({ projects: { status: 'loading', items: [], error: '' } }, useCache ? 'API 호출 시작' : '다시 시도 클릭');
    try {
      const repos = await fetchRepos({ useCache });
      const items = repos.filter((repo) => isShownRepo(repo, CONFIG.SHOW_REPO_PATTERN)); // 포크 제외 + 올인원 과정만
      store.setState(
        { projects: { status: 'success', items, error: '' }, filter: ALL, visibleCount: CONFIG.PAGE_SIZE },
        `API 성공 ${items.length}개`,
      );
    } catch (error) {
      store.setState({ projects: { status: 'error', items: [], error: error.message } }, 'API 실패');
    }
  };

  // 이벤트 위임: 버튼이 다시 그려져도 바깥 상자에 한 번만 연결하면 된다
  statusBox.addEventListener('click', ({ target }) => {
    if (target.closest('[data-action="retry"]')) loadProjects({ useCache: false });
  });

  filterBox.addEventListener('click', ({ target }) => {
    const button = target.closest('[data-lang]');
    if (button) store.setState({ filter: button.dataset.lang, visibleCount: CONFIG.PAGE_SIZE }, `필터 ${button.dataset.lang}`);
  });

  moreBox.addEventListener('click', ({ target }) => {
    if (target.closest('[data-action="more"]')) {
      store.setState({ visibleCount: store.getState().visibleCount + CONFIG.PAGE_SIZE }, '더 보기');
    }
  });

  loadProjects();
};
