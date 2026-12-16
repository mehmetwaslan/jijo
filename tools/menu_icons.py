"""Draws the menu icons: black hand-drawn line, slight view from above, each drink in its own colour."""
import os
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'menu')
INK = '#141312'; PAPER = '#fbf7ef'
def L(w=2.6): return f'fill="none" stroke="{INK}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"'
def P(d, fill=None, w=2.6, stroke=True, op=None):
    a = f'd="{d}"'
    a += f' fill="{fill}"' if fill else ' fill="none"'
    if stroke: a += f' stroke="{INK}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"'
    if op: a += f' opacity="{op}"'
    return f'<path {a}/>'
def ell(cx, cy, rx, ry, w=1.0):
    k = 0.5523
    return (f'M{cx-rx:.1f} {cy:.1f} C{cx-rx:.1f} {cy-ry*k-w*.6:.1f} {cx-rx*k:.1f} {cy-ry:.1f} {cx+w*.5:.1f} {cy-ry:.1f} '
            f'C{cx+rx*k+w:.1f} {cy-ry:.1f} {cx+rx+w*.6:.1f} {cy-ry*k:.1f} {cx+rx:.1f} {cy+w*.5:.1f} '
            f'C{cx+rx-w*.4:.1f} {cy+ry*k+w*.5:.1f} {cx+rx*k:.1f} {cy+ry+w*.4:.1f} {cx:.1f} {cy+ry+w*.3:.1f} '
            f'C{cx-rx*k:.1f} {cy+ry+w*.3:.1f} {cx-rx:.1f} {cy+ry*k:.1f} {cx-rx:.1f} {cy:.1f} Z')
def cupbody(cx, y0, rx0, y1, rx1, belly=0.55, close=False):
    """rounded cup: sides bulge, flat-ish rounded base"""
    b = (y1 - y0)
    d = (f'M{cx-rx0:.1f} {y0:.1f} C{cx-rx0+1:.1f} {y0+b*belly:.1f} {cx-rx1-6:.1f} {y1-4:.1f} {cx-rx1:.1f} {y1:.1f} '
         f'C{cx-rx1*.4:.1f} {y1+4:.1f} {cx+rx1*.4:.1f} {y1+4:.1f} {cx+rx1:.1f} {y1:.1f} '
         f'C{cx+rx1+6:.1f} {y1-4:.1f} {cx+rx0-1:.1f} {y0+b*belly:.1f} {cx+rx0:.1f} {y0+1:.1f}')
    return d + (' Z' if close else '')
def glassbody(cx, y0, rx0, y1, rx1, close=False):
    d = (f'M{cx-rx0:.1f} {y0:.1f} C{cx-rx0+1:.1f} {y0+(y1-y0)*.5:.1f} {cx-rx1-.5:.1f} {y1-8:.1f} {cx-rx1:.1f} {y1-1:.1f} '
         f'C{cx-rx1*.5:.1f} {y1+4.5:.1f} {cx+rx1*.5:.1f} {y1+4.5:.1f} {cx+rx1:.1f} {y1-1:.1f} '
         f'C{cx+rx1+.5:.1f} {y1-8:.1f} {cx+rx0-1:.1f} {y0+(y1-y0)*.5:.1f} {cx+rx0:.1f} {y0+1:.1f}')
    return d + (' Z' if close else '')
def band(cx, y0, rx0, y1, rx1, ya, yb):
    """the part of a straight-sided glass between heights ya..yb (liquid seen through the glass)"""
    f = lambda y: rx0 + (rx1 - rx0) * (y - y0) / (y1 - y0)
    ra, rb = f(ya) - 1.6, f(yb) - 1.6
    bot = f'C{cx-rb*.5:.1f} {yb+4.5:.1f} {cx+rb*.5:.1f} {yb+4.5:.1f} {cx+rb:.1f} {yb-1:.1f}' if yb >= y1 - 1 else f'C{cx-rb*.5:.1f} {yb+4:.1f} {cx+rb*.5:.1f} {yb+4:.1f} {cx+rb:.1f} {yb:.1f}'
    return (f'M{cx-ra:.1f} {ya:.1f} L{cx-rb:.1f} {yb-1:.1f} {bot} L{cx+ra:.1f} {ya:.1f} '
            f'C{cx+ra*.5:.1f} {ya+3.5:.1f} {cx-ra*.5:.1f} {ya+3.5:.1f} {cx-ra:.1f} {ya:.1f} Z')
