(function () {
  var CHEV = '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h10"/></svg>';
  var header = document.querySelector('[data-header]');
  if (header) {
    header.innerHTML =
      '<a class="logo" href="index.html">[НАЗВАНИЕ]<span>.</span></a>' +
      '<div class="top-right">' +
      '<div class="langdd"><button class="lang" type="button" aria-label="Язык" aria-haspopup="true"><span data-lang-code>UA</span><svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg></button>' +
      '<div class="langlist" role="menu">' +
      '<button type="button" data-set-lang="uk">Українська <small>UA</small></button>' +
      '<button type="button" data-set-lang="cs">Čeština <small>CZ</small></button>' +
      '<button type="button" data-set-lang="en">English <small>EN</small></button>' +
      '<button type="button" data-set-lang="ru">Русский <small>RU</small></button>' +
      '</div></div>' +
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
    sound.querySelector('span').textContent = T(v.muted ? 'Включить звук' : 'Выключить звук');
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
    open.closest('td').innerHTML = '<span class="phone-ok">' + T('+420 [номер]') + '</span>';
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


/* ---------- custom dropdowns in site style ---------- */
(function () {
  var CH = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#5B5D56" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg>';
  function build(select, labelText, host) {
    var dd = document.createElement('div'); dd.className = 'dd';
    var btn = document.createElement('button'); btn.type = 'button'; btn.className = 'dd-btn'; btn.setAttribute('aria-haspopup', 'listbox'); btn.setAttribute('aria-expanded', 'false');
    btn.innerHTML = '<span class="l">' + (labelText ? '<span class="k"></span>' : '') + '<span class="v"></span></span>' + CH;
    if (labelText) btn.querySelector('.k').textContent = labelText;
    var list = document.createElement('div'); list.className = 'dd-list'; list.setAttribute('role', 'listbox');
    [].forEach.call(select.options, function (o, i) {
      var b = document.createElement('button'); b.type = 'button'; b.className = 'dd-opt'; b.setAttribute('role', 'option');
      b.textContent = o.textContent; b.dataset.i = i; list.appendChild(b);
    });
    function sync() {
      btn.querySelector('.v').textContent = select.options[select.selectedIndex].textContent;
      [].forEach.call(list.children, function (b, i) { b.setAttribute('aria-selected', i === select.selectedIndex ? 'true' : 'false'); });
    }
    dd._sync = sync;
    host.parentNode.insertBefore(dd, host.nextSibling);
    dd.appendChild(select); dd.appendChild(btn); dd.appendChild(list);
    sync();
  }
  function closeAll(except) { document.querySelectorAll('.dd.open,.langdd.open').forEach(function (d) { if (d !== except) { d.classList.remove('open'); var b = d.querySelector('.dd-btn'); if (b) b.setAttribute('aria-expanded', 'false'); } }); }
  document.querySelectorAll('label.field').forEach(function (lab) {
    var sel = lab.querySelector('select'); if (!sel) return;
    var k = lab.querySelector('span'); build(sel, k ? k.textContent : '', lab); lab.remove();
  });
  document.querySelectorAll('.form select, .sheet select, .auth-card select').forEach(function (sel) {
    if (sel.closest('.dd')) return;
    var holder = document.createElement('span'); sel.parentNode.insertBefore(holder, sel); build(sel, '', holder); holder.remove();
  });
  document.addEventListener('click', function (e) {
    var b = e.target.closest('.dd-btn');
    if (b) { var d = b.parentNode, open = !d.classList.contains('open'); closeAll(d); d.classList.toggle('open', open); b.setAttribute('aria-expanded', open); if (open) { var cur = d.querySelector('[aria-selected="true"]'); if (cur) cur.focus(); } return; }
    var o = e.target.closest('.dd-opt');
    if (o) { var d2 = o.closest('.dd'), sel = d2.querySelector('select'); sel.selectedIndex = +o.dataset.i; sel.dispatchEvent(new Event('change', { bubbles: true })); d2._sync(); d2.classList.remove('open'); d2.querySelector('.dd-btn').focus(); return; }
    var lb = e.target.closest('.langdd .lang');
    if (lb) { var ld = lb.parentNode; var op = !ld.classList.contains('open'); closeAll(ld); ld.classList.toggle('open', op); return; }
    var sl = e.target.closest('[data-set-lang]');
    if (sl) { setLang(sl.getAttribute('data-set-lang')); closeAll(); return; }
    if (!e.target.closest('.dd,.langdd')) closeAll();
  });
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape') closeAll();
    var o = e.target.closest && e.target.closest('.dd-opt');
    if (o && (e.key === 'ArrowDown' || e.key === 'ArrowUp')) { e.preventDefault(); var n = e.key === 'ArrowDown' ? o.nextElementSibling : o.previousElementSibling; if (n) n.focus(); }
  });
})();

/* ---------- languages ---------- */
var LANGS = { uk: 'UA', cs: 'CZ', en: 'EN', ru: 'RU' };
var ORIG = new WeakMap(), ORIG_ATTR = new WeakMap();
function T(s) { var d = (window.I18N || {})[window.CUR_LANG]; if (!d) return s; var k = s.trim(); return d[k] ? s.replace(k, d[k]) : s; }
function setLang(lang) {
  if (!LANGS[lang]) lang = 'uk';
  window.CUR_LANG = lang;
  try { localStorage.setItem('lang', lang); } catch (e) {}
  document.documentElement.lang = lang;
  var code = document.querySelector('[data-lang-code]'); if (code) code.textContent = LANGS[lang];
  document.querySelectorAll('[data-set-lang]').forEach(function (b) { b.setAttribute('aria-current', b.getAttribute('data-set-lang') === lang ? 'true' : 'false'); });
  var w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT, { acceptNode: function (n) { var p = n.parentNode && n.parentNode.nodeName; return (p === 'SCRIPT' || p === 'STYLE') ? NodeFilter.FILTER_REJECT : NodeFilter.FILTER_ACCEPT; } });
  var n; while ((n = w.nextNode())) {
    if (!ORIG.has(n)) { if (!/[А-Яа-яЁёІіЇїЄє]/.test(n.nodeValue)) continue; ORIG.set(n, n.nodeValue); }
    var src = ORIG.get(n), key = src.replace(/\s+/g, ' ').trim(), d = window.I18N && window.I18N[lang];
    n.nodeValue = (lang === 'ru' || !d || !d[key]) ? src : src.replace(src.trim(), d[key]);
  }
  document.querySelectorAll('[placeholder],[aria-label],[alt],[data-apply]').forEach(function (el) {
    var o = ORIG_ATTR.get(el); if (!o) { o = {}; ['placeholder', 'aria-label', 'alt', 'data-apply'].forEach(function (a) { if (el.hasAttribute(a)) o[a] = el.getAttribute(a); }); ORIG_ATTR.set(el, o); }
    var d = window.I18N && window.I18N[lang];
    Object.keys(o).forEach(function (a) { el.setAttribute(a, (lang !== 'ru' && d && d[o[a].trim()]) || o[a]); });
  });
  if (!document.body.dataset.title) document.body.dataset.title = document.title;
  var t = document.body.dataset.title, parts = t.split(' — '); var d2 = window.I18N && window.I18N[lang];
  document.title = parts.map(function (p) { return (lang !== 'ru' && d2 && d2[p]) || p; }).join(' — ');
  var v = document.querySelector('.video-box video');
  if (v) { var want = 'assets/promo-' + (lang === 'ru' ? 'uk' : lang) + '.mp4'; if (v.getAttribute('src') !== want) { v.setAttribute('src', want); v.setAttribute('poster', 'assets/promo-poster-' + (lang === 'ru' ? 'uk' : lang) + '.jpg'); v.load(); v.play().catch(function () {}); } }
  document.querySelectorAll('.dd').forEach(function (dd) { if (dd._sync) dd._sync(); });
}
(function () { var l = 'uk'; try { l = localStorage.getItem('lang') || 'uk'; } catch (e) {} setLang(l); })();
