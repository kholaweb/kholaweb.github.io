"""Schémas et courbes des exercices E3.1 à E3.12.  py contenu/electricite/e3/figures_E3.py"""
import math, os, sys
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, '..', '..', '..', 'scripts'))
from schemas import Dessin, planche   # noqa: E402

F = os.path.join(ICI, 'figures')
exp, cos, sin, sqrt = math.exp, math.cos, math.sin, math.sqrt


def basculant(d, pivot, vers, nom=None, cote='h', t=.8):
    """Levier d'interrupteur articulé en pivot, couché dans la direction de vers."""
    bout = (pivot[0] + (vers[0] - pivot[0]) * t, pivot[1] + (vers[1] - pivot[1]) * t)
    d.borne(pivot)
    d.fil(pivot, bout)
    d.etiquette(((pivot[0] + bout[0]) / 2, (pivot[1] + bout[1]) / 2), nom, cote, 2.6)


# ------------------------------------------------------------------ E3.1
d = Dessin()
d.tension((0, 28), (0, 0), 'e(t)', 'g'); d.res((0, 0), (36, 0), 'R')
d.courant((0, 0), (10, 0), 'i', 'h'); d.cond((36, 0), (36, 28), 'C', 'g'); d.fil((36, 28), (0, 28))
d.fil((36, 0), (48, 0)); d.fil((36, 28), (48, 28)); d.fleche((47, 25), (47, 3), 'u(t)', 'd')
d.noeud((36, 0)); d.noeud((36, 28))
d.borne((48, 0)); d.borne((48, 28))
for k, (ox, titre) in enumerate(((-18, 'échelon'), (24, 'deux paliers'), (66, 'rampe'))):
    g = d.graphe(ox, 58, 19, 13)
    d.axes(g, 1.4, -.12, 1.4, 't', 'e')
    if k == 0:
        d.courbe(g, lambda x: 1.0, 0, 1.2)
    elif k == 1:
        d.courbe(g, lambda x: .5, 0, .55); d.courbe(g, lambda x: 1.0, .55, 1.2)
        d.fil(g.P(.55, .5), g.P(.55, 1)); d.rappel(g, (.55, .5), (.55, 0)); d.repere(g, x=.55, nom='T')
    else:
        d.courbe(g, lambda x: min(x / .8, 1.0), 0, 1.2)
        d.rappel(g, (.8, 1), (.8, 0)); d.repere(g, x=.8, nom='T_o')
    if k:
        d.rappel(g, (0, 1), (.55 if k == 1 else .8, 1))
    d.repere(g, y=1, nom='E')
    d.texte(g.X(.6), g.Y(0) + 9.0, titre)
d.save('E3_1_enon_img1', F)

T31 = 2.0
def u_pal(s):
    return .5 * (1 - exp(-s)) if s < T31 else 1 - .5 * (1 + exp(-T31)) * exp(-(s - T31))
def u_ram(s):
    T0 = 5.0
    if s < T0:
        return (s - 1 + exp(-s)) / T0
    return 1 - (1 - exp(-T0)) / T0 * exp(-(s - T0))

d = Dessin()
g = d.graphe(0, 30, 13, 24)
d.axes(g, 5.6, -.08, 1.35, 't')
d.courbe(g, lambda x: .5, 0, T31); d.courbe(g, lambda x: 1.0, T31, 5.0); d.courbe(g, u_pal, 0, 5.0, couleur=1)
d.rappel(g, (T31, .5), (T31, 0)); d.repere(g, x=T31, nom='T'); d.repere(g, y=1, nom='E'); d.repere(g, y=.5, nom=('E', '2'))
d.texte(g.X(2.6), g.Y(1.0) - 2.6, 'deux paliers')
d.nommer(g, .5, .5, 'e', 0, -1.6); d.nommer(g, 3.2, .66, 'u', 0, 0)
g = d.graphe(92, 30, 9.4, 24)
d.axes(g, 7.8, -.08, 1.35, 't')
d.courbe(g, lambda s: min(s / 5.0, 1.0), 0, 7.2); d.courbe(g, u_ram, 0, 7.2, couleur=1)
d.rappel(g, (5, 1), (5, 0)); d.repere(g, x=5, nom='T_o'); d.repere(g, y=1, nom='E')
d.texte(g.X(3.4), g.Y(1.0) - 2.6, 'rampe')
d.nommer(g, 1.9, .5, 'e', 0, 0); d.nommer(g, 3.4, .36, 'u', 0, 0)
d.save('E3_1_cor_img1', F)

