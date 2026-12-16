#!/usr/bin/env python3
"""Static build of the Jijo Coffee site.

python3 build.py                 -> builds for a root domain (Cloudflare Pages)
BASE=/jijo python3 build.py      -> builds for a sub-path preview
NOINDEX=1 python3 build.py       -> adds noindex (preview builds)
"""
import os, html

BASE = os.environ.get('BASE', '').rstrip('/')
NOINDEX = os.environ.get('NOINDEX') == '1'
OUT = os.path.dirname(os.path.abspath(__file__))
SITE = 'Jijo Coffee'
OPENING = 'Opening in London in 2027'

NAV = [('Menu', 'menu'), ('Our story', 'story'), ('Experiences', 'experiences'), ('Shop', 'shop')]


def u(path=''):
    return (BASE + '/' + path) if path else (BASE + '/')


def page(slug, title, desc, body, hero=None, current=None):
    nav = ''.join('<a href="%s"%s>%s</a>' % (u(s), ' aria-current="page"' if s == current else '', n) for n, s in NAV)
    robots = '<meta name="robots" content="noindex">' if NOINDEX else ''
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
<meta property="og:image" content="{u('assets/og.png')}">
<meta name="theme-color" content="#85431E">
<link rel="icon" href="{u('assets/icon-32.png')}" sizes="32x32">
<link rel="icon" href="{u('assets/mark.svg')}" type="image/svg+xml">
<link rel="apple-touch-icon" href="{u('assets/icon-180.png')}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bodoni+Moda:wght@400&family=Inter:wght@600&family=Jost:wght@300;400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{u('site.css')}">
</head>
<body>
<header class="site-header">
  <a class="brand" href="{u()}" aria-label="{SITE} home"><img src="{u('assets/logo.svg')}" alt="{SITE} logo: a hand-drawn hedgehog above the word jijo" width="112" height="112"></a>
  <button class="menu-toggle" aria-expanded="false" aria-controls="nav">Menu</button>
  <nav class="pill" id="nav">{nav}</nav>
</header>
'''
    foot = f'''
<footer class="site-footer">
  <div class="foot-in">
    <img src="{u('assets/mark.svg')}" alt="" width="54" height="54">
    <p class="foot-line">{OPENING}</p>
    <nav class="foot-nav">{nav}</nav>
    <p class="foot-small">Specialty coffee, pastries and a place to sit.<br>Stonework and installation by <a href="https://marlastone.co.uk" rel="noopener">Marla Stone London</a>.</p>
    <p class="foot-small">&copy; 2026 {SITE}</p>
  </div>
</footer>
<script src="{u('site.js')}" defer></script>
</body>
</html>
'''
    path = os.path.join(OUT, 'index.html' if slug == '' else slug + '.html')
    with open(path, 'w', encoding='utf-8') as f:
        f.write(head + (hero or '') + '<main>' + body + '</main>' + foot)


def small_hero(eyebrow, title, sub):
    return f'''<section class="hero hero-small">
  <div class="hero-copy"><p class="eyebrow">{eyebrow}</p><h1>{title}</h1><p>{sub}</p></div>
</section>'''


def media(name):
    return u('assets/media/' + name)


# ---------------------------------------------------------------- home
home_hero = f'''<section class="hero hero-full">
  <video class="hero-media" autoplay muted loop playsinline preload="metadata" poster="{media('hero.jpg')}" aria-hidden="true">
    <source src="{media('hero.mp4')}" type="video/mp4">
  </video>
  <div class="hero-copy">
    <p class="eyebrow">Specialty coffee &middot; London</p>
    <h1>Brewing for the community</h1>
    <p>{OPENING}</p>
  </div>
  <a class="scroll" href="#welcome" aria-label="Scroll to content"><span></span></a>
</section>'''

tiles = [
    ('Espresso bar', 'Hot and iced', 'espresso.jpg', 'Barista pulling an espresso shot at the Jijo espresso bar', 'menu#espresso'),
    ('Brew bar', 'V60, Chemex, batch', 'brewing.jpg', 'Filter coffee being brewed by hand at the Jijo brew bar', 'menu#brew'),
    ('Signature drinks', 'Matcha, iced, seasonal', 'signature.png', 'Jijo signature drinks: matcha and iced coffee', 'menu#signature'),
    ('Tea bar', 'Loose leaf and herbal', 'tea.png', 'Loose-leaf tea served at the Jijo tea bar', 'menu#tea'),
    ('Something to eat', 'Baked and delivered fresh', 'eat.png', 'Fresh pastries and sandwiches at Jijo Coffee', 'menu#food'),
    ('Something to take home', 'Beans, mugs, prints', 'buy.png', 'Jijo Coffee beans, mugs and prints to take home', 'shop'),
]
tile_html = ''.join(
    f'<a class="tile reveal" href="{u(h)}"><span class="tile-img"><img src="{media(img)}" alt="{alt}" loading="lazy" width="600" height="750"></span>'
    f'<span class="tile-cap"><b>{t}</b><i>{s}</i></span></a>' for t, s, img, alt, h in tiles)

home = f'''
<section class="sec" id="welcome">
  <p class="label">Welcome</p>
  <div class="two">
    <h2>A coffee shop with room to sit, good things to eat and art on the walls.</h2>
    <div>
      <p>Jijo is a specialty coffee shop opening in London in 2027. We serve the coffees people know and love, made carefully, alongside slower brews for anyone who wants to try something new.</p>
      <p>The pastries are fresh every morning, the sandwiches are made the same day, and the walls belong to local artists. Come for a flat white, stay for the afternoon.</p>
      <p><a class="link" href="{u('story')}">Read our story</a></p>
    </div>
  </div>