def handle(x, y, s=1.0):
    return f'M{x:.1f} {y:.1f} C{x+13*s:.1f} {y-3*s:.1f} {x+17*s:.1f} {y+8*s:.1f} {x+11*s:.1f} {y+15*s:.1f} C{x+7*s:.1f} {y+19*s:.1f} {x:.1f} {y+20*s:.1f} {x-6*s:.1f} {y+17*s:.1f}'
def saucer(cx, y, rx): return f'M{cx-rx:.1f} {y:.1f} C{cx-rx+8:.1f} {y+13:.1f} {cx-14:.1f} {y+17:.1f} {cx+2:.1f} {y+17:.1f} C{cx+20:.1f} {y+17:.1f} {cx+rx-6:.1f} {y+12:.1f} {cx+rx:.1f} {y:.1f}'
def heart(cx, cy, s, fill):
    return P(f'M{cx:.1f} {cy+5*s:.1f} C{cx-9*s:.1f} {cy+1*s:.1f} {cx-8*s:.1f} {cy-5*s:.1f} {cx-3.5*s:.1f} {cy-4.5*s:.1f} C{cx-1.5*s:.1f} {cy-4.3*s:.1f} {cx:.1f} {cy-3*s:.1f} {cx:.1f} {cy-1.5*s:.1f} C{cx:.1f} {cy-3*s:.1f} {cx+1.5*s:.1f} {cy-4.3*s:.1f} {cx+3.5*s:.1f} {cy-4.5*s:.1f} C{cx+8*s:.1f} {cy-5*s:.1f} {cx+9*s:.1f} {cy+1*s:.1f} {cx:.1f} {cy+5*s:.1f} Z', fill, stroke=False)
def rosetta(cx, cy, fill):
    o = ''
    for i, (w, h) in enumerate([(11, 2.6), (9, 2.4), (6.5, 2.2), (4, 2)]):
        y = cy + 4.5 - i * 3.1
        o += P(f'M{cx-w:.1f} {y-1.2:.1f} C{cx-w*.4:.1f} {y+h+.6:.1f} {cx+w*.4:.1f} {y+h+.6:.1f} {cx+w:.1f} {y-1.2:.1f} C{cx+w*.4:.1f} {y+.6:.1f} {cx-w*.4:.1f} {y+.6:.1f} {cx-w:.1f} {y-1.2:.1f} Z', fill, stroke=False)
    return o + P(f'M{cx:.1f} {cy-7:.1f} L{cx:.1f} {cy+6.5:.1f}', None, 1.1, stroke=False).replace('fill="none"', f'fill="none" stroke="{fill}" stroke-width="1.2" stroke-linecap="round"')
def ice(x, y, s=7, r=12, op=.75):
    return f'<rect x="{x}" y="{y}" width="{s}" height="{s}" rx="1.6" transform="rotate({r} {x+s/2} {y+s/2})" fill="#ffffff" opacity="{op}" stroke="{INK}" stroke-width="1.1"/>'
def steam(x, y):
    return ''.join(P(f'M{x+dx} {y} C{x+dx-4} {y-5} {x+dx+4} {y-9} {x+dx} {y-14}', None, 1.8) for dx in (-8, 2, 12))
def straw(x0, y0, x1, y1, col='#c9a57a'):
    return f'<path d="M{x0} {y0} L{x1} {y1}" stroke="{INK}" stroke-width="6" stroke-linecap="round"/><path d="M{x0} {y0} L{x1} {y1}" stroke="{col}" stroke-width="2.8" stroke-linecap="round"/>'
def svg(b): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 120" width="240" height="240">{b}</svg>'

def hot(cx, ry0, rx, ry, y1, rx1, liquid, art='', sauc=True, hs=1.0, hy=None, extra='', pre=''):
    """cup seen slightly from above: liquid surface inside the rim"""
    s = pre
    if sauc: s += P(saucer(cx, y1 - 3, rx + 9))
    s += P(cupbody(cx, ry0 + 2, rx, y1, rx1, close=True), PAPER, stroke=False)
    s += P(ell(cx, ry0 + .5, rx - 4.2, ry - 3), liquid, stroke=False) + art
    s += P(ell(cx, ry0, rx, ry)) + P(cupbody(cx, ry0 + 3, rx, y1, rx1))
    s += P(handle(cx + rx - 2, (hy if hy is not None else ry0 + 10), hs)) + extra
    return svg(s)