# ------------------------------------------------------------------ E3.2
d = Dessin()
d.cond((0, 0), (0, 32), 'C', 'g'); d.bob((0, 0), (26, 0), 'L'); d.res((26, 0), (48, 0), 'R')
d.fil((48, 0), (52, 0)); basculant(d, (52, 0), (60, 10), 'K', 'hd', .72)
d.borne((62, 0), '`2`', 'h'); d.fil((62.6, 0), (74, 0)); d.tension((74, 32), (74, 0), 'E', 'd')
d.borne((60, 10), '`1`', 'g'); d.fil((60, 10.6), (60, 32)); d.fil((0, 32), (74, 32))
d.save('E3_2_enon_img1', F)

lam, om = .12, 2 * math.pi / 2.0
W = sqrt(om**2 - lam**2)
d = Dessin()
g = d.graphe(0, 24, 13, 18)
d.axes(g, 9.4, -1.2, 1.3, 't', 'q(t)')
d.courbe(g, lambda t: exp(-lam * t) * (cos(W * t) + lam / W * sin(W * t)), 0, 9, n=700)
d.courbe(g, lambda t: exp(-lam * t), 0, 9, couleur=1)
d.courbe(g, lambda t: -exp(-lam * t), 0, 9, couleur=1)
d.repere(g, y=1, nom='q_o'); d.texte(g.X(3.3), g.Y(exp(-lam * 3.3)) - 2.4, 'q_o`e`^{-λt}')
d.save('E3_2_cor_img1', F)

# ------------------------------------------------------------------ E3.3
d = Dessin()
d.borne((0, 0)); d.borne((0, 30)); d.cond((.6, 0), (30, 0), 'C', 'h')
d.cond((30, 0), (30, 30), "C'", 'g'); d.fil((30, 0), (48, 0)); d.res((48, 0), (48, 30), 'R', 'd')
d.fil((.6, 30), (48, 30)); d.fil((48, 0), (60, 0)); d.fil((48, 30), (60, 30))
d.fleche((3, 27), (3, 3), 'e(t)', 'd'); d.fleche((59, 27), (59, 3), 's(t)', 'd')
d.noeud((30, 0)); d.noeud((30, 30)); d.noeud((48, 0)); d.noeud((48, 30))
d.borne((60, 0)); d.borne((60, 30))
g = d.graphe(90, 22, 30, 18)
d.axes(g, 1.7, -.15, 1.3, 't', 'e(t)')
d.courbe(g, lambda x: x / .7, 0, .7); d.courbe(g, lambda x: 0.0, .7, 1.55)
d.rappel(g, (.7, 1), (.7, 0)); d.rappel(g, (0, 1), (.7, 1))
d.repere(g, x=.7, nom='T'); d.repere(g, y=1, nom='kT')
d.save('E3_3_enon_img1', F)

tau, T, a = 1.0, .35, .6                                      # T/tau, C/(C+C')
s1 = lambda t: a / T * tau * (1 - exp(-t / tau))
saut = a / T * (tau * (1 - exp(-T / tau)) - T)
d = Dessin()
g = d.graphe(0, 30, 70, 26)
d.axes(g, 1.45, -.3, 1.3, 't')
d.courbe(g, lambda t: t / T, 0, T, couleur=1); d.courbe(g, lambda t: 0.0, T, 1.3, couleur=1)
d.rappel(g, (T, 1), (T, saut)); d.courbe(g, s1, 0, T); d.courbe(g, lambda t: saut * exp(-(t - T) / tau), T, 1.3)
d.texte(g.X(.24), g.Y(.86), 'e(t)', 'end'); d.texte(g.X(.27), g.Y(.2), 's(t)', 'start')
d.repere(g, x=T, nom='T', cote='hd'); d.repere(g, y=1, nom='kT'); d.rappel(g, (0, 1), (T, 1))
d.save('E3_3_cor_img1', F)


