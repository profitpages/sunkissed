"""Builds Sunkissed's JSON templates + header/footer groups from section presets (Canva copy).
Run: python _design-source/tools/gen_templates.py   (QA demo templates index.sections-demo*.json are git-ignored)."""
import json, os, re, glob
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))


def schema(name):
    t = open(f'sections/{name}.liquid', encoding='utf-8').read()
    return json.loads(t[t.index('{% schema %}') + 12:t.index('{% endschema %}')])


def sec(name, preset=None, settings=None, blocks=None):
    sc = schema(name)
    pr = None
    if sc.get('presets'):
        pr = next((p for p in sc['presets'] if p['name'] == preset), None) if preset else sc['presets'][0]
        assert pr is not None or preset is None, (name, preset, [p['name'] for p in sc['presets']])
    st = dict(pr.get('settings', {})) if pr else {}
    st.update(settings or {})
    st = {k: v for k, v in st.items() if v is not None}
    defs = {x['id']: x for x in sc.get('settings', []) if 'id' in x}
    bad = set(st) - set(defs)
    assert not bad, (name, bad)
    for k, v in st.items():
        if defs[k].get('type') == 'select': assert v in [o['value'] for o in defs[k]['options']], (name, k, v)
    out = {"type": name, "settings": st}
    bl = blocks if blocks is not None else (pr.get('blocks', []) if pr else [])
    if bl:
        btypes = {b['type']: {x['id']: x for x in b.get('settings', []) if 'id' in x} for b in sc.get('blocks', [])}
        out['blocks'] = {}; out['block_order'] = []
        for i, b in enumerate(bl, 1):
            assert b['type'] in btypes, (name, b['type'])
            bad = set(b.get('settings', {})) - set(btypes[b['type']])
            assert not bad, (name, b['type'], bad)
            for k, v in b.get('settings', {}).items():
                d = btypes[b['type']][k]
                if d.get('type') == 'select': assert v in [o['value'] for o in d['options']], (name, b['type'], k, v)
            bid = f"{b['type'].replace('@', '')}_{i}"
            out['blocks'][bid] = {"type": b['type'], "settings": b.get('settings', {})}
            out['block_order'].append(bid)
    return out


def write(path, secs, layout=None):
    assert len(secs) <= 25, path
    d = {"sections": {k: v for k, v in secs}, "order": [k for k, _ in secs]}
    if layout: d = {"layout": layout, **d}
    os.makedirs(os.path.dirname(path), exist_ok=True)
    json.dump(d, open(path, 'w', encoding='utf-8', newline='\n'), indent=2, ensure_ascii=False)


for f in glob.glob('templates/*.json') + glob.glob('templates/customers/*.json'):
    os.remove(f)

ALL = '/collections/all'
BEST = '/collections/all?sort_by=best-selling'
NEW = '/collections/all?sort_by=created-descending'
cat = lambda title: {"type": "collection", "settings": {"title": title}}
quote = lambda q: {"type": "testimonial", "settings": {"stars": 5, "quote": q, "author": "Customer name", "detail": "Verified buyer"}}

# ---------- HOME (Canva order) ----------
quote_s = lambda q: {"type": "testimonial", "settings": {"stars": 5, "quote": q, "author": "Customer name", "detail": "Verified purchase"}}
write('templates/index.json', [
    ("hero", sec('sun-hero')),
    ("shoreline", sec('shoreline-cards')),
    ("new_arrivals", sec('featured-products', settings={"kicker": "Just landed", "heading": "New arrivals", "text": "", "heading_align": "left", "link_label": "",
        "limit": 8, "columns": 4, "layout": "carousel", "card_style": "boxed", "image_ratio": "portrait", "card_button": "solid", "quick_add_position": "below",
        "show_rating": False, "color_scheme": "scheme-2"})),
    ("story", sec('slab-story')),
    ("categories", sec('category-rail')),
    ("best_sellers", sec('collection-tabs', settings={"kicker": "The tried-and-true", "heading": "Best sellers", "limit": 4, "columns": 4, "card_style": "bordered",
        "link_label": "Shop all", "color_scheme": "scheme-1"}, blocks=[
        {"type": "collection", "settings": {"label": "All"}}, {"type": "collection", "settings": {"label": "Swim"}},
        {"type": "collection", "settings": {"label": "Lingerie"}}, {"type": "collection", "settings": {"label": "Resort"}}])),
    ("set_builder", sec('set-builder')),
    ("fit", sec('fit-band')),
    ("coverage", sec('coverage-finder')),
    ("promo", sec('promo-panel')),
    ("postcards", sec('postcard-edits')),
    ("reviews", sec('testimonials', settings={"layout": "cards", "kicker": "Love notes", "heading": "Worn, loved, repeated", "text": "", "color_scheme": "scheme-3"}, blocks=[
        quote_s("Add a short quote from a real customer here — what they bought and how it felt to wear."),
        quote_s("Swap in another genuine review: fit, fabric, and where they wore it."),
        quote_s("A third customer voice works well here. Keep it to one or two sentences.")])),
    ("journal", sec('journal-mosaic')),
    ("care", sec('icon-columns', settings={"style": "cards", "align": "left", "bordered": False, "kicker": "Made with more care",
        "heading": "Good for your drawer, gentler on the shore", "color_scheme": "scheme-1"}, blocks=[
        {"type": "column", "settings": {"icon": "waves", "title": "Recycled stretch", "text": "Tell customers what your swim fabric is made from and why it lasts."}},
        {"type": "column", "settings": {"icon": "leaf", "title": "Lower-impact dyes", "text": "Share how your colours are developed and what you do to use less water."}},
        {"type": "column", "settings": {"icon": "heart-hand", "title": "Designed to stay", "text": "Timeless shapes, considered construction, and fewer pieces you will reach for longer."}}])),
    ("newsletter", sec('newsletter', settings={"layout": "center", "field_style": "box", "kicker": "A little something for your inbox", "heading": "Take 15% off your first sun-soaked order",
        "text": "<p>Sign up for first looks, fit notes, and coastal dispatches. No noise, just the good part.</p>", "placeholder": "Your email address", "button_label": "Unlock 15%",
        "consent": "", "color_scheme": "scheme-7"})),
])

