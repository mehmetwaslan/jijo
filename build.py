import math, random
#!/usr/bin/env python3
"""Static build of the Jijo Coffee site.

python3 build.py                 -> builds for a root domain (Cloudflare Pages)
BASE=/jijo python3 build.py      -> builds for a sub-path preview
NOINDEX=1 python3 build.py       -> adds noindex (preview builds); the live site is built without it
"""
import os, html

BASE = os.environ.get('BASE', '').rstrip('/')
NOINDEX = os.environ.get('NOINDEX') == '1'
ORIGIN = 'https://jijocoffee.co.uk'
SITEMAP = []
OUT = os.path.dirname(os.path.abspath(__file__))
SITE = 'Jijo Coffee'
OPENING = 'Opening in London in 2027'

import json, hashlib
VER = hashlib.md5(b''.join(open(os.path.join(OUT, f), 'rb').read() for f in ('jijo.css', 'marla.css', 'site.js', 'assets/media/espresso-bar.svg', 'assets/media/brew-bar.svg', 'assets/media/signature-drinks.svg', 'assets/media/tea-bar.svg', 'assets/hedgehog.svg', 'assets/hedgehog-cream.svg', 'assets/logo-hog-cream.svg', 'assets/logo-word-cream.svg', 'assets/logo.svg', 'assets/mark.svg', 'assets/shop/mug.svg'))).hexdigest()[:8]
POSTS = json.load(open(os.path.join(OUT, 'journal.json'), encoding='utf-8'))
JOURNAL = all(os.path.exists(os.path.join(OUT, 'assets/journal', p['photos'][0]['file'])) for p in POSTS)
NAV = [('Menu', 'menu'), ('Our story', 'story'), ('Experiences', 'experiences'), ('Shop', 'shop')] + ([('Journal', 'journal')] if JOURNAL else [])


def u(path=''):
    return (BASE + '/' + path) if path else (BASE + '/')


def hog_inline():
    # the logo hedgehog inline, so its four legs can move while it walks
    s = open(os.path.join(OUT, 'assets/logo-hog-cream.svg'), encoding='utf-8').read()
    s = s.replace(' width="1200" height="1200"', ' width="112" height="112" focusable="false"')
    for x, cls in (('M132.0 207.0', 'lg la'), ('M150.0 207.0', 'lg lb'), ('M236.0 207.0', 'lg lb'), ('M254.0 207.0', 'lg la')):
        assert f'<path d="{x}' in s
        s = s.replace(f'<path d="{x}', f'<path class="{cls}" d="{x}')
    return s.replace('\n', '')


def _ground(f):
    # height of the hand-drawn ground line (px, down is positive) at fraction f of the walk
    # flat: the line is straight, only the hand wobble of the stroke remains
    return 0.0


def _walk_f(t):
    # where the hedgehog is (fraction of the walk) at t percent of the loop; mirrors @keyframes logoWalk
    if t <= 16: return .344 * t / 16
    if t <= 19: return .344
    if t <= 49.5: return .344 + .656 * (t - 19) / 30.5
    if t <= 72: return 1 - .479 * (t - 49.5) / 22.5
    if t <= 75: return .521
    if t <= 99.5: return .521 * (1 - (t - 75) / 24.5)
    return 0.0


def hog_ground():
    rnd = random.Random(7)
    pts = []
    for i in range(0, 108):
        f = i / 100
        pts.append('%d %.1f' % (i * 10, _ground(min(f, 1.0)) + rnd.uniform(-.45, .45)))
    line = ('<svg class="hogground" viewBox="0 -8 1000 48" preserveAspectRatio="none" aria-hidden="true" focusable="false">'
            '<path d="M' + ' L'.join(pts) + '" fill="none" stroke="#f7f1e8" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round" vector-effect="non-scaling-stroke"/></svg>')
    ts = sorted(set(list(range(0, 100)) + [16, 19, 49.5, 72, 75, 99.5, 100]))
    kf = ''.join('%s%%{transform:translateY(calc(%.1fpx*var(--a)))}' % (('%g' % t), _ground(_walk_f(t))) for t in ts)
    return line, '<style>@keyframes logoRoam{' + kf + '}</style>'


def brand_img(slug):
    alt = f'{SITE} logo: a hand-drawn hedgehog above the word jijo'
    if slug != '':
        return f'<img src="{u('assets/logo-cream.svg')}" alt="{alt}" width="112" height="112">'
    return (f'<img src="{u('assets/logo-word-cream.svg')}?v={VER}" alt="{alt}" width="112" height="112">'
            f'{hog_ground()[0]}<span class="hogstep" aria-hidden="true"><span class="hogy">{hog_inline()}</span></span>{hog_ground()[1]}')


def page(slug, title, desc, body, hero=None, current=None, extra_head=''):
    nav = ('<a href="%s"%s>Home</a>' % (u(), ' aria-current="page"' if slug == '' else '')) + ''.join('<a href="%s"%s>%s</a>' % (u(s), ' aria-current="page"' if s == current else '', n) for n, s in NAV)
    noidx = NOINDEX or slug == '404'
    canon = ORIGIN + '/' + slug
    robots = '<meta name="robots" content="noindex">' if noidx else f'<link rel="canonical" href="{canon}">\n<meta property="og:url" content="{canon}">'
    if not noidx:
        SITEMAP.append(canon)
    head = f'''<!doctype html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
{robots}
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:type" content="website">
<meta property="og:image" content="{ORIGIN}/assets/og.png?v={VER}">
<meta name="theme-color" content="#85431E">
<link rel="icon" href="{u('assets/icon-32.png')}?v={VER}" sizes="32x32">
<link rel="icon" href="{u('assets/mark.svg')}?v={VER}" type="image/svg+xml">
<link rel="apple-touch-icon" href="{u('assets/icon-180.png')}?v={VER}">
<link rel="stylesheet" href="{u('fonts.css')}?v={VER}">
<link rel="stylesheet" href="{u('fonts2.css')}?v={VER}">
<link rel="stylesheet" href="{u('marla.css')}?v={VER}">
<link rel="stylesheet" href="{u('jijo.css')}?v={VER}">
{extra_head}
</head>
<body>
<header class="site-header">
  <a class="brand{' walk' if slug == '' else ''}" href="{u()}" aria-label="{SITE} home">{brand_img(slug)}</a>
  <button class="menu-toggle" aria-expanded="false" aria-controls="nav">Menu</button>
  <nav class="pill" id="nav">{nav}</nav>
</header>
'''
    cols = ''.join('<a href="%s">%s</a>' % (u(sl), n) for n, sl in NAV)
    foot = f'''
<footer><div class="in">
  <div class="f-top"><h3 class="f-h">{OPENING}</h3><a class="f-cta" href="{u('story')}">Our story</a></div>
  <p class="f-p">We are choosing our first home now. The address and the opening date will be announced here first.</p>
  <div class="f-box">
    <div class="f-tagwrap"><a href="{u()}"><img src="{u('assets/logo-cream.svg')}" alt="{SITE} logo" width="96" height="96" loading="lazy"></a>
      <p class="f-tag">Specialty coffee, fresh pastries and a place to sit.</p></div>
    <div class="f-col"><h4>Jijo</h4><a href="{u()}">Home</a>{cols}</div>
    <div class="f-col"><h4>Menu</h4><a href="{u('menu#espresso')}">Espresso bar</a><a href="{u('menu#brew')}">Brew bar</a><a href="{u('menu#signature')}">Signature drinks</a><a href="{u('menu#tea')}">Tea bar</a><a href="{u('menu#food')}">Something to eat</a></div>
    <div class="f-col"><h4>Follow</h4><a href="https://www.instagram.com/jijocoffee/" rel="noopener">Instagram</a><a href="https://www.facebook.com/jijocoffee" rel="noopener">Facebook</a></div>
  </div>
  <div class="f-bot"><p>&copy; 2026 {SITE}</p><p class="s">Stonework and installation by <a href="https://marlastone.co.uk" rel="noopener">Marla Stone London</a></p></div>
</div></footer>
<script src="{u('site.js')}?v={VER}" defer></script>
</body>
</html>
'''
    path = os.path.join(OUT, 'index.html' if slug == '' else slug + '.html')
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(head + (hero or '') + '<main class="hm" id="main-start">' + body + '</main>' + foot)


def exists(rel):
    return os.path.exists(os.path.join(OUT, rel))


SCRL = '<a class="scrl" href="#main-start" aria-label="Scroll down"><svg viewBox="0 0 24 24" width="30" height="30" fill="none" stroke="#fff" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M12 4v15M5.5 12.5 12 19l6.5-6.5"/></svg></a>'


def small_hero(eyebrow, title, sub, img=None, alt='', pos='50% 50%', strip='', video=None):
    if video:
        return f'''<div class="hero cover tall full vid"><video autoplay muted loop playsinline webkit-playsinline disablepictureinpicture disableremoteplayback preload="auto" poster="{u(video[1])}" aria-label="{html.escape(alt)}"><source src="{u(video[0])}" type="video/mp4"></video>
  <div class="hero-copy"><h1>{title}</h1><p>{sub}</p></div>{strip}{SCRL}
</div>'''
    if img and exists(img):
        return f'''<div class="hero cover tall full" style="--pos:{pos}"><img src="{u(img)}" alt="{html.escape(alt)}" width="1536" height="1024" fetchpriority="high">
  <div class="hero-copy"><h1>{title}</h1><p>{sub}</p></div>{strip}{SCRL}
</div>'''
    return f'''<div class="hero tall plain">
  <div class="hero-copy"><h1>{title}</h1><p>{sub}</p></div>
</div>'''


def media(name):
    return u('assets/media/' + name)


# ---------------------------------------------------------------- home
home_hero = f'''<div class="hm-hero">
  <video autoplay muted loop playsinline webkit-playsinline disablepictureinpicture disableremoteplayback preload="auto" poster="{media('hero.jpg')}" aria-hidden="true"><source src="{media('hero.mp4')}" type="video/mp4"></video>
  <div class="hm-copy mid"><p class="k">SPECIALTY COFFEE &middot; LONDON</p><p class="big">Brewing for the community</p>
  <p class="s">Careful coffee, fresh pastries and a calm room to sit in. {OPENING}</p></div>{SCRL}
</div>'''

cards = [
    ('Espresso bar', 'Hot and iced', 'The classics, made properly', ['Flat white', 'Latte', 'Cortado', 'Mocha'], 'espresso-bar.svg', 'Line drawing of the Jijo espresso bar: an espresso machine pulling a shot and milk poured into a flat white', 'menu#espresso'),
    ('Brew bar', 'Slow coffee', 'One cup at a time', ['V60', 'Chemex', 'AeroPress', 'Cold brew'], 'brew-bar.svg', 'Line drawing of the Jijo brew bar: a gooseneck kettle pouring into a V60, with a Chemex and two glasses of filter coffee', 'menu#brew'),
    ('Signature drinks', 'Seasonal', 'Changes with the weather', ['Matcha latte', 'Iced latte', 'Lemonade'], 'signature-drinks.svg', 'Line drawing of Jijo signature drinks: lemonade, a latte and matcha being poured into a cup', 'menu#signature'),
    ('Tea bar', 'Loose leaf', 'Black, green and herbal', ['Oolong', 'Herbal infusions', 'Iced tea'], 'tea-bar.svg', 'Line drawing of the Jijo tea bar: a glass teapot, two cups of tea and lemon slices', 'menu#tea'),
]
card_html = ''.join(
    f'<a class="hm-proj" href="{u(h)}"><span class="hm-ph"><img src="{media(img)}?v={VER}" alt="{alt}" loading="lazy" width="1200" height="900"><em>{tag}</em></span>'
    f'<div><h3>{t}</h3><p class="loc">{loc}</p><p class="ch">' + ''.join(f'<i>{c}</i>' for c in chips) + '</p></div></a>'
    for t, tag, loc, chips, img, alt, h in cards)

home = f'''
<div class="hm-band"><img src="{media('dark-emperador-marble.webp')}" alt="" width="1920" height="1080"><div><h1>SPECIALTY COFFEE SHOP OPENING IN LONDON</h1>
<p>Coffee people know and love, made carefully, with room to sit and art on the walls.</p></div></div>

<section class="hm-feat v2" id="welcome">
  <div class="hm-h2"><h2>All Fresh, All For You</h2>
  <p>Espresso done properly, filter brewed by hand, matcha and iced drinks all year, and loose-leaf tea. The pastries are fresh every morning and the sandwiches are made the same day.</p></div>
  <div class="hm-projs">{card_html}</div>
  <p class="sv-links c pjb"><a class="sv-all" href="{u('menu')}">Full menu <span aria-hidden="true">&rarr;</span></a></p>
</section>

<div class="hogtrack"><div class="hm-green hog-on"><img class="hogw" src="{u('assets/hedgehog.svg')}" alt="" width="92" height="48" loading="lazy"><p>CURIOUS WHAT WE WILL BE POURING?</p><a class="hbtn" href="{u('menu')}">SEE THE MENU</a></div></div>

<section class="hm-split">
  <div class="img"><img src="{media('jijo-logo-takeaway-cup.webp')}" alt="Hands holding a Jijo Coffee takeaway cup with the hedgehog logo" width="1536" height="1024" loading="lazy"></div>
  <div class="txt"><p class="kick">Our name</p><h2>Jijo Means Hedgehog</h2>
  <p>The small animal in our logo, and the temperament we aim for: unhurried, attentive and at home in its own neighbourhood. A coffee shop should belong to its street the same way.</p>
  <ul>
    <li>Careful coffee<small>Beans from roasters who can tell us where they came from.</small></li>
    <li>Somewhere to stay<small>Seats you can settle into, natural stone and warm light. Laptops and dogs welcome.</small></li>
    <li>A room for the neighbourhood<small>Local artists on the walls, a long table to share, tastings and workshops in the evenings.</small></li>
  </ul></div>
</section>
'''
page('', 'Jijo Coffee | Specialty coffee shop opening in London', 'Jijo is a specialty coffee shop opening in London in 2027: careful espresso and filter coffee, matcha, fresh pastries and a calm place to sit.', home, home_hero)

