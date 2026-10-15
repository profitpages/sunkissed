# Sunkissed: Shopify OS 2.0 theme (swim, intimates & resortwear)

Built from the Canva site `beachwear-shopify-homepage` (home, `/page-2` product page, `/page-3` collection page). The Canva source and extracted copy are in `_design-source/`.

**The look is warm resort:**
- ivory, sand, coral, terracotta, ocean and espresso
- Fraunces titles in sentence case, Work Sans body text
- bold tracked eyebrows
- rounded cards (20–34px) and pill buttons
- soft brown-tinted shadows and a gentle lift on hover

The three Canva pages used three brand names (Sunkissed / Marea Sol / Solenne Coast), two shipping thresholds ($120 / $150) and two body fonts. The theme unifies them:
- The wordmark is your **shop name**.
- The threshold is one setting, $120.
- Work Sans is used throughout.

## 1. Install
1. *Online Store › Themes › Add theme › Upload zip*, then choose `beachwear-theme.zip`.
2. Create the menus `main-menu` (header) and `footer`.
3. Create a page with the template `page.wishlist` and pick it in *Theme settings › Wishlist*.
4. Pick collections in these sections:
   - Shoreline cards
   - Category rail
   - Best sellers tabs (until you do, the tabs show products from the whole store)
   - the collection page's category pills
5. Install a **reviews app** (Judge.me, Okendo, Shopify Product Reviews…). Star ratings and the product-page review list come only from the app; the theme never shows invented ratings.
6. Replace the placeholder illustrations with your photography.

## 2. Theme settings
- **Typography:** Fraunces + Work Sans from Shopify's font library (self-hosted WOFF2, preloaded).
- **Layout:** page width 1280px, card and image radius 24px, pill buttons (40).
- **Cards:**
  - boxed ivory cards with 4:5 images
  - a dark pill "Quick add" below
  - wishlist heart, colour swatches
  - Sale (terracotta) / New (ocean) badges
- **Colour swatches:** *Theme settings › Colour swatches* maps option names to colours (`Coral: #e96f58`, `Ocean: #1f6074`, …). Unlisted names fall back to the CSS colour name.
- **Free shipping threshold:** $120. It drives the cart progress bar.

### Colour schemes
| Scheme | Use |
|---|---|
| 1 Ivory #fffaf2 | Page background, info card |
| 2 Sand #f1dfc8 | New arrivals, journal, promo surround, product benefits, related rail |
| 3 Mist #dcebed | Shop by category, reviews, size finder |
| 4 Terracotta #b9573f | Fit band |
| 5 Ocean #1f6074 | Announcement, promo panel, "A little extra sun" pairing, collection newsletter |
| 6 Espresso #2d1d1a | Hero shade, collection banner, footer |
| 7 Coral #e96f58 | Home and product newsletter, collection editorial |
| 8 Shell #f6eee2 | Collection page background |

## 3. Pages (Canva order)

**Home:**
- **Sun hero:** full-bleed photo, warm left shade, coral sun orb, and an arch-topped cutout photo that floats over the edge.
- **Shoreline cards:** "Made for the shoreline". Three tall rounded collection cards; the middle one is raised.
- **New arrivals:** a rail on sand with arrows.
- **Slab story:** the photo rests on a coral slab ("Less fuss. More salt on your skin.").
- **Category rail:** "Shop by category" on mist.
- **Best sellers:** filter pills (All / Swim / Lingerie / Resort).
- **Fit band:** terracotta, with a floating "Measure softly · Bust · Waist · Hip" note.
- **Promo panel:** ocean, with a sun orb and a tilted photo breaking out of the panel. It can feature a product.
- **Love notes:** testimonial cards on mist. They contain placeholder text; paste real customer quotes.
- **Journal mosaic:** 6 photos, tiles 1 and 4 tall, captions on hover.
- **Care cards:** Icon columns › Style: Rounded cards.
- **Newsletter:** coral, "Take 15% off".

**Product:**
- **Gallery:**
  - sand-framed rounded thumbnails beside a rounded stage
  - a "New season" chip, a round zoom button
  - the third product image floats tilted over the corner
  - a caption chip from the setting or the metafield `custom.gallery_caption`
- **Info card:**
  - terracotta collection eyebrow, title, short description, rating from the app, hairline
  - Fraunces price
  - round colour swatches with the colour name
  - size boxes with a "Size guide" link; sold-out sizes are struck through
  - fit note from the setting or the metafield `custom.fit_note` / `custom.model_info`
  - qty, terracotta **Add to cart** with a solid offset shadow, outline **Buy it now**
- **Benefits strip** on sand.
- **"Built for the long swim":** detail accordions reading description, materials and care metafields.
- **"A little extra sun":** bought-together pairing on ocean. Sources, in order:
  - metafield `custom.frequently_bought_together`
  - picked products
  - Shopify recommendations
  - store products
- Reviews (app block).
- **Material story:** photo, ocean badge, stat tiles.
- Size finder.
- "More to meet the tide" related rail.
- Recently viewed.
- Coral newsletter.

**Collection:**
- **Banner:** breadcrumb above a rounded banner panel. The panel has a left shade, eyebrow, the collection title and description, a pill button that jumps to the products, and a tilted cutout of the collection's second product.
- **Intro row** between hairlines ("Made for salt, sun & soft landings.").
- **Category pills.**
- **Toolbar:** a rounded ivory bar with a soft shadow, showing the "N pieces" count, a pill Filters button (opens the drawer) and a pill Sort.
- **Product grid:** 4 columns with load more.
- Coral editorial split ("One top. Three moods.").
- "More to love" rail.
- Fit strip.
- Single review quote.
- Ocean newsletter.

