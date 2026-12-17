const password = document.getElementById('password');
const toggle = document.getElementById('toggle');
const meterFill = document.getElementById('meterFill');
const strength = document.getElementById('strength');
const scoreText = document.getElementById('score');
const feedback = document.getElementById('feedback');
const rules = {
  length: value => value.length >= 12,
  lower: value => /[a-z]/.test(value),
  upper: value => /[A-Z]/.test(value),
  number: value => /[0-9]/.test(value),
  special: value => /[^A-Za-z0-9]/.test(value)
};
toggle.addEventListener('click', () => {
  const hidden = password.type === 'password';
  password.type = hidden ? 'text' : 'password';
  toggle.textContent = hidden ? 'Hide' : 'Show';
  toggle.setAttribute('aria-label', hidden ? 'Hide password' : 'Show password');
});
password.addEventListener('input', () => {
  const value = password.value;
  const passed = Object.entries(rules).filter(([key, test]) => {
    const ok = test(value);
    document.getElementById(key).classList.toggle('pass', ok);
    return ok;
  }).length;
  scoreText.textContent = `${passed} / 5`;
  meterFill.style.width = `${passed * 20}%`;
  const colors = ['#e05252','#e05252','#e5a33b','#e5a33b','#24a477','#16835c'];
  meterFill.style.background = colors[passed];
  const labels = ['Very weak','Weak','Fair','Good','Strong','Very strong'];
  strength.textContent = value.length ? labels[passed] : 'Not checked';
  const advice = {
    0:'Add more characters and mix different character types.',
    1:'Try a longer password and include uppercase, lowercase, numbers and symbols.',
    2:'Good start. Add more variety and make the password longer.',
    3:'Nearly there. Aim for all five checklist items.',
    4:'Strong password pattern. Make sure it is unique to this account.',
    5:'Great! This password meets all five basic checks. Keep it private.'
  };
  feedback.textContent = value.length ? advice[passed] : 'Start typing to see your password strength.';
});