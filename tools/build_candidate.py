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
        <p class="note" style="margin:0 0 12px"><span class="stars">★★★★★</span> [рейтинг] · [N] отзывов работников</p>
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

LOGIN_CSS = """<style>
.auth-page{min-height:calc(100vh - 34px);display:flex;flex-direction:column;align-items:center;padding:40px 16px 24px;background:#EFEEE9}
.auth-logo{font:800 22px Unbounded,sans-serif;color:#161814;margin-bottom:36px}.auth-logo span{color:#E85A0C}
.auth-card{width:100%;max-width:400px;background:#fff;border-radius:24px;padding:32px 28px;box-shadow:0 1px 0 #E2E0D8,0 24px 48px -32px rgba(22,24,20,.35)}
.auth-card h1{font:700 26px/1.2 Onest,sans-serif;letter-spacing:-0.02em;margin:0 0 6px;text-align:center;color:#161814}
.auth-card .sub{font-size:15px;line-height:1.5;color:#5B5D56;text-align:center;margin:0 0 24px}
.auth-card .auth-btn{display:flex;align-items:center;justify-content:center;gap:10px;width:100%;height:50px;background:#fff;border:1px solid #DDDBD3;border-radius:12px;font:600 15px Onest,sans-serif;color:#161814;cursor:pointer;margin-bottom:10px;padding:0 14px}
.auth-card .auth-btn:hover{background:#F7F6F2;border-color:#C9C7BE}
.auth-card .auth-btn svg{flex:0 0 20px}
.auth-or{display:flex;align-items:center;gap:12px;color:#7A7C74;font-size:13px;margin:18px 0}.auth-or::before,.auth-or::after{content:"";flex:1;height:1px;background:#E4E2DA}
.auth-card label.f{display:block;font-size:13px;font-weight:600;color:#5B5D56;margin-bottom:6px}
.auth-card input.in{display:block;width:100%;height:50px;border:1px solid #DDDBD3;border-radius:12px;padding:0 14px;font:500 16px Onest,sans-serif;color:#161814;box-sizing:border-box}
.auth-card input.in:focus{outline:2px solid #FF6A1A;outline-offset:-1px;border-color:transparent}
.auth-seg{display:flex;background:#F4F3EF;border-radius:12px;padding:4px;gap:4px;margin:12px 0 16px}
.auth-seg label{flex:1;position:relative;text-align:center;padding:9px 6px;border-radius:9px;cursor:pointer;font:600 14px Onest,sans-serif;color:#5B5D56}
.auth-seg input{position:absolute;opacity:0;width:1px;height:1px}
.auth-seg label:has(input:checked){background:#fff;color:#161814;box-shadow:0 1px 3px rgba(0,0,0,.12)}
.auth-card .go{display:flex;align-items:center;justify-content:center;width:100%;height:52px;border:0;border-radius:12px;background:#FF6A1A;color:#161814;font:700 16px Onest,sans-serif;cursor:pointer;text-decoration:none}
.auth-card .go.ghost{background:#fff;border:1px solid #DDDBD3}
.auth-terms{font-size:12px;line-height:1.5;color:#7A7C74;text-align:center;margin:16px 0 0}.auth-terms a{color:#161814;text-decoration:underline}
.auth-code{display:flex;gap:10px;justify-content:center;margin:20px 0}
.auth-code input{width:52px;height:60px;text-align:center;font:700 24px Onest,sans-serif;border:1px solid #DDDBD3;border-radius:12px}
.auth-chips{display:flex;flex-wrap:wrap;gap:8px;margin:4px 0 16px}
.auth-card select.in{appearance:auto}
.auth-foot{margin-top:24px;font-size:14px;color:#5B5D56;text-align:center}.auth-foot a{color:#13804A;font-weight:600}
.auth-steps-row{display:flex;gap:10px;margin-top:12px}.auth-steps-row>*{flex:1}
</style>"""

