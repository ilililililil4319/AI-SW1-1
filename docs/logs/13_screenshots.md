# 화면 자동 캡처

- 실행 시각: 2026-12-10 16:16:49 KST
- 스크립트: `scripts/13_screenshots.sh`

```text
$ /home/nt/codyssey/AI-SW1-1/.venv/bin/python tests/e2e.py screenshots
브라우저: Chromium 159.0.8154.6, 주소: http://127.0.0.1:56943/

[진짜 GitHub API로 한 번 불러오기 (실패하면 가짜 응답으로 대신)]
✅ Projects 데이터: 진짜 GitHub API  (카드 9개)

[자동 캡처 → docs/screenshots/auto/]
✅ docs/screenshots/auto/desktop.png  (527 KB)
✅ docs/screenshots/auto/desktop-dark.png  (515 KB)
✅ docs/screenshots/auto/tablet.png  (463 KB)
✅ docs/screenshots/auto/mobile.png  (357 KB)
✅ docs/screenshots/auto/mobile-dark.png  (363 KB)
✅ docs/screenshots/auto/mobile-menu.png  (63 KB)
✅ docs/screenshots/auto/state-loading.png  (28 KB)
✅ docs/screenshots/auto/state-error.png  (39 KB)
✅ docs/screenshots/auto/state-empty.png  (28 KB)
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
