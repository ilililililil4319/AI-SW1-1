# 6. 폼 UX

- 실행 시각: 2026-12-10 16:16:06 KST
- 스크립트: `scripts/06_form.sh`


## 검사 규칙 (js/utils.js)

```text
$ grep -n -A9 '^const validateContact' js/utils.js
18:const validateContact = ({ name = '', email = '', message = '' }, minLength = 10) => {
19-  const errors = {};
20-  if (!name.trim()) errors.name = '이름을 입력해 주세요.';
21-  if (!email.trim()) errors.email = '이메일을 입력해 주세요.';
22-  else if (!isValidEmail(email)) errors.email = '이메일 형식이 올바르지 않습니다. 예) you@example.com';
23-  if (!message.trim()) errors.message = '메시지를 입력해 주세요.';
24-  else if (message.trim().length < minLength) errors.message = `메시지는 ${minLength}자 이상 적어 주세요.`;
25-  return errors;
26-};
27-
```


## 브라우저에서 입력, 제출하며 확인

```text
$ /home/nt/codyssey/AI-SW1-1/.venv/bin/python tests/e2e.py form
브라우저: Chromium 159.0.8154.6, 주소: http://127.0.0.1:41361/

[빈 칸으로 제출]
✅ name: 에러 문구 + 빨간 테두리  (이름을 입력해 주세요.)
✅ email: 에러 문구 + 빨간 테두리  (이메일을 입력해 주세요.)
✅ message: 에러 문구 + 빨간 테두리  (메시지를 입력해 주세요.)
✅ preventDefault → 페이지 이동/새로고침 없음
✅ 첫 번째 틀린 칸(이름)으로 커서 이동
✅ 에러 문구가 입력칸 바로 아래  (입력칸과 4px 차이)

[형식 검사]
✅ 이름을 채우면 이름 에러 사라짐
✅ hong@example → 이메일 형식 에러  (이메일 형식이 올바르지 않습니다. 예) you@example.com)
✅ 5글자 메시지 → 10자 이상 에러  (메시지는 10자 이상 적어 주세요.)

[입력하는 동안 다시 검사 (input 이벤트)]
✅ 이메일을 고치는 순간 이메일 에러 사라짐 (제출 전)
✅ 메시지를 고치면 메시지 에러도 사라짐

[올바르게 제출]
✅ 보내는 중... + 버튼 잠금 (두 번 클릭 방지)
✅ 성공 메시지 표시  (메시지가 접수되었습니다. 고맙습니다! (데모: 실제 이메일은 보내지 않습니다))
✅ 입력칸 비움 (form.reset)
✅ 페이지 이동 없음

[결과] 15/15 통과
```


## 결과

- 확인 통과: 15개, 실패: 0개
