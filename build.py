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
<link href="https://fonts.googleapis.com/css2?family=Bodoni+Moda:wght@400&family=Cormorant+Garamond:wght@500&family=Figtree:wght@400;500;700;900&family=Inter:wght@400;600;900&family=Jost:wght@300;400&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{u('site.css')}?v=3">
</head>
<body>
<header class="site-header">
  <a class="brand" href="{u()}" aria-label="{SITE} home"><img src="{u('assets/logo-lines.svg')}" alt="{SITE} logo: a hand-drawn hedgehog above the word jijo" width="112" height="112"></a>
  <button class="menu-toggle" aria-expanded="false" aria-controls="nav">Menu</button>
  <nav class="pill" id="nav">{nav}</nav>
</header>
'''
    cols = ''.join('<a href="%s">%s</a>' % (u(sl), n) for n, sl in NAV)
    foot = f'''
<footer class="site-footer"><div class="in">
  <div class="f-top"><h3 class="f-h">{OPENING}</h3><a class="f-cta" href="{u('menu')}">See the menu</a></div>
  <p class="f-p">We are choosing our first home now. The address and the opening date will be announced here first.</p>
  <div class="f-box">
    <div class="f-tagwrap"><a href="{u()}"><img src="{u('assets/logo-lines.svg')}" alt="{SITE} logo" width="96" height="96" loading="lazy"></a>
      <p class="f-tag">Specialty coffee, fresh pastries and a place to sit.</p></div>
    <div class="f-col"><h4>Jijo</h4><a href="{u()}">Home</a>{cols}</div>
    <div class="f-col"><h4>Menu</h4><a href="{u('menu#espresso')}">Espresso bar</a><a href="{u('menu#brew')}">Brew bar</a><a href="{u('menu#signature')}">Signature drinks</a><a href="{u('menu#tea')}">Tea bar</a><a href="{u('menu#food')}">Something to eat</a></div>
  </div>
  <div class="f-bot"><p>&copy; 2026 {SITE}</p><p class="s">Stonework and installation by <a href="https://marlastone.co.uk" rel="noopener">Marla Stone London</a></p></div>
</div></footer>
<script src="{u('site.js')}?v=3" defer></script>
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
home_hero = f'''<div class="hm-hero">
  <video autoplay muted loop playsinline preload="metadata" poster="{media('hero.jpg')}" aria-hidden="true"><source src="{media('hero.mp4')}" type="video/mp4"></video>
  <div class="hm-copy"><p class="k">Specialty coffee. London.</p><p class="big">Brewing for<br>the community</p>
  <p class="s">Careful coffee, fresh pastries and a calm room to sit in. {OPENING}</p></div>
</div>'''

cards = [
    ('Espresso bar', 'Hot and iced', 'The classics, made properly', ['Flat white', 'Latte', 'Cortado', 'Mocha'], 'espresso.webp', 'Milk being poured into a flat white at the Jijo espresso bar', 'menu#espresso'),
    ('Brew bar', 'Slow coffee', 'One cup at a time', ['V60', 'Chemex', 'AeroPress', 'Cold brew'], 'brewing.webp', 'Filter coffee being brewed by hand at the Jijo brew bar', 'menu#brew'),
    ('Signature drinks', 'Seasonal', 'Changes with the weather', ['Matcha latte', 'Iced latte', 'Lemonade'], 'signature.webp', 'Jijo signature drinks: matcha latte, iced coffee and lemonade', 'menu#signature'),
    ('Tea bar', 'Loose leaf', 'Black, green and herbal', ['Oolong', 'Herbal infusions', 'Iced tea'], 'tea.webp', 'Loose-leaf tea served in a glass pot at the Jijo tea bar', 'menu#tea'),
]
card_html = ''.join(
    f'<a class="hm-proj" href="{u(h)}"><span class="hm-ph"><img src="{media(img)}" alt="{alt}" loading="lazy" width="800" height="600"><em>{tag}</em></span>'
    f'<div><h3>{t}</h3><p class="loc">{loc}</p><p class="ch">' + ''.join(f'<i>{c}</i>' for c in chips) + '</p></div></a>'
    for t, tag, loc, chips, img, alt, h in cards)