# ------------------------------------------------------------------ E3.4
def wien():
    d = Dessin()
    d.cond((0, 0), (0, 30), 'C', 'd'); d.res((0, 0), (38, 0), 'R'); d.res((38, 0), (38, 30), 'R', 'g')
    d.fil((38, 0), (56, 0)); d.cond((56, 0), (56, 30), 'C', 'g'); d.fil((0, 30), (56, 30))
    d.fleche((-7, 27), (-7, 3), 'u', 'g'); d.fleche((65, 27), (65, 3), 'v', 'd')
    d.courant((56, 0), (56, 10), 'i_2', 'd'); d.courant((4, 0), (14, 0), 'i_1', 'h')
    d.etiquette((0, 10), "q'", 'g', 2.4); d.etiquette((56, 11.5), 'q', 'd', 2.4)
    d.noeud((38, 0)); d.noeud((38, 30))
    return d


wien().save('E3_4_enon_img1', F)

r1, r2 = (-3 + sqrt(5)) / 2, (-3 - sqrt(5)) / 2
v34 = lambda t: (exp(r1 * t) - exp(r2 * t)) / sqrt(5)
tm = math.log(r2 / r1) / (r1 - r2)
d = Dessin()
g = d.graphe(0, 30, 11, 85)
d.axes(g, 7.6, -.02, .36, 't', 'v(t)')
d.courbe(g, v34, 0, 7.2)
d.rappel(g, (tm, 0), (tm, v34(tm))); d.rappel(g, (0, v34(tm)), (tm, v34(tm)))
d.repere(g, x=tm, nom='t_m'); d.repere(g, y=v34(tm), nom='v_{.max}')
d.save('E3_4_cor_img1', F)


# ------------------------------------------------------------------ E3.5
def circuit35(ferme=False):
    d = Dessin()
    d.tension((0, 34), (0, 8), 'E', 'd')
    d.interrupteur((0, 8), (0, 0), ouvert=not ferme, nom='K', cote='g')
    d.bob((0, 0), (24, 0), 'L'); d.fil((24, 0), (34, 0)); d.courant((24, 0), (34, 0), 'i', 'h'); d.res((34, 0), (52, 0), 'R')
    d.fil((52, 0), (76, 0)); d.cond((60, 0), (60, 34), 'C', 'g'); d.res((76, 0), (76, 34), 'R', 'g')
    d.fil((0, 34), (76, 34)); d.courant((60, 22), (60, 32), 'i_2', 'd'); d.courant((76, 26), (76, 33), 'i_1', 'd')
    d.noeud((60, 0)); d.noeud((60, 34))
    d.fil((76, 0), (88, 0)); d.fil((76, 34), (88, 34)); d.fleche((87, 31), (87, 3), 'u(t)', 'd')
    d.noeud((76, 0)); d.noeud((76, 34))
    d.borne((88, 0)); d.borne((88, 34))
    return d


circuit35().save('E3_5_enon_img1', F)

i35 = lambda x: .5 * (1 + exp(-x) * (sin(x) - cos(x)))
u35 = lambda x: .5 * (1 - exp(-x) * (cos(x) + sin(x)))
d = Dessin()
g = d.graphe(0, 40, 16, 56)
d.axes(g, 6.4, -.03, .72, 't/τ')
d.courbe(g, u35, 0, 6.0); d.courbe(g, i35, 0, 6.0, couleur=1)
d.rappel(g, (0, .5), (6.0, .5)); d.repere(g, y=.5, nom=('1', '2'))
for x, f, nom in ((math.pi / 2, i35, ('π', '2')), (math.pi, u35, 'π')):
    d.rappel(g, (x, 0), (x, f(x))); d.repere(g, x=x, nom=nom)
