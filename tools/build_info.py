import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from page import page

LAWYER = '<div class="ph">Текст готовит юрист. Здесь — только структура раздела.</div>'

page('pricing.html', 'Тарифы для агентств', """
<div class="inner">
  <h1 class="h1">Тарифы для агентств по трудоустройству</h1>
  <p class="lead">Размещение доступно только агентствам с действующим разрешением MPSV. Для соискателей сервис бесплатный.</p>
  <div class="price-grid">
    <div class="planc"><span style="font:700 18px Unbounded">Start</span><div><b>5 000 Kč</b> <span class="note">/ мес без DPH</span></div><ul><li>Отметка «Разрешение MPSV проверено»</li><li>До [N] активных вакансий</li><li>Отклики кандидатов</li><li>Контакт кандидата — 100 Kč</li></ul><a class="btn ghost" href="agency-register.html">Начать</a></div>
    <div class="planc cur"><span style="font:700 18px Unbounded">Pro</span><div><b>[ЦЕНА]</b> <span class="note">/ мес без DPH</span></div><ul><li>Всё из Start</li><li>[N] бесплатных контактов в месяц</li><li>3 ТОП-вакансии в месяц</li><li>Страница агентства с фото проживания</li></ul><a class="btn" href="agency-register.html">Начать</a></div>
    <div class="planc biz"><span style="font:700 18px Unbounded">Business</span><div><b>[ЦЕНА]</b> <span class="note">/ мес без DPH</span></div><ul><li>Всё из Pro</li><li>База кандидатов</li><li>Рассылки подписчикам регионов</li><li>Аналитика заработной платы по регионам</li></ul><a class="btn ghost" href="agency-register.html">Начать</a></div>
  </div>
  <div class="box" style="margin-top:16px">
    <h2>Разовые услуги</h2>
    <div class="row-item"><span>ТОП на 7 дней — вверху поиска в регионе, максимум 3 места</span><b>[ЦЕНА]</b></div>
    <div class="row-item"><span>Поднять вакансию в списке</span><b>[ЦЕНА]</b></div>
    <div class="row-item"><span>Метка «Срочно» на 7 дней</span><b>[ЦЕНА]</b></div>
    <div class="row-item"><span>Рассылка подписчикам региона (Telegram, WhatsApp, e-mail)</span><b>[ЦЕНА]</b></div>
    <div class="row-item"><span>Контакт кандидата сверх тарифа</span><b>100 Kč</b></div>
  </div>
  <div class="box" style="margin-top:16px">
    <h2>Как проходит проверка</h2>
    <ul class="list"><li>Вы указываете IČO и номер разрешения MPSV</li><li>Мы сверяем данные с реестром MPSV и ARES</li><li>Проверка повторяется каждый день; если разрешение перестаёт действовать, вакансии скрываются</li></ul>
  </div>
</div>
""")

page('terms.html', 'Условия использования', f"""
<div class="inner legal" style="max-width:820px">
  <h1 class="h1">Условия использования</h1>
  {LAWYER}
  <h2>1. Кто мы</h2><p>[Название фирмы, IČO, адрес, контакты.]</p>
  <h2>2. Что делает сервис</h2><p>[Сервис публикует вакансии агентств по трудоустройству с разрешением MPSV. Сервис не заключает трудовые договоры и не является работодателем.]</p>
  <h2>3. Для соискателей</h2><p>[Сервис бесплатный. Как работает отклик и передача контакта агентству.]</p>
  <h2>4. Для агентств</h2><p>[Требование разрешения MPSV, единый формат вакансий, запрет дискриминации в объявлениях, оплата и тарифы, блокировка.]</p>
  <h2>5. Платные размещения</h2><p>[Маркировка «Реклама», правила ранжирования.]</p>
  <h2>6. Жалобы</h2><p>[Как сообщить о недобросовестной вакансии или агентстве.]</p>
  <h2>7. Ответственность и споры</h2><p>[Ограничение ответственности, применимое право — ЧР.]</p>
</div>
""")

page('privacy.html', 'Защита персональных данных', f"""
<div class="inner legal" style="max-width:820px">
  <h1 class="h1">Защита персональных данных</h1>
  {LAWYER}
  <h2>Кто обрабатывает данные</h2><p>[Správce osobních údajů — название, IČO, контакт.]</p>
  <h2>Какие данные</h2><p>[Имя, телефон, e-mail, тип документов, опыт, местонахождение, дата выхода.]</p>
  <h2>Зачем и на каком основании</h2><p>[Передача отклика выбранному агентству — согласие; база кандидатов — отдельное согласие; уведомления — согласие.]</p>
  <h2>Кому передаём</h2><p>[Только агентству, на вакансию которого вы откликнулись, или агентствам с доступом к базе — если вы это разрешили.]</p>
  <h2>Сколько храним</h2><p>[Сроки хранения.]</p>
  <h2>Ваши права</h2><p>[Доступ, исправление, удаление, отзыв согласия, жалоба в ÚOOÚ.]</p>
  <h2>Cookies</h2><p>[Какие cookies используются.]</p>
</div>
""")

page('contacts.html', 'Контакты', """
<div class="inner" style="max-width:820px">
  <h1 class="h1">Контакты</h1>
  <div class="cols">
    <div class="wide"><div class="box">
      <h2>Написать нам</h2>
      <form class="form" data-demo>
        <label>Имя<input type="text" required></label>
        <label>E-mail или телефон<input type="text" required></label>
        <label class="span">Тема<select><option>Вопрос соискателя</option><option>Агентство: регистрация и тарифы</option><option>Жалоба на вакансию или агентство</option></select></label>
        <label class="span">Сообщение<textarea required></textarea></label>
        <button class="btn span" type="submit">Отправить</button>
      </form>
      <div class="done note">Сообщение отправлено (демо).</div>
    </div></div>
    <div class="narrow"><div class="box">
      <h2>Реквизиты</h2>
      <dl class="dl"><dt>Фирма</dt><dd>[НАЗВАНИЕ] s.r.o.</dd><dt>IČO</dt><dd>[НОМЕР]</dd><dt>Адрес</dt><dd>[адрес]</dd><dt>E-mail</dt><dd>[e-mail]</dd></dl>
    </div></div>
  </div>
</div>
""")
print('info pages ok')