# ---------------------------------------------------------------- menu
# Layout follows the old site's menu: two columns, a line under each group title, name + price, a line of copy, diet tags.
# Coffee, pastry and sandwich prices are the business plan's averages rounded to menu prices.
V, VG = 'Vegetarian', 'Vegan'
MENU = [
 ('espresso', 'Espresso bar', 'Eternal love for coffee', [
  ('Espresso', 'We all come from it.', [('Single', '3.20'), ('Double', '3.60')], []),
  ('Americano', 'Espresso, but with commitment issues. Just add water, and suddenly it is ready to stay a while.', '4.10', [VG]),
  ('Cortado', 'Espresso that has found its soulmate: milk. Short, sweet and never too much.', '4.20', []),
  ('Flat white', 'A double shot under a thin layer of silky milk. The one to order when you want to taste the coffee.', '4.60', []),
  ('Latte', 'More milk, more time. Hot or iced.', '4.50', []),
  ('Cappuccino', 'Thirds, the classic way: espresso, milk and a proper foam.', '4.50', []),
  ('Mocha', 'Espresso and real chocolate, for the days that need both.', '4.90', []),
 ]),
 ('brew', 'Brew bar', 'One cup at a time', [
  ('V60', 'Poured by hand over a single origin. Takes three minutes and is worth all of them.', '5.00', [VG]),
  ('Chemex', 'A clean, bright pot to share between two.', '8.00', [VG]),
  ('AeroPress', 'Full-bodied and quick, the travelling brewer\'s favourite.', '4.80', [VG]),
  ('Batch brew', 'Today\'s filter, ready when you are in a hurry.', '3.80', [VG]),
  ('Cold brew', 'Steeped slowly overnight, served over ice.', '4.80', [VG]),
 ]),
 ('signature', 'Signature drinks', 'Hot and cold', [
  ('Matcha latte', 'Ceremonial-grade matcha whisked to order. Hot or iced.', '5.20', []),
  ('Iced latte', 'On the menu all year, whatever the London weather says.', '5.20', []),
  ('Hot chocolate', 'Made with real chocolate, not powder.', '4.20', [V]),
  ('Lemonade', 'Pressed lemons, a little mint, a lot of ice.', '4.00', [VG]),
  ('Smoothie', 'Fruit, blended to order.', '5.20', [VG]),
 ]),
 ('tea', 'Tea bar', 'Loose leaf, properly brewed', [
  ('Loose-leaf tea', 'Black, green or oolong, served in a pot.', '3.60', [VG]),
  ('Herbal infusion', 'Caffeine-free and calming.', '3.60', [VG]),
  ('Iced tea', 'Brewed in-house, lightly sweetened.', '3.80', [VG]),
 ]),
 ('food', 'Something to eat', 'Fresh and tasty', [
  ('Croissant', 'Baked every morning. Butter, and plenty of it.', '3.90', [V]),
  ('Cinnamon roll', 'Soft, sticky and best eaten warm.', '4.70', [V]),
  ('Simit', 'The sesame ring of Istanbul mornings. Crisp outside, chewy inside.', '3.50', [VG]),
  ('B&ouml;rek', 'Layers of thin pastry with cheese or spinach.', '5.50', [V]),
  ('Baklava', 'Pistachio, butter and syrup. Two pieces and a strong coffee.', '4.50', [V]),
  ('Sandwiches', 'Made the same day on fresh bread.', [('Cheese', '6.20'), ('Chicken', '6.10'), ('Veggie', '5.40')], []),
 ]),
]


def mitem(n, d, price, tags):
    if isinstance(price, list):
        top = ''
        sizes = '<dl>' + ''.join(f'<div><dt>{a}</dt><dd>&pound;{b}</dd></div>' for a, b in price) + '</dl>'
    else:
        top = f'<span class="pr">&pound;{price}</span>'
        sizes = ''
    t = '<p class="ch">' + ''.join(f'<i>{x}</i>' for x in tags) + '</p>' if tags else ''
    slug = n.lower().replace('&ouml;', 'o').replace(' ', '-')
    ico = f'<img class="mico" src="{u('assets/menu/' + slug + '.svg')}" alt="" width="92" height="92" loading="lazy">' if exists('assets/menu/' + slug + '.svg') else ''
    return f'<li{' class="has-ico"' if ico else ''}><div class="mtx"><div class="mh"><b>{n}</b>{top}</div><p>{d}</p>{sizes}{t}</div>{ico}</li>'


