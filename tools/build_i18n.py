import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from i18n_a import A
from i18n_b import B
from i18n_c import C
ALL = {**A, **B, **C}
out = {'uk': {}, 'cs': {}, 'en': {}}
for k, (uk, cs, en) in ALL.items():
    out['uk'][k] = uk; out['cs'][k] = cs; out['en'][k] = en
js = 'window.I18N=' + json.dumps(out, ensure_ascii=False, separators=(',', ':')) + ';\n'
open(os.path.join(os.path.dirname(__file__), '..', 'assets', 'i18n.js'), 'w', encoding='utf-8').write(js)
S = json.load(open('/home/claude/strings.json'))
skip = {'Українська', 'Русский'}
missing = [s for s in S if s not in ALL and s not in skip and not s.endswith('— [НАЗВАНИЕ]')]
print('entries', len(ALL), 'missing', len(missing)); print('\n'.join(missing))