d.nommer(g, 1.15, .635, 'Ri/E', 0, 0)
d.nommer(g, 2.3, .40, 'u/E', 0, 0)
d.save('E3_5_cor_img1', F)

# ------------------------------------------------------------------ E3.6 (réécrit)
from schemas import COURBES, isource   # noqa: E402
d = Dessin()
d._source(isource, (0, 30), (0, 0), None, 'g', .5, fleche=False); d.courant((0, 8), (0, 0), 'I_o', 'g')
d.fil((0, 0), (28, 0))
d.fleche((9, 26), (9, 4), 'u', 'd')
d.res((22, 0), (22, 30), 'R_1', 'd', variable=True)
d.interrupteur((28, 0), (38, 0), ouvert=True, nom='K', cote='h')
d.res((42, 0), (64, 0), 'R_2'); d.fil((38, 0), (42, 0))
d.courant((64, 0), (76, 0), 'i', 'h'); d.fil((64, 0), (76, 0))
d.bob((76, 0), (76, 30), 'L', 'd'); d.fil((76, 30), (0, 30))
d.noeud((22, 0)); d.noeud((22, 30))
for p, q in (((40, -7), (84, -7)), ((84, -7), (84, 36)), ((84, 36), (40, 36)), ((40, 36), (40, -7))):
    d.fil(p, q, pointille=True)
d.texte(62, 40.5, '`électroaimant`')
d.save('E3_6_enon_img1', F)

d = Dessin()
g = d.graphe(0, 26, 140, 18)
d.axes(g, .44, -.1, 1.3, 't `(s)`', 'i/I')
d.courbe(g, lambda x: 1 - exp(-x / .1), 0, .4, n=600)
d.courbe(g, lambda x: 1 - exp(-x / .02), 0, .4, couleur=1, n=600)
d.rappel(g, (0, 1), (.4, 1)); d.repere(g, y=1, nom='1'); d.repere(g, x=.1, nom='0,1'); d.repere(g, x=.3, nom='0,3')
d.texte(g.X(.07), g.Y(1.08), 'R_1 = `90 Ω`', 'start', COURBES[1])
d.texte(g.X(.14), g.Y(.55), 'R_1 = `10 Ω`', 'start', COURBES[0])
g = d.graphe(88, 34, 140, .13)
d.axes(g, .44, -12, 228, 't `(s)`', 'u `(V)`')
d.courbe(g, lambda x: 20 + 20 * exp(-x / .1), 0, .4, n=600)
d.courbe(g, lambda x: 20 + 180 * exp(-x / .02), 0, .4, couleur=1, n=600)
d.repere(g, y=20, nom='20'); d.repere(g, y=40, nom='40'); d.repere(g, y=200, nom='200')
d.repere(g, x=.1, nom='0,1'); d.repere(g, x=.3, nom='0,3')
d.texte(g.X(.035), g.Y(110), 'R_1 = `90 Ω`', 'start', COURBES[1])
d.texte(g.X(.12), g.Y(46), 'R_1 = `10 Ω`', 'start', COURBES[0])
d.save('E3_6_cor_img1', F)


# ------------------------------------------------------------------ E3.7
def circuit37():
    d = Dessin()
    a = d.aop(56, 26, plus_en_haut=False)                  # m en haut (y = 22), p en bas (y = 30)
    d.fil((38, 22), a['m']); d.res((12, 22), (38, 22), 'R', 'h'); d.fil((12, 22), (12, 48))
    d.fil((38, 22), (38, 0)); d.res((44, 0), (70, 0), 'R', 'h'); d.fil((38, 0), (44, 0)); d.fil((70, 0), (78, 0))
    d.fil((38, 10), (44, 10)); d.cond((44, 10), (70, 10), 'C', 'h'); d.fil((70, 10), (78, 10))
    d.fil(a['s'], (78, 26)); d.fil((78, 26), (78, 0))
    d.borne((22, 30)); d.res((22.6, 30), (46, 30), 'R_e', 'h'); d.fil((46, 30), a['p'])
    d.res((46, 30), (46, 48), 'R_e', 'd'); d.fil((12, 48), (84, 48)); d.borne((22, 48))
    d.borne((84, 26)); d.fil((78, 26), (83.4, 26)); d.borne((84, 48))
    d.fleche((24, 45), (24, 33), 'V_e', 'd'); d.fleche((84, 45), (84, 29), 'V_s', 'd')
    for p in ((38, 22), (38, 10), (78, 10), (78, 26), (46, 30), (46, 48)):
        d.noeud(p)
    return d