# ---------- PRODUCT (Canva order) ----------
coll = lambda h, src, c, o=False: {"type": "row", "settings": {"heading": h, "source": src, "content": c, "open": o}}
main_blocks = [
    {"type": "kicker", "settings": {"source": "collection"}},
    {"type": "title"},
    {"type": "description", "settings": {"words": 30}},
    {"type": "rating"},
    {"type": "divider"},
    {"type": "price", "settings": {"show_stock": False, "show_rating": False}},
    {"type": "variant_picker", "settings": {"label_prefix": "Select your", "size_guide_option": "Size", "size_guide_label": "Size guide", "size_guide_title": "Size guide",
        "size_guide_text": "<p>Measure softly over bare skin or a thin layer, then match the closest row. Between sizes? Choose the larger for more coverage.</p><ul><li>XS — bust 78–81 cm · waist 60–63 cm · hip 86–89 cm</li><li>S — bust 82–86 cm · waist 64–68 cm · hip 90–94 cm</li><li>M — bust 87–91 cm · waist 69–73 cm · hip 95–99 cm</li><li>L — bust 92–97 cm · waist 74–79 cm · hip 100–105 cm</li><li>XL — bust 98–104 cm · waist 80–86 cm · hip 106–112 cm</li></ul>"}},
    {"type": "fit_note", "settings": {"text": "True to size with adjustable ties. If you are between sizes, choose the larger."}},
    {"type": "buy_buttons", "settings": {"inline_qty": True, "show_buy_now": True, "show_wishlist": False}},
    {"type": "inventory", "settings": {"show_in_stock": False, "in_stock_text": "", "threshold": 5}},
]
write('templates/product.json', [
    ("main", sec('main-product', settings={"show_breadcrumb": True, "sticky_bar": True, "thumbs_position": "left", "lifestyle_first": False, "show_badge": False,
        "show_wishlist": False, "enable_zoom": True, "zoom_hint": "", "stage_chip": "New season", "show_float": True}, blocks=main_blocks)),
    ("benefits", sec('trust-bar', settings={"show_icons": True, "caps": False, "full_width": True, "color_scheme": "scheme-2"}, blocks=[
        {"type": "item", "settings": {"icon": "sparkle", "title": "Removable soft cups", "text": ""}},
        {"type": "item", "settings": {"icon": "ties", "title": "Fully adjustable straps", "text": ""}},
        {"type": "item", "settings": {"icon": "leaf", "title": "Recycled fabric", "text": ""}},
        {"type": "item", "settings": {"icon": "waves", "title": "Chlorine-resistant finish", "text": ""}}])),
    ("details", sec('product-details', settings={"kicker": "The finer details", "heading": "Built for the long swim", "color_scheme": "scheme-1"}, blocks=[
        coll("Description", "description", "", True),
        coll("Fit & sizing", "custom", "<p>Moderate coverage with adjustable ties. If you prefer more coverage through the bust, choose the larger of two sizes.</p>"),
        coll("Materials", "materials", "<p>Fabric composition is listed on the care label.</p>"),
        coll("Care", "care", "<p>Rinse after saltwater or chlorine, hand wash cool with gentle detergent, and dry flat in shade.</p>"),
        coll("Shipping & returns", "custom", "<p>Orders ship within 1–2 business days. Unworn items with hygiene liners intact may be returned within 30 days of delivery.</p>")])),
    ("wet_dry", sec('wet-dry')),
    ("pairing", sec('frequently-bought', settings={"kicker": "Wear it with", "heading": "A little extra sun", "color_scheme": "scheme-5"})),
    ("reviews", sec('reviews', settings={"kicker": "From the shoreline", "heading": "Loved in the light", "write_label": "Write a review", "color_scheme": "scheme-1"})),
    ("materials", sec('material-story')),
    ("care", sec('care-ritual')),
    ("size_finder", sec('size-finder', settings={"kicker": "Feel-good fit", "heading": "Which size am I?", "color_scheme": "scheme-3"})),
    ("recommendations", sec('product-recommendations', settings={"intent": "related", "kicker": "Continue the story", "heading": "More to meet the tide", "limit": 8, "columns": 4,
        "layout": "carousel", "card_style": "boxed", "image_ratio": "portrait", "card_button": "solid", "show_quick_add": True, "color_scheme": "scheme-2"})),
    ("recent", sec('recently-viewed', settings={"kicker": "", "heading": "Recently viewed", "link_label": "", "color_scheme": "scheme-1"})),
    ("newsletter", sec('newsletter', settings={"layout": "center", "field_style": "box", "kicker": "", "heading": "A note from the coast",
        "text": "<p>New drops, faraway places, and a little sun in your inbox — occasionally, and always beautifully.</p>", "placeholder": "Your email address",
        "button_label": "Join the list", "consent": "", "color_scheme": "scheme-7"})),
])

