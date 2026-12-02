import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from page import page

OK = '<span class="ok">✓ разрешение MPSV</span>'

page('vacancy.html', 'Работник склада, Kladno', f"""
<div class="inner">
  <div class="crumbs"><a href="index.html">Главная</a> / <a href="vacancies.html">Вакансии</a> / Работник склада</div>
  <div class="cols">
    <div class="wide">
      <div class="box">
        <div class="meta" style="display:flex;gap:8px;margin-bottom:12px"><span class="tag urgent">СРОЧНО</span></div>
        <h1 class="h1">Работник склада</h1>
        <div class="agency" style="margin-bottom:16px"><a href="agency-profile.html">[Агентство B] s.r.o.</a> {OK}</div>
        <div class="pay" style="margin-bottom:18px"><b>32 000 Kč</b> <span>нетто / мес · 175 Kč/ч брутто</span></div>
        <div class="facts" style="margin-bottom:20px"><span>Kladno</span><span>Проживание 4 000 Kč</span><span>Без знания чешского</span><span>3 смены</span><span>DPP</span></div>
        <a class="btn" href="#" data-apply="Работник склада · Kladno">Откликнуться</a>
      </div>
      <div class="box">
        <h2>Что делать</h2>
        <ul class="list"><li>Комплектация заказов по сканеру</li><li>Приём и отгрузка товара</li><li>Работа с ручной тележкой; погрузчик — по желанию, с удостоверением VZV</li></ul>
      </div>
      <div class="box">
        <h2>Требования</h2>
        <ul class="list"><li>Документы для работы в ЧР: временная защита, zaměstnanecká karta или гражданство ЕС</li><li>Опыт не обязателен — обучение на месте</li><li>Возраст 18+</li></ul>
      </div>
      <div class="box">
        <h2>Мы предлагаем</h2>
        <ul class="list"><li>Проживание рядом с работой, 2–3 человека в комнате</li><li>Развозка на смену</li><li>Аванс (záloha) после первой недели</li><li>Помощь с документами</li></ul>
      </div>
    </div>
    <div class="narrow">
      <div class="box">
        <h2>Условия</h2>
        <dl class="dl">
          <dt>Зарплата нетто</dt><dd>32 000 Kč / мес</dd>
          <dt>Ставка брутто</dt><dd>175 Kč / ч</dd>
          <dt>Проживание</dt><dd>4 000 Kč / мес</dd>
          <dt>График</dt><dd>3 смены, 8 ч</dd>
          <dt>Договор</dt><dd>DPP</dd>
          <dt>Чешский язык</dt><dd>не нужен</dd>
          <dt>Начало</dt><dd>сразу</dd>
        </dl>
      </div>
      <div class="box">
        <h2>Агентство</h2>
        <div class="verify"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>Разрешение MPSV действует · проверено сегодня</div>
        <p class="note" style="margin:12px 0">[Агентство B] s.r.o. · IČO [НОМЕР] · č. j. разрешения [НОМЕР]</p>
        <a class="btn ghost sm full" href="agency-profile.html">Все вакансии агентства</a>
      </div>
      <div class="box">
        <h2>Не нашли подходящее?</h2>
        <p class="note" style="margin:0 0 12px">Подпишитесь — новые вакансии в Kladno придут в Telegram, WhatsApp или на e-mail.</p>
        <a class="btn dark sm full" href="login.html">Подписаться</a>
      </div>
    </div>
  </div>
</div>
""", modal=True)

