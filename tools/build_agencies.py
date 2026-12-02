import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from page import page

AG = [
    ('A', 'Středočeský kraj, Praha', 'Производство, склад', 14),
    ('B', 'Středočeský kraj', 'Склад, логистика', 9),
    ('C', 'Plzeňský kraj', 'Металлообработка, сварка', 6),
    ('D', 'Jihomoravský kraj', 'Склад, пищевое производство', 11),
    ('E', 'Moravskoslezský kraj', 'Автомобильное производство', 7),
    ('F', 'Praha', 'Уборка, гостиницы', 5),
]
cards = ''.join(f"""
    <article class="agcard">
      <div style="display:flex;gap:14px;align-items:center"><span class="logo-sq">{a}</span><div><b style="font-size:17px">[Агентство {a}] s.r.o.</b><div class="note">IČO [НОМЕР]</div></div></div>
      <div class="verify" style="padding:10px 12px;font-size:14px">✓ Разрешение MPSV действует</div>
      <div class="note"><span class="stars">★★★★★</span> [рейтинг] · [N] отзывов</div>
      <div class="note">Регионы: {r}<br>Сферы: {s}</div>
      <a class="btn ghost sm" href="agency-profile.html">{n} вакансий →</a>
    </article>""" for a, r, s, n in AG)

page('agencies.html', 'Проверенные агентства', f"""
<div class="inner">
  <h1 class="h1">Проверенные агентства</h1>
  <p class="lead">Все агентства на сайте имеют действующее разрешение MPSV на посредничество в трудоустройстве. Мы сверяем его с государственным реестром каждый день.</p>
  <div class="grid">{cards}
  </div>
</div>
""")

page('agency-profile.html', '[Агентство A] s.r.o.', """
<div class="inner">
  <div class="crumbs"><a href="index.html">Главная</a> / <a href="agencies.html">Агентства</a> / [Агентство A] s.r.o.</div>
  <div class="box" style="display:flex;flex-wrap:wrap;gap:20px;align-items:center;margin-bottom:16px">
    <span class="logo-sq" style="width:84px;height:84px;font-size:30px;border-radius:22px;background:#F4F3EF;display:flex;align-items:center;justify-content:center;font-family:Unbounded">A</span>
    <div style="flex:1 1 300px">
      <h1 class="h1" style="margin-bottom:6px">[Агентство A] s.r.o.</h1>
      <div class="note">IČO [НОМЕР] · č. j. разрешения MPSV [НОМЕР] · на сайте с 2026</div>
    </div>
    <div class="verify">✓ Разрешение MPSV действует · проверено сегодня</div>
  </div>
  <div class="cols">
    <div class="wide">
      <div class="box">
        <h2>О нас</h2>
        <p style="margin:0;line-height:1.6;color:#3A3A34">[Описание агентства: с какими предприятиями работает, в каких регионах, какие условия даёт работникам. Текст заполняет само агентство.]</p>
      </div>
      <div class="box">
        <h2>Вакансии агентства</h2>
        <div class="row-item"><div><b><a href="vacancy.html">Оператор производства</a></b><div class="note">Mladá Boleslav · 38 000 Kč нетто</div></div><a class="btn sm" href="#" data-apply="Оператор производства · Mladá Boleslav">Откликнуться</a></div>
        <div class="row-item"><div><b><a href="vacancy.html">Упаковщик</a></b><div class="note">Kolín · 29 000 Kč нетто</div></div><a class="btn sm" href="#" data-apply="Упаковщик · Kolín">Откликнуться</a></div>
        <div class="row-item"><div><b><a href="vacancy.html">Работник склада</a></b><div class="note">Praha-východ · 31 000 Kč нетто</div></div><a class="btn sm" href="#" data-apply="Работник склада · Praha-východ">Откликнуться</a></div>
      </div>
      <div class="box">
        <h2>Проживание</h2>
        <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(160px,1fr));gap:10px">
          <div class="ph" style="aspect-ratio:4/3;display:flex;align-items:center;justify-content:center">[Фото общежития]</div>
          <div class="ph" style="aspect-ratio:4/3;display:flex;align-items:center;justify-content:center">[Фото комнаты]</div>
          <div class="ph" style="aspect-ratio:4/3;display:flex;align-items:center;justify-content:center">[Фото кухни]</div>
        </div>
      </div>
      <div class="box">
        <h2>Отзывы <span class="sample">пример оформления</span></h2>
        <div class="review"><div class="who2"><b style="color:#161814">[Имя], оператор производства</b><span class="stars">★★★★★</span></div><p>[Текст отзыва работника: условия, проживание, выплаты, отношение координатора.]</p></div>
        <div class="review"><div class="who2"><b style="color:#161814">[Имя], работник склада</b><span class="stars">★★★★☆</span></div><p>[Текст отзыва работника.]</p></div>
        <div class="review"><div class="who2"><b style="color:#161814">[Имя], упаковщик</b><span class="stars">★★★★★</span></div><p>[Текст отзыва работника.]</p></div>
        <p class="note" style="margin:6px 0 0">Отзывы проверяются: оставить их могут только работники, которые устроились через сайт.</p>
      </div>
    </div>
    <div class="narrow">
      <div class="box">
        <h2>Коротко</h2>
        <dl class="dl"><dt>Регионы</dt><dd>Středočeský, Praha</dd><dt>Сферы</dt><dd>Производство, склад</dd><dt>Языки</dt><dd>UA · RU · CZ</dd><dt>Активных вакансий</dt><dd>14</dd></dl>
      </div>
      <div class="box">
        <h2>Отзывы работников</h2>
        <div class="rating"><b>4,6</b><div><div class="stars" aria-label="4,6 из 5">★★★★★</div><div class="note">[N] отзывов · <span class="sample">пример</span></div></div></div>
        <p class="note" style="margin:10px 0 0">Оставить отзыв может только тот, кто откликался через сайт и работал через это агентство.</p>
      </div>
    </div>
  </div>
</div>
""", modal=True)
print('agency pages ok')
