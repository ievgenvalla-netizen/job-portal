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
<div class="inner" data-steps style="max-width:480px;margin:0 auto">
  <h1 class="h1" style="text-align:center">Вход или регистрация</h1>
  <p class="lead" style="text-align:center">Один способ для входа и для новой регистрации. Пароль не нужен. Искать вакансии можно и без кабинета.</p>

  <section class="box" data-step style="display:flex;flex-direction:column;gap:10px">
    <button class="auth-btn" type="button" data-goto="2"><span class="ai" style="background:#4285F4;font:800 16px Onest">G</span>Продолжить с Google</button>
    <button class="auth-btn" type="button" data-goto="1"><span class="ai" style="background:#25D366"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 20l1.3-3.9A8 8 0 1 1 8 19z"/></svg></span>Через WhatsApp</button>
    <button class="auth-btn" type="button" data-goto="2"><span class="ai" style="background:#2AABEE"><svg width="16" height="16" viewBox="0 0 24 24" fill="#fff" aria-hidden="true"><path d="M21 4L3 11l6 2 2 6 3-4 5 4z"/></svg></span>Через Telegram</button>
    <div class="or">или по номеру телефона</div>
    <form class="form" style="grid-template-columns:1fr">
      <label>Номер телефона<input type="tel" placeholder="+420 / +380" required></label>
      <div class="seg" role="radiogroup" aria-label="Куда прислать код">
        <label><input type="radio" name="via" checked>SMS</label>
        <label><input type="radio" name="via">WhatsApp</label>
      </div>
      <a class="btn" href="#" data-next>Получить код</a>
    </form>
    <p class="note" style="text-align:center;margin:4px 0 0">Продолжая, вы соглашаетесь с <a href="terms.html">условиями</a> и <a href="privacy.html">обработкой данных</a>.</p>
  </section>

  <section class="box" data-step hidden style="text-align:center">
    <h2>Введите код</h2>
    <p class="note">Мы отправили 4-значный код на +420 ••• ••• 123</p>
    <div class="code"><input inputmode="numeric" maxlength="1" aria-label="Цифра 1"><input inputmode="numeric" maxlength="1" aria-label="Цифра 2"><input inputmode="numeric" maxlength="1" aria-label="Цифра 3"><input inputmode="numeric" maxlength="1" aria-label="Цифра 4"></div>
    <div class="actions"><a class="btn ghost sm" href="#" data-goto="0">Назад</a><a class="btn sm" href="#" data-next>Подтвердить</a></div>
    <p class="note">Не пришёл? <a href="#">Отправить снова</a> через 0:45</p>
  </section>

  <section class="box" data-step hidden>
    <h2>Пару слов о вас</h2>
    <p class="note" style="margin-top:-6px">Нужно один раз — чтобы агентства понимали, кому звонить.</p>
    <form class="form" data-demo data-go="candidate.html" style="grid-template-columns:1fr">
      <label>Имя и фамилия<input type="text" required></label>
      <label>Документы для работы в ЧР<select><option>Временная защита</option><option>Zaměstnanecká karta</option><option>Гражданин ЕС</option><option>Другое</option></select></label>
      <div class="lab">Куда присылать новые вакансии
        <div style="display:flex;flex-wrap:wrap;gap:8px;margin-top:4px"><button type="button" class="toggle-chip on">Telegram</button><button type="button" class="toggle-chip">WhatsApp</button><button type="button" class="toggle-chip on">E-mail</button></div>
      </div>
      <label class="check"><input type="checkbox">Разрешаю проверенным агентствам видеть мою анкету в базе кандидатов (можно отключить в любой момент).</label>
      <button class="btn" type="submit">Готово</button>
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