circuit37().save('E3_7_enon_img1', F)

d = Dessin()
g = d.graphe(0, 26, 16, 20)
d.axes(g, 5.3, -.1, 1.3, 't', 'V_s')
d.courbe(g, lambda x: 1 - .5 * exp(-x), 0, 5); d.courbe(g, lambda x: 0.0, -.6, 0)
d.rappel(g, (0, 1), (5, 1)); d.repere(g, y=1, nom='E'); d.repere(g, y=.5, nom=('E', '2'))
d.save('E3_7_cor_img1', F)


# ------------------------------------------------------------------ E3.8 et E3.9
def circuit38(t0=False):
    d = Dessin()
    d.tension((0, 30), (0, 0), 'E' if t0 else 'e(t)', 'g')
    if t0:
        d.fil((0, 0), (36, 0)); d.courant((0, 0), (14, 0), 'i', 'h')
    else:
        d.fil((0, 0), (10, 0)); d.courant((0, 0), (10, 0), 'i', 'h'); d.cond((10, 0), (36, 0), 'C', 'h')
    d.res((36, 0), (36, 30), 'R', 'g')
    d.fil((0, 30), (36, 30))
    if t0:
        d.fleche((45, 27), (45, 3), 'u', 'd')
    else:
        d.fil((36, 0), (54, 0)); d.bob((54, 0), (54, 30), 'L', 'g'); d.fil((36, 30), (54, 30))
        d.fleche((63, 27), (63, 3), 'u', 'd')
        d.noeud((36, 0)); d.noeud((36, 30))
    return d


circuit38().save('E3_8_enon_img1', F)
circuit38(t0=True).save('E3_8_cor_img1', F)

# oscillogramme de u après un front montant : R = 4,7 kΩ, L = 10 mH, C = 10 nF, E = 5 V
lam = 1 / (2 * 4700 * 10e-9)
wd = sqrt(1 / (10e-3 * 10e-9) - lam**2)
u38 = lambda x: 5 * exp(-lam * x * 1e-4) * (cos(wd * x * 1e-4) - lam / wd * sin(wd * x * 1e-4))
d = Dessin()
g = d.graphe(0, 30, 26, 5)
d.axes(g, 3.4, -3.4, 5.8, 't `(µs)`', 'u `(V)`')
d.courbe(g, u38, 0, 3.25, n=600)
for x, y, nx, ny in ((.61, 2.61, '61', '2,61'), (1.24, 1.33, '124', '1,33')):
    d.rappel(g, (x, 0), (x, y)); d.rappel(g, (0, y), (x, y))
    d.repere(g, x=x, nom=nx); d.repere(g, y=y, nom=ny)
d.repere(g, y=5, nom='5,00')
d.save('E3_8_enon_img2', F)

# E3.9 : la même association, dessinée avec R et L entre deux nœuds A et B
d = Dessin()
d.tension((0, 34), (0, 0), 'E', 'g')
d.interrupteur((0, 0), (14, 0), ouvert=True, nom='K', cote='h')
d.fil((14, 0), (22, 0)); d.courant((14, 0), (22, 0), 'i', 'h')
d.res((22, 0), (52, 0), 'R', 'h')
d.fil((22, 0), (22, 14)); d.bob((22, 14), (52, 14), 'L', 'b'); d.fil((52, 14), (52, 0))
d.fil((52, 0), (64, 0)); d.cond((64, 0), (64, 34), 'C', 'd'); d.fil((64, 34), (0, 34))
d.noeud((22, 0), 'A', 'h'); d.noeud((52, 0), 'B', 'h')
d.save('E3_9_enon_img1', F)

