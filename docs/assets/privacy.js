"use strict";
(() => {
  const notice = document.querySelector('.cookie-notice');
  if (!notice) return;
  const script = document.querySelector('script[src$="assets/privacy.js"]');
  const path = new URL('../', script.src).pathname;
  const status = notice.querySelector('[role="status"]');
  const saved = () => document.cookie.split(';').some(c => c.trim() === 'forgeos_privacy=notice-v1');
  const write = (value, age) => {
    document.cookie = `forgeos_privacy=${value}; Max-Age=${age}; Path=${path}; SameSite=Lax${location.protocol === 'https:' ? '; Secure' : ''}`;
  };
  notice.hidden = saved();
  document.querySelectorAll('[data-cookie-settings]').forEach(button => button.addEventListener('click', () => {
    notice.hidden = false;
    status.textContent = saved() ? 'Your notice preference is saved. Tracking is off.' : 'No notice preference is saved. Tracking is off.';
    notice.querySelector('button').focus();
  }));
  notice.querySelector('[data-cookie-save]').addEventListener('click', () => {
    write('notice-v1', 15552000);
    if (saved()) notice.hidden = true;
    else status.textContent = 'Your browser did not save the preference. You can continue without saving.';
  });
  notice.querySelector('[data-cookie-skip]').addEventListener('click', () => { notice.hidden = true; });
  notice.querySelector('[data-cookie-forget]').addEventListener('click', () => {
    write('', 0);
    status.textContent = saved() ? 'Remove this preference through your browser cookie settings.' : 'Preference removed. No tracking has been enabled.';
  });
})();
