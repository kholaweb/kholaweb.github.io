"""Schémas des exercices E1.5 à E1.9, à la charte des livres (kholor_svg).

    py contenu/electricite/e1/figures_E1.py

Écrit les SVG (et leurs PNG de repli) dans contenu/electricite/e1/figures/.
Le composeur de pages les convertit pour le web (couleurs suivant le thème).
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.expanduser('~'), 'Documents', 'kholor', 'kholor_edition',
                                'kholor_claude_code', 'kholor_production'))
sys.dont_write_bytecode = True
from kholor_svg import *

ICI = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'figures')
os.makedirs(ICI, exist_ok=True)


def hres(x0, x1, y):
    return resistor((x0, y), (x1, y))


def vres(x, y0, y1):
    return resistor((x, y0), (x, y1))


def fleche(a, b):
    """Flèche d'un courant, posée sur un fil."""
    u = unit(a, b)
    return head((b[0], b[1]), u)


def lab(x, y, t, sub=None, anchor='middle', it=True):
    return text(x, y, t, sub, it=it, anchor=anchor)


def morceaux(x, y, pieces, anchor='middle'):
    return rich(x, y, pieces, anchor)[0]


# ------------------------------------------------------------------ E1.5
def e1_5(courants=False):
    xg, xa, xb, xd, yh, yb = 14.0, 44.0, 80.0, 110.0, 12.0, 44.0
    ym = (yh + yb) / 2
    b = ''
    b += line((xg, yh), (xg, ym - CR)) + vsource((xg, ym)) + line((xg, ym + CR), (xg, yb))
    b += line((xd, yh), (xd, ym - CR)) + vsource((xd, ym)) + line((xd, ym + CR), (xd, yb))
    b += hres(xg, xa, yh) + hres(xa, xb, yh) + hres(xb, xd, yh)
    b += vres(xa, yh, yb) + vres(xb, yh, yb)
    b += line((xg, yb), (xd, yb))
    b += arrow((xg - 6.0, ym + 4.5), (xg - 6.0, ym - 4.5)) + lab(xg - 7.6, ym + 1.2, 'E', '1', anchor='end')
    b += arrow((xd + 6.0, ym + 4.5), (xd + 6.0, ym - 4.5)) + lab(xd + 7.6, ym + 1.2, 'E', '2', anchor='start')
    b += lab((xg + xa) / 2, yh - 3.0, 'r', '1') + lab((xa + xb) / 2, yh - 3.0, 'R') + lab((xb + xd) / 2, yh - 3.0, 'r', '2')
    b += lab(xa + 3.2, ym + 1.2, 'R', '1', anchor='start') + lab(xb + 3.2, ym + 1.2, 'R', '2', anchor='start')
    b += fleche((xa + 2.0, yh), (xa + 7.0, yh)) + lab(xa + 5.5, yh + 4.6, 'I')
    for p in ((xa, yh), (xb, yh), (xa, yb), (xb, yb)):
        b += node(p)
    b += lab(xa, yh - 2.4, 'A') + lab(xb, yh - 2.4, 'B') + lab(xa, yb + 4.8, 'M')
    if courants:
        b += fleche((xg + 2.0, yh), (xg + 8.0, yh)) + lab(xg + 6.0, yh + 4.6, 'I', '1')
        b += fleche((xd - 2.0, yh), (xd - 8.0, yh)) + lab(xd - 6.0, yh + 4.6, 'I', '2')
        b += fleche((xa, yb - 6.5), (xa, yb - 2.0)) + morceaux(xa + 2.0, yb - 2.6, [I('I'), SR('1'), R(' − '), I('I')], 'start')
        b += fleche((xb, yb - 6.5), (xb, yb - 2.0)) + morceaux(xb + 2.0, yb - 2.6, [I('I'), SR('2'), R(' + '), I('I')], 'start')
    return b


save('E1_5_enon_img1', 128, 52, e1_5(), ICI)
save('E1_5_cor_img1', 128, 52, e1_5(courants=True), ICI)


