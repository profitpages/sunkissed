"""Places the 6 extra sections into the generated templates (edits gen_templates.py, then it is re-run)."""
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
p = 'gen_templates.py'
t = open(p, encoding='utf-8').read()
subs = [
    ('    ("fit", sec(\'fit-band\')),\n    ("promo", sec(\'promo-panel\')),\n',
     '    ("set_builder", sec(\'set-builder\')),\n    ("fit", sec(\'fit-band\')),\n    ("coverage", sec(\'coverage-finder\')),\n    ("promo", sec(\'promo-panel\')),\n    ("postcards", sec(\'postcard-edits\')),\n'),
    ('    ("pairing", sec(\'frequently-bought\'',
     '    ("wet_dry", sec(\'wet-dry\')),\n    ("pairing", sec(\'frequently-bought\''),
    ('    ("materials", sec(\'material-story\')),\n',
     '    ("materials", sec(\'material-story\')),\n    ("care", sec(\'care-ritual\')),\n'),
    ('    ("fit", sec(\'fit-band\', settings={"layout": "strip"',
     '    ("packing", sec(\'packing-list\', settings={"color_scheme": "scheme-8", "card_scheme": "scheme-1"})),\n    ("fit", sec(\'fit-band\', settings={"layout": "strip"'),
]
for a, b in subs:
    if b in t: continue
    assert t.count(a) == 1, a[:60]
    t = t.replace(a, b, 1)
open(p, 'w', encoding='utf-8', newline='\n').write(t)
print('ok')