I = {}
I['espresso'] = hot(58, 56, 22, 8.5, 86, 13, '#5a3219', P(ell(58, 56.5, 13, 4.2), '#a5683a', stroke=False) + P(ell(57, 56.3, 7, 2.2), '#c98f58', stroke=False), hs=.72, hy=62)
I['americano'] = svg(P(cupbody(58, 36, 27, 96, 21, belly=.6, close=True), PAPER, stroke=False) + P(ell(58, 34.5, 22.8, 6.6), '#3a2115', stroke=False)
    + P(f'M44 33 C50 30.5 60 30.3 66 31.5', None, 1.6, stroke=False).replace('fill="none"', 'fill="none" stroke="#7a4a2c" stroke-width="1.8" stroke-linecap="round"')
    + P(ell(58, 34, 27, 9.5)) + P(cupbody(58, 37, 27, 96, 21, belly=.6)) + P(handle(83, 50, 1.25)) + steam(54, 20))
# cortado: small faceted glass, coffee and milk seen through it
I['cortado'] = svg(P(glassbody(60, 42, 23, 98, 17, close=True), '#f1e7d8', stroke=False) + P(band(60, 42, 23, 98, 17, 50, 98), '#b47c4c', stroke=False)
    + P(band(60, 42, 23, 98, 17, 78, 98), '#8f5a33', stroke=False) + P(ell(60, 41.5, 19, 5.6), '#c69462', stroke=False) + P(ell(59, 41.3, 6, 1.9), '#f1e3cf', stroke=False)
    + P(ell(60, 41, 23, 8.2)) + P(glassbody(60, 44, 23, 98, 17))
    + ''.join(P(f'M{x} 62 L{x+dx} 96', None, 1.5) for x, dx in ((46, 2.2), (60, 0), (74, -2.2))))
I['latte'] = hot(57, 44, 33, 11.5, 90, 19, '#cfa173', rosetta(57, 44.5, '#f6ecdc'), hs=1.05)
I['cappuccino'] = hot(57, 46, 31, 11.5, 90, 20, '#a9713f',
    P(ell(57, 46.5, 21.5, 6.6), '#f3e8d7', stroke=False) + heart(57, 46.8, 1.15, '#a9713f')
    + ''.join(f'<circle cx="{x}" cy="{y}" r=".9" fill="#6b3d22"/>' for x, y in ((40, 44), (44, 50), (71, 43), (74, 49), (50, 41.5), (64, 51.5), (47, 46), (68, 46))), hs=1.0)
# mocha: glass mug, chocolate coffee, cream swirl and a drizzle
I['mocha'] = svg(P(glassbody(56, 38, 26, 98, 21, close=True), '#f1e7d8', stroke=False) + P(band(56, 38, 26, 98, 21, 46, 98), '#6c3b22', stroke=False)
    + P(band(56, 38, 26, 98, 21, 46, 58), '#9a6238', stroke=False)
    + P('M34 37 C36 27 46 24 54 27 C58 20 70 22 71 29 C78 29 81 35 78 39 C70 44 42 44 34 37 Z', '#fbf5ea', 2.2)
    + P('M42 32 C48 36 52 28 58 32 C63 35 67 30 72 33', None, 1.6, stroke=False).replace('fill="none"', 'fill="none" stroke="#6c3b22" stroke-width="2" stroke-linecap="round"')
    + P(glassbody(56, 40, 26, 98, 21)) + P(handle(80, 54, 1.2)))
# chemex: hourglass, wooden collar, coffee in the lower half
I['chemex'] = svg(P('M30 20 L54 56 L34 94 C36 105 84 105 86 94 L66 56 L90 20 Z', '#f6efe3', stroke=False)
    + P('M40.5 82 C46 85.5 74 85.5 79.5 82 L86 94 C84 105 36 105 34 94 Z', '#7d4524', stroke=False) + P('M40.5 82 C48 79 72 79 79.5 82 C72 85.5 48 85.5 40.5 82 Z', '#96582f', stroke=False)
    + P(ell(60, 20, 30, 7)) + P('M30.5 22 C37 34 47 46 54 56 C46 68 37 82 34 94 C36 105.5 84 105.5 86 94 C83 82 74 68 66 56 C73 46 83 34 89.5 22')
    + P('M48 49 C55 52.5 65 52.5 72 49 L68 63 C63 65.5 57 65.5 52 63 Z', '#c08a54', 2.2) + P('M60 64 L60 71', None, 1.8) + '<circle cx="60" cy="73" r="2.2" fill="#c08a54" stroke="#141312" stroke-width="1.2"/>')