page('login.html', 'Вход и регистрация', """
<div class="inner" style="max-width:520px;margin:0 auto">
  <h1 class="h1" style="text-align:center">Вход для соискателей</h1>
  <p class="lead" style="text-align:center;margin-left:auto;margin-right:auto">Кабинет нужен, чтобы видеть свои отклики и получать новые вакансии. Искать можно и без регистрации.</p>
  <div class="tabs" style="justify-content:center"><a href="#" data-tab="in">Вход</a><a href="#" data-tab="up">Регистрация</a></div>
  <section class="box" data-pane="in">
    <form class="form" data-demo data-go="candidate.html">
      <label class="span">Телефон или e-mail<input type="text" required></label>
      <p class="note span" style="margin:0">Отправим одноразовый код — пароль не нужен.</p>
      <button class="btn span" type="submit">Получить код</button>
    </form>
  </section>
  <section class="box" data-pane="up" hidden>
    <form class="form" data-demo data-go="candidate.html">
      <label class="span">Имя и фамилия<input type="text" required></label>
      <label>Телефон<input type="tel" required></label>
      <label>E-mail<input type="email"></label>
      <label class="span">Документы для работы в ЧР<select><option>Временная защита</option><option>Zaměstnanecká karta</option><option>Гражданин ЕС</option><option>Другое</option></select></label>
      <div class="span lab">Куда присылать новые вакансии
        <div style="display:flex;flex-wrap:wrap;gap:8px;margin-top:4px"><button type="button" class="toggle-chip on">Telegram</button><button type="button" class="toggle-chip">WhatsApp</button><button type="button" class="toggle-chip on">E-mail</button></div>
      </div>
      <label class="check span"><input type="checkbox" required>Согласен(на) с <a href="terms.html">условиями использования</a> и <a href="privacy.html">обработкой персональных данных</a>.</label>
      <label class="check span"><input type="checkbox">Разрешаю проверенным агентствам видеть мою анкету в базе кандидатов (можно отключить в любой момент).</label>
      <button class="btn span" type="submit">Создать кабинет</button>
    </form>
  </section>
  <p class="note" style="text-align:center;margin-top:16px">Вы агентство? <a href="agency-register.html">Регистрация агентства</a></p>
</div>
""")

page('candidate.html', 'Мой кабинет', """
<div class="inner">
  <h1 class="h1">Добрый день, Петро</h1>
  <p class="lead">Здесь ваши отклики и подписки на новые вакансии.</p>
  <div class="tabs"><a href="#" data-tab="replies">Мои отклики</a><a href="#" data-tab="subs">Уведомления</a><a href="#" data-tab="profile">Анкета</a></div>

  <section class="box" data-pane="replies">
    <div class="row-item"><div><b><a href="vacancy.html">Работник склада · Kladno</a></b><div class="note">[Агентство B] s.r.o. · отклик 01.12.2026</div></div><span class="status ok">Агентство связалось</span></div>
    <div class="row-item"><div><b><a href="vacancy.html">Оператор производства · Mladá Boleslav</a></b><div class="note">[Агентство A] s.r.o. · отклик 30.11.2026</div></div><span class="status seen">Просмотрен</span></div>
    <div class="row-item"><div><b><a href="vacancy.html">Водитель погрузчика · Kladno</a></b><div class="note">[Агентство D] s.r.o. · отклик 29.11.2026</div></div><span class="status new">Отправлен</span></div>
  </section>

  <section class="box" data-pane="subs" hidden>
    <h2>Подписки на новые вакансии</h2>
    <div class="row-item"><div><b>Středočeský kraj · Работник склада</b><div class="note">от 30 000 Kč нетто · с проживанием</div></div><div style="display:flex;gap:6px;flex-wrap:wrap"><span class="status ok">Telegram</span><span class="status ok">E-mail</span></div></div>
    <div class="row-item"><div><b>Praha · Любая должность</b><div class="note">без знания чешского</div></div><div style="display:flex;gap:6px"><span class="status ok">WhatsApp</span></div></div>
    <form class="form" data-demo style="margin-top:18px">
      <label>Регион<select><option>Plzeňský kraj</option><option>Praha</option><option>Jihomoravský kraj</option></select></label>
      <label>Должность<select><option>Любая</option><option>Работник склада</option><option>Сварщик</option></select></label>
      <button class="btn span" type="submit">Добавить подписку</button>
    </form>
    <div class="done note">Подписка добавлена (демо).</div>
  </section>

  <section class="box" data-pane="profile" hidden>
    <form class="form" data-demo>
      <label>Имя и фамилия<input type="text" value="Петро П."></label>
      <label>Телефон<input type="tel" value="+420 [номер]"></label>
      <label>Документы<select><option>Временная защита</option><option>Zaměstnanecká karta</option></select></label>
      <label>Где сейчас<input type="text" value="Praha"></label>
      <label>Опыт<input type="text" value="Склад, 2 года"></label>
      <label>Готов выйти<select><option>С понедельника</option><option>Сразу</option><option>Через 2 недели</option></select></label>
      <label class="check span"><input type="checkbox" checked>Показывать анкету проверенным агентствам в базе кандидатов</label>
      <button class="btn span" type="submit">Сохранить</button>
    </form>
    <div class="done note">Сохранено (демо).</div>
    <p class="note" style="margin-top:14px"><a href="#">Скачать мои данные</a> · <a href="#">Удалить аккаунт</a></p>
  </section>
</div>
""")
print('candidate pages ok')
