"""Home-page menu cards: each old photo redrawn as a line scene in the menu-icon style."""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import menu_icons as M
P, INK, PAPER = M.P, M.INK, M.PAPER
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'media')
ICON_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'menu')
def icon(name, x, y, s):
    body = re.sub(r'^<svg[^>]*>|</svg>$', '', open(os.path.join(ICON_DIR, name + '.svg')).read().strip())
    return f'<g transform="translate({x} {y}) scale({s})">{body}</g>'
def scene(body, bg='#efe6d8', top='#f7f2e9'):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 300" width="1200" height="900">'
            f'<rect width="400" height="300" fill="{bg}"/><path d="M0 204 C120 200 280 200 400 204 L400 300 L0 300 Z" fill="{top}"/>'
            f'<path d="M0 204 C120 200 280 200 400 204" fill="none" stroke="{INK}" stroke-width="2.6" stroke-linecap="round"/>{body}</svg>')
STEEL, STEEL_D, DARK = '#dcd7cf', '#bdb7ad', '#3a3532'
def col(d, c, w): return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'

def inner(svg): return re.sub(r'^<svg[^>]*>|</svg>$', '', svg.strip())
def put(svg, x, y, sc): return f'<g transform="translate({x} {y}) scale({sc})">{inner(svg)}</g>'
def hand(x, y, rot=0, sc=1.0):
    """a hand closed round a handle, with a sweater cuff, coming in from the right"""
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({sc})">'
            + P('M26 -12 L70 -16 L70 34 L26 30 Z', '#f3ead9', 3) + P('M38 -13 L38 31 M50 -14 L50 32 M62 -15 L62 33', None, 1.4)
            + P('M28 -6 C12 -12 -8 -10 -20 0 C-30 8 -32 22 -24 30 C-14 38 6 36 18 30 L28 26 Z', '#eac8a8', 3)
            + P('M-18 4 C-10 0 -2 0 6 4 M-22 14 C-12 10 -2 10 8 14 M-20 24 C-12 21 -2 21 6 24', None, 1.8)
            + P('M4 -9 C10 -16 22 -16 26 -8', None, 2.4) + '</g>')
def glass(x, y, w, h, liquid, level=.45):
    r0, r1 = w / 2, w / 2 - 3
    return (P(M.glassbody(x, y, r0, y + h, r1, close=True), '#f6f0e6', stroke=False) + P(M.band(x, y, r0, y + h, r1, y + h * level, y + h), liquid, stroke=False)
            + P(M.ell(x, y, r0, r0 * .3)) + P(M.glassbody(x, y + 1.5, r0, y + h, r1)))
def lemon(x, y, r):
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="#f7e27a" stroke="{INK}" stroke-width="2.4"/><circle cx="{x}" cy="{y}" r="{r*.68:.1f}" fill="#fbf0b0"/>'
            + ''.join(P(f'M{x} {y} L{x+r*.68*dx:.1f} {y+r*.68*dy:.1f}', None, 1.2) for dx, dy in ((1, 0), (.5, .87), (-.5, .87), (-1, 0), (-.5, -.87), (.5, -.87))))

HOG = re.sub(r'^<svg[^>]*>|</svg>$', '', open(os.path.join(OUT, '..', 'hedgehog.svg')).read().strip())
HOG = HOG.replace('stroke-width="6"', 'stroke-width="13"').replace('stroke-width="5"', 'stroke-width="11"')
def hog(x, y, w, flip=False):
    """the logo hedgehog standing with its feet at (x..x+w, y)"""
    k = w / 296.0
    body = f'<path d="M78 204 C70 150 120 108 178 109 C214 110 244 128 262 150 L322 187 L288 207 Z" fill="{PAPER}"/>' + HOG
    if flip: return f'<g transform="translate({x + w} {y - 219 * k}) scale({-k} {k}) translate(-35.6 0)">{body}</g>'
    return f'<g transform="translate({x - 35.6 * k} {y - 219 * k}) scale({k})">{body}</g>'

