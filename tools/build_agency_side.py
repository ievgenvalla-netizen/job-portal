import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from page import page

CHECK = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>'

# ---------- registration wizard ----------
page('agency-register.html', 'Регистрация агентства', f"""
<div class="inner" data-steps style="max-width:760px;margin:0 auto">
  <h1 class="h1">Регистрация агентства по трудоустройству</h1>
  <p class="lead">Размещать вакансии могут только агентства с действующим разрешением MPSV. Проверка проходит автоматически по государственному реестру.</p>
  <ol class="stepper"><li>Фирма</li><li>Разрешение MPSV</li><li>Контакты</li><li>Тариф</li></ol>

  <section class="box" data-step>
    <h2>Данные фирмы</h2>
    <div class="form">
      <label>IČO<input type="text" placeholder="12345678" required><span class="hint">Подтянем название и адрес из ARES</span></label>
      <label>DIČ<input type="text" placeholder="CZ12345678"></label>
      <label class="span">Название фирмы<input type="text" value="[Агентство] s.r.o."></label>
      <label class="span">Юридический адрес<input type="text" value="[адрес из ARES]"></label>
      <label>Ответственное лицо<input type="text" required></label>
      <label>Должность<input type="text" placeholder="jednatel"></label>
    </div>
    <div class="actions"><span></span><a class="btn" href="#" data-next>Далее</a></div>
  </section>

  <section class="box" data-step hidden>
    <h2>Разрешение MPSV</h2>
    <div class="form">
      <label>Номер решения (č. j.)<input type="text" placeholder="MPSV-2024/12345-421/1" required></label>
      <label>Действует до<input type="text" placeholder="дд.мм.гггг"></label>
      <div class="span lab">Формы посредничества по § 14
        <div style="display:flex;flex-wrap:wrap;gap:8px;margin-top:4px"><button type="button" class="toggle-chip on">a) поиск работы и работников</button><button type="button" class="toggle-chip">b) консультации</button><button type="button" class="toggle-chip on">c) временное направление</button></div>
      </div>
    </div>
    <div class="verify" style="margin-top:16px">{CHECK}Найдено в реестре MPSV: [Агентство] s.r.o., разрешение действует</div>
    <p class="note">В рабочей версии проверка идёт по публичному реестру MPSV и повторяется каждый день. Если разрешение перестанет действовать, вакансии агентства автоматически скрываются.</p>
    <div class="actions"><a class="btn ghost" href="#" data-prev>Назад</a><a class="btn" href="#" data-next>Далее</a></div>
  </section>

  <section class="box" data-step hidden>
    <h2>Контакты для кандидатов и для нас</h2>
    <div class="form">
      <label>E-mail для входа<input type="email" required></label>
      <label>Телефон<input type="tel" required></label>
      <label>Куда присылать отклики<select><option>E-mail</option><option>Telegram</option><option>WhatsApp</option></select></label>
      <label>Языки общения с кандидатами<input type="text" value="UA, RU, CZ"></label>
      <label class="check span"><input type="checkbox" required>Принимаю <a href="terms.html">условия для агентств</a> и договор об обработке персональных данных.</label>
    </div>
    <div class="actions"><a class="btn ghost" href="#" data-prev>Назад</a><a class="btn" href="#" data-next>Далее</a></div>
  </section>

  <section class="box" data-step hidden>
    <h2>Выберите тариф</h2>
    <div class="price-grid">
      <label class="planc" style="cursor:pointer"><span style="display:flex;gap:10px;align-items:center"><input type="radio" name="plan" checked> <b style="font-size:20px">Start</b></span><div><b>5 000 Kč</b> <span class="note">/ мес</span></div><span class="note">Вакансии + контакты по 100 Kč</span></label>
      <label class="planc cur" style="cursor:pointer"><span style="display:flex;gap:10px;align-items:center"><input type="radio" name="plan"> <b style="font-size:20px">Pro</b></span><div><b>[ЦЕНА]</b> <span class="note">/ мес</span></div><span class="note">+ бесплатные контакты и 3 ТОП-места</span></label>
      <label class="planc biz" style="cursor:pointer"><span style="display:flex;gap:10px;align-items:center"><input type="radio" name="plan"> <b style="font-size:20px">Business</b></span><div><b>[ЦЕНА]</b> <span class="note">/ мес</span></div><span class="note">+ база кандидатов и рассылки</span></label>
    </div>
    <p class="note">Оплата картой (Stripe) или по счёту (faktura). Цены без DPH.</p>
    <div class="actions"><a class="btn ghost" href="#" data-prev>Назад</a><a class="btn" href="#" data-next>Оплатить и начать</a></div>
  </section>

  <section class="box" data-step hidden style="text-align:center">
    <div class="verify" style="justify-content:center">{CHECK}Агентство зарегистрировано и проверено</div>
    <h2 style="margin-top:18px">Можно размещать вакансии</h2>
    <div style="display:flex;gap:10px;justify-content:center;flex-wrap:wrap"><a class="btn" href="vacancy-new.html">Создать первую вакансию</a><a class="btn ghost" href="agency.html">В кабинет</a></div>
  </section>
</div>
""")

