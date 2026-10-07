import re,json
h=open('home.page.html',encoding='utf-8').read()
s=next(m.group(1) for m in re.finditer(r'<script[^>]*>(.*?)</script>',h,re.S) if 'announcement-text' in m.group(1))
raw=re.search(r"JSON\.parse\('(.*?)'\);",s,re.S).group(1)
raw=raw.encode('utf-8').decode('unicode_escape').encode('latin-1').decode('utf-8') if False else raw
# JS single-quoted string unescape
txt=json.loads('"'+raw.replace('"','\\"').replace("\'","'")+'"') if False else None
import codecs
js=re.sub(r"\'", "'", raw)
js=re.sub(r'\/', '/', js)
data=json.load(open('bootstrap.json',encoding='utf-8'))
# find dicts that look like template data maps: values with "A?":"O"
found=[]
def walk(o,path):
    if isinstance(o,dict):
        keys=[k for k in o if isinstance(o[k],dict) and o[k].get('A?')=='O']
        if len(keys)>40 and any('-' in k for k in keys): found.append((path,o))
        for k,v in o.items(): walk(v,path+[k])
    elif isinstance(o,list):
        for i,v in enumerate(o): walk(v,path+[i])
walk(data,[])
print(len(found))
def val(v):
    a=v.get('A',{})
    out={}
    if isinstance(a,dict):
        t=a.get('A')
        if isinstance(t,dict) and t.get('A?')=='A': out['text']=t['A']
        for k,c in a.items():
            if isinstance(c,dict) and c.get('A?')=='P' and isinstance(c.get('A'),dict) and 'C' in c['A']: out.setdefault('colors',{})[k]=c['A']['C']
            if isinstance(c,dict) and c.get('A?')=='S': out['img']=c['A'].get('A')
            if isinstance(c,dict) and c.get('A?')=='O' and isinstance(c.get('A'),dict):
                for kk,cc in c['A'].items():
                    if isinstance(cc,dict) and cc.get('A?')=='S' and isinstance(cc.get('A'),dict): out['img']=cc['A'].get('A')
                    if isinstance(cc,dict) and cc.get('A?')=='O':
                        for k3,c3 in cc['A'].items():
                            if isinstance(c3,dict) and c3.get('A?')=='S' and isinstance(c3.get('A'),dict): out['img']=c3['A'].get('A')
    return out
for path,o in found:
    d={k:val(v) for k,v in o.items() if isinstance(v,dict)}
    keys=set(d)
    ids={n:set(re.findall(r'data-template-id="([^"]+)"',open(n+'.codelet.html',encoding='utf-8').read())) for n in ('home','product','collection')}
    name=max(ids,key=lambda n:len(ids[n]&keys))
    print(name,len(d),path[-3:])
    json.dump(d,open(name+'.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