# ---------- COLLECTION (Canva order) ----------
catlink = lambda l: {"type": "link", "settings": {"label": l}}
write('templates/collection.json', [
    ("banner", sec('collection-banner')),
    ("intro", sec('collection-intro')),
    ("categories", sec('category-bar', settings={"color_scheme": "scheme-8"}, blocks=[catlink(l) for l in ['All Swim', 'Bikinis', 'One-pieces', 'Cover-ups', 'Accessories']])),
    ("grid", sec('main-collection', settings={"filter_layout": "drawer", "columns": 4, "columns_mobile": "2", "card_style": "boxed", "image_ratio": "portrait",
        "quick_add_position": "below", "per_page": 12, "load_more": True, "show_density": False, "open_filters": 4, "color_scheme": "scheme-8"}, blocks=[])),
    ("editorial", sec('image-with-text', settings={"layout": "split", "image_side": "left", "placeholder_art": "sofa", "min_height": 440, "kicker": "Build your own horizon", "kicker_plain": True,
        "heading": "One top. Three moods.", "text": "<p>Meet the art of the separate: colour-forward, endlessly pairable, unmistakably yours.</p>",
        "button_label": "Shop separates", "button_link": ALL, "button_style": "solid", "color_scheme": "scheme-7", "section_scheme": "scheme-8"})),
    ("recommended", sec('featured-products', settings={"kicker": "Continue the escape", "heading": "More to love", "text": "", "heading_align": "left", "link_label": "",
        "limit": 8, "columns": 4, "layout": "carousel", "card_style": "boxed", "image_ratio": "portrait", "card_button": "solid", "show_rating": False, "color_scheme": "scheme-8"})),
    ("packing", sec('packing-list', settings={"color_scheme": "scheme-8", "card_scheme": "scheme-1"})),
    ("fit", sec('fit-band', settings={"layout": "strip", "kicker": "", "heading": "Fit, without the guesswork.",
        "text": "<p>Our swim is engineered to hold, move, and soften with wear. Use our detailed measurements to find your most natural fit.</p>",
        "button_label": "Explore the fit guide", "color_scheme": "scheme-2"})),
    ("review", sec('testimonials', settings={"layout": "single", "kicker": "Worn & adored", "heading": "", "text": "", "color_scheme": "scheme-1"}, blocks=[
        quote_s("Add a favourite line from a real customer here — one sentence about how the fit made them feel.")])),
    ("newsletter", sec('newsletter', settings={"layout": "center", "field_style": "box", "kicker": "", "heading": "Postcards from the coast.",
        "text": "<p>A little escape in your inbox: new drops, considered travel notes, and first access to seasonal edits.</p>", "placeholder": "Email address",
        "button_label": "Join us", "consent": "", "color_scheme": "scheme-5"})),
])

# ---------- Other pages ----------
write('templates/list-collections.json', [("main", sec('main-list-collections', settings={"kicker": "Discover Sunkissed", "heading": "All collections", "tile_link_label": "Explore →"}))])
write('templates/cart.json', [("main", sec('main-cart')),
    ("also", sec('featured-products', settings={"kicker": "", "heading": "You might also like", "heading_align": "left", "link_label": "", "limit": 4, "columns": 4, "card_style": "boxed", "image_ratio": "portrait"}))])