# courant appelé, pour Q = 10 : unité de temps 1/ω_o, unité de courant E/R
Q = 10.0
W = sqrt(1 - 1 / (4 * Q * Q))
i39 = lambda x: exp(-x / (2 * Q)) * (cos(W * x) + (1 - 1 / (2 * Q * Q)) * Q / W * sin(W * x))
d = Dessin()
g = d.graphe(0, 30, 4.2, 2.2)
d.axes(g, 20.5, -11, 12, 't', 'i(t)')
d.courbe(g, i39, 0, 19.5, n=900)
d.rappel(g, (0, i39(1.47)), (1.47, i39(1.47))); d.repere(g, y=i39(1.47), nom='I_{.m}'); d.repere(g, y=1, nom=('E', 'R'))
d.save('E3_9_cor_img2', F)

# courant appelé au régime critique : unité de temps 1/ω_o, unité de courant E/R
ic = lambda x: (1 - x / 2) * exp(-x)
d = Dessin()
g = d.graphe(0, 26, 9, 22)
d.axes(g, 7.4, -.25, 1.2, 't', 'i(t)')
d.courbe(g, ic, 0, 7.0, n=500)
d.repere(g, x=2, nom='2/ω_o'); d.repere(g, y=1, nom=('E', 'R'))
d.rappel(g, (3, 0), (3, ic(3)))
d.repere(g, x=3, nom='3/ω_o')
d.save('E3_9_cor_img1', F)

# ------------------------------------------------------------------ E3.10
d = Dessin()
d.tension((0, 30), (0, 0), 'E', 'g'); d.res((0, 0), (30, 0), 'R'); d.courant((0, 0), (8, 0), 'i', 'h')
d.fil((30, 0), (50, 0)); d.cond((32, 0), (32, 30), 'C', 'g'); d.res((50, 0), (50, 30), "R'", 'g')
d.fil((24, 30), (50, 30)); d.interrupteur((12, 30), (24, 30), ouvert=True, nom='K', cote='h'); d.fil((0, 30), (12, 30))
d.fil((50, 0), (60, 0)); d.fil((50, 30), (60, 30)); d.fleche((59, 27), (59, 3), 'u', 'd')
d.noeud((32, 0)); d.noeud((32, 30)); d.noeud((50, 0)); d.noeud((50, 30))
d.borne((60, 0)); d.borne((60, 30))
d.brut('', (18, 41.5))
d.save('E3_10_enon_img1', F)

k = .55                                                       # R'/(R+R')
d = Dessin()
g = d.graphe(0, 40, 24, 34)
d.axes(g, 4.5, -.05, 1.2, 't', 'q(t)')
d.courbe(g, lambda x: 1 - exp(-x), 0, 4.2); d.courbe(g, lambda x: k * (1 - exp(-x / k)), 0, 4.2, couleur=1)
d.rappel(g, (0, 0), (1.15, 1.15)); d.rappel(g, (0, 1), (4.2, 1)); d.rappel(g, (0, k), (4.2, k))
d.rappel(g, (1, 1), (1, 0)); d.rappel(g, (k, k), (k, 0))
d.repere(g, x=1, nom='τ', cote='b'); d.repere(g, x=k, nom="τ'"); d.repere(g, y=1, nom='CE')
d.repere(g, y=k, nom="CE R'/(R+R')")
d.texte(g.X(2.4), g.Y(1 - exp(-2.4)) + 4.0, "`sans fuite`")
d.texte(g.X(3.0), g.Y(k) + 4.0, "`avec fuite`")
d.save('E3_10_cor_img1', F)