def mgroup(g):
    return f'<div class="mgroup" id="{g[0]}"><h2>{g[1]}</h2><p class="msub">{g[2]}</p><ul class="mlist">' + ''.join(mitem(*i) for i in g[3]) + '</ul></div>'


menu = f'''
<section class="menu2">
  <div class="mcol">{mgroup(MENU[0])}{mgroup(MENU[3])}</div>
  <div class="mcol">{mgroup(MENU[1])}{mgroup(MENU[2])}{mgroup(MENU[4])}</div>
</section>
<p class="hogline"><img src="{u('assets/hedgehog.svg')}" alt="" width="110" height="58" loading="lazy"></p>
<p class="mnote">Oat, soy and other plant-based milks are available for every drink. Please tell us about any allergies before you order. Prices are our opening guide and include VAT.</p>
'''
page('menu', 'Menu | Jijo Coffee, London', 'The Jijo Coffee menu: espresso, hand-brewed filter coffee, matcha and iced drinks, loose-leaf tea, fresh pastries and sandwiches.', menu,
     small_hero('Menu', 'What we serve', 'Coffee first, and something good to go with it.', 'assets/media/hero-menu-coffee-pastries.webp', 'Flat white, latte and cappuccino with fresh pastries on the counter, from the Jijo Coffee menu',
                strip='<nav class="ct-strip mstrip" aria-label="Menu sections">' + ''.join(f'<a href="#{g[0]}">{g[1]}</a>' for g in MENU) + '</nav>'), 'menu')

# ---------------------------------------------------------------- story
story = f'''
<section class="ab-intro"><div><p class="kick">Our story</p><h2>About Jijo Coffee</h2>
<p>Jijo began with a conviction about what a coffee shop is for. A good caf&eacute; is one of the few rooms left in a city where people who live side by side actually meet: the regular and the newcomer, the freelancer and the retired teacher, the artist and the person who has never bought a painting. The coffee is what brings them in. The room, and the people in it, are why they stay.</p>
<p>So we are building ours around its community. The coffee is specialty grade and made with care, because that is the least a guest deserves. The walls are given to local artists, the long table is there to be shared, and the evenings belong to tastings, workshops and whatever our neighbours want to bring through the door.</p>
<p>Our name means hedgehog: small, unhurried and quietly attentive, an animal that does its best work without making a fuss. It is the temperament we aim for behind the bar, from the first <a href="{u('menu#espresso')}">flat white</a> of the morning to the last pour at the <a href="{u('menu#brew')}">slow bar</a>.</p></div>
<img src="{u('assets/logo.svg')}?v={VER}" alt="The Jijo Coffee logo: a hand-drawn hedgehog above the word jijo on an earth-brown square" width="1200" height="1200" loading="lazy"></section>

<section class="ab-resp jj"><div class="top"><h2>How We Make Coffee</h2><p>Good coffee is mostly a matter of not rushing and not cutting corners. We weigh every dose, taste every morning before the doors open, and would rather make you one cup you remember than two you forget.</p></div>
<div class="cols"><div><h3>Brewing</h3><p>The classics from the espresso machine, and six ways to brew by hand: V60, Chemex, AeroPress, French press, syphon and a batch brewer for when you are in a hurry.</p></div>
<div><h3>Sourcing</h3><p>Our beans come from roasters who trade fairly and can trace every bag to its farm. Packaging is compostable wherever we can manage it.</p></div>
<div><h3>Baking</h3><p>Pastries arrive fresh each morning and sandwiches are made the same day. Simit, b&ouml;rek and baklava sit beside the croissants, because they belong with coffee too.</p></div></div></section>

<section class="ab-atelier"><p class="kick">The room</p><h2>A Place Built to Stay In</h2>
<div class="txt"><p><strong>Designed In-House</strong></p><p>Jijo is designed by its founder, an architectural designer, rather than by a shopfitting catalogue. The floors, walls and counter are natural stone, cut and installed by <a href="https://marlastone.co.uk" rel="noopener">Marla Stone London</a>, with warm timber, soft light and seats you can settle into.</p>
<p><strong>Room to Sit, Room to Work</strong></p><p>There are tables for two, a long table for everyone else, sockets where you need them and no one hurrying you out. Laptops and dogs are welcome. So is doing nothing at all for an hour.</p>
<p><strong>Walls That Belong to Local Artists</strong></p><p>The walls are a small gallery. A new local artist shows every few weeks, each with an opening evening, and the work is sold directly by the artist. See what else happens here on the <a href="{u('experiences')}">experiences</a> page.</p>
<p><strong>A Community, Not a Customer Base</strong></p><p>A neighbourhood caf&eacute; earns its place one regular at a time. We want to know your name and your order, keep our prices fair, buy from the bakers and makers around us, and open our doors to the groups that hold a street together: the book club, the running club, the school fundraiser. In ten years we would like to be the place people cannot imagine the street without.</p></div>
<a class="hbtn" href="{u('menu')}">SEE THE MENU</a>
<p class="sig"><span>Jijo Coffee is a specialty coffee shop opening in London in 2027.</span></p></section>
'''
QSTATS = '<div class="qstats" aria-label="Jijo Coffee in numbers"><div><b>6</b><i></i><span>Ways to brew</span></div><div><b>26</b><i></i><span>On the menu</span></div><div><b>4</b><i></i><span>Bars</span></div><div><b>1</b><i></i><span>Hedgehog</span></div><div><b>2027</b><i></i><span>Opening in London</span></div></div>'
page('story', 'Our story | Jijo Coffee, London', 'Jijo Coffee is a community coffee shop opening in London in 2027: specialty coffee made with care, local art on the walls and a room built for its neighbourhood.', story,
     small_hero('Our story', 'We are what we do', 'Specialty coffee, a considered room, and the community that gathers in it.', 'assets/media/hero-story.webp', 'Jijo Coffee interior: stone counter, wooden chairs and a wall of framed art by local artists', strip=QSTATS), 'story')

