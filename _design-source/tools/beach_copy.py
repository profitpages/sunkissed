"""Copy pass: inherited Pandora fashion defaults -> Sunkissed beachwear (swim, intimates, resort)."""
import os, glob
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
subs = [
    ('$75', '$120'),
    ('Not sure of your size? Our stylists can help.', 'Not sure of your size? Our fit team can help.'),
    ('Knitwear, bags and silk pieces.', 'Cover-ups, totes and sun hats.'),
    ('Coats, tailoring and occasion dresses.', 'Kaftans, linen shirts and sarongs.'),
    ('Check the spelling or try a broader word, like “dress” or “blazer”.', 'Check the spelling or try a broader word, like “bikini” or “cover-up”.'),
    ('Search dresses, tailoring, bags…', 'Search bikinis, one-pieces, cover-ups…'),
    ('<p>Dresses, tailoring and knitwear for every occasion.</p>', '<p>Swim, intimates and resort layers for every shade of escape.</p>'),
    ('<p>Fluid satins, soft tailoring and timeless shapes for the new season.</p>', '<p>Sculpting swim, seamless layers and easy linen for the new season.</p>'),
    ('Fluid satins, soft tailoring and timeless shapes.', 'Sculpting swim, seamless layers and easy linen.'),
    ('<p>Try the collection on, feel the fabrics and book a fitting with a stylist.</p>', '<p>Try the collection on, feel the fabrics and get fit advice from our team.</p>'),
    ('Slip dress, tailored blazer, ankle boots.', 'Triangle top, high-waist brief, linen shirt.'),
    ('Tarnish resistant\\nHypoallergenic\\nGift ready', 'Chlorine resistant\\nQuick drying\\nUPF 50+ fabric'),
    ('<p>Forty-five unhurried minutes with a Sunkissed stylist — in store or by video — to build a wardrobe that feels like you.</p>',
     '<p>Thirty unhurried minutes with our fit team — in store or by video — to find the swim that feels most like you.</p>'),
    ('dresses, blazers, knitwear, bags', 'bikinis, one-pieces, cover-ups, totes'),
    ('Tailoring, knitwear and accessories designed to work together.', 'Swim, intimates and resort layers designed to work together.'),
    ('"Knitwear"', '"Cover-ups"'), ('"Tailoring"', '"Resortwear"'), ('"Dresses"', '"Bikinis"'),
    ('The occasion edit', 'The resort edit'), ('Designed for your next occasion', 'Designed for your next escape'),
    ('From late dinners to unforgettable entrances', 'From first swim to last-light dinners'),
]
n = 0
for f in glob.glob('sections/*.liquid') + glob.glob('snippets/*.liquid') + ['locales/en.default.json', 'config/settings_schema.json']:
    t = open(f, encoding='utf-8').read()
    o = t
    for a, b in subs: t = t.replace(a, b)
    if t != o:
        open(f, 'w', encoding='utf-8', newline='\n').write(t); n += 1
print('changed', n)