# ------------------------------------------------------------------ E3.11
def circuit311():
    d = Dessin()
    d.tension((0, 36), (0, 12), 'E', 'g'); d.interrupteur((0, 12), (0, 0), ouvert=True, nom='K', cote='g')
    d.res((0, 0), (30, 0), 'R'); d.courant((30, 0), (40, 0), 'i', 'h'); d.fil((30, 0), (84, 0))
    d.bob((44, 0), (44, 36), 'L', 'g'); d.cond((64, 0), (64, 36), 'C', 'g'); d.res((84, 0), (84, 36), 'r', 'g')
    d.fil((0, 36), (84, 36)); d.fil((84, 0), (94, 0)); d.fil((84, 36), (94, 36))
    d.fleche((93, 33), (93, 3), 'u', 'd')
    d.courant((44, 24), (44, 34), 'i_1', 'd'); d.courant((64, 24), (64, 34), 'i_2', 'd')
    d.courant((84, 24), (84, 34), 'i_3', 'd')
    for p in ((44, 0), (64, 0), (84, 0), (44, 36), (64, 36), (84, 36)):
        d.noeud(p)
    d.borne((0, 0), 'A', 'hg'); d.point((0, 36), 'B', 'bg')
    d.borne((94, 0)); d.borne((94, 36))
    return d


circuit311().save('E3_11_enon_img1', F)

d = Dessin()
for x0, instant, branche, nom in ((0, '`à `t` = 0`^+', 'C', 'i_2'), (74, '`quand `t` → ∞`', 'L', 'i_1')):
    d.tension((x0, 30), (x0, 0), 'E', 'g'); d.res((x0, 0), (x0 + 24, 0), 'R')
    d.courant((x0 + 24, 0), (x0 + 32, 0), 'i', 'h')
    d.fil((x0 + 24, 0), (x0 + 52, 0)); d.fil((x0 + 36, 0), (x0 + 36, 30)); d.res((x0 + 52, 0), (x0 + 52, 30), 'r', 'd')
    d.fil((x0, 30), (x0 + 52, 30)); d.courant((x0 + 36, 10), (x0 + 36, 20), nom, 'g')
    d.noeud((x0 + 36, 0)); d.noeud((x0 + 36, 30))
    d.texte(x0 + 26, 38, instant)
d.save('E3_11_cor_img1', F)


# ------------------------------------------------------------------ E3.12
def circuit312():
    d = Dessin()
    d.cond((0, 0), (0, 32), 'C', 'd'); d.bob((8, 0), (32, 0), 'L'); d.res((32, 0), (54, 0), 'R')
    d.fil((0, 0), (8, 0)); d.fil((54, 0), (60, 0)); d.cond((60, 0), (60, 32), 'C', 'd')
    d.interrupteur((38, 32), (26, 32), ouvert=True, nom='K', cote='h')
    d.fil((0, 32), (26, 32)); d.fil((38, 32), (60, 32))
    d.courant((0, 0), (8, 0), 'i', 'b')
    d.fleche((-6, 28), (-6, 4), 'u', 'g'); d.etiquette((0, 10), 'q_1', 'g', 2.0); d.etiquette((60, 10), 'q_2', 'g', 2.0)
    d.point((0, 0), 'A', 'h'); d.point((60, 0), 'D', 'h'); d.point((0, 32), 'B', 'b'); d.point((60, 32), 'E', 'b')
    return d


circuit312().save('E3_12_enon_img1', F)

lam, om = .25, 2.2
W = sqrt(om**2 - lam**2)
d = Dessin()
g = d.graphe(0, 40, 5.5, 34)
d.axes(g, 17.5, -.05, 1.15, 't', 'u(t)')
d.courbe(g, lambda t: .5 * (1 + exp(-lam * t) * (cos(W * t) + lam / W * sin(W * t))), 0, 16.5, n=800)
d.rappel(g, (0, .5), (16.5, .5)); d.repere(g, y=1, nom=('Q_o', 'C')); d.repere(g, y=.5, nom=('Q_o', '2C'))
d.save('E3_12_cor_img1', F)

if '--planche' in sys.argv:
    planche(F, sys.argv[sys.argv.index('--planche') + 1])
else:
    print('figures écrites')