# ---------- new vacancy form ----------
page('vacancy-new.html', 'Новая вакансия', """
<div class="inner" style="max-width:860px;margin:0 auto">
  <div class="crumbs"><a href="agency.html">Кабинет агентства</a> / Новая вакансия</div>
  <h1 class="h1">Новая вакансия</h1>
  <p class="lead">Все поля со звёздочкой обязательны — так кандидаты сравнивают вакансии честно, а вы получаете меньше лишних звонков.</p>
  <form class="form box" data-demo data-go="agency.html#vacancies">
    <label class="span">Должность *<input type="text" placeholder="Например: Работник склада" required></label>
    <label>Регион *<select required><option>Středočeský kraj</option><option>Praha</option><option>Plzeňský kraj</option></select></label>
    <label>Город *<input type="text" placeholder="Kladno" required></label>
    <label>Зарплата нетто, Kč / мес *<input type="number" placeholder="32000" required><span class="hint">Показывается на карточке крупно</span></label>
    <label>Ставка брутто, Kč / ч<input type="number" placeholder="175"></label>
    <label>Проживание *<select><option>Платное — укажу цену</option><option>Бесплатное</option><option>Не предоставляется</option></select></label>
    <label>Цена проживания, Kč / мес<input type="number" placeholder="4000"></label>
    <label>График *<input type="text" placeholder="3 смены по 8 ч" required></label>
    <label>Тип договора *<select><option>HPP</option><option>DPP</option><option>DPČ</option></select></label>
    <label>Чешский язык<select><option>Не нужен</option><option>Базовый</option><option>Хороший</option></select></label>
    <label>Начало работы<select><option>Сразу</option><option>С даты</option></select></label>
    <div class="span lab">Подходит для
      <div style="display:flex;flex-wrap:wrap;gap:8px;margin-top:4px"><button type="button" class="toggle-chip">Семейных пар</button><button type="button" class="toggle-chip on">Без опыта</button><button type="button" class="toggle-chip">С удостоверением VZV</button></div>
      <span class="hint">Запрещены требования по полу, возрасту, национальности — закон о занятости (запрет дискриминации).</span>
    </div>
    <label class="span">Обязанности *<textarea required></textarea></label>
    <label class="span">Что предлагаете<textarea placeholder="Развозка, аванс, помощь с документами…"></textarea></label>
    <div class="span lab">Продвижение
      <div style="display:flex;flex-wrap:wrap;gap:8px;margin-top:4px"><button type="button" class="toggle-chip">ТОП на 7 дней</button><button type="button" class="toggle-chip">Срочно</button><button type="button" class="toggle-chip">Рассылка подписчикам региона</button></div>
    </div>
    <div class="span actions"><a class="btn ghost" href="agency.html">Отмена</a><button class="btn" type="submit">Опубликовать</button></div>
  </form>
</div>
""")

# ---------- agency dashboard with sections ----------
def tr(ini, name, meta, job, docs, where, when, opened=False):
    contact = '<span class="phone-ok">+420 [номер]</span>' if opened else '<span class="lock"><i>+420 ••• ••• •••</i><button class="open-btn" type="button">Открыть · 100 Kč</button></span>'
    return f'<tr><td><div class="who"><span class="av">{ini}</span><div><b>{name}</b><small>{meta}</small></div></div></td><td>{job}</td><td>{docs}</td><td>{where}</td><td>{when}</td><td>{contact}</td></tr>'

rows = ''.join([
    tr('ПП', 'Петро П.', '34 года · склад 2 года', 'Работник склада · Kladno', 'Временная защита', 'Praha', 'С понедельника'),
    tr('ОК', 'Олена К.', '29 лет · упаковка', 'Упаковщик · Kolín', 'Временная защита', 'Kolín', 'Сразу', True),
    tr('АМ', 'Андрій М.', '41 год · сварщик MIG/MAG', 'Сварщик · Rakovník', 'Zaměstnanecká karta', 'Plzeň', 'Через 2 недели'),
    tr('ІС', 'Ігор С.', '25 лет · погрузчик', 'Работник склада · Kladno', 'Временная защита', 'Украина', 'Через месяц'),
])