</section>

<section class="sec">
  <p class="label">All fresh, all for you</p>
  <div class="tiles">{tile_html}</div>
</section>

<section class="band reveal">
  <video class="band-media" autoplay muted loop playsinline preload="none" poster="{media('band.jpg')}" aria-hidden="true">
    <source src="{media('band.mp4')}" type="video/mp4">
  </video>
  <div class="band-in">
    <img src="{u('assets/mark.svg')}" alt="" width="92" height="92">
    <h2>Jijo means hedgehog</h2>
    <p>It is the Kurdish word for the small animal in our logo: quiet, curious and always out looking for something good. That is roughly how we feel about coffee.</p>
  </div>
</section>

<section class="sec">
  <p class="label">What to expect</p>
  <div class="three">
    <div class="reveal"><h3>Careful coffee</h3><p>Espresso done properly, filter brewed by hand, matcha and iced drinks all year. Beans from roasters who can tell us where they came from.</p></div>
    <div class="reveal"><h3>Somewhere to stay</h3><p>Seats you can settle into, natural stone and warm light. Laptops are welcome, and so are dogs.</p></div>
    <div class="reveal"><h3>Part of the street</h3><p>Rotating work from local artists, tastings and small workshops, and a loyalty card that lives in our app.</p></div>
  </div>
</section>

<section class="sec sec-tight" id="meet">
  <p class="label">Let&rsquo;s meet</p>
  <div class="two">
    <h2>{OPENING}.</h2>
    <div>
      <p>We are choosing our first home now. The address and opening date will be announced here first.</p>
      <p>Until then, have a look at <a class="link" href="{u('menu')}">what we will be serving</a>.</p>
    </div>
  </div>
</section>
'''
page('', 'Jijo Coffee | Specialty coffee shop opening in London', 'Jijo is a specialty coffee shop opening in London in 2027: careful espresso and filter coffee, matcha, fresh pastries and a calm place to sit.', home, home_hero)

# ---------------------------------------------------------------- menu
def mlist(items):
    return '<ul class="mlist">' + ''.join(f'<li><b>{n}</b><span>{d}</span></li>' for n, d in items) + '</ul>'

menu = f'''
<section class="sec">
  <p class="note">This is the menu we are opening with. Prices will be published before opening day.</p>

  <div class="mgroup" id="espresso"><p class="label">Espresso bar</p>{mlist([
    ('Espresso', 'Single or double'), ('Americano', 'Hot or iced'), ('Flat white', 'Double shot, silky milk'),
    ('Latte', 'Hot or iced'), ('Cappuccino', 'Classic, with a proper foam'), ('Cortado', 'Short and balanced'),
    ('Macchiato', 'Espresso marked with milk'), ('Mocha', 'Espresso and real chocolate')])}</div>

  <div class="mgroup" id="brew"><p class="label">Brew bar</p>{mlist([
    ('V60', 'Hand-poured, one cup at a time'), ('Chemex', 'To share'), ('AeroPress', 'Clean and full-bodied'),
    ('Batch brew', 'Ready when you are in a hurry'), ('Cold brew', 'Steeped slowly, served over ice')])}</div>

  <div class="mgroup" id="signature"><p class="label">Signature drinks</p>{mlist([
    ('Matcha latte', 'Hot or iced'), ('Iced latte', 'All year round'), ('Seasonal special', 'Changes with the weather'),
    ('Hot chocolate', 'Made with real chocolate'), ('Smoothies and lemonades', 'Made to order')])}</div>

  <div class="mgroup" id="tea"><p class="label">Tea bar</p>{mlist([
    ('Loose-leaf teas', 'Black, green and oolong'), ('Herbal infusions', 'Caffeine-free'), ('Iced tea', 'Brewed in-house')])}</div>

  <div class="mgroup" id="food"><p class="label">Something to eat</p>{mlist([
    ('Croissants and pastries', 'Baked fresh every morning'), ('Turkish pastries', 'A nod to where we started'),
    ('Sandwiches', 'Made the same day'), ('Cakes and cookies', 'For the afternoon')])}</div>

  <p class="note">Oat, soy and other plant-based milks are available for every drink. Please tell us about any allergies before you order.</p>