# ------------------------------------------------------------------ E1.6
def e1_6(courants=False):
    xa, xb, xc, yh, ym, yb = 14.0, 66.0, 100.0, 10.0, 34.0, 58.0
    b = ''
    b += line((xa, yh), (xc, yh)) + line((xa, yb), (xc, yb))
    for x in (xa, xb, xc):
        b += vres(x, yh, ym) + vres(x, ym, yb)
    xs = 28.0
    b += line((xa, ym), (xs - CR, ym)) + vsource((xs, ym), vertical=False) + hres(xs + CR, xb, ym)
    b += hres(xb, xc, ym)
    b += arrow((xs + 4.5, ym - 5.4), (xs - 4.5, ym - 5.4)) + lab(xs, ym - 7.0, 'E')
    for x, y in ((xa, ym), (xb, ym), (xc, ym), (xb, yh), (xb, yb)):
        b += node((x, y))
    b += lab(xa - 2.6, ym + 1.2, 'A', anchor='end') + lab(xb + 2.6, ym + 4.6, 'B', anchor='start')
    b += lab(xc + 2.6, ym + 1.2, 'C', anchor='start')
    xm = (xb + xc) / 2
    b += point((xm, yh)) + lab(xm, yh - 2.2, 'M') + point((xm, yb)) + lab(xm, yb + 4.6, 'N')
    # r à côté de chacune des huit résistances
    for x in (xa, xb, xc):
        for y in ((yh + ym) / 2, (ym + yb) / 2):
            b += lab(x - 3.0, y + 1.2, 'r', anchor='end')
    b += lab((xs + CR + xb) / 2, ym - 3.0, 'r') + lab((xb + xc) / 2, ym - 3.0, 'r')
    b += fleche((xs + CR + 8.0, ym), (xs + CR + 3.0, ym)) + lab(xs + CR + 5.5, ym + 4.6, 'I')
    b += fleche((xc - 2.0, ym), (xc - 7.0, ym)) + lab(xc - 4.5, ym + 4.6, 'i')
    if courants:
        x1 = 38.0
        b += fleche((x1 - 3.0, yh), (x1 + 3.0, yh)) + morceaux(x1, yh - 2.4, [I('I'), R('/2')])
        b += fleche((x1 - 3.0, yb), (x1 + 3.0, yb)) + morceaux(x1, yb + 5.0, [I('I'), R('/2')])
        num = [I('I'), R(' − '), I('i')]
        b += fleche((xb, yh + 2.0), (xb, yh + 6.0)) + frac(xb + 3.4, yh + 5.4, num, [R('2')], 'start')[0]
        b += fleche((xb, yb - 2.0), (xb, yb - 6.0)) + frac(xb + 3.4, yb - 4.6, num, [R('2')], 'start')[0]
        b += fleche((xc, yh + 2.0), (xc, yh + 6.0)) + morceaux(xc + 2.6, yh + 5.4, [I('i'), R('/2')], 'start')
        b += fleche((xc, yb - 2.0), (xc, yb - 6.0)) + morceaux(xc + 2.6, yb - 3.4, [I('i'), R('/2')], 'start')
    return b


save('E1_6_enon_img1', 110, 66, e1_6(), ICI)
save('E1_6_cor_img1', 112, 66, e1_6(courants=True), ICI)


def diode(c, vers_la_gauche):
    """Diode idéale centrée en c, horizontale, passante dans le sens indiqué."""
    x, y = c
    s = -1.0 if vers_la_gauche else 1.0
    tri = [(x - s * 2.2, y - 2.2), (x - s * 2.2, y + 2.2), (x + s * 2.2, y)]
    return (line((x - 2.2, y), (x + 2.2, y)) + poly(tri, closed=True, fill='#000')
            + line((x + s * 2.2, y - 2.2), (x + s * 2.2, y + 2.2)))


b = ''
for x0, gauche, rep in ((2.0, True, '(a)'), (72.0, False, '(b)')):
    y = 9.0
    b += lab(x0 + 2.6, y - 2.0, 'B', anchor='end') + lab(x0 + 57.4, y - 2.0, 'C', anchor='start')
    b += line((x0, y), (x0 + 6.0, y)) + hres(x0 + 6.0, x0 + 30.0, y)
    b += lab(x0 + 18.0, y - 3.0, 'r')
    b += line((x0 + 30.0, y), (x0 + 40.0, y)) + diode((x0 + 42.2, y), gauche) + line((x0 + 44.4, y), (x0 + 60.0, y))
    b += lab(x0 + 30.0, 19.0, rep, it=False)
    b += terminal((x0 + 4.0, y)) + terminal((x0 + 56.0, y))    # bornes du dipôle
