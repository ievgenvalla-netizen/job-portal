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
    var cell = open.closest('td');
    cell.innerHTML = '<span class="phone-ok">+420 [номер]</span>';
  }
});

document.addEventListener('submit', function (e) {
  var f = e.target.closest('#apply form');
  if (!f) return;
  e.preventDefault();
  f.style.display = 'none';
  f.parentNode.querySelector('.done').style.display = 'block';
});