# aeropress: plunger and chamber standing on a mug
I['aeropress'] = svg(P('M47 30 L47 70 L73 70 L73 30 Z', '#eee6d8', stroke=False) + P('M48.5 48 L48.5 70 L71.5 70 L71.5 48 Z', '#6f3f22', stroke=False)
    + P('M44 12 L76 12 L76 18 L44 18 Z', '#3a3532', 2.2) + P('M53 18 L53 30 M67 18 L67 30', None, 2.2) + P('M45 30 L75 30', None, 2.6)
    + P('M47 30 L47 70 M73 30 L73 70') + P('M42 70 L78 70 L78 76 L42 76 Z', '#3a3532', 2.2)
    + P(cupbody(60, 80, 24, 106, 17, close=True), PAPER, stroke=False) + P(ell(60, 80, 20, 4.6), '#7d4524', stroke=False) + P(ell(60, 79.5, 24, 6.6)) + P(cupbody(60, 82, 24, 106, 17)) + P(handle(82, 86, .8))
    + P('M60 76 L60 79', None, 1.6))
# batch brew: a full mug of black filter coffee, steaming
I['batch-brew'] = svg(P(cupbody(56, 44, 28, 98, 24, belly=.7, close=True), PAPER, stroke=False) + P(ell(56, 42.5, 23.8, 6.8), '#4a2a17', stroke=False)
    + P(ell(56, 42, 28, 9.6)) + P(cupbody(56, 45, 28, 98, 24, belly=.7)) + P(handle(82, 56, 1.3)) + steam(52, 28))
# cold brew: tall glass, dark coffee over ice
I['cold-brew'] = svg(P(glassbody(58, 30, 24, 104, 18, close=True), '#efe6d8', stroke=False) + P(band(58, 30, 24, 104, 18, 40, 104), '#4a2a17', stroke=False)
    + ice(44, 46, 11, 14) + ice(60, 52, 11, -18) + ice(48, 66, 10, 30) + P(ell(58, 30, 20, 5.4), '#5d3620', stroke=False) + ice(50, 25, 9, 20, .9) + ice(62, 27, 8, -12, .9)
    + P(ell(58, 29.5, 24, 8)) + P(glassbody(58, 32, 24, 104, 18)))
I['iced-latte'] = svg(P(glassbody(58, 30, 24, 104, 18, close=True), '#efe6d8', stroke=False) + P(band(58, 30, 24, 104, 18, 40, 104), '#ead8bd', stroke=False)
    + P(band(58, 30, 24, 104, 18, 40, 64), '#a8703f', stroke=False) + P(band(58, 30, 24, 104, 18, 60, 72), '#cba27a', stroke=False)
    + ice(45, 46, 11, 14) + ice(61, 54, 11, -18) + ice(49, 70, 10, 30) + P(ell(58, 30, 20, 5.4), '#b98150', stroke=False)
    + straw(70, 12, 60, 60) + P(ell(58, 29.5, 24, 8)) + P(glassbody(58, 32, 24, 104, 18)))
I['hot-chocolate'] = svg(P(cupbody(56, 46, 29, 98, 23, belly=.7, close=True), PAPER, stroke=False) + P(ell(56, 44.5, 24.8, 7), '#5c3220', stroke=False)
    + ''.join(f'<rect x="{x}" y="{y}" width="9" height="6.5" rx="2.4" transform="rotate({r} {x+4} {y+3})" fill="#fffaf2" stroke="#141312" stroke-width="1.3"/>' for x, y, r in ((42, 39, -12), (54, 42, 8), (63, 37.5, 22)))
    + P(ell(56, 44, 29, 10)) + P(cupbody(56, 47, 29, 98, 23, belly=.7)) + P(handle(83, 58, 1.25)) + steam(52, 28))
I['lemonade'] = svg(P(glassbody(56, 32, 24, 104, 18, close=True), '#f3ecd9', stroke=False) + P(band(56, 32, 24, 104, 18, 42, 104), '#f1d660', stroke=False)
    + ice(43, 50, 11, 14) + ice(58, 60, 11, -18) + P(ell(56, 32, 20, 5.4), '#f5e07c', stroke=False)
    + '<circle cx="80" cy="30" r="12" fill="#f7e27a" stroke="#141312" stroke-width="2.4"/><circle cx="80" cy="30" r="8" fill="#fbf0b0"/>'
    + ''.join(P(f'M80 30 L{80+8*dx:.1f} {30+8*dy:.1f}', None, 1.2) for dx, dy in ((1, 0), (.5, .87), (-.5, .87), (-1, 0), (-.5, -.87), (.5, -.87)))
    + P('M44 28 C40 20 44 14 52 14 C54 21 51 27 44 28 Z', '#7fae55', 2) + P(ell(56, 31.5, 24, 8)) + P(glassbody(56, 34, 24, 104, 18)))