# ---------------------------------------------------------------- experiences
exp = f'''
<section class="hm-feat v2">
  <div class="hm-h2"><h2>More Than a Cup</h2>
  <p>A coffee shop is a room first. Ours is built for evenings as well as mornings: small classes at the brew bar, tastings around one table, and a wall that changes every few weeks.</p></div>
</section>

<section class="hm-split">
  <div class="img"><img src="{media('workshop-aeropress.webp')}" alt="Pressing an AeroPress into a cup at a Jijo Coffee home-brewing workshop" width="1536" height="1024" loading="lazy"></div>
  <div class="txt"><p class="kick">Workshops</p><h2>Learn to Brew at Home</h2>
  <p>Hands-on classes for six people at the brew bar. You make every cup yourself and leave with a recipe that works in your own kitchen.</p>
  <ul>
    <li>V60 from scratch<small>Grind, ratio and pour, until the cup tastes the way you want it.</small></li>
    <li>AeroPress and French press<small>Two forgiving brewers and how to get the best from each.</small></li>
    <li>Milk and latte art<small>Steaming, texture and a first heart in the cup.</small></li>
  </ul></div>
</section>

<section class="hm-split rev">
  <div class="img"><img src="{media('tasting-roast-levels.webp')}" alt="Light, medium and dark roast coffee beans side by side at a Jijo Coffee tasting" width="1536" height="1024" loading="lazy"></div>
  <div class="txt"><p class="kick">Tastings</p><h2>One Coffee, Three Ways</h2>
  <p>Small evening sessions around one table. We brew the same coffee by different methods, then different coffees by the same method, and talk about why they taste the way they do.</p>
  <ul>
    <li>Origins side by side<small>Ethiopia next to Colombia next to Brazil, in plain language.</small></li>
    <li>Roast levels<small>What light, medium and dark really change in the cup.</small></li>
    <li>Coffee and pastry<small>Which coffee goes with simit, b&ouml;rek or baklava, and why.</small></li>
  </ul></div>
</section>

<div class="hm-green"><p>FIRST DATES ANNOUNCED WHEN WE OPEN IN 2027</p><a class="hbtn" href="{u('menu')}">SEE THE MENU</a></div>

<section class="hm-feat v2">
  <div class="hm-h2"><h2>Art on the Walls</h2>
  <p>The walls belong to local artists. A new show goes up every few weeks, each with an opening evening, and the work is for sale directly from the artist.</p></div>
</section>
'''
page('experiences', 'Experiences | Jijo Coffee, London', 'Home-brewing workshops, coffee tastings and rotating exhibitions by local artists at Jijo Coffee in London.', exp,
     small_hero('Experiences', 'More than a cup', 'Tastings, workshops and art, all in one room.', 'assets/media/hero-experiences.webp', 'Coffee blooming in a V60 filter during a Jijo Coffee brewing workshop'), 'experiences')

