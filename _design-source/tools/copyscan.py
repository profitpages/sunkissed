import os, json, glob, re
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
WORDS = re.compile(r'(?i)(sofa|room|furniture|boucl|decor|décor|living|interior|lamp|rug|cushion|wood|oak|chair|table|textile|bedroom|dining|office|home|lounge|walnut|ceramic|upholster|candle|vase|throw|travertine|white-glove|furnish|armchair|sideboard|mirror|lighting)')
SKIP = {'split-hero', 'brand-story'}
out = []
def walk(o, path):
    if isinstance(o, dict):
        for k, v in o.items():
            if isinstance(v, str) and WORDS.search(v) and k not in ('type', 'id', 'value'): out.append((path + '.' + k, v[:120]))
            else: walk(v, path + '.' + k)
    elif isinstance(o, list):
        for i, v in enumerate(o): walk(v, path + f'[{i}]')
for f in sorted(glob.glob('sections/*.liquid')):
    n = os.path.basename(f)[:-7]
    if n in SKIP: continue
    t = open(f, encoding='utf-8').read()
    if '{% schema %}' not in t: continue
    sc = json.loads(t[t.index('{% schema %}') + 12:t.index('{% endschema %}')])
    walk(sc, n)
for k, v in out: print(k, '=>', v)
print(len(out))
