"""One-off: rebrand the forked Pandora backbone as Sunkissed."""
import os, glob
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
ren = {'assets/pandora.css': 'assets/sunkissed.css',
       'assets/section-pandora-more.css': 'assets/section-signature-more.css',
       'assets/section-pandora-collection.css': 'assets/section-signature-collection.css',
       'assets/section-pandora.css': 'assets/section-signature.css'}
for a, b in ren.items():
    if os.path.exists(a): os.replace(a, b)
files = [f for d in ('assets', 'sections', 'snippets', 'config', 'locales', 'layout', 'templates') for f in glob.glob(f'{d}/**/*', recursive=True) if os.path.isfile(f)]
subs = [('section-pandora-more.css', 'section-signature-more.css'), ('section-pandora-collection.css', 'section-signature-collection.css'),
        ('section-pandora.css', 'section-signature.css'), ("'pandora.css'", "'sunkissed.css'"), ('pandora-more', 'signature-more'),
        ('PandoraCart', 'SunkissedCart'), ('PandoraFormatMoney', 'SunkissedFormatMoney'),
        ("pandora:", "sunkissed:"), ('@pandorafashi', '@sunkissedswim'), ('pandorafashi', 'sunkissedswim'),
        ('Pandora Fashi', 'Sunkissed'), ('PANDORA FASHI', 'SUNKISSED'), ('PANDORA', 'SUNKISSED'), ('Pandora', 'Sunkissed'), ('pandora', 'sunkissed')]
n = 0
for f in files:
    try: t = open(f, encoding='utf-8').read()
    except UnicodeDecodeError: continue
    o = t
    for a, b in subs: t = t.replace(a, b)
    if t != o:
        open(f, 'w', encoding='utf-8', newline='\n').write(t); n += 1
print('changed', n)