# ---------------------------------------------------------------- shop
PRODUCTS = [
    ('coffee-bag', 'House Espresso', 'Whole bean or ground &middot; 250 g &middot; &pound;11', 'Line drawing of a Jijo Coffee house espresso bag with the hedgehog logo'),
    ('coffee-bag-origin', 'Single Origin Filter', 'Changes with the season &middot; 250 g &middot; &pound;13', 'Line drawing of a Jijo Coffee single origin filter coffee bag'),
    ('mug', 'Hedgehog Mug', 'Stoneware, 300 ml &middot; &pound;14', 'Line drawing of a Jijo Coffee stoneware mug with the hedgehog logo'),
    ('v60-kit', 'V60 Starter Kit', 'Dripper, server and 40 papers &middot; &pound;32', 'Line drawing of a V60 dripper on a glass server from the Jijo Coffee shop'),
    ('tote', 'Hedgehog Tote', 'Heavy cotton &middot; &pound;12', 'Line drawing of a Jijo Coffee cotton tote bag with the hedgehog logo'),
    ('print', 'Artist Prints', 'By the artists on our walls &middot; from &pound;25', 'Line drawing of a framed hedgehog print sold at Jijo Coffee'),
]
pcards = ''.join(f'<div class="card pcard"><img src="{u('assets/shop/' + f + '.svg')}?v={VER}" alt="{alt}" width="800" height="800" loading="lazy"><b>{n}</b><small>{d}</small></div>' for f, n, d, alt in PRODUCTS)
shop = f'''
<section class="hm-feat v2">
  <div class="hm-h2"><h2>Something to Take Home</h2>
  <p>The coffees we serve, bagged the week they are roasted, and a small shelf of things that make a morning easier. Everything here will be on the shelf from opening day.</p></div>
</section>
<section class="related"><div class="rel-head"><h2>Delivered Fresh</h2><div class="rel-text"><p>Prices are our opening guide. Online orders will follow once the shop is open.</p></div></div>
<div class="cards three">{pcards}</div></section>
<div class="hm-green"><p>THE SHELF OPENS WITH THE SHOP IN 2027</p><a class="hbtn" href="{u('menu')}">SEE THE MENU</a></div>
'''
page('shop', 'Shop | Coffee beans, mugs and brewing gear | Jijo Coffee, London', 'Coffee beans, hedgehog mugs, V60 kits, totes and artist prints from Jijo Coffee, on the shelf when the London shop opens in 2027.', shop,
     small_hero('Shop', 'Something to take home', 'Beans, mugs and things made with local artists.', alt='Coffee farm at sunrise, ripe coffee cherries and a jute sack of freshly picked coffee', video=('assets/media/coffee-origin.mp4', 'assets/media/coffee-origin.jpg')), 'shop')

# ---------------------------------------------------------------- journal
SHORT = {
    'flat-white-vs-latte-vs-cappuccino': ('Flat White, Latte or Cappuccino', 'Milk drinks'),
    'v60-pour-over-coffee-guide': ('How to Brew a V60', 'Brewing'),
    'matcha-latte-guide': ('Matcha Latte Guide', 'Matcha'),
    'turkish-pastries-with-coffee': ('Turkish Pastries with Coffee', 'Food'),
    'cold-brew-vs-iced-coffee': ('Cold Brew vs Iced Coffee', 'Cold drinks'),
    'aeropress-vs-chemex-vs-french-press': ('AeroPress, Chemex or French Press', 'Brewing'),
    'how-to-choose-coffee-beans-single-origin': ('How to Choose Coffee Beans', 'Beans'),
    'why-specialty-coffee-costs-more-london': ('Why Specialty Coffee Costs More', 'London'),
    'working-from-a-cafe-etiquette': ('Working from a Caf&eacute;', 'Caf&eacute; life'),
    'the-hedgehog-story-what-jijo-means': ('The Hedgehog Story', 'Jijo'),
}
BY = {p['slug']: p for p in POSTS}


def jimg(slug, n=1):
    return 'assets/journal/' + BY[slug]['photos'][n - 1]['file']


