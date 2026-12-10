// form.js — 문의 폼 유효성 검사
// 이벤트(submit, input) → 상태(form.status, form.errors) → 화면(입력칸 아래 에러 문구, 결과 문구)
// 이 파일은 기능을 "정의"만 한다. 실제로 켜는 곳은 app.js (앱 시작점)
const initForm = () => {
  const form = document.querySelector('#contact-form');
  const submitButton = form.querySelector('[type="submit"]');
  const resultText = document.querySelector('#form-result');
  const FIELDS = ['name', 'email', 'message'];

  // 폼의 현재 값 → { name, email, message }
  const getValues = () => Object.fromEntries(new FormData(form));

  const RESULT_TEXT = {
    sending: '보내는 중...',
    success: CONFIG.FORMSPREE_ID
      ? '메시지가 전송되었습니다. 고맙습니다!'
      : '메시지가 접수되었습니다. 고맙습니다! (데모: 실제 이메일은 보내지 않습니다)',
    fail: '전송에 실패했습니다. 잠시 뒤 다시 시도해 주세요.',
  };

  // render: 에러가 있는 칸만 빨간 테두리 + 바로 아래 문구
  const renderForm = ({ form: { status, errors } }) => {
    FIELDS.forEach((field) => {
      const input = form.querySelector(`#${field}`);
      const errorText = form.querySelector(`#${field}-error`);
      const message = errors[field] ?? '';
      errorText.textContent = message;
      input.setAttribute('aria-invalid', String(Boolean(message)));
    });
    submitButton.disabled = status === 'sending';
    resultText.textContent = RESULT_TEXT[status] ?? '';
    resultText.classList.remove('is-success', 'is-error'); // 이전 색을 지우고
    if (status === 'success') resultText.classList.add('is-success'); // 지금 상태 색만 붙인다
    if (status === 'fail') resultText.classList.add('is-error');
  };

  store.subscribe((state, prev) => {
    if (state.form !== prev.form) renderForm(state);
  });

  // 실제 전송: Formspree ID가 있으면 보내고, 없으면 0.6초 기다리는 흉내만 낸다
  const sendMessage = async (values) => {
    if (!CONFIG.FORMSPREE_ID) {
      await new Promise((resolve) => window.setTimeout(resolve, 600));
      return;
    }
    const response = await fetch(`https://formspree.io/f/${CONFIG.FORMSPREE_ID}`, {
      method: 'POST',
      headers: { Accept: 'application/json', 'Content-Type': 'application/json' },
      body: JSON.stringify(values),
    });
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
  };

  form.addEventListener('submit', async (event) => {
    event.preventDefault(); // 페이지 새로고침(기본 동작) 막기
    const values = getValues();
    const errors = validateContact(values, CONFIG.MESSAGE_MIN_LENGTH);
    const invalidFields = Object.keys(errors);

    if (invalidFields.length > 0) {
      store.setState({ form: { status: 'invalid', errors } }, `제출 실패: ${invalidFields.join(', ')}`);
      form.querySelector(`#${invalidFields[0]}`).focus(); // 첫 번째 잘못된 칸으로 이동
      return;
    }

    store.setState({ form: { status: 'sending', errors: {} } }, '제출: 전송 시작');
    try {
      await sendMessage(values);
      form.reset();
      store.setState({ form: { status: 'success', errors: {} } }, '제출 성공');
    } catch {
      store.setState({ form: { status: 'fail', errors: {} } }, '제출: 전송 실패');
    }
  });

  // 한 번 틀린 뒤에는 입력할 때마다 다시 검사 → 고치면 에러 문구가 바로 사라진다
  form.addEventListener('input', () => {
    const { status } = store.getState().form;
    if (status === 'invalid') {
      const errors = validateContact(getValues(), CONFIG.MESSAGE_MIN_LENGTH);
      store.setState({ form: { status: Object.keys(errors).length ? 'invalid' : 'idle', errors } }, '입력 중 다시 검사');
    } else if (status === 'success' || status === 'fail') {
      store.setState({ form: { status: 'idle', errors: {} } }, '새로 입력 시작');
    }
  });
};