body = f"""
<div class="dash">
  <aside class="side">
    <a class="logo" href="index.html">[НАЗВАНИЕ]<span>.</span></a>
    <nav>
      <a href="#" data-tab="overview">Обзор</a>
      <a href="#" data-tab="vacancies">Мои вакансии</a>
      <a href="#" data-tab="replies">Отклики<span class="badge">4</span></a>
      <a href="#" data-tab="base">База кандидатов</a>
      <a href="#" data-tab="promo">Продвижение</a>
      <a href="#" data-tab="billing">Тариф и оплата</a>
      <a href="#" data-tab="profile">Профиль агентства</a>
    </nav>
    <div class="plan">Тариф <b style="color:#161814">Pro</b><br>Продление 02.01.2027</div>
  </aside>

  <main class="main">
    <div style="display:flex;flex-wrap:wrap;gap:14px;justify-content:space-between;align-items:center">
      <span class="pill" style="font-size:13px;padding:6px 12px">{CHECK}Разрешение MPSV проверено · č. j. [НОМЕР] · сегодня 06:00</span>
      <a class="btn" href="vacancy-new.html" style="min-height:50px">+ Новая вакансия</a>
    </div>

    <section data-pane="overview">
      <h1 class="h1">Обзор</h1>
      <div class="kpis">
        <div class="kpi"><small>Активные вакансии</small><div>12</div><p>из [N] по тарифу</p></div>
        <div class="kpi"><small>Отклики за 7 дней</small><div>48</div><p>просмотров вакансий: 2 140</p></div>
        <div class="kpi"><small>Открыто контактов</small><div>21</div><p>в этом месяце</p></div>
        <div class="kpi"><small>ТОП-места</small><div>2 / 3</div><p>осталось в этом месяце</p></div>
      </div>
      <div class="box" style="margin-top:16px"><h2>Что сделать</h2>
        <div class="row-item"><span>4 новых отклика ждут ответа</span><a class="btn sm" href="#" data-tab="replies">Открыть</a></div>
        <div class="row-item"><span>Вакансия «Сварщик · Rakovník» без просмотров 3 дня</span><a class="btn ghost sm" href="#" data-tab="promo">Поднять</a></div>
        <div class="row-item"><span>Заполните страницу агентства — фото проживания повышают отклики</span><a class="btn ghost sm" href="#" data-tab="profile">Заполнить</a></div>
      </div>
    </section>

    <section data-pane="vacancies" hidden>
      <h1 class="h1">Мои вакансии</h1>
      <div class="panel"><div class="scroll"><table>
        <thead><tr><th>Вакансия</th><th>Статус</th><th>Просмотры</th><th>Отклики</th><th>Продвижение</th><th>Действия</th></tr></thead>
        <tbody>
          <tr><td><b>Оператор производства</b><br><small class="note">Mladá Boleslav · 38 000 Kč</small></td><td><span class="status ok">Активна</span></td><td>820</td><td>19</td><td><span class="tag top">ТОП</span> до 08.12</td><td><a href="vacancy-new.html">Изменить</a></td></tr>
          <tr><td><b>Работник склада</b><br><small class="note">Kladno · 32 000 Kč</small></td><td><span class="status ok">Активна</span></td><td>640</td><td>15</td><td><span class="tag urgent">СРОЧНО</span></td><td><a href="vacancy-new.html">Изменить</a></td></tr>
          <tr><td><b>Сварщик MIG/MAG</b><br><small class="note">Rakovník · 41 000 Kč</small></td><td><span class="status ok">Активна</span></td><td>95</td><td>2</td><td>—</td><td><a href="#" data-tab="promo">Поднять</a></td></tr>
          <tr><td><b>Упаковщик</b><br><small class="note">Kolín · 29 000 Kč</small></td><td><span class="status seen">На паузе</span></td><td>410</td><td>12</td><td>—</td><td><a href="vacancy-new.html">Изменить</a></td></tr>
        </tbody></table></div></div>
    </section>

    <section data-pane="replies" hidden>
      <h1 class="h1">Отклики</h1>
      <section class="panel">
        <div class="panel-head"><h2>Новые отклики</h2><span>Контакт открывается за 100 Kč · в тарифе Pro осталось 12 бесплатных</span></div>
        <div class="scroll"><table>
          <thead><tr><th>Кандидат</th><th>Вакансия</th><th>Документы</th><th>Местонахождение</th><th>Дата выхода</th><th>Контакт</th></tr></thead>
          <tbody>{rows}</tbody>
        </table></div>
      </section>
    </section>

    <section data-pane="base" hidden>
      <h1 class="h1">База кандидатов</h1>
      <p class="lead">Только кандидаты, которые сами разрешили показывать анкету агентствам. Доступно в тарифе Business.</p>
      <div class="bar" style="margin-top:0">
        <label class="field"><span>Регион</span><select><option>Středočeský kraj</option><option>Praha</option></select></label>
        <label class="field"><span>Опыт</span><select><option>Склад</option><option>Производство</option><option>Сварка</option></select></label>
        <label class="field"><span>Документы</span><select><option>Любые</option><option>Временная защита</option></select></label>
      </div>
      <div class="panel"><div class="scroll"><table>
        <thead><tr><th>Кандидат</th><th>Опыт</th><th>Документы</th><th>Где сейчас</th><th>Готов выйти</th><th>Контакт</th></tr></thead>
        <tbody>
          {tr('ВК','Віталій К.','38 лет','Склад, 5 лет','Временная защита','Beroun','Сразу')}
          {tr('НБ','Наталія Б.','31 год','Упаковка, 1 год','Временная защита','Kladno','С понедельника')}
          {tr('РД','Роман Д.','27 лет','Погрузчик VZV','Zaměstnanecká karta','Praha','Через 2 недели')}
        </tbody></table></div></div>
    </section>

    <section data-pane="promo" hidden>
      <h1 class="h1">Продвижение</h1>
      <div class="price-grid">
        <div class="planc biz"><b style="font-size:20px">ТОП на 7 дней</b><span class="note">Закрепление вверху поиска в регионе, золотая рамка. Максимум 3 места на регион.</span><div><b>[ЦЕНА]</b></div><a class="btn sm" href="#">Выбрать вакансию</a></div>
        <div class="planc"><b style="font-size:20px">Поднять</b><span class="note">Вакансия снова первой в списке, как новая.</span><div><b>[ЦЕНА]</b></div><a class="btn sm" href="#">Выбрать вакансию</a></div>
        <div class="planc"><b style="font-size:20px">Срочно</b><span class="note">Оранжевая метка «Срочно» на 7 дней.</span><div><b>[ЦЕНА]</b></div><a class="btn sm" href="#">Выбрать вакансию</a></div>
        <div class="planc"><b style="font-size:20px">Рассылка</b><span class="note">Отправка вакансии подписчикам региона в Telegram, WhatsApp и на e-mail.</span><div><b>[ЦЕНА]</b></div><a class="btn sm" href="#">Выбрать вакансию</a></div>
      </div>
      <p class="note">Платные места помечаются на сайте как «Реклама».</p>
    </section>

    <section data-pane="billing" hidden>
      <h1 class="h1">Тариф и оплата</h1>
      <div class="plans">
        <div class="planc"><span style="font:700 16px Unbounded">Start</span><div><b>5 000 Kč</b> <span class="note">/ мес</span></div><ul><li>Отметка «Разрешение MPSV проверено»</li><li>До [N] активных вакансий</li><li>Контакты по 100 Kč</li></ul><a class="btn ghost sm" href="#">Перейти</a></div>
        <div class="planc cur"><span style="font:700 16px Unbounded">Pro <span class="badge" style="font:700 12px Onest">Ваш тариф</span></span><div><b>[ЦЕНА]</b> <span class="note">/ мес</span></div><ul><li>Всё из Start</li><li>[N] бесплатных контактов</li><li>3 ТОП-вакансии в месяц</li><li>Страница агентства</li></ul></div>
        <div class="planc biz"><span style="font:700 16px Unbounded">Business</span><div><b>[ЦЕНА]</b> <span class="note">/ мес</span></div><ul><li>Всё из Pro</li><li>Доступ к базе кандидатов</li><li>Рассылки подписчикам</li><li>Аналитика заработной платы по регионам</li></ul><a class="btn sm" href="#">Перейти</a></div>
      </div>
      <div class="box" style="margin-top:16px"><h2>Счета</h2>
        <div class="row-item"><span>Faktura [НОМЕР] · 01.12.2026 · Pro</span><span class="status ok">Оплачено</span></div>
        <div class="row-item"><span>Faktura [НОМЕР] · 26.11.2026 · контакты 3 × 100 Kč</span><span class="status ok">Оплачено</span></div>
      </div>
    </section>

    <section data-pane="profile" hidden>
      <h1 class="h1">Профиль агентства</h1>
      <form class="form box" data-demo>
        <label>Название<input type="text" value="[Агентство A] s.r.o."></label>
        <label>IČO<input type="text" value="[НОМЕР]" disabled></label>
        <label class="span">О нас<textarea>[Описание агентства]</textarea></label>
        <label>Регионы<input type="text" value="Středočeský kraj, Praha"></label>
        <label>Языки<input type="text" value="UA, RU, CZ"></label>
        <div class="span lab">Фото проживания<div class="ph" style="margin-top:4px">Перетащите фото сюда (в демо не загружаются)</div></div>
        <button class="btn span" type="submit">Сохранить</button>
      </form>
      <div class="done note">Сохранено (демо).</div>
      <p class="note"><a href="agency-profile.html">Посмотреть страницу агентства, как её видят кандидаты →</a></p>
    </section>
  </main>
</div>
"""
page('agency.html', 'Кабинет агентства', body, shell=False)
print('agency side ok')
