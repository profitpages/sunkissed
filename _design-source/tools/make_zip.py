"""Builds ../beachwear-theme.zip (theme folders only, QA demo templates excluded)."""
import os, zipfile, fnmatch
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
out = os.path.join('..', 'beachwear-theme.zip')
if os.path.exists(out): os.remove(out)
n = 0
with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as z:
    for d in ['assets', 'config', 'layout', 'locales', 'sections', 'snippets', 'templates']:
        for dp, _, fs in os.walk(d):
            for f in fs:
                p = os.path.join(dp, f).replace(os.sep, '/')
                if fnmatch.fnmatch(p, 'templates/index.sections-demo*.json'): continue
                z.write(p, p); n += 1
print('zipped', n, 'files ->', os.path.abspath(out))
