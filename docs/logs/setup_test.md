# 테스트 도구 설치 (playwright 1.65.3)

- 실행 시각: 2026-12-10 16:13:49 KST
- 스크립트: `scripts/setup_test.sh`


## 1. 파이썬 가상환경 .venv

```text
$ /home/nt/codyssey/AI-SW1-1/.venv/bin/python --version
Python 3.14.4
```


## 2. playwright 설치 (버전 고정)

```text
$ /home/nt/codyssey/AI-SW1-1/.venv/bin/python -m pip install --quiet playwright==1.65.3

```

```text
$ /home/nt/codyssey/AI-SW1-1/.venv/bin/python -m playwright --version
Version 1.65.3
```


## 3. 테스트용 Chromium 받기

```text
$ /home/nt/codyssey/AI-SW1-1/.venv/bin/python -m playwright install chromium

```


## 4. 브라우저가 실제로 열리는지

```text
$ /home/nt/codyssey/AI-SW1-1/.venv/bin/python -c 'from playwright.sync_api import sync_playwright as s; p=s().start(); b=p.chromium.launch(); print('Chromium', b.version, '열기 성공'); b.close(); p.stop()'
Chromium 159.0.8154.6 열기 성공
```

- ✅ playwright 설치됨

## 결과

- 확인 통과: 1개, 실패: 0개