G = '<svg width="20" height="20" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="11" fill="#4285F4"/><text x="12" y="16.5" text-anchor="middle" font-family="Arial" font-weight="700" font-size="13" fill="#fff">G</text></svg>'
WA = '<svg width="20" height="20" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="11" fill="#25D366"/><path d="M8 16.5l.6-1.9A4.6 4.6 0 1 1 10 16z" fill="none" stroke="#fff" stroke-width="1.6" stroke-linejoin="round"/></svg>'
TG = '<svg width="20" height="20" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="11" fill="#2AABEE"/><path d="M17 8l-11 4.3 3.4 1.1 1.2 3.4 1.9-2.2 3 2.2z" fill="#fff"/></svg>'

page('login.html', 'Вход', LOGIN_CSS + """
<main class="auth-page" data-steps>
  <a class="auth-logo" href="index.html">[НАЗВАНИЕ]<span>.</span></a>

  <section class="auth-card" data-step>
    <h1>Вход или регистрация</h1>
    <p class="sub">Без пароля. Искать вакансии можно и без кабинета.</p>
    <button class="auth-btn" type="button" data-goto="2">""" + G + """Продолжить с Google</button>
    <button class="auth-btn" type="button" data-goto="1">""" + WA + """Продолжить через WhatsApp</button>
    <button class="auth-btn" type="button" data-goto="2">""" + TG + """Продолжить через Telegram</button>
    <div class="auth-or">или по номеру телефона</div>
    <label class="f" for="ph">Номер телефона</label>
    <input class="in" id="ph" type="tel" placeholder="+420 / +380">
    <div class="auth-seg" role="radiogroup" aria-label="Куда прислать код">
      <label><input type="radio" name="via" checked>Код по SMS</label>
      <label><input type="radio" name="via">Код в WhatsApp</label>
    </div>
    <a class="go" href="#" data-goto="1">Получить код</a>
    <p class="auth-terms">Продолжая, вы соглашаетесь с <a href="terms.html">условиями</a> и <a href="privacy.html">обработкой данных</a>.</p>
  </section>

  <section class="auth-card" data-step hidden>
    <h1>Введите код</h1>
    <p class="sub">Отправили 4 цифры на +420 ••• ••• 123</p>
    <div class="auth-code"><input inputmode="numeric" maxlength="1" aria-label="Цифра 1"><input inputmode="numeric" maxlength="1" aria-label="Цифра 2"><input inputmode="numeric" maxlength="1" aria-label="Цифра 3"><input inputmode="numeric" maxlength="1" aria-label="Цифра 4"></div>
    <a class="go" href="#" data-goto="2">Подтвердить</a>
    <div class="auth-steps-row"><a class="go ghost" href="#" data-goto="0">Назад</a></div>
    <p class="auth-terms">Не пришёл код? <a href="#">Отправить снова</a></p>
  </section>

  <section class="auth-card" data-step hidden>
    <h1>Почти готово</h1>
    <p class="sub">Один раз — чтобы агентства знали, кому звонить.</p>
    <form data-demo data-go="candidate.html">
      <label class="f" for="nm">Имя и фамилия</label>
      <input class="in" id="nm" type="text" required style="margin-bottom:14px">
      <label class="f" for="dc">Документы для работы в ЧР</label>
      <select class="in" id="dc" style="margin-bottom:14px"><option>Временная защита</option><option>Zaměstnanecká karta</option><option>Гражданин ЕС</option><option>Другое</option></select>
      <span class="f" style="display:block;font-size:13px;font-weight:600;color:#5B5D56;margin-bottom:6px">Куда присылать новые вакансии</span>
      <div class="auth-chips"><button type="button" class="toggle-chip on">Telegram</button><button type="button" class="toggle-chip">WhatsApp</button><button type="button" class="toggle-chip on">E-mail</button></div>
      <label style="display:flex;gap:10px;align-items:flex-start;font-size:13px;line-height:1.45;color:#4F514A;margin-bottom:18px"><input type="checkbox" style="margin-top:2px">Показывать мою анкету проверенным агентствам (можно отключить в любой момент)</label>
      <button class="go" type="submit">Готово</button>
    </form>
  </section>

  <p class="auth-foot">Вы агентство? <a href="agency-register.html">Регистрация агентства →</a></p>
</main>
""", shell=False)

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
