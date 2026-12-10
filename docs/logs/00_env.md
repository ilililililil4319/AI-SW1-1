# 실행 환경

- 실행 시각: 2026-12-10 16:15:49 KST
- 스크립트: `scripts/00_env.sh`


## 운영체제

```text
$ grep PRETTY_NAME /etc/os-release
PRETTY_NAME="Ubuntu 26.04.1 LTS"
```

```text
$ uname -srm
Linux 6.18.58.1-microsoft-standard-WSL2 x86_64
```


## 도구 버전

```text
$ git --version
git version 2.53.0
```

```text
$ python3 --version
Python 3.14.4
```

```text
$ curl --version | head -1
curl 8.18.0 (x86_64-pc-linux-gnu) libcurl/8.18.0 OpenSSL/3.5.5 zlib/1.3.1 brotli/1.2.0 zstd/1.5.7 libidn2/2.3.8 libpsl/0.21.2 libssh2/1.11.1 nghttp2/1.68.0 librtmp/2.3 mit-krb5/1.22.1 OpenLDAP/2.6.10
```

```text
$ /home/nt/codyssey/AI-SW1-1/.venv/bin/python -m playwright --version
Version 1.65.3
```


## 저장소

```text
$ git remote -v
origin	git@github.com:ilililililil4319/AI-SW1-1.git (fetch)
origin	git@github.com:ilililililil4319/AI-SW1-1.git (push)
```

```text
$ git branch --show-current
main
```

```text
$ git log --oneline | wc -l
28
```

- ✅ git 설치
- ✅ python3 설치
- ✅ curl 설치
- ✅ GitHub 저장소 연결 (origin)

## 결과

- 확인 통과: 4개, 실패: 0개