I['smoothie'] = svg(P(glassbody(58, 32, 24, 104, 17, close=True), '#f3ecd9', stroke=False) + P(band(58, 32, 24, 104, 17, 36, 104), '#cf6585', stroke=False)
    + P(ell(58, 32, 20, 5.4), '#dd86a0', stroke=False) + '<circle cx="50" cy="31" r="2.6" fill="#9c2f52"/><circle cx="57" cy="33" r="2.2" fill="#9c2f52"/>'
    + straw(72, 10, 62, 62, '#f3ecd9') + P(ell(58, 31.5, 24, 8)) + P(glassbody(58, 34, 24, 104, 17)))
# tea: glass teapot with amber tea
I['loose-leaf-tea'] = svg(P('M30 62 C30 44 44 36 58 36 C72 36 86 44 86 62 C86 82 74 94 58 94 C42 94 30 82 30 62 Z', '#f6efe3', stroke=False)
    + P('M31 66 C32 84 44 94 58 94 C72 94 84 84 85 66 C76 70 40 70 31 66 Z', '#c47a2c', stroke=False) + P('M31 66 C40 62.5 76 62.5 85 66 C76 70 40 70 31 66 Z', '#d99444', stroke=False)
    + P('M30 62 C30 44 44 36 58 36 C72 36 86 44 86 62 C86 82 74 94 58 94 C42 94 30 82 30 62 Z')
    + P('M44 38 C48 33 68 33 72 38', None, 2.6) + '<circle cx="58" cy="29" r="4" fill="#fbf7ef" stroke="#141312" stroke-width="2.4"/>'
    + P('M31 58 C20 54 14 46 12 40 C18 42 26 46 32 50', '#f6efe3', 2.6) + P('M85 52 C98 50 102 62 97 70 C93 76 87 78 83 76'))
I['herbal-infusion'] = svg(P(saucer(56, 88, 40)) + P(cupbody(56, 48, 30, 91, 18, close=True), '#f6efe3', stroke=False) + P(cupbody(56, 60, 28.5, 91, 18, close=True), '#d9cf74', stroke=False)
    + P(ell(56, 47, 25.6, 7.2), '#e3da8a', stroke=False) + P('M50 47 C52 42 58 41 62 44 C60 49 54 50 50 47 Z', '#7fae55', 1.6) + P(ell(56, 46.5, 30, 10)) + P(cupbody(56, 49, 30, 91, 18)) + P(handle(84, 56, 1.05)))
I['iced-tea'] = svg(P(glassbody(56, 32, 24, 104, 18, close=True), '#f3ecd9', stroke=False) + P(band(56, 32, 24, 104, 18, 42, 104), '#c9812f', stroke=False)
    + ice(43, 50, 11, 14) + ice(58, 62, 11, -18) + ice(47, 76, 10, 28) + P(ell(56, 32, 20, 5.4), '#d99a48', stroke=False)
    + '<circle cx="80" cy="30" r="12" fill="#f7e27a" stroke="#141312" stroke-width="2.4"/><circle cx="80" cy="30" r="8" fill="#fbf0b0"/>'
    + ''.join(P(f'M80 30 L{80+8*dx:.1f} {30+8*dy:.1f}', None, 1.2) for dx, dy in ((1, 0), (.5, .87), (-.5, .87), (-1, 0), (-.5, -.87), (.5, -.87)))
    + P(ell(56, 31.5, 24, 8)) + P(glassbody(56, 34, 24, 104, 18)))
# food
I['croissant'] = svg(P('M14 74 C12 58 26 42 46 38 C56 32 70 32 80 40 C96 44 108 58 106 76 C104 84 96 86 92 80 C90 72 84 66 76 66 C66 62 54 62 44 66 C36 66 30 72 28 80 C24 86 16 84 14 74 Z', '#dba45c')
    + P('M46 38 C42 48 42 58 44 66 M60 34 C58 44 58 54 60 63 M80 40 C78 50 76 58 76 66 M28 52 C30 60 32 66 36 68 M94 54 C92 60 88 66 84 68', None, 2))