if JOURNAL:
    import re
    cards = ''.join(
        f'<a class="otile" href="{u('journal/' + p['slug'])}"><img src="{u(jimg(p['slug']))}" alt="{html.escape(p['photos'][0]['alt'])}" width="1672" height="941" loading="lazy" decoding="async">'
        f'<small>{SHORT[p['slug']][1]}</small><em class="arr" aria-hidden="true">&rarr;</em><span><b>{SHORT[p['slug']][0]}</b><i>{html.escape(p['desc'])}</i></span></a>' for p in POSTS)
    jbody = f'''<nav class="crumbs" aria-label="Breadcrumb"><a href="{u()}">Home</a><span>&gt;</span><b>Journal</b></nav>
<section class="related pgrid tiles sq"><div class="rel-head"><h2>The Jijo Journal</h2><div class="rel-text"><p>Plain-spoken guides to the drinks on our menu, brewing at home, and the pastries that go with them.</p></div></div>
<div class="cards">{cards}</div></section>'''
    page('journal', 'Journal | Coffee guides from Jijo Coffee, London', 'Coffee guides from Jijo Coffee in London: flat white vs latte, V60 and matcha at home, cold brew, choosing beans and Turkish pastries.', jbody,
         small_hero('Journal', 'Journal', 'Notes on coffee, brewing and pastry.', 'assets/media/hero-journal.webp', 'Barista pouring latte art, from the Jijo Coffee journal'), 'journal')

    for p in POSTS:
        slug = p['slug']; body = p['body']
        # links written for sub-pages
        second = ''
        if len(p['photos']) > 1 and exists(jimg(slug, 2)):  # second photos now used as page heroes are simply absent
            ph = p['photos'][1]
            second = f'<figure><img src="{u(jimg(slug, 2))}" alt="{html.escape(ph['alt'])}" width="1536" height="1024" loading="lazy" decoding="async"><figcaption>{html.escape(ph['caption'])}</figcaption></figure>'
        body = body.replace('<!--photo-->', second)
        heads = re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', body)
        toc = '<details class="toc"><summary>Contents</summary><ol>' + ''.join(f'<li><a href="#{i}">{t}</a></li>' for i, t in heads) + '</ol></details>'
        nxt = ''.join(f'<li><a href="{u(h.strip('/'))}">{t}</a></li>' for t, h in p['links'] if exists(h.strip('/') + '.html') or h.strip('/').startswith('journal/'))
        rel = [BY[h.split('/')[-1]] for t, h in p['links'] if h.startswith('/journal/') and h.split('/')[-1] in BY]
        rel += [q for q in POSTS if q is not p and q not in rel]
        relcards = ''.join(
            f'<a class="card pcard" href="{u('journal/' + q['slug'])}"><img src="{u(jimg(q['slug']))}" alt="{html.escape(q['photos'][0]['alt'])}" width="1672" height="941" loading="lazy" decoding="async"><b>{SHORT[q['slug']][0]}</b><small>{SHORT[q['slug']][1]}</small></a>' for q in rel[:3])
        ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
            {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in p['faq']]}, ensure_ascii=False)
        ld2 = json.dumps({'@context': 'https://schema.org', '@type': 'Article', 'headline': p['title'], 'description': p['desc'],
                          'author': {'@type': 'Person', 'name': 'Mehmet Aslan'}, 'publisher': {'@type': 'Organization', 'name': SITE},
                          'datePublished': '2026-12-16'}, ensure_ascii=False)
        ph = p['photos'][0]
        hero = f'''<div class="hero tall"><img src="{u(jimg(slug))}" alt="{html.escape(ph['alt'])}" width="1672" height="941" fetchpriority="high">
  <div class="hero-copy"><h1>{html.escape(p['title'])}</h1><p>{html.escape(ph['caption'])}</p></div></div>'''
        abody = f'''<nav class="crumbs" aria-label="Breadcrumb"><a href="{u()}">Home</a><span>&gt;</span><a href="{u('journal')}">Journal</a><span>&gt;</span><b>{SHORT[slug][0]}</b></nav>
<p class="byline">By <b>Mehmet Aslan</b>, founder of Jijo Coffee <span>&middot;</span> Published <time datetime="2026-12-16">16 Dec 2026</time></p>
<div class="article-wrap one gd"><article class="prose gd">{toc}{body}
<h2 id="read-next">Read next</h2><ul>{nxt}</ul></article></div>
<section class="related"><div class="rel-head"><h2>More from the Journal</h2></div><div class="cards three">{relcards}</div></section>
<section class="help"><h3>Curious what we will be pouring?</h3><p>Have a look at the menu we are opening with in London in 2027.</p>
<div class="cta"><a class="btn solid" href="{u('menu')}">See the menu</a><a class="btn" href="{u('journal')}">All journal posts</a></div></section>'''
        page('journal/' + slug, p['meta_title'], p['desc'], abody, hero, 'journal',
             f'<script type="application/ld+json">{ld}</script><script type="application/ld+json">{ld2}</script>')

# ---------------------------------------------------------------- 404, robots, sitemap
page('404', 'Page not found | Jijo Coffee', 'This page could not be found.', f'<section class="sec"><p class="hogline big"><img src="{u("assets/hedgehog.svg")}" alt="The Jijo hedgehog" width="260" height="137"></p><p class="note" style="text-align:center">That page is not here. <a class="link" href="{u()}">Go back home</a>.</p></section>',
     small_hero('404', 'Nothing brewing here', 'The page you were looking for does not exist.'))

with open(os.path.join(OUT, 'robots.txt'), 'w') as f:
    f.write('User-agent: *\n' + ('Disallow: /\n' if NOINDEX else f'Allow: /\n\nSitemap: {ORIGIN}/sitemap.xml\n'))
if not NOINDEX:
    with open(os.path.join(OUT, 'sitemap.xml'), 'w') as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'  <url><loc>{x}</loc></url>\n' for x in SITEMAP) + '</urlset>\n')
print('built', 'BASE=' + (BASE or '/'), 'noindex' if NOINDEX else 'index')