home = f'''
<div class="hm-band"><h1>Specialty coffee shop opening in London</h1>
<p>Coffee people know and love, made carefully, with room to sit and art on the walls.</p></div>

<section class="hm-feat" id="welcome">
  <div class="hm-h2"><h2>All Fresh, All For You</h2>
  <p>Espresso done properly, filter brewed by hand, matcha and iced drinks all year, and loose-leaf tea. The pastries are fresh every morning and the sandwiches are made the same day.</p></div>
  <div class="hm-projs">{card_html}</div>
  <p class="sv-links"><a class="sv-all" href="{u('menu')}">Full menu <span aria-hidden="true">&rarr;</span></a></p>
</section>

<div class="hm-green"><p>{OPENING}</p><a class="hbtn" href="{u('menu')}">SEE THE MENU</a></div>

<section class="hm-split">
  <div class="img"><img src="{u('assets/logo.svg')}" alt="The Jijo Coffee logo: a hand-drawn hedgehog above the word jijo on an earth-brown square" width="593" height="593" loading="lazy"></div>
  <div class="txt"><p class="kick">Our name</p><h2>Jijo Means Hedgehog</h2>
  <p>It is the Kurdish word for the small animal in our logo: quiet, curious and always out looking for something good. That is roughly how we feel about coffee.</p>
  <ul>
    <li>Careful coffee<small>Beans from roasters who can tell us where they came from.</small></li>
    <li>Somewhere to stay<small>Seats you can settle into, natural stone and warm light. Laptops and dogs welcome.</small></li>
    <li>Part of the street<small>Work by local artists on the walls, tastings and small workshops.</small></li>
  </ul></div>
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
    ('Croissants and pastries', 'Baked fresh every morning'), ('Turkish pastries', 'Savoury and sweet'),
    ('Sandwiches', 'Made the same day'), ('Cakes and cookies', 'For the afternoon')])}</div>

  <p class="note">Oat, soy and other plant-based milks are available for every drink. Please tell us about any allergies before you order.</p>
</section>
'''
page('menu', 'Menu | Jijo Coffee, London', 'The Jijo Coffee menu: espresso, hand-brewed filter coffee, matcha and iced drinks, loose-leaf tea, fresh pastries and sandwiches.', menu,
     small_hero('Menu', 'What we serve', 'Coffee first, and something good to go with it.'), 'menu')

# ---------------------------------------------------------------- story
story = f'''
<section class="hm-end" style="padding-top:90px">
  <div class="hm-h2"><h2>A Community Hub With Good Coffee</h2>
  <p>Jijo is a coffee shop built around the people who use it. The coffee is ethically sourced and carefully made, the walls show work by local artists, and everyone who comes through the door is welcome to stay as long as they like.</p></div>
</section>

<section class="sec" style="padding-top:0">
  <p class="label">What we care about</p>
  <div class="three">
    <div class="reveal"><h3>Brewing</h3><p>We make the classics well and keep a slow bar for V60 and Chemex. Nothing fussy, just coffee that tastes the way it should.</p></div>
    <div class="reveal"><h3>Sourcing</h3><p>Our beans come from roasters who trade fairly and can trace every bag. Packaging is compostable wherever we can manage it.</p></div>
    <div class="reveal"><h3>Community</h3><p>The walls are a small gallery for local artists, and the tables are there for anyone who wants to meet, work or simply sit.</p></div>
  </div>
</section>

<section class="hm-end" style="padding-top:96px">
  <div class="hm-h2"><h2>Why a Hedgehog</h2>
  <p>Jijo is the Kurdish word for hedgehog, the small animal in our logo. Hedgehogs are quiet, curious and out early looking for something good, which is a fair description of the people who open a coffee shop.</p></div>
</section>
'''
page('story', 'Our story | Jijo Coffee, London', 'Jijo Coffee is a community coffee shop opening in London: ethically sourced coffee, local art on the walls, and a name that means hedgehog in Kurdish.', story,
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
