# 화면 자동 캡처

- 실행 시각: 2026-12-10 17:17:39 KST
- 스크립트: `scripts/13_screenshots.sh`

```text
$ ~/codyssey/AI-SW1-1/.venv/bin/python tests/e2e.py screenshots
브라우저: Chromium 159.0.8154.6, 주소: http://127.0.0.1:55015/

[진짜 GitHub API로 한 번 불러오기 (실패하면 가짜 응답으로 대신)]
✅ Projects 데이터: 진짜 GitHub API  (카드 5개)

[자동 캡처 → docs/screenshots/auto/]
✅ docs/screenshots/auto/desktop.png  (503 KB)
✅ docs/screenshots/auto/desktop-dark.png  (490 KB)
✅ docs/screenshots/auto/tablet.png  (434 KB)
✅ docs/screenshots/auto/mobile.png  (317 KB)
✅ docs/screenshots/auto/mobile-dark.png  (321 KB)
✅ docs/screenshots/auto/mobile-menu.png  (63 KB)
✅ docs/screenshots/auto/state-loading.png  (30 KB)
✅ docs/screenshots/auto/state-error.png  (41 KB)
✅ docs/screenshots/auto/state-empty.png  (29 KB)
✅ docs/screenshots/auto/form-errors.png  (45 KB)

[결과] 11/11 통과
```

```text
$ ls -1 docs/screenshots/auto/
desktop-dark.png
desktop.png
form-errors.png
mobile-dark.png
mobile-menu.png
mobile.png
state-empty.png
state-error.png
state-loading.png
tablet.png
```


## 결과

- 확인 통과: 11개, 실패: 0개