**Welcome popup:** rounded, "Take 15% off your first sun-soaked order". It remembers dismissal for 14 days.

## 4. New sections in this theme
| Section | File |
|---|---|
| Sun hero | `sections/sun-hero.liquid` |
| Shoreline cards | `sections/shoreline-cards.liquid` |
| Slab story | `sections/slab-story.liquid` |
| Category rail | `sections/category-rail.liquid` |
| Fit band (band / compact strip) | `sections/fit-band.liquid` |
| Promo panel | `sections/promo-panel.liquid` |
| Journal mosaic | `sections/journal-mosaic.liquid` |
| Material story | `sections/material-story.liquid` |
| Collection intro | `sections/collection-intro.liquid` |

- These styles are in `assets/section-sunkissed.css`; the skin is in `assets/sunkissed.css`.

### Extra sections (added after the Canva build)
| Section | What it does | Placed on |
|---|---|---|
| Set builder | Pick a top and a bottom (from two collections), size each separately, see the set total, and add both to the bag in one click | Home |
| Coverage finder | Two pill questions (coverage, support). Shows the first result block that suits both answers, with a photo and a link to its collection | Home |
| Postcard edits | Destination edits as tilted postcards with a perforated stamp, a note and a postmark; they straighten on hover | Home |
| Packing list | A product checklist with a luggage-tag photo. Untick what you don't need; the total updates; "Add checked to bag" | Collection |
| Care ritual | Numbered swim-care steps (rinse · wash · dry flat · shade) in rounded cards joined by a wave line | Product |
| Wet & dry | A before/after slider (drag or arrow keys) comparing a piece dry and wet, with three short proof points | Product |

| Image accordion | Tall rounded photo panels; the one you hover widens to show title, text and link (stacks on phones) | *Add section* |
| Image marquee | An endless, gently tilted strip of rounded photos with caption chips; pauses on hover, still with reduced motion | *Add section* |

- Their styles are in `assets/section-sunkissed-more.css` and their JavaScript in `assets/sunkissed-sections.js`.

### General-purpose sections (all restyled for Sunkissed)
- **Content:** Video reviews (TikTok-style vertical videos with product chips and a full-screen feed), Multirow, Multicolumn, Image with text, Rich text, Editorial collage, Editorial cards, Dual banner, Slideshow, Hero, Video, Scrolling text, Countdown banner, By the numbers, Timeline, Comparison table, FAQ, Testimonials.
- **Shopping:** Press & logos, Social gallery, Shoppable gallery, Shop the look, Lookbook, Gift guide, Collection grid/mosaic/spotlight/tabs, Featured product(s), Complete the look, Recently viewed, Blog posts, Contact form, Stores.
- `assets/sunkissed-harmony.css` loads at the end of the page (after every section stylesheet). It gives these inherited sections rounded frames, pill chips, sentence-case labels and coral accents. Adding to the bag reuses the theme cart, so the drawer opens and the count updates.
- Set builder, packing list and coverage finder fill themselves from your store's products and collections until you pick your own, so they never show empty.
- All the inherited sections (size finder, lookbook, shop by colour, fit & care, FAQ, video reviews, multirow, multicolumn…) are restyled by the skin and available in *Add section*.

## 5. Metafields used (all optional)
| Metafield | Purpose |
|---|---|
| `custom.gallery_caption` (single line) | Caption chip on the product image |
| `custom.fit_note` / `custom.model_info` | Line under the size boxes |
| `custom.frequently_bought_together` (product list) | Pairing products |
| `custom.material`, `custom.care_instructions` … | Detail accordions, fit & care |

## 6. Development
- `_design-source/tools/gen_templates.py` rebuilds every JSON template and the header and footer groups from section presets. It validates that select values and blocks exist, and writes QA demo pages `index.sections-demo*.json` (git-ignored, not in the zip).
- `validate.py` checks select and range defaults.
- `foundation.py` holds the colour schemes and settings.
- `beach_copy.py` is the copy pass.
- Theme Check: no errors.
- Mobile audit at 375 and 320px: no page overflow on home, collection, product, cart and search.

## Profit Pages add-ons
Quantity breaks, bundle, reviews and cart upsells come from the store-builder kit (`scripts/theme-addons`). After regenerating templates with `gen_templates.py`, re-run `node store-builder/scripts/theme-addons/apply.cjs <this folder> <key>` so `templates/product.json` gets its quantity-breaks and bundle blocks back.

## Keeping in step with the store builder

The store builder's copy (`store-builder/themes/sunkissed/src`) is the live version. It has these, applied there:
- the hardening passes
- the theme editor in nine languages (`t:` keys, `locales/*.schema.json`)
- the add-ons kits in `scripts/theme-addons`, including the product-information blocks: Emoji benefits, Urgency text, Clickable discount, Shipping checkpoints and Quantity selector

This repo was synced from that copy on 2026-10-15.

After changing files here:
1. Commit, then import the theme: `node scripts/import-theme.mjs sunkissed ../beachwear-theme`
2. Key and translate any new editor labels:
   - `node scripts/theme-schema-i18n.mjs sunkissed`
   - `railway run node scripts/i18n-translate.mjs schema`
3. Copy `themes/sunkissed/src` back here, so the two stay identical.

Never import an older checkout of this repo: it would undo the fixes made in the app.
