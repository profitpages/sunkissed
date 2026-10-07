"""Sunkissed foundation: color schemes, fonts, layout defaults (from the Canva beachwear tokens)."""
import json, os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))

SCHEMES = {
    # name: bg, text, muted, accent, card, border, button, button_label, outline, shadow
    'scheme-1': ('Ivory', '#fffaf2', '#2d1d1a', '#765e52', '#b9573f', '#fffdf8', '#dccbbb', '#2d1d1a', '#fffaf2', '#2d1d1a', '#4b2d1f'),
    'scheme-2': ('Sand', '#f1dfc8', '#2d1d1a', '#6b5246', '#b9573f', '#fffaf2', '#dcc4a6', '#2d1d1a', '#fffaf2', '#2d1d1a', '#4b2d1f'),
    'scheme-3': ('Mist', '#dcebed', '#2d1d1a', '#4f5f61', '#1f6074', '#fffaf2', '#bfd5d8', '#2d1d1a', '#fffaf2', '#2d1d1a', '#1d3a42'),
    'scheme-4': ('Terracotta', '#b9573f', '#fffaf2', '#f6dccf', '#f1dfc8', '#c4664f', '#cf7d67', '#fffaf2', '#2d1d1a', '#fffaf2', '#2d1209'),
    'scheme-5': ('Ocean', '#1f6074', '#fffaf2', '#d6e7ea', '#f3a08e', '#2a6f84', '#3c7f92', '#e96f58', '#fffaf2', '#fffaf2', '#0a2830'),
    'scheme-6': ('Espresso', '#2d1d1a', '#fffaf2', '#e9d6c4', '#f3a08e', '#3a2723', '#4d3833', '#e96f58', '#fffaf2', '#fffaf2', '#000000'),
    'scheme-7': ('Coral', '#e96f58', '#fffaf2', '#fde3dc', '#2d1d1a', '#ec7f6a', '#f09783', '#2d1d1a', '#fffaf2', '#fffaf2', '#4a1a10'),
    'scheme-8': ('Shell', '#f6eee2', '#2d1d1a', '#765e52', '#a94e39', '#fffaf3', '#ddcdbb', '#2d1d1a', '#fffaf3', '#2d1d1a', '#4b2d1f'),
}
keys = ['background', 'text', 'muted', 'accent', 'card', 'border', 'button', 'button_label', 'secondary_button_label', 'shadow']
defaults = {
    'logo_width': 150, 'wordmark_style': 'plain', 'wordmark_font': 'heading',
    'type_heading_font': 'fraunces_n4', 'type_body_font': 'work_sans_n4', 'heading_scale': 100, 'body_scale': 100,
    'title_case': 'none', 'heading_case': 'uppercase',
    'page_width': 1280, 'section_spacing': 88, 'radius_card': 24, 'radius_image': 24, 'radius_button': 40, 'button_weight': '700',
    'animations_enable': True, 'reveal_enable': True, 'parallax_enable': True, 'depth': 4, 'shadow_intensity': 70,
    'decor_enable': False, 'float_enable': False, 'grain_enable': False, 'slab_offset': 8,
    'card_style': 'boxed', 'card_ratio': 'portrait', 'card_quick_add': 'below', 'card_button': 'solid', 'card_show_type': False, 'card_show_rating': True,
    'free_shipping_threshold': 120, 'cart_reassurance': 'Free shipping over $120 · 30-day try-on returns', 'cart_gift_label': 'This order is a gift',
    'color_action': '#b9573f', 'color_action_label': '#fffaf2', 'color_accent_button': '#e96f58', 'color_accent_button_label': '#fffaf2',
    'color_linen': '#f1dfc8', 'color_blush': '#fde3dc', 'color_champagne': '#e9d6c4', 'color_stars': '#e96f58',
    'color_sale': '#b9573f', 'color_sale_text': '#fffaf2', 'color_badge_new': '#1f6074', 'color_low_stock': '#b9573f',
    'search_suggestions': 'Bikinis, One-pieces, Cover-ups, Seamless briefs',
    'swatch_enable': True,
    'swatch_map': '\n'.join([
        'Coral: #e96f58', 'Coral Glow: #e96f58', 'Terracotta: #b9573f', 'Terra: #b9573f', 'Ocean: #1f6074', 'Ocean Blue: #24647b',
        'Azure: #3b86a0', 'Espresso: #2d1d1a', 'Cacao: #5b3a2e', 'Sand: #e9d6c4', 'Ivory: #f4ecdf', 'Shell: #f6e3d8',
        'Sienna: #c49b68', 'Mist: #dcebed', 'Sage: #a5b49e', 'Black: #1d1a1a', 'White: #ffffff']),
}
labels = {'color_action': 'Button hover (terracotta)', 'color_linen': 'Image backdrop (sand)', 'color_blush': 'Shell pink', 'color_champagne': 'Driftwood',
          'color_accent_button': 'Accent button (coral)'}
sp = 'config/settings_schema.json'
d = json.load(open(sp, encoding='utf-8'))
d[0]['theme_name'] = 'Sunkissed'
d[0]['theme_author'] = 'Profit Pages'
for g in d:
    for s in g.get('settings', []):
        i = s.get('id')
        if s.get('type') == 'color_scheme_group':
            defs = {x['id']: x for x in s['definition']}
            for k, v in zip(keys, SCHEMES['scheme-1'][1:]): defs[k]['default'] = v
        if i == 'card_ratio':
            s['options'] = [{'value': 'portrait', 'label': 'Portrait 4:5 (Sunkissed)'}, {'value': 'portrait34', 'label': 'Portrait 3:4'},
                            {'value': 'classic', 'label': 'Classic (4:4.75)'}, {'value': 'square', 'label': 'Square'}, {'value': 'tall', 'label': 'Tall 2:3'}]
        if i == 'radius_button': s['info'] = '40 = pill (Sunkissed). 0 = square.'
        if i in defaults: s['default'] = defaults[i]
        if i in labels: s['label'] = labels[i]
json.dump(d, open(sp, 'w', encoding='utf-8', newline='\n'), indent=2, ensure_ascii=False)

data = {'current': dict(defaults)}
data['current'].update({'social_instagram': 'https://instagram.com', 'social_pinterest': 'https://pinterest.com', 'social_tiktok': 'https://tiktok.com'})
old = json.load(open('config/settings_data.json', encoding='utf-8'))['current']
data['current']['color_schemes'] = {sid: {'settings': {**dict(zip(keys, v[1:])), 'background_gradient': ''}} for sid, v in SCHEMES.items()}
json.dump(data, open('config/settings_data.json', 'w', encoding='utf-8', newline='\n'), indent=2, ensure_ascii=False)
print('ok')
