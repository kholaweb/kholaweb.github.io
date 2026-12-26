"""Schémas et courbes des exercices E3.17 et E3.21.  py contenu/electricite/e3/figures_E3b.py"""
import math, os, sys
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, '..', '..', '..', 'scripts'))
from schemas import Dessin, planche   # noqa: E402
import kholor_svg as k   # noqa: E402

F = os.path.join(ICI, 'figures')
exp, log, sqrt = math.exp, math.log, math.sqrt


def grille(d, g, xs, ys, x0, x1, y0, y1):
    """Quadrillage pâle d'un graphe, pour la lecture des valeurs."""
    for x in xs:
        d.brut(k.line(g.P(x, y0), g.P(x, y1), color='#c8c8c8', width=.1), g.P(x, y0), g.P(x, y1))
    for y in ys:
        d.brut(k.line(g.P(x0, y), g.P(x1, y), color='#c8c8c8', width=.1), g.P(x0, y), g.P(x1, y))


# ------------------------------------------------------------------ E3.17
d = Dessin()
# courbe 1 : t en ms, u en volts
g = d.graphe(0, 26, 10, 4.4)
grille(d, g, [1, 2, 3, 4], [1, 2, 3, 4, 5], 0, 4.4, 0, 5.4)
d.axes(g, 4.7, -.6, 6.3, 't (`ms`)', 'u (`V`)', x0=-1.8)
d.courbe(g, lambda t: 0.0, -1.6, 0)
d.courbe(g, lambda t: 5 * exp(-t), 0, 4.4)
d.brut(k.line(g.P(0, 0), g.P(0, 5), color=k.COURBES[0], width=.45), g.P(0, 0), g.P(0, 5))
d.texte(g.P(0, 0)[0] - 1.8, g.P(0, 0)[1] + 4.2, '`0`')
for x in (1, 2, 3, 4):
    d.repere(g, x=x, nom=str(x))
for y in (1, 3, 5):
    d.repere(g, y=y, nom=str(y))
d.texte(*[c + e for c, e in zip(g.P(2.6, 4.4), (0, 0))], '`courbe 1`')
# courbe 2 : t en dixièmes de ms, u/2
g = d.graphe(78, 26, 10, 4.4)
grille(d, g, [.5 * j for j in range(1, 9)], [1, 2, 3, 4, 5], 0, 4.4, 0, 5.4)
d.axes(g, 4.7, -.6, 6.3, 't (`ms`)', 'u (`V`)', x0=-1.8)
d.courbe(g, lambda t: 0.0, -1.6, 0)
d.courbe(g, lambda t: 5 * (1 - exp(-t / .7)), 0, 4.4)
for x, n in ((1, '0,1'), (2, '0,2'), (3, '0,3'), (4, '0,4')):
    d.repere(g, x=x, nom=n)
for y, n in ((1, '2'), (3, '6'), (5, '10')):
    d.repere(g, y=y, nom=n)
d.texte(g.P(0, 0)[0] - 1.8, g.P(0, 0)[1] + 4.2, '`0`')
d.texte(*g.P(2.6, 6.0), '`courbe 2`')
d.save('E3_17_enon_img1', F)

d = Dessin()


def montage(x, y, titre, dipole, parallele=False):
    """Source E à gauche, interrupteur K en haut, dipôle à droite entre les bornes de u."""
    d.tension((x, y + 26), (x, y), 'E', 'g')
    if parallele:
        d.fil((x, y), (x + 10, y))
        d.interrupteur((x + 20, y), (x + 10, y), True, '`K`', 'h')
        d.fil((x + 20, y), (x + 38, y))
        d.res((x + 24, y), (x + 24, y + 26), 'R', 'g')
        d.noeud((x + 24, y)); d.noeud((x + 24, y + 26))
        d.bob((x + 38, y), (x + 38, y + 26), 'L', 'g')
        d.fil((x + 38, y + 26), (x, y + 26))
        d.courant((x + 38, y + 20), (x + 38, y + 26), 'i', 'd')
        d.fleche((x + 44, y + 22), (x + 44, y + 4), 'u', 'd')
    else:
        d.res((x, y), (x + 17, y), 'R')
        d.fil((x + 17, y), (x + 21, y))
        d.interrupteur((x + 31, y), (x + 21, y), True, '`K`', 'h')
        d.fil((x + 31, y), (x + 38, y))
        if dipole == 'L':
            d.bob((x + 38, y), (x + 38, y + 26), 'L', 'g')
        else:
            d.cond((x + 38, y), (x + 38, y + 26), 'C', 'g')
        d.fil((x + 38, y + 26), (x, y + 26))
        d.courant((x, y + 8), (x, y), 'i', 'd', t=.5)
        d.fleche((x + 44, y + 22), (x + 44, y + 4), 'u', 'd')
    d.texte(x + 19, y + 33, '`%s`' % titre)


montage(0, 0, 'montage 1', 'L', True)
montage(72, 0, 'montage 2', 'L')
montage(36, 46, 'montage 3', 'C')
d.save('E3_17_enon_img2', F)