save('E1_6_cor_img2', 136, 22, b, ICI)


# ------------------------------------------------------------------ E1.8
def voltametre(c):
    x, y = c
    s = f'<circle class="s" cx="{f(x)}" cy="{f(y)}" r="{f(CR)}"/>'
    s += line((x - CR, y), (x - 1.0, y)) + line((x + 1.0, y), (x + CR, y))
    s += line((x - 1.0, y - 2.2), (x - 1.0, y + 2.2)) + line((x + 1.0, y - 2.2), (x + 1.0, y + 2.2))
    return s


def e1_8():
    xg, xm, xd, yh, ym, yb = 12.0, 48.0, 84.0, 12.0, 32.0, 50.0
    b = ''
    xs = (xg + xd) / 2
    b += line((xg, yh), (xs - CR, yh)) + vsource((xs, yh), vertical=False) + line((xs + CR, yh), (xd, yh))
    b += line((xg, yh), (xg, yb)) + line((xd, yh), (xd, ym))
    b += hres(xg, xm, ym) + hres(xm, xd, ym)
    xv = (xg + xm) / 2
    b += line((xg, yb), (xv - CR, yb)) + voltametre((xv, yb)) + line((xv + CR, yb), (xm, yb)) + line((xm, yb), (xm, ym))
    b += arrow((xs + 4.5, yh - 5.4), (xs - 4.5, yh - 5.4)) + lab(xs, yh - 7.0, 'E')
    b += node((xg, ym)) + node((xm, ym))
    b += lab(xv, ym - 3.0, 'x') + morceaux((xm + xd) / 2, ym - 3.0, [I('R'), R(' − '), I('x')])
    b += fleche((xg, yh + 6.0), (xg, yh + 11.0)) + lab(xg - 2.4, yh + 9.6, 'I', anchor='end')
    b += fleche((xm, yb - 6.0), (xm, yb - 11.0)) + lab(xm + 2.4, yb - 7.4, 'i', anchor='start')
    b += morceaux(xv, yb + 8.0, [R('('), I('E'), R('′, '), I('r'), R(')')])
    return b


save('E1_8_enon_img1', 92, 62, e1_8(), ICI)


def courbe_e1_8():
    g = Graphe(14.0, 58.0, 8.6, 15.0)
    b = g.axes(0, 10.9, 0, 3.45, nom_x=[I('x'), R(' (Ω)')], nom_y=[I('i'), R(' (A)')])
    b += g.graduations_x([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], nd=0)
    b += g.graduations_y([1, 2, 3], nd=0)
    rouge = COURBES[0]
    b += g.courbe(lambda x: 0.0, 0.0, 4.0, color=rouge, width=0.5)
    b += g.courbe(lambda x: (10 * x - 40) / (20 + 10 * x - x * x), 4.0, 10.0, color=rouge, width=0.34)
    b += g.rappel(10, 3, color=rouge)
    b += point(g.P(4, 0), d=1.2, color=rouge) + point(g.P(10, 3), d=1.2, color=rouge)
    return b


save('E1_8_cor_graphe1', 118, 66, courbe_e1_8(), ICI)


# ------------------------------------------------------------------ E1.9
def e1_9():
    xg, xd, yh, yb, xs, xr = 16.0, 76.0, 14.0, 34.0, 32.0, 56.0
    b = line((xg, yh), (xg, yb)) + line((xd, yh), (xd, yb))
    for y in (yh, yb):
        b += line((xg, y), (xs - CR, y)) + vsource((xs, y), vertical=False) + hres(xs + CR, xd, y)
    b += arrow((xs + 4.5, yh - 5.4), (xs - 4.5, yh - 5.4)) + lab(xs, yh - 7.0, 'e')
    b += arrow((xs + 4.5, yb + 5.4), (xs - 4.5, yb + 5.4)) + lab(xs, yb + 9.6, 'e′')
    xrr = (xs + CR + xd) / 2
    b += lab(xrr, yh - 3.0, 'r') + lab(xrr, yb - 3.0, 'r′')
    b += fleche((xg, (yh + yb) / 2 - 2.5), (xg, (yh + yb) / 2 + 2.5)) + lab(xg - 2.4, (yh + yb) / 2 + 1.2, 'i', anchor='end')
    return b


save('E1_9_cor_img1', 84, 48, e1_9(), ICI)
print('figures écrites dans', ICI)