</section>
'''
page('menu', 'Menu | Jijo Coffee, London', 'The Jijo Coffee menu: espresso, hand-brewed filter coffee, matcha and iced drinks, loose-leaf tea, fresh pastries and sandwiches.', menu,
     small_hero('Menu', 'What we serve', 'Coffee first, and something good to go with it.'), 'menu')

# ---------------------------------------------------------------- story
story = f'''
<section class="sec">
  <p class="label">Where we come from</p>
  <div class="two">
    <h2>We ran two caf&eacute;s in Istanbul before this one.</h2>
    <div>
      <p>For nearly six years we owned and ran two caf&eacute;s in Kad&#305;k&ouml;y, on the Asian side of Istanbul. We learned the trade there: early mornings, regulars who become friends, and how much a neighbourhood can come to rely on one good room.</p>
      <p>Jijo is the London version of that idea. The coffee is specialty, the pace is calm, and the door is open to everyone.</p>
    </div>
  </div>
</section>

<section class="sec">
  <p class="label">What we care about</p>
  <div class="three">
    <div class="reveal"><h3>Brewing</h3><p>We make the classics well and keep a slow bar for V60 and Chemex. Nothing fussy, just coffee that tastes the way it should.</p></div>
    <div class="reveal"><h3>Sourcing</h3><p>Our beans come from roasters who trade fairly and can trace every bag. Packaging is compostable wherever we can manage it.</p></div>
    <div class="reveal"><h3>Community</h3><p>The walls are a small gallery for local artists, and the tables are there for anyone who wants to meet, work or simply sit.</p></div>
  </div>
</section>

<section class="sec sec-tight">
  <p class="label">The room</p>
  <div class="two">
    <h2>Designed by us, built in natural stone.</h2>
    <div>
      <p>The shop is designed in-house, with stone floors and walls supplied and installed by <a class="link" href="https://marlastone.co.uk" rel="noopener">Marla Stone London</a>. Clean lines, soft light and materials that get better with age.</p>
    </div>
  </div>
</section>
'''
page('story', 'Our story | Jijo Coffee, London', 'The story behind Jijo Coffee: two cafés in Istanbul, a move to London, and a specialty coffee shop built around its neighbourhood.', story,
     small_hero('Our story', 'We are what we do', 'Coffee, a good room, and the people who come through the door.'), 'story')

# ---------------------------------------------------------------- experiences
exp = f'''
<section class="sec">
  <p class="label">From opening</p>
  <div class="three">
    <div class="reveal"><h3>Tastings</h3><p>Small evening sessions where we brew the same coffee three ways and talk about why it tastes different each time.</p></div>
    <div class="reveal"><h3>Workshops</h3><p>Hands-on classes in home brewing, from choosing beans to pouring a V60 you are proud of.</p></div>
    <div class="reveal"><h3>Art on the walls</h3><p>A new local artist every few weeks, with an opening evening for each show.</p></div>
  </div>
  <p class="note">The first dates will be announced once we open in 2027.</p>
</section>
'''
page('experiences', 'Experiences | Jijo Coffee, London', 'Coffee tastings, home-brewing workshops and rotating exhibitions by local artists at Jijo Coffee in London.', exp,
     small_hero('Experiences', 'More than a cup', 'Tastings, workshops and art, all in one room.'), 'experiences')

# ---------------------------------------------------------------- shop
shop = f'''
<section class="sec">
  <p class="label">Coming with the shop</p>
  <div class="three">
    <div class="reveal"><h3>Beans</h3><p>The coffees we serve, bagged to take home, whole or ground for your brewer.</p></div>
    <div class="reveal"><h3>Mugs and brewing gear</h3><p>Hedgehog mugs, V60 kits and the small things that make a morning easier.</p></div>
    <div class="reveal"><h3>Prints and totes</h3><p>Pieces made with the artists who show on our walls.</p></div>
  </div>
  <p class="note">The shelf opens with the shop in 2027. Online orders will follow.</p>
</section>
'''
page('shop', 'Shop | Jijo Coffee, London', 'Coffee beans, hedgehog mugs, brewing gear and artist prints from Jijo Coffee, available when the London shop opens.', shop,
     small_hero('Shop', 'Something to take home', 'Beans, mugs and things made with local artists.'), 'shop')

# ---------------------------------------------------------------- 404, robots, sitemap
page('404', 'Page not found | Jijo Coffee', 'This page could not be found.', f'<section class="sec"><p class="note">That page is not here. <a class="link" href="{u()}">Go back home</a>.</p></section>',
     small_hero('404', 'Nothing brewing here', 'The page you were looking for does not exist.'))

with open(os.path.join(OUT, 'robots.txt'), 'w') as f:
    f.write('User-agent: *\n' + ('Disallow: /\n' if NOINDEX else 'Allow: /\n'))
print('built', 'BASE=' + (BASE or '/'), 'noindex' if NOINDEX else 'index')
