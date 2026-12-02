(function () {
  var CHEV = '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h10"/></svg>';
  var header = document.querySelector('[data-header]');
  if (header) {
    header.innerHTML =
      '<a class="logo" href="index.html">[НАЗВАНИЕ]<span>.</span></a>' +
      '<div class="top-right">' +
      '<button class="lang" type="button" aria-label="Язык">RU</button>' +
      '<button class="burger" type="button" aria-label="Меню">' + CHEV + '</button>' +
      '<nav class="menu">' +
      '<div class="mgroup cand"><small>Ищу работу</small>' +
      '<a href="vacancies.html">Вакансии</a>' +
      '<a href="agencies.html">Проверенные агентства</a>' +
      '<a href="login.html">Войти / Регистрация</a>' +
      '<a href="candidate.html">Мой кабинет</a></div>' +
      '<div class="mgroup ag"><small>Для агентств</small>' +
      '<a href="agency-register.html">Зарегистрировать агентство</a>' +
      '<a href="agency.html">Кабинет агентства</a>' +
      '<a href="pricing.html">Тарифы и условия</a></div>' +
      '</nav></div>';
  }
  var footer = document.querySelector('[data-footer]');
  if (footer) {
    footer.innerHTML =
      '<span>© [НАЗВАНИЕ]</span>' +
      '<a href="vacancies.html">Вакансии</a>' +
      '<a href="agencies.html">Агентства</a>' +
      '<a href="terms.html">Условия использования</a>' +
      '<a href="privacy.html">Защита персональных данных</a>' +
      '<a href="contacts.html">Контакты</a>' +
      '<a class="ag" href="pricing.html">Для агентств по трудоустройству →</a>';
  }
})();

document.addEventListener('click', function (e) {
  var burger = e.target.closest('.burger');
  var menu = document.querySelector('.menu');
  if (burger && menu) { menu.classList.toggle('open'); return; }
  if (menu && !e.target.closest('.menu')) menu.classList.remove('open');

  var sound = e.target.closest('.sound');
  if (sound) {
    var v = document.querySelector('.video-box video');
    v.muted = !v.muted;
    if (!v.muted) { v.currentTime = 0; v.play(); }
    sound.querySelector('span').textContent = v.muted ? 'Включить звук' : 'Выключить звук';
    return;
  }

  var apply = e.target.closest('[data-apply]');
  if (apply) {
    e.preventDefault();
    var m = document.getElementById('apply');
    m.querySelector('[data-job]').textContent = apply.getAttribute('data-apply');
    m.querySelector('form').style.display = '';
    m.querySelector('.done').style.display = 'none';
    m.classList.add('open');
    return;
  }
  if (e.target.closest('.x') || e.target.classList.contains('modal')) {
    document.querySelectorAll('.modal').forEach(function (x) { x.classList.remove('open'); });
  }

  var open = e.target.closest('.open-btn');
  if (open) {
    open.closest('td').innerHTML = '<span class="phone-ok">+420 [номер]</span>';
    return;
  }

  // tabs: <a data-tab="id"> switches <section data-pane="id">
  var tab = e.target.closest('[data-tab]');
  if (tab) {
    e.preventDefault();
    showTab(tab.getAttribute('data-tab'));
    history.replaceState(null, '', '#' + tab.getAttribute('data-tab'));
    return;
  }

  // steps: [data-next] / [data-prev]
  var step = e.target.closest('[data-next],[data-prev]');
  if (step) {
    e.preventDefault();
    var wrap = step.closest('[data-steps]');
    var cur = +wrap.getAttribute('data-current') || 0;
    var form = wrap.querySelectorAll('[data-step]')[cur];
    if (step.hasAttribute('data-next') && form) {
      var bad = [].slice.call(form.querySelectorAll('[required]')).filter(function (i) { return !i.checkValidity(); });
      if (bad.length) { bad[0].reportValidity(); return; }
    }
    goStep(wrap, cur + (step.hasAttribute('data-next') ? 1 : -1));
    return;
  }

  var gt = e.target.closest('[data-goto]');
  if (gt) { e.preventDefault(); goStep(gt.closest('[data-steps]'), +gt.getAttribute('data-goto')); return; }

  var chip = e.target.closest('.toggle-chip');
  if (chip) { chip.classList.toggle('on'); }
});

function showTab(id) {
  var panes = document.querySelectorAll('[data-pane]');
  if (!panes.length) return;
  var found = false;
  panes.forEach(function (p) { var on = p.getAttribute('data-pane') === id; p.hidden = !on; if (on) found = true; });
  if (!found) { panes.forEach(function (p, i) { p.hidden = i !== 0; }); id = panes[0].getAttribute('data-pane'); }
  document.querySelectorAll('[data-tab]').forEach(function (t) { t.classList.toggle('on', t.getAttribute('data-tab') === id); });
}
function goStep(wrap, n) {
  var steps = wrap.querySelectorAll('[data-step]');
  n = Math.max(0, Math.min(steps.length - 1, n));
  steps.forEach(function (s, i) { s.hidden = i !== n; });
  wrap.setAttribute('data-current', n);
  wrap.querySelectorAll('.stepper li').forEach(function (li, i) { li.classList.toggle('on', i <= n); });
  window.scrollTo({ top: 0, behavior: 'smooth' });
}
document.addEventListener('DOMContentLoaded', function () {
  showTab(location.hash.slice(1));
  document.querySelectorAll('[data-steps]').forEach(function (w) { goStep(w, 0); });
});

document.addEventListener('submit', function (e) {
  var f = e.target;
  if (f.matches('[data-demo]')) {
    e.preventDefault();
    var done = f.parentNode.querySelector('.done');
    if (done) { f.style.display = 'none'; done.style.display = 'block'; }
    var go = f.getAttribute('data-go'); if (go) location.href = go;
  }
});
