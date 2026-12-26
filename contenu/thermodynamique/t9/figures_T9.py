"""Schémas des exercices T9 (physique statistique)."""
import math, os, sys
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, '..', '..', '..', 'scripts'))
import schemas             # noqa: E402,F401  (chemin de kholor_svg)
from couleurs import colorer  # noqa: E402

F = os.path.join(ICI, 'figures')
os.makedirs(F, exist_ok=True)
colorer(globals())


def pt(x, y):
    return (x, -y)


def courbe(d, pts, couleur='#000', largeur=.26, tirets=False):
    c = [pt(*q) for q in pts]
    d.brut(kc.poly(c, color=couleur, width=largeur, dots=tirets), *c)


def trait(d, a, b, couleur='#000', largeur=.2):
    d.brut(kc.line(pt(*a), pt(*b), color=couleur, width=largeur), pt(*a), pt(*b))


def rappel(d, a, b):
    d.fil(pt(*a), pt(*b), pointille=True)


def axe(d, a, b):
    d.fleche(pt(*a), pt(*b))


# ══ T9.2 : potentiel de Morse ═══════════════════════════════════════════
a, alpha = 74.14, 2.002e-2          # pm, pm^-1
morse = lambda r: (1 - math.exp(-alpha * (r - a))) ** 2
para = lambda r: (alpha * (r - a)) ** 2
d = Dessin()
sx, sy = 80.0 / 300.0, 14.0         # mm par pm, mm par unité de E/E0
P = lambda r, e: (sx * r, sy * e)
axe(d, (0, 0), (sx * 320, 0))
nom(d, (sx * 320, 0), 'r', 1.4, -.1, 'start')
axe(d, (0, 0), (0, sy * 3.5))
nom(d, (0, sy * 3.5), 'E_p', 2.0, 0, 'start')
rappel(d, P(0, 1), P(300, 1))
nom(d, P(0, 1), 'E_0', -1.6, 0, 'end')
nom(d, (0, 0), '`0`', -2.0, -2.4)
rappel(d, P(a, 0), P(a, 1))
trait(d, (sx * a, -.8), (sx * a, .8))
nom(d, P(a, 0), 'a', 0, -3.2)
def suite(u, v, f):
    pts = []
    for i in range(801):
        r = u + (v - u) * i / 800
        if f(r) <= 3.2:
            pts.append(P(r, f(r)))
    return pts
courbe(d, suite(1, 300, morse), kc.COURBES[0], .4)
courbe(d, suite(a - 62, a + 62, para), kc.COURBES[1], .34)
nom(d, P(235, 1), 'E_p(r)', 0, -5.0, 'middle', kc.COURBES[0])
nom(d, P(a + 62, para(a + 62)), '`parabole`', 1.6, 0, 'start', kc.COURBES[1])
d.save('T9_2_cor_graphe1', F)
print('figures T9 écrites')
