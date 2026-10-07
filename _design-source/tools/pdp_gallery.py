"""Canva product gallery extras: season chip on the stage, floating tilted mini photo, caption chip."""
import os, json, re
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
p = 'sections/main-product.liquid'
t = open(p, encoding='utf-8').read()

anchor = "          {%- if s.enable_zoom and s.zoom_hint != blank and media_count > 0 -%}"
extras = '''          {%- if s.stage_chip != blank -%}<span class="gallery__chip">{{ s.stage_chip | escape }}</span>{%- endif -%}
          {%- liquid
            assign cap = product.metafields.custom.gallery_caption.value | default: s.stage_caption
            assign float_media = nil
            if s.show_float and media_count > 2
              assign float_media = product.media[2]
            endif
          -%}
          {%- if float_media != nil and float_media.preview_image != blank -%}
            <span class="gallery__float" aria-hidden="true">{{ float_media.preview_image | image_url: width: 400 | image_tag: loading: 'lazy', widths: '200, 300, 400', sizes: '160px', alt: '' }}</span>
          {%- endif -%}
          {%- if cap != blank -%}<p class="gallery__caption">{{ cap | escape }}</p>{%- endif -%}
'''
assert anchor in t and 'gallery__chip' not in t
t = t.replace(anchor, extras + anchor, 1)

m = re.search(r'{%\s*schema\s*%}(.*){%\s*endschema\s*%}', t, re.S)
j = json.loads(m.group(1))
i = next(k for k, x in enumerate(j['settings']) if x.get('id') == 'zoom_hint')
j['settings'][i + 1:i + 1] = [
    {"type": "text", "id": "stage_chip", "label": "Chip on the main image", "default": "New season"},
    {"type": "text", "id": "stage_caption", "label": "Caption on the main image",
     "info": "Short line shown bottom-left. A product metafield custom.gallery_caption overrides it."},
    {"type": "checkbox", "id": "show_float", "label": "Float the third product image over the corner", "default": True},
]
for x in j['settings']:
    if x.get('id') == 'zoom_hint': x.pop('default', None)
t = t[:m.start(1)] + '\n' + json.dumps(j, indent=2, ensure_ascii=False) + '\n' + t[m.end(1):]
open(p, 'w', encoding='utf-8', newline='\n').write(t)
print('ok')
