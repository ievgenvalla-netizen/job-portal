import time
"""Small helper that wraps page content into the shared HTML template."""

HEAD = """<!doctype html>
<html lang="uk">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} — [НАЗВАНИЕ]</title>
<meta name="robots" content="noindex">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Onest:wght@400;500;600;700&family=Unbounded:wght@600;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/styles.css?v=__V__">
</head>
<body>
<div class="demo-note">Демо-версия · все данные — примеры</div>
"""

VERSION = str(int(time.time()))

APPLY_MODAL = """
<div class="modal" id="apply">
  <div class="sheet">
    <button class="x" type="button" aria-label="Закрыть">Закрыть ✕</button>
    <form data-demo style="display:flex;flex-direction:column;gap:14px">
      <h2>Отклик</h2>
      <div style="color:#4F514A" data-job></div>
      <label>Имя и фамилия<input type="text" required></label>
      <label>Телефон<input type="tel" placeholder="+420 / +380" required></label>
      <label>Документы<select><option>Временная защита</option><option>Zaměstnanecká karta</option><option>Гражданин ЕС</option><option>Другое</option></select></label>
      <label>Уведомления о новых вакансиях<select><option>Telegram</option><option>WhatsApp</option><option>E-mail</option><option>Не нужно</option></select></label>
      <label class="consent"><input type="checkbox" required>Согласен(на) на передачу моих контактов этому агентству по трудоустройству для связи по вакансии.</label>
      <button class="btn" type="submit">Отправить</button>
    </form>
    <div class="done"><h2>Заявка отправлена</h2><p style="color:#4F514A">Агентство свяжется с вами. Это демо — данные никуда не отправлены.</p></div>
  </div>
</div>
"""


def page(filename, title, body, modal=False, shell=True):
    html = HEAD.format(title=title).replace('__V__', VERSION)
    if shell:
        html += '<div class="wrap">\n<header class="top" data-header></header>\n'
        html += body
        html += '\n</div>\n<footer class="foot" data-footer></footer>\n'
    else:
        html += body
    if modal:
        html += APPLY_MODAL
    html += '<script src="assets/i18n.js?v=' + VERSION + '"></script>\n<script src="assets/app.js?v=' + VERSION + '"></script>\n</body>\n</html>\n'
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(html)
