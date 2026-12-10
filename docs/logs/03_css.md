# 3. CSS 스타일링 (레이아웃, 반응형)

- 실행 시각: 2026-12-10 16:15:51 KST
- 스크립트: `scripts/03_css.sh`


## CSS 변수와 다크 모드 변수

```text
$ grep -n -E '^:root|^\[data-theme="dark"\]|--color-bg:|--font-base|--space-md:' css/style.css
8::root {
10:  --color-bg: #f8fafc;
26:  --font-base: "Noto Sans KR", system-ui, -apple-system, sans-serif;
37:  --space-md: 1rem;
49:[data-theme="dark"] {
50:  --color-bg: #0f172a;
80:  font-family: var(--font-base);
```


## 레이아웃: 네비 Flexbox, Projects Grid

```text
$ grep -n -A4 -E '^\.nav \{|^\.projects__grid \{' css/style.css
237:.nav {
238-  display: flex;
239-  align-items: center;
240-  justify-content: space-between;
241-  height: 100%;
--
480:.projects__grid {
481-  display: grid;
482-  grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
483-  gap: var(--space-md);
484-}
```


## 반응형 브레이크포인트 (모바일 퍼스트 = min-width)

```text
$ grep -n @media css/style.css
748:@media (prefers-reduced-motion: reduce) {
767:@media (min-width: 768px) {
810:@media (min-width: 1024px) {
```


## 자동 검사 (파일)

```text
$ python3 tests/static_check.py css
✅ :root 변수 - 색  (12개)
✅ :root 변수 - 글꼴  (7개)
✅ :root 변수 - 간격  (5개)
✅ 다크 모드 변수 [data-theme="dark"]  (14개 덮어씀)
✅ 네비게이션 Flexbox (display:flex + space-between)
✅ Projects Grid auto-fit + minmax
✅ 모바일 퍼스트 (min-width 미디어 쿼리만 사용)  (min-width: 768px, min-width: 1024px)
✅ 브레이크포인트 768px (태블릿)
✅ 브레이크포인트 1024px (데스크톱)
✅ 모바일: 햄버거 보임, 768px 이상에서 숨김
✅ 모바일 메뉴는 .active일 때만 보임
✅ .btn:hover + transition
✅ .project-card:hover + transition
✅ .skill-card:hover + transition
✅ 카드 box-shadow
✅ 외부 CSS 라이브러리 없음 (Bootstrap, Tailwind)

[결과] 16/16 통과
```


## 실제 브라우저에서 화면 폭별 확인

```text
$ /home/nt/codyssey/AI-SW1-1/.venv/bin/python tests/e2e.py responsive
브라우저: Chromium 159.0.8154.6, 주소: http://127.0.0.1:38077/

[화면 폭별 레이아웃 (가짜 API 4개 저장소)]
✅  375px: 햄버거 보임, 메뉴 접힘, Skills 1열, Projects 1열, 가로 넘침 없음
✅  767px: 햄버거 보임, 메뉴 접힘, Skills 1열, Projects 2열, 가로 넘침 없음
✅  768px: 햄버거 숨김, 메뉴 가로, Skills 2열, Projects 2열, 가로 넘침 없음
✅ 1023px: 햄버거 숨김, 메뉴 가로, Skills 2열, Projects 3열, 가로 넘침 없음
✅ 1024px: 햄버거 숨김, 메뉴 가로, Skills 3열, Projects 3열, 가로 넘침 없음
✅ 1440px: 햄버거 숨김, 메뉴 가로, Skills 3열, Projects 3열, 가로 넘침 없음

[결과] 6/6 통과
```


## 결과

- 확인 통과: 22개, 실패: 0개
