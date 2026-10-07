"""QA round 1: collection-tabs fall back to store products; serif .display; pill tabs; sentence-case links; welcome popup."""
import os, json, re
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))

p = 'sections/collection-tabs.liquid'
t = open(p, encoding='utf-8').read()
old = '''            {%- if c != blank and c.products_count > 0 -%}
              {%- for product in c.products limit: s.limit -%}
                <li class="product-grid__item">{%- render 'product-card', product: product, style: s.card_style, section_id: section.id -%}</li>
              {%- endfor -%}
            {%- else -%}'''
new = '''            {%- liquid
              assign fallback = collections.all
              assign skip = forloop.index0 | times: s.limit
              if fallback.products_count <= skip
                assign skip = 0
              endif
            -%}
            {%- if c != blank and c.products_count > 0 -%}
              {%- for product in c.products limit: s.limit -%}
                <li class="product-grid__item">{%- render 'product-card', product: product, style: s.card_style, section_id: section.id -%}</li>
              {%- endfor -%}
            {%- elsif fallback.products_count > 0 -%}
              {%- for product in fallback.products limit: s.limit offset: skip -%}
                <li class="product-grid__item">{%- render 'product-card', product: product, style: s.card_style, section_id: section.id -%}</li>
              {%- endfor -%}
            {%- else -%}'''
if 'assign fallback = collections.all' not in t:
    assert old in t
    t = t.replace(old, new, 1)
    t = t.replace("{%- comment -%} Collection tabs — one tab per collection, each showing a product grid (server-rendered, accessible tabs). {%- endcomment -%}",
                  "{%- comment -%} Collection tabs — one tab per collection, each showing a product grid (server-rendered, accessible tabs).\n  Tabs without a collection show products from the whole store until one is chosen. {%- endcomment -%}", 1)
    open(p, 'w', encoding='utf-8', newline='\n').write(t)

css = '''
/* QA round 1 */
.display { font-family: var(--font-heading); font-weight: var(--font-heading-weight); }
.link-underline { text-transform: none; letter-spacing: 0; }
.ctabs__list { gap: 8px; }
.ctabs .ctabs__tab { padding: 8px 16px; border: 1px solid var(--text); border-radius: 999px; color: var(--text); font: 700 .875rem/1.2 var(--font-body); letter-spacing: 0; text-transform: none; }
.ctabs .ctabs__tab[aria-selected='true'] { background: var(--text); color: var(--bg); }
.ctabs .ctabs__tab::after { display: none; }
.ctabs .ctabs__tab:hover { background: color-mix(in srgb, var(--text) 8%, transparent); }
.ctabs .ctabs__tab[aria-selected='true']:hover { background: var(--text); }
'''
open('assets/sunkissed.css', 'a', encoding='utf-8', newline='\n').write(css)
print('ok')
