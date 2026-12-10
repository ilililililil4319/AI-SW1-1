# 보너스 과제

- 실행 시각: 2026-12-10 16:16:21 KST
- 스크립트: `scripts/11_bonus.sh`

```text
$ /home/nt/codyssey/AI-SW1-1/.venv/bin/python tests/e2e.py bonus
브라우저: Chromium 159.0.8154.6, 주소: http://127.0.0.1:48357/

[보너스 1. 언어별 필터 (array.filter)]
✅ 필터 버튼 = 전체 + 응답에 있는 언어 (포크 언어 제외)  (전체 | HTML | Python | Shell)
✅ Python 클릭 → Python 카드만  (Python, Python)
✅ 누른 버튼 강조 (aria-pressed=true)
✅ 전체 클릭 → 다시 모든 카드

[보너스 2. 타이핑 효과]
✅ 처음엔 일부 글자만  ('')
✅ 시간이 지나면 문장 완성
✅ 화면 낭독기용 전체 문장(sr-only) 따로 있음  (업무자동화와 창업을 꿈꾸고 있어요)

[보너스 3. 폼 실제 전송 (Formspree) - 전송 코드 확인]
   현재 설정 FORMSPREE_ID = '' (비어 있음 → 사이트는 데모 모드)
✅ ID를 넣으면 formspree.io로 POST 전송  (https://formspree.io/f/test123)
✅ 보낸 내용(JSON)에 이름·이메일·메시지
✅ 응답 200 → '전송되었습니다'

[보너스 4. 시스템 다크 모드 감지 (prefers-color-scheme)]
✅ 저장값 없음 + 시스템 다크 → dark로 시작
✅ 시스템을 light로 바꾸면 따라감 (저장값 없을 때)
✅ 직접 고른 값(dark)이 있으면 시스템보다 우선

[결과] 13/13 통과
```


## 결과

- 확인 통과: 13개, 실패: 0개
