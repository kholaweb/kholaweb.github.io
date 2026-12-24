"""Schémas et courbes des exercices AO7.1 et AO7.2.  py contenu/electronique/ao7/figures_AO7.py"""
import math, os, sys
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, '..'))
from outils_ao import Dessin, planche, trait, aller, arrow   # noqa: E402

F = os.path.join(ICI, 'figures')

# ------------------------------------------------------------------ AO7.1 : filtre de Wien
d = Dessin()
d.borne((0, 0), None); d.fil((0.7, 0), (24, 0)); d.courant((0.7, 0), (16, 0), 'i', 'h')
d.cond((24, 0), (24, 14), 'C', 'd'); d.res((24, 14), (24, 28), 'R', 'd'); d.fil((24, 28), (24, 34)); d.noeud((24, 30))
d.fil((16, 34), (32, 34)); d.cond((16, 34), (16, 50), 'C', 'g'); d.res((32, 34), (32, 50), 'R', 'g')
d.fil((16, 50), (32, 50)); d.fil((24, 50), (24, 56))
d.fil((24, 30), (45.4, 30)); d.borne((46, 30), None)
d.fil((0, 56), (46, 56)); d.masse((24, 56))
d.fleche((0, 55), (0, 1.4), 'v_e', 'd'); d.fleche((46, 55), (46, 31.4), 'v_s', 'd')
d.save('AO7_1_enon_img1', F)

# oscillateur
d = Dessin()
a = d.aop(24, 14, plus_en_haut=True)
d.fil(a['m'], (20, 18), (20, 28)); d.noeud((20, 28)); d.res((20, 28), (20, 42), 'R_1', 'g')
d.res((20, 28), (40, 28), 'R_2', 'b'); d.fil((40, 28), (40, 14))
d.fil(a['s'], (44, 14)); d.noeud((40, 14))
d.res((44, 14), (58, 14), 'R', 'b'); d.cond((58, 14), (72, 14), 'C', 'h'); d.noeud((74, 14))
d.fil((72, 14), (86, 14)); d.res((74, 14), (74, 42), 'R', 'g'); d.cond((86, 14), (86, 42), 'C', 'g')
d.noeud((86, 14)); d.fil((86, 14), (86, 0), (16, 0), (16, 10), a['p'])
d.fil((20, 42), (96, 42)); d.masse((48, 42))
d.fleche((44, 41), (44, 16), 'v_1', 'd'); d.fil((86, 14), (96, 14)); d.fleche((96, 41), (96, 15), 'v_2', 'd')
d.save('AO7_1_enon_img2', F)

# diagrammes de Bode
H = lambda X: 1 / math.sqrt(9 + (10 ** X - 10 ** -X) ** 2)
d = Dessin()
g = d.graphe(0, 0, 17, 1.0)
d.axes(g, 2.2, -46, 8, 'X', 'G `(dB)`', x0=-2)
d.courbe(g, lambda X: 20 * math.log10(H(X)), -2, 2)
d.asymptote(g, (-2, -40), (0, 0), (2, -40))
d.fil(g.P(0, -9.5), g.P(.8, -9.5), pointille=True)
d.texte(g.P(.84, -9.5)[0], g.P(.84, -9.5)[1] + 1.1, '-9,5 `dB`', 'start')
for x in (-2, -1, 1, 2):
    d.repere(g, x=x, nom=str(x), cote='h')
for y, n in ((-20, '-20'), (-40, '-40')):
    d.repere(g, y=y, nom=n)
g = d.graphe(0, 82, 17, .25)
d.axes(g, 2.2, -105, 115, 'X', 'φ `(°)`', x0=-2)
d.courbe(g, lambda X: -math.degrees(math.atan((10 ** X - 10 ** -X) / 3)), -2, 2)
d.asymptote(g, (-2, 90), (0, 90)); d.asymptote(g, (0, -90), (2, -90))
for x in (-2, -1, 1, 2):
    d.repere(g, x=x, nom=str(x))
d.repere(g, y=-90, nom='-90')
d.repere(g, y=90); d.texte(g.P(0, 90)[0] + 2.4, g.P(0, 90)[1] + 1.1, '90', 'start')
d.save('AO7_1_cor_img1', F)

# ------------------------------------------------------------------ AO7.2 : dipôle
d = Dessin()
a = d.aop(16, 12, plus_en_haut=True)
d.borne((0, 8), "`B'`", 'g'); d.fil((0.7, 8), a['p']); d.courant((0.7, 8), (8, 8), 'i', 'h'); d.noeud((11, 8))
d.fil((11, 8), (11, -4)); d.res((11, -4), (38, -4), "R'"); d.fil((38, -4), (38, 12)); d.noeud((38, 12))
d.fil(a['s'], (38, 12))
d.fil(a['m'], (12, 16), (12, 26)); d.noeud((12, 26)); d.res((12, 26), (38, 26), 'R_2', 'b'); d.fil((38, 26), (38, 12))
d.res((12, 26), (12, 40), 'R_1', 'd'); d.fil((0.7, 40), (12, 40)); d.borne((0, 40), '`B`', 'g'); d.masse((12, 40))
d.fleche((1, 38.6), (1, 9.4), 'v', 'd')
d.save('AO7_2_enon_img1', F)

d = Dessin()
d.bob((0, 0), (0, 26), 'L', 'g'); d.res((12, 0), (12, 26), 'R', 'g'); d.cond((26, 0), (26, 26), 'C', 'g')
d.fil((0, 0), (40, 0)); d.fil((0, 26), (40, 26))
d.noeud((40, 0), "`B'`", 'h'); d.noeud((40, 26), '`B`', 'b')
d.fil((40, -5), (60, -5), (60, 31), (40, 31), (40, -5), pointille=True)
d.texte(50, 14, '`dipôle`')
d.fleche((33, 23), (33, 3), 'v', 'd')
d.save('AO7_2_enon_img2', F)

d = Dessin()
k = .4
d.brut(arrow((-38, 0), (40, 0)), (-38, 0), (40, 0)); d.brut(arrow((0, 20), (0, -22)), (0, 20), (0, -22))
X, Y = 32, 16
pts = [(-X, 0), (-k * X, -(1 - k) * Y / .6 * .6), (k * X, (1 - k) * Y), (X, 0)]
pts = [(-X, 0), (-k * X, -(1 - k) * Y), (k * X, (1 - k) * Y), (X, 0)]
trait(d, *pts)
for x, s in ((-X, '-V_{.sat}'), (-k * X, '-kV_{.sat}'), (k * X, 'kV_{.sat}'), (X, 'V_{.sat}')):
    d.fil((x, -.7), (x, .7)); d.texte(x, 4.4 if x < 0 else -2.4, s)
for p in pts[1:3]:
    d.fil((p[0], 0), p, pointille=True)
d.texte(40, -1.6, 'v', 'end'); d.texte(1.8, -20, 'i', 'start')
d.save('AO7_2_cor_img1', F)
if __name__ == '__main__':
    planche(F, os.path.join(os.environ['TEMP'], 'planche_AO.png'))
