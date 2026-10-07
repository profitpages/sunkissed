"""Rewrites the PRODUCT block of gen_templates.py (Canva info column + extra sections). Run once, then run gen_templates.py."""
import os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
p = '_design-source/tools/gen_templates.py'
t = open(p, encoding='utf-8').read()
a = t.index('# ---------- PRODUCT ----------')
b = t.index('# ---------- COLLECTION ----------')
new = r'''# ---------- PRODUCT ----------
coll = lambda h, src, c: {"type": "collapsible", "settings": {"heading": h, "source": src, "content": c}}
q = lambda qq, aa: {"type": "question", "settings": {"question": qq, "answer": aa}}
main_blocks = [
    {"type": "kicker", "settings": {"source": "collection"}},
    {"type": "title"},
    {"type": "price", "settings": {"show_stock": False, "show_rating": True}},
    {"type": "description"},
    {"type": "divider"},
    {"type": "variant_picker", "settings": {"label_prefix": "Select", "size_guide_option": "Size", "size_guide_label": "Size guide", "size_guide_title": "Size guide",
        "size_guide_text": "<p>Take your regular size for a close, fluid fit. Between sizes? Size up for a relaxed drape.</p><ul><li>XS — bust 80 cm · waist 62 cm · hip 88 cm</li><li>S — bust 84 cm · waist 66 cm · hip 92 cm</li><li>M — bust 88 cm · waist 70 cm · hip 96 cm</li><li>L — bust 94 cm · waist 76 cm · hip 102 cm</li><li>XL — bust 100 cm · waist 82 cm · hip 108 cm</li></ul><p>Use the size finder further down this page to match your measurements.</p>"}},
    {"type": "divider"},
    {"type": "buy_buttons", "settings": {"inline_qty": True, "show_buy_now": False, "show_wishlist": True}},
    {"type": "inventory", "settings": {"show_in_stock": False, "in_stock_text": "", "threshold": 5}},
    coll("Delivery", "shipping", "<p>Free shipping on orders over $75. Orders are carefully packed and dispatched within 1–2 business days.</p>"),
    coll("Returns", "custom", "<p>Returns are accepted within 30 days of delivery, provided your piece is unworn and returned with original tags.</p>"),
    coll("Garment care", "care", "<p>Follow the care label inside the garment. Steam gently and store on a padded hanger.</p>"),
    coll("Product details", "description", ""),
    coll("Materials", "materials", "<p>Fabric composition is listed on the care label.</p>"),
    coll("Fit & sizing", "custom", "<p>See the size guide for measurements. Model information is shown in the product description where available.</p>"),
]
write('templates/product.json', [
    ("main", sec('main-product', settings={"show_breadcrumb": True, "sticky_bar": True, "thumbs_position": "left", "lifestyle_first": False, "show_badge": False, "show_wishlist": False, "enable_zoom": True}, blocks=main_blocks)),
    ("fit_care", sec('fit-care')),
    ("bought_together", sec('frequently-bought')),
    ("trust", sec('trust-bar', settings={"show_icons": True, "caps": True, "full_width": True, "color_scheme": "scheme-3"}, blocks=[
        {"type": "item", "settings": {"icon": "truck", "title": "Free shipping over $75", "text": ""}},
        {"type": "item", "settings": {"icon": "return", "title": "30-day returns", "text": ""}},
        {"type": "item", "settings": {"icon": "shield-check", "title": "Secure payment", "text": ""}},
        {"type": "item", "settings": {"icon": "headphones", "title": "Stylist support", "text": ""}}])),
    ("promo", sec('image-with-text', settings={"layout": "split", "image_side": "left", "placeholder_art": "sofa", "min_height": 440, "kicker": "The Occasion Edit", "kicker_plain": True,
        "heading": "Designed for your next occasion", "text": "<p>From late dinners to unforgettable entrances, discover pieces that turn getting dressed into a ritual.</p>",
        "button_label": "Discover the edit", "button_link": ALL, "button_style": "solid", "color_scheme": "scheme-7", "section_scheme": "scheme-1"})),
    ("complete_look", sec('complete-the-look', settings={"kicker": "Styling notes", "heading": "Complete the look", "text": "", "link_label": "", "limit": 4, "columns": 4,
        "image_ratio": "portrait34", "show_bundle": False, "show_quick_add": True, "color_scheme": "scheme-1"})),
    ("lookbook", sec('lookbook', settings={"kicker": "Styled by us", "heading": "Ways to wear it", "columns": 3, "color_scheme": "scheme-1"})),
    ("size_finder", sec('size-finder', settings={"kicker": "Find your fit", "heading": "Which size am I?", "color_scheme": "scheme-3"})),
    ("reviews", sec('reviews', settings={"kicker": "Worn and loved", "heading": "Customer reviews", "write_label": "Write a review", "color_scheme": "scheme-1"})),
    ("faq", sec('faq', settings={"kicker": "Good to know", "heading": "Questions, answered", "text": "", "layout": "side", "style": "plus", "align": "left", "color_scheme": "scheme-1"}, blocks=[
        q("How does this piece fit?", "<p>Our pieces are cut for a close, fluid fit. Use the size guide or the size finder on this page — and if you are between sizes, size up for a relaxed drape.</p>"),
        q("When will my order arrive?", "<p>Orders are dispatched within 1–2 business days. Shipping is free on orders over $75.</p>"),
        q("Can I return or exchange it?", "<p>Yes. Return unworn pieces with their original tags within 30 days of delivery.</p>"),
        q("How should I care for it?", "<p>Follow the care label inside the garment. Steam rather than iron delicate fabrics, and store on a padded hanger.</p>")])),
    ("recommendations", sec('product-recommendations', settings={"intent": "related", "kicker": "You may also like", "heading": "More to discover", "limit": 4, "columns": 4,
        "layout": "grid", "card_style": "plain", "image_ratio": "portrait34", "show_quick_add": True, "color_scheme": "scheme-1"})),
    ("recent", sec('recently-viewed', settings={"kicker": "", "heading": "Recently viewed", "link_label": "", "color_scheme": "scheme-1"})),
    ("newsletter", sec('newsletter', settings={"layout": "split", "field_style": "line", "kicker": "A note from Pandora Fashi", "heading": "Get 10% off your first order",
        "text": "", "placeholder": "Your email address", "button_label": "Subscribe", "color_scheme": "scheme-6"})),
])

'''
t = t[:a] + new + t[b:]
open(p, 'w', encoding='utf-8', newline='\n').write(t)
print('ok')
