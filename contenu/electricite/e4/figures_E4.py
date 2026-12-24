"""Schémas, courbes et diagramme de Fresnel des exercices E4.1 à E4.8."""
import math, os, sys
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, '..', '..', '..', 'scripts'))
from schemas import Dessin, planche, line, COURBES   # noqa: E402

F = os.path.join(ICI, 'figures')

# ------------------------------------------------------------------ E4.1
d = Dessin()
d.res((0, 0), (28, 0), 'R', 'h', variable=True); d.fil((28, 0), (30, 0)); d.cond((30, 0), (56, 0), 'C', 'h')
d.bob((0, 18), (28, 18), 'L', 'b'); d.bob((28, 18), (56, 18), 'L', 'b')
d.fil((0, 0), (0, 36)); d.fil((56, 0), (56, 36)); d.tension((56, 36), (0, 36), 'e(t)', 'b')
d.fleche((28, 14), (28, 3), 'u(t)', 'd')
d.noeud((28, 0), 'A', 'h'); d.noeud((28, 18), 'B', 'bg'); d.noeud((0, 18), 'G', 'g'); d.noeud((56, 18), 'H', 'd')
d.save('E4_1_enon_img1', F)


# ------------------------------------------------------------------ E4.2
d = Dessin()
d.tension((0, 30), (0, 0), 'e(t)', 'g'); d.res((0, 0), (32, 0), 'R')
d.bob((32, 0), (32, 30), 'L', 'g'); d.fil((32, 0), (50, 0)); d.cond((50, 0), (50, 30), 'C', 'd')
d.fil((0, 30), (50, 30)); d.fil((50, 0), (62, 0)); d.fil((50, 30), (62, 30)); d.fleche((61, 27), (61, 3), 'u(t)', 'd')
d.noeud((32, 0)); d.noeud((32, 30)); d.noeud((50, 0)); d.noeud((50, 30))
d.save('E4_2_enon_img1', F)

# ------------------------------------------------------------------ E4.3
d = Dessin()
d.res((0, 0), (30, 0), 'R_1'); d.cond((30, 0), (60, 0), 'C', 'h')
d.res((0, 16), (30, 16), 'R_2'); d.bob((30, 16), (60, 16), 'L', 'h')
d.fil((0, 0), (0, 36)); d.fil((60, 0), (60, 36)); d.tension((60, 36), (0, 36), 'e(t)', 'b')
d.courant((14, 36), (4, 36), 'i(t)', 'h')
d.noeud((0, 16), 'A', 'g'); d.noeud((60, 16), 'B', 'd')
d.save('E4_3_enon_img1', F)


# ------------------------------------------------------------------ E4.4
def circuit44(avec_r):
    d = Dessin()
    d.tension((0, 30), (0, 0), 'e(t)', 'g')
    if avec_r:
        d.bob((0, 0), (26, 0), 'L'); d.res((26, 0), (48, 0), 'R')
    else:
        d.bob((0, 0), (48, 0), 'L')
    d.cond((48, 0), (48, 30), 'C', 'g'); d.fil((0, 30), (48, 30))
    d.fil((48, 0), (58, 0)); d.fil((48, 30), (58, 30)); d.fleche((57, 27), (57, 3), 'u(t)', 'd')
    d.noeud((48, 0)); d.noeud((48, 30))
    return d


circuit44(False).save('E4_4_enon_img1', F)
circuit44(True).save('E4_4_enon_img2', F)

d = Dessin()
g = d.graphe(0, 40, 22, 8)
d.axes(g, 2.9, -.1, 4.6, 'x', 'U_m/E_m')
d.courbe(g, lambda x: 1 / abs(1 - x * x), 0, .877); d.courbe(g, lambda x: 1 / abs(1 - x * x), 1.118, 2.7)
d.rappel(g, (1, 0), (1, 4.4)); d.repere(g, x=1, nom='1'); d.repere(g, y=1, nom='1')
g = d.graphe(94, 40, 22, 18 / math.pi)
d.axes(g, 2.9, -math.pi * 1.35, .9, 'x', 'φ')
d.courbe(g, lambda x: 0.0, 0, 1); d.courbe(g, lambda x: -math.pi, 1, 2.7)
d.rappel(g, (1, 0), (1, -math.pi)); d.rappel(g, (0, -math.pi), (1, -math.pi))
d.repere(g, x=1, nom='1', cote='h'); d.repere(g, y=-math.pi, nom='-π')
d.save('E4_4_cor_img1', F)


def gain(q):
    return lambda x: 1 / math.sqrt((1 - x * x)**2 + (x / q)**2)


d = Dessin()
g = d.graphe(0, 82, 36, 17)
d.axes(g, 2.9, -.1, 4.6, 'x', 'U_m/E_m')
for k, q in enumerate((4.0, 2.0, 1 / math.sqrt(2), .4)):
    d.courbe(g, gain(q), 0, 2.7, couleur=k, n=900)