S = {}
# espresso bar: machine pulling a shot, milk poured into a flat white, a small jug beside it
S['espresso-bar'] = scene(
    # machine
    P('M22 203 L22 44 C22 32 30 26 42 26 L232 26 C244 26 250 32 250 44 L250 203 Z', STEEL, 3)
    + P('M22 62 L250 62', None, 2.4) + ''.join(f'<rect x="{x}" y="38" width="16" height="11" rx="3" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>' for x in (42, 66, 90, 114))
    + f'<circle cx="212" cy="44" r="9" fill="{PAPER}" stroke="{INK}" stroke-width="2.2"/>' + P('M212 44 L217 39', None, 2)
    + P('M112 62 L112 84 C112 90 118 92 124 92 L172 92 C178 92 184 90 184 84 L184 62 Z', DARK, 2.6)
    + P('M120 92 L120 104 L176 104 L176 92 Z', '#5a544f', 2.6) + P('M176 98 L222 110', None, 9).replace(f'stroke="{INK}" stroke-width="9"', f'stroke="{INK}" stroke-width="10"')
    + P('M138 104 L138 112 M158 104 L158 112', None, 3)
    + col('M138 113 L139 150', '#6b3d22', 2.2) + col('M158 113 L157 150', '#6b3d22', 2.2)
    + P('M30 180 L242 180 L242 203 L30 203 Z', STEEL_D, 2.6) + ''.join(P(f'M{x} 184 L{x} 199', None, 1.6) for x in range(44, 236, 14))
    # shot glass
    + P('M128 132 L132 178 C140 182 156 182 164 178 L168 132 Z', '#f6f0e6', stroke=False) + P('M130 152 L132 178 C140 182 156 182 164 178 L166 152 C156 156 140 156 130 152 Z', '#5a3219', stroke=False)
    + P('M130 152 C140 148.5 156 148.5 166 152 C156 156 140 156 130 152 Z', '#b0713f', stroke=False)
    + P(M.ell(148, 132, 20, 5.2)) + P('M128 133 L132 178 C140 182.5 156 182.5 164 178 L168 133')
    # steam wand
    + P('M236 72 C244 96 240 128 232 158', None, 4) + P('M232 158 L229 168', None, 5)
    # the cup in front
    + icon('flat-white', 142, 150, 1.32)
    # milk stream, jug and hand
    + P('M275 95 C260 120 243 160 226 204 C232 207 239 205 243 200 C257 164 273 128 289 106 Z', '#fffdf8', 2.2)
    + f'<g transform="rotate(-38 322 104)">' + P('M292 70 L296 134 C308 142 336 142 348 134 L352 70 Z', STEEL, 3) + P(M.ell(322, 70, 30, 8), '#f3efe8', 3)
    + P('M292 72 C282 70 276 76 280 84', None, 3) + P('M351 84 C368 84 372 104 366 116 C362 124 354 126 349 124', None, 3.4) + '</g>'
    + hand(366, 112, -8, .92)
    # small jug on the right
    + P('M338 222 L341 262 C348 268 366 268 373 262 L376 222 Z', STEEL, 2.8) + P(M.ell(357, 222, 19, 5.4), '#f3efe8', 2.8)
    + P('M338 224 C331 222 327 227 330 233', None, 2.6) + P('M375 232 C386 232 388 246 384 253 C381 258 376 259 373 258', None, 2.8)
    + hog(22, 268, 62)
)
# brew bar: gooseneck kettle pouring into a V60, a Chemex and two glasses of filter coffee
S['brew-bar'] = scene(
    icon('chemex', 4, 96, 1.5) + icon('v60', 112, 98, 1.52)
    # kettle
    + col('M268 92 C242 94 238 66 224 54 C214 46 205 48 203 58', INK, 10) + col('M268 92 C242 94 238 66 224 54 C214 46 205 48 203 58', STEEL, 5)
    + col('M203 60 C204 82 204 104 205 122', INK, 4.4) + col('M203 60 C204 82 204 104 205 122', '#d7eaf0', 2)
    + P('M262 100 C262 62 286 44 312 44 C338 44 360 62 360 100 Z', STEEL, 3) + P('M262 100 L360 100', None, 3)
    + P('M298 44 C300 36 324 36 326 44', STEEL, 2.6) + f'<circle cx="312" cy="33" r="5" fill="{DARK}" stroke="{INK}" stroke-width="2"/>'
    + col('M354 66 C386 60 392 96 362 100', INK, 9) + col('M354 66 C386 60 392 96 362 100', DARK, 4.5) + hand(392, 76, 6, .8)
    # two glasses in front
    + glass(286, 214, 40, 52, '#96582f', .38) + glass(326, 236, 36, 44, '#96582f', .42)
    + hog(14, 290, 56)
)
# signature drinks: lemonade, a shot, a latte, and matcha being poured
matcha_cup = M.hot(57, 46, 31, 11.5, 90, 20, '#8fae4c', P(M.ell(57, 46.5, 13, 4), '#dfe8b9', stroke=False) + M.heart(57, 46.8, .9, '#8fae4c'), sauc=False)
S['signature-drinks'] = scene(
    icon('cortado', 150, 96, 1.05)
    + icon('lemonade', 2, 70, 1.78)
    + put(matcha_cup, 222, 112, 1.38)
    + P('M318 96 C308 116 304 140 302 170 C306 173 311 172 313 168 C316 142 322 120 330 104 Z', '#9db85a', 2.2)
    + '<g transform="rotate(-42 346 84)">' + P('M322 58 L325 106 C334 113 358 113 367 106 L370 58 Z', DARK, 3) + P(M.ell(346, 58, 24, 6.5), '#8fae4c', 3)
    + P('M322 60 C314 58 309 63 312 70', None, 3) + '</g>'
    + hand(384, 92, -6, .86)
    + icon('latte', 128, 158, 1.2)
    + hog(318, 268, 60, flip=True)
)
# tea bar: glass teapot, two cups of tea, lemon slices
tea_cup = M.hot(56, 47, 30, 10, 91, 18, '#c9812f', P(M.ell(54, 46.5, 10, 2.6), '#dd9c4c', stroke=False), sauc=True)
S['tea-bar'] = scene(
    # milk jug at the back
    P('M40 132 C36 150 36 176 44 196 C54 202 74 202 84 196 C92 176 92 150 88 132 Z', PAPER, 3) + P(M.ell(64, 132, 24, 6), PAPER, 3)
    + P('M40 134 C30 130 24 136 28 146', None, 3) + P('M88 148 C102 148 104 170 96 180 C92 184 88 184 86 182', None, 3)
    + icon('loose-leaf-tea', 96, 60, 1.9)
    + put(tea_cup, 0, 150, 1.22) + put(tea_cup, 262, 150, 1.22)
    + P(M.ell(214, 262, 50, 12), PAPER, 2.8) + lemon(196, 256, 15) + lemon(220, 260, 15) + lemon(240, 253, 13)
    + hog(336, 297, 54, flip=True)
)
import xml.dom.minidom
for k, v in S.items():
    xml.dom.minidom.parseString(v)
    open(os.path.join(OUT, k + '.svg'), 'w').write(v)
print(len(S), 'scenes')
