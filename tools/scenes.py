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
    + P('M400 96 C380 92 362 96 350 108 C340 118 342 132 352 138 C364 144 380 138 392 130 L400 126 Z', '#eac8a8', 3)
    + P('M352 116 C360 112 368 112 374 116 M350 126 C358 122 368 122 376 126', None, 2)
    # small jug on the right
    + P('M338 222 L341 262 C348 268 366 268 373 262 L376 222 Z', STEEL, 2.8) + P(M.ell(357, 222, 19, 5.4), '#f3efe8', 2.8)
    + P('M338 224 C331 222 327 227 330 233', None, 2.6) + P('M375 232 C386 232 388 246 384 253 C381 258 376 259 373 258', None, 2.8)
)
import xml.dom.minidom
for k, v in S.items():
    xml.dom.minidom.parseString(v)
    open(os.path.join(OUT, k + '.svg'), 'w').write(v)
print(len(S), 'scenes')