I['cinnamon-roll'] = svg(P(ell(60, 62, 40, 30), '#d79c58') + P('M60 62 C56 58 62 54 66 58 C72 64 62 74 52 70 C40 64 44 46 60 44 C80 42 90 60 82 74 C74 88 46 90 34 76 C26 64 30 46 44 38', None, 2.4)
    + P('M34 54 C40 50 44 58 50 54 M70 50 C76 52 78 46 84 50 M46 80 C52 76 58 84 66 80', None, 3, stroke=False).replace('fill="none"', 'fill="none" stroke="#fff8ec" stroke-width="3.6" stroke-linecap="round"'))
I['simit'] = svg(P(ell(60, 62, 42, 32), '#c9883c') + P(ell(60, 60, 17, 11), '#fbf7ef')
    + P('M24 50 C30 56 30 66 26 74 M40 36 C46 42 46 50 44 54 M74 34 C72 42 74 48 78 52 M96 50 C90 58 92 66 96 74 M48 88 C50 80 56 76 60 74 M76 88 C74 82 70 76 66 73', None, 1.8)
    + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="1.9" ry="1.1" transform="rotate({r} {x} {y})" fill="#f7e9c8"/>' for x, y, r in ((30, 60, 30), (36, 46, -20), (52, 38, 40), (66, 37, -30), (84, 46, 20), (90, 62, 60), (84, 78, -40), (66, 86, 10), (52, 84, 50), (36, 76, -10), (44, 58, 70), (78, 62, -60), (60, 80, 0), (60, 44, 20))))
# borek: a layered slice with a line of spinach
I['borek'] = svg(P('M16 86 L60 28 L104 86 C76 96 44 96 16 86 Z', '#e2b468') + P('M16 86 C44 96 76 96 104 86 L104 94 C76 104 44 104 16 94 Z', '#c99548')
    + P('M17 90 C44 100 76 100 103 90', None, 3, stroke=False).replace('fill="none"', 'fill="none" stroke="#5f8a3a" stroke-width="3.4" stroke-linecap="round"')
    + P('M34 64 C48 70 72 70 86 64 M44 50 C52 54 68 54 76 50 M26 76 C46 84 74 84 94 76', None, 1.8)
    + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="1.8" ry="1" transform="rotate({r} {x} {y})" fill="#3a2a1a"/>' for x, y, r in ((56, 44, 20), (64, 58, -30), (48, 60, 40), (72, 72, 10), (42, 74, -20), (58, 76, 60))))
I['baklava'] = svg(''.join(
    P(f'M{x} {y} L{x+24} {y-13} L{x+48} {y} L{x+24} {y+13} Z', '#dca24e') + P(f'M{x} {y} L{x} {y+11} L{x+24} {y+24} L{x+48} {y+11} L{x+48} {y} L{x+24} {y+13} Z', '#bd7f32')
    + P(f'M{x+24} {y+13} L{x+24} {y+24}', None, 2) + P(f'M{x+3} {y+5} L{x+24} {y+17} L{x+45} {y+5}', None, 1.3)
    + f'<ellipse cx="{x+24}" cy="{y}" rx="9" ry="4.6" fill="#7fae55" stroke="#141312" stroke-width="1.6"/>'
    for x, y in ((12, 48), (58, 62), (20, 76))))
I['sandwiches'] = svg(P('M14 84 L62 30 L106 84 Z', '#f3e2c2') + P('M14 84 L106 84 L106 98 L14 98 Z', '#e8cf9f')
    + P('M15 88 C24 84 30 92 38 88 C46 84 52 92 60 88 C68 84 74 92 82 88 C90 84 96 92 105 88', None, 3, stroke=False).replace('fill="none"', 'fill="none" stroke="#6f9d45" stroke-width="3.6" stroke-linecap="round"')
    + P('M15 93 L105 93', None, 3, stroke=False).replace('fill="none"', 'fill="none" stroke="#d9694f" stroke-width="3" stroke-linecap="round"')
    + P('M14 84 L62 30 L106 84 L106 98 L14 98 Z') + P('M14 84 L106 84', None, 2.2) + P('M62 30 L62 18', None, 2) + '<circle cx="62" cy="16" r="3" fill="#d9694f" stroke="#141312" stroke-width="1.4"/>')

import xml.dom.minidom
for k, v in I.items():
    xml.dom.minidom.parseString(v)
    open(os.path.join(OUT, k + '.svg'), 'w').write(v)
print(len(I), 'icons')