# ------------------------------------------------------------------ E3.21
d = Dessin()
RX, RY, LX = 6.0, 11.0, 52.0
d.brut(k.ellipse((0, 0), 4.3, 8.0, color=k.PRUNE, width=k.TS, fill=k.FOND_SOLIDE), (-4.3, -8), (4.3, 8))
d.brut(k.ellipse((0, 0), RX, RY, color=k.PRUNE, width=.45), (-RX, -RY), (RX, RY))
for y in (-RY, RY):
    d.brut(k.line((0, y), (LX, y), color=k.PRUNE, width=.45), (0, y), (LX, y))
demi = [(LX + RX * math.sin(math.pi * j / 40), -RY * math.cos(math.pi * j / 40)) for j in range(41)]
d.brut(k.poly(demi, color=k.PRUNE, width=.45), *demi)
d.brut(k.arrow((14, 19), (1.5, 2)), (1.5, 2), (14, 19)); d.texte(14, 22.5, '`axoplasme`')
d.brut(k.arrow((46, -18), (38, -11.2)), (38, -18), (46, -11)); d.texte(46, -20, '`membrane`')
d.texte(36, 18, '`extérieur`')
d.save('E3_21_enon_img1', F)


def cellule(d, x, pas=26):
    d.res((x, 0), (x + 16, 0), 'R')
    d.fil((x + 16, 0), (x + pas, 0))
    d.res((x + 16, 0), (x + 16, 26), "R'", 'g')
    d.fil((x + 16, 0), (x + pas, 0))
    d.cond((x + pas, 0), (x + pas, 26), 'C', 'd')
    d.noeud((x + 16, 0)); d.noeud((x + 16, 26))


d = Dessin()
d.tension((0, 26), (0, 0), 'e', 'g')
for j in range(3):
    x = j * 32
    cellule(d, x)
    if j < 2:
        d.fil((x + 26, 0), (x + 32, 0))
        d.noeud((x + 26, 0)); d.noeud((x + 26, 26))
d.fil((0, 26), (90, 26))
d.noeud((90, 0)); d.noeud((90, 26))
d.fil((90, 0), (96, 0), pointille=True); d.fil((90, 26), (96, 26), pointille=True)
d.save('E3_21_enon_img2', F)

d = Dessin()
d.tension((0, 26), (0, 0), 'e(t)', 'g')
d.res((0, 0), (24, 0), 'R')
d.res((24, 0), (24, 26), "R'", 'g')
d.cond((40, 0), (40, 26), 'C', 'g')
d.fil((24, 0), (54, 0)); d.courant((44, 0), (50, 0), 'i = 0', 'h')
d.fil((0, 26), (54, 26))
d.noeud((24, 0)); d.noeud((24, 26)); d.noeud((40, 0)); d.noeud((40, 26))
d.borne((54.6, 0)); d.borne((54.6, 26)); d.fleche((54.6, 23), (54.6, 3), 'u(t)', 'd')
d.save('E3_21_enon_img3', F)

d = Dessin()
d.borne((-.6, 0)); d.borne((-.6, 28))
d.fil((0, 0), (8, 0)); d.courant((0, 0), (8, 0), 'i(x)', 'h')
d.res((8, 0), (30, 0), 'λ`d`x')
d.res((34, 0), (34, 28), ('`1`', 'g`d`x'), 'g')
d.cond((50, 0), (50, 28), 'γ`d`x', 'd')
d.fil((30, 0), (74, 0)); d.courant((60, 0), (72, 0), 'i(x+`d`x)', 'h')
d.fil((0, 28), (74, 28))
d.noeud((34, 0)); d.noeud((34, 28)); d.noeud((50, 0)); d.noeud((50, 28))
d.borne((74.6, 0)); d.borne((74.6, 28))
d.fleche((-.6, 25), (-.6, 3), 'u(x)', 'g'); d.fleche((74.6, 25), (74.6, 3), 'u(x+`d`x)', 'd')
d.save('E3_21_enon_img4', F)

delta = 1 / sqrt(6.0e9 * 5.6e-4) * 1000          # mm
d = Dessin()
g = d.graphe(0, 30, 24, 26)
d.axes(g, 3.3, -.08, 1.2, 'x (`mm`)', ('u(x)', 'u_{o}'), x0=0)
d.courbe(g, lambda x: exp(-x / delta), 0, 3.0)
d.brut(k.line(g.P(0, 1), g.P(delta, 0), dashed=True, color=k.COURBES[0], width=.2), g.P(0, 1), g.P(delta, 0))
d.rappel(g, (delta, exp(-1)), (delta, 0)); d.rappel(g, (0, exp(-1)), (delta, exp(-1)))
d.repere(g, y=1, nom='`1`'); d.repere(g, y=exp(-1), nom='`0,37`'); d.repere(g, x=delta, nom='δ')
for x in (1, 2, 3):
    d.repere(g, x=x, nom=str(x))
d.save('E3_21_cor_img1', F)

