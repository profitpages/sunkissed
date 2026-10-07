"""Checks every section schema: select defaults must be one of the options; range defaults within min/max and on step;
preset settings / block settings must use known ids. Run: python _design-source/tools/validate.py [--fix]"""
import os, json, glob, sys
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
fix = '--fix' in sys.argv
problems = 0
for f in sorted(glob.glob('sections/*.liquid')):
    t = open(f, encoding='utf-8').read()
    if '{% schema %}' not in t: continue
    a = t.index('{% schema %}') + 12; b = t.index('{% endschema %}')
    sc = json.loads(t[a:b]); changed = False
    def check(ss, where):
        global problems
        nonlocal_changed = False
        for s in ss:
            if s.get('type') in ('select', 'radio') and 'default' in s:
                vals = [o['value'] for o in s['options']]
                if s['default'] not in vals:
                    problems += 1; print(f, where, s['id'], 'default', s['default'], 'not in', vals[:6])
                    if fix:
                        s['default'] = 'room' if 'room' in vals and s['default'] == 'hero' else vals[0]; nonlocal_changed = True
            if s.get('type') == 'range' and 'default' in s:
                d, lo, hi, st = s['default'], s['min'], s['max'], s.get('step', 1)
                if not (lo <= d <= hi) or round((d - lo) / st, 6) % 1:
                    problems += 1; print(f, where, s['id'], 'range default', d, (lo, hi, st))
        return nonlocal_changed
    changed |= check(sc.get('settings', []), 'settings')
    for bl in sc.get('blocks', []):
        changed |= check(bl.get('settings', []), 'block:' + bl.get('type', ''))
    # presets: select values must be valid too
    sel = {s['id']: [o['value'] for o in s['options']] for s in sc.get('settings', []) if s.get('type') == 'select'}
    bsel = {bl['type']: {s['id']: [o['value'] for o in s['options']] for s in bl.get('settings', []) if s.get('type') == 'select'} for bl in sc.get('blocks', []) if 'type' in bl}
    for p in sc.get('presets', []):
        for k, v in (p.get('settings') or {}).items():
            if k in sel and v not in sel[k]:
                problems += 1; print(f, 'preset', p['name'], k, v)
                if fix: p['settings'][k] = 'room' if 'room' in sel[k] and v == 'hero' else sel[k][0]; changed = True
        for blk in p.get('blocks', []):
            for k, v in (blk.get('settings') or {}).items():
                opts = bsel.get(blk['type'], {}).get(k)
                if opts and v not in opts:
                    problems += 1; print(f, 'preset block', p['name'], k, v)
                    if fix: blk['settings'][k] = 'room' if 'room' in opts and v == 'hero' else opts[0]; changed = True
    if changed and fix:
        t = t[:a] + '\n' + json.dumps(sc, indent=2, ensure_ascii=False) + '\n' + t[b:]
        open(f, 'w', encoding='utf-8', newline='\n').write(t)
print('problems:', problems)
