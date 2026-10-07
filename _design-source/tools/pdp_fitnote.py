"""Fit note block (Canva: "True to size with adjustable ties. Our model wears size S." under the size boxes)."""
import os, json, re
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
p = 'sections/main-product.liquid'
t = open(p, encoding='utf-8').read()
anchor = "            {%- when 'material_line' -%}"
add = '''            {%- when 'fit_note' -%}
              {%- assign fit_note = product.metafields.custom.fit_note.value | default: product.metafields.custom.model_info.value | default: block.settings.text -%}
              {%- if fit_note != blank -%}<p class="pdp__fitnote" {{ block.shopify_attributes }}>{{ fit_note | escape }}</p>{%- endif -%}

'''
assert anchor in t
if "'fit_note'" not in t:
    t = t.replace(anchor, add + anchor, 1)
    m = re.search(r'{%\s*schema\s*%}(.*){%\s*endschema\s*%}', t, re.S)
    j = json.loads(m.group(1))
    i = next(k for k, b in enumerate(j['blocks']) if b['type'] == 'material_line')
    j['blocks'].insert(i, {"type": "fit_note", "name": "Fit note", "limit": 1, "settings": [
        {"type": "text", "id": "text", "label": "Text", "default": "True to size with adjustable ties.",
         "info": "A product metafield custom.fit_note (or custom.model_info) replaces this text."}]})
    t = t[:m.start(1)] + '\n' + json.dumps(j, indent=2, ensure_ascii=False) + '\n' + t[m.end(1):]
    open(p, 'w', encoding='utf-8', newline='\n').write(t)
open('assets/component-product.css', 'a', encoding='utf-8', newline='\n').write(
    "\n.pdp__fitnote { margin: -8px 0 0; font-size: .78rem; line-height: 1.6; color: #70574c; }\n.pdp__info > .variants + .pdp__fitnote, .pdp__info > * + .pdp__fitnote { margin-top: 12px; }\n")
print('ok')