d.repere(g, x=1, nom='1'); d.repere(g, y=1, nom='1')
for k, nom in enumerate(('Q = `4`', 'Q = `2`', 'Q = `1/√2`', 'Q = `0,4`')):
    x, y = g.X(1.75), g.Y(4.1) + 4.8 * k
    d.brut(line((x, y), (x + 5.5, y), color=COURBES[k]), (x, y - 1), (x + 5.5, y + 1))
    d.texte(x + 7, y + 1.1, nom, 'start')
d.save('E4_4_cor_img2', F)

# ------------------------------------------------------------------ E4.5
d = Dessin()
d.borne((0, 0), 'A'); d.borne((0, 30), 'B'); d.res((.6, 0), (30, 0), 'R'); d.res((30, 0), (58, 0), 'R')
d.bob((30, 0), (30, 30), 'L', 'd'); d.cond((58, 0), (58, 30), 'C', 'g'); d.fil((.6, 30), (70, 30)); d.fil((58, 0), (70, 0))
d.borne((70.6, 0), 'C', 'd'); d.borne((70.6, 30), 'D', 'd')
d.fleche((3, 27), (3, 3), 'e', 'd'); d.fleche((68, 27), (68, 3), 'v', 'g')
d.noeud((30, 0), 'K', 'h'); d.noeud((30, 30)); d.noeud((58, 0)); d.noeud((58, 30))
d.save('E4_5_enon_img1', F)

# ------------------------------------------------------------------ E4.6
d = Dessin()
d.tension((0, 46), (0, 0), 'u(t)', 'g'); d.fil((0, 0), (44, 0)); d.courant((8, 0), (20, 0), 'i', 'h')
d.bob((26, 0), (26, 23), 'L', 'g'); d.res((26, 23), (26, 46), 'R', 'g'); d.cond((44, 0), (44, 46), 'C', 'd')
d.fil((0, 46), (44, 46)); d.courant((26, 1), (26, 9), 'i_L', 'd'); d.courant((44, 6), (44, 16), 'i_C', 'd')
d.noeud((26, 0)); d.noeud((26, 46))
d.save('E4_6_enon_img1', F)

w, L, C, R, U = 2 * math.pi * 500, .5, .1e-6, 500.0, 127 * math.sqrt(2)
IL = U / (R + 1j * L * w)
IC = U * 1j * C * w
I = IL + IC
k = 420.0                                                     # mm par ampère
O = (0.0, 0.0)
P = lambda z: (z.real * k, -z.imag * k)
d = Dessin()
d.fil((0, 0), (62, 0), pointille=True); d.texte(62, 3.6, 'u', 'end')
for z in (IL, IC, I):
    d.fleche(O, P(z))
d.fil(P(IC), P(I), pointille=True); d.fil(P(IL), P(I), pointille=True)
d.texte(P(IL)[0] + 1.5, P(IL)[1] + 2.5, 'I_L', 'start')
d.texte(P(IC)[0] + 1.5, P(IC)[1] + 1.0, 'I_C', 'start')
d.texte(P(I)[0] + 1.5, P(I)[1] + 2.0, 'I', 'start')
d.point(O, 'O', 'g')
d.save('E4_6_cor_img1', F)


# ------------------------------------------------------------------ E4.7
def cellule():
    d = Dessin()
    d.borne((0, 0), 'A_1'); d.borne((0, 30), 'B_1'); d.bob((.6, 0), (32, 0), 'L'); d.bob((32, 0), (62, 0), 'L')
    d.cond((32, 0), (32, 30), 'C', 'd'); d.res((62, 0), (62, 30), 'Z_2', 'd'); d.fil((.6, 30), (62, 30)); d.fil((64.5, 17.4), (66.7, 17.4))
    d.fleche((3, 27), (3, 3), 'u_1', 'd'); d.fleche((54, 27), (54, 3), 'u_2', 'g')
    d.noeud((32, 0), 'K', 'h'); d.noeud((32, 30), 'M', 'b'); d.noeud((62, 0), 'A_2', 'h'); d.noeud((62, 30), 'B_2', 'b')
    return d


cellule().save('E4_7_enon_img1', F)

# ------------------------------------------------------------------ E4.8
d = Dessin()
d.tension((0, 32), (0, 0), 'e(t)', 'g'); d.bob((0, 0), (32, 0), '`2`L'); d.res((32, 0), (62, 0), '`2`R')
d.cond((32, 0), (32, 32), 'C', 'g'); d.bob((62, 0), (62, 32), 'L', 'g'); d.fil((62, 0), (80, 0))
d.res((80, 0), (80, 32), 'R', 'd'); d.courant((80, 3), (80, 9), 'i', 'd'); d.fil((0, 32), (80, 32))
d.noeud((32, 0), 'K', 'h'); d.noeud((62, 0), 'M', 'h'); d.noeud((62, 32), 'N', 'b'); d.noeud((32, 32))
d.save('E4_8_enon_img1', F)

if '--planche' in sys.argv:
    planche(F, sys.argv[sys.argv.index('--planche') + 1])
else:
    print('figures écrites')