write('templates/search.json', [("main", sec('main-search'))])
write('templates/page.json', [("main", sec('main-page'))])
write('templates/page.contact.json', [("main", sec('main-page')), ("form", sec('contact-form')), ("stores", sec('boutiques'))])
write('templates/page.wishlist.json', [("main", sec('main-wishlist'))])
write('templates/blog.json', [("main", sec('main-blog'))])
write('templates/article.json', [("main", sec('main-article')),
    ("journal", sec('blog-posts', settings={"heading": "More from the journal", "kicker": "Keep reading", "link_label": ""}))])
write('templates/404.json', [("main", sec('main-404')),
    ("best", sec('featured-products', settings={"kicker": "While you're here", "heading": "Best Sellers", "heading_align": "left", "link_label": "", "card_style": "boxed", "image_ratio": "portrait", "limit": 4, "columns": 4}))])
write('templates/password.json', [("main", sec('main-password'))], layout='password')
for n, s in [("login", "main-login"), ("register", "main-register"), ("account", "main-account"), ("order", "main-order"),
             ("addresses", "main-addresses"), ("activate_account", "main-reset-password"), ("reset_password", "main-reset-password")]:
    write(f'templates/customers/{n}.json', [("main", sec(s))])

# ---------- QA demo pages ----------
optional = [s for s in sorted(os.path.basename(f)[:-7] for f in glob.glob('sections/*.liquid'))
            if not s.startswith('main-') and s not in ('header', 'footer', 'announcement-bar', 'cart-drawer', 'cart-icon-bubble',
               'predictive-search', 'quick-add', 'card-render', 'cart-recommendations')]
entries = []
for n in optional:
    sc = schema(n)
    if not sc.get('presets'): continue
    eo = sc.get('enabled_on')
    if eo and 'index' not in eo.get('templates', []): continue
    for p in sc['presets']:
        key = re.sub(r'[^a-z0-9]+', '_', (n + '_' + p['name']).lower())[:40]
        entries.append((key, sec(n, p['name'])))
for i in range(0, len(entries), 25):
    write(f'templates/index.sections-demo{"" if i == 0 else "-" + str(i // 25 + 1)}.json', entries[i:i + 25])
print('demo sections:', len(entries))

# ---------- Header & footer groups ----------
hg = {"type": "header", "name": "Header group", "sections": {
    "announcement": {"type": "announcement-bar", "blocks": {
        "a1": {"type": "announcement", "settings": {"text": "Free shipping on orders over $120 · The high summer edit is here", "link": "", "icon": "sparkle"}},
        "a2": {"type": "announcement", "settings": {"text": "30-day try-on returns on swim and intimates", "link": "", "icon": "return"}}},
        "block_order": ["a1", "a2"], "settings": {"enable": True, "color_scheme": "scheme-5", "caps": False, "interval": 5}},
    "header": {"type": "header", "settings": {"menu": "main-menu", "logo_position": "left", "nav_style": "plain", "sticky": True, "mega_images": True, "cart_style": "icon",
        "show_search": True, "show_account": True, "show_wishlist": True, "color_scheme": "scheme-1", "menu_scheme": "scheme-1",
        "sheet_note": "Free shipping on orders over $120."}}},
    "order": ["announcement", "header"]}
json.dump(hg, open('sections/header-group.json', 'w', encoding='utf-8', newline='\n'), indent=2, ensure_ascii=False)
fg = {"type": "footer", "name": "Footer group", "sections": {"footer": {"type": "footer", "blocks": {
    "shop": {"type": "menu", "settings": {"heading": "Shop", "menu": "main-menu"}},
    "help": {"type": "menu", "settings": {"heading": "Help", "menu": "footer"}},
    "about": {"type": "menu", "settings": {"heading": "About", "menu": "footer"}},
    "contact": {"type": "newsletter", "settings": {"heading": "Follow the sun", "text": "<p>Slow mornings, saltwater, and pieces made to live in.</p>"}}},
    "block_order": ["shop", "help", "about", "contact"],
    "settings": {"color_scheme": "scheme-6", "blurb": "<p>Swim, intimates, and easy resort layers for days that begin with the sea.</p>", "show_social": True,
                 "show_country": True, "show_language": True, "show_policies": True, "show_payment": True}},
    "welcome": sec('welcome-popup')}, "order": ["footer", "welcome"]}
json.dump(fg, open('sections/footer-group.json', 'w', encoding='utf-8', newline='\n'), indent=2, ensure_ascii=False)
print(sorted(os.listdir('templates')))
