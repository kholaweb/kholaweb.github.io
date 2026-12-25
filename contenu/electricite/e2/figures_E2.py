"""Schémas des exercices E2.1 à E2.18.  py contenu/electricite/e2/figures_E2.py"""
import os, sys
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, '..', '..', '..', 'scripts'))
from schemas import Dessin, planche   # noqa: E402

F = os.path.join(ICI, 'figures')


# ------------------------------------------------------------------ E2.1
d = Dessin()
d.fil((0, 0), (56, 0), (56, 56), (0, 56), (0, 0))
d.tension((28, 0), (28, 15), 'E', 'd'); d.res((28, 15), (28, 30), 'R', 'd')
d.res((0, 30), (28, 30), 'R'); d.res((28, 30), (56, 30), 'R'); d.res((28, 30), (28, 56), 'R', 'd')
d.noeud((28, 30), 'A', 'bd'); d.noeud((28, 0), 'M'); d.noeud((0, 30), 'C', 'g'); d.noeud((56, 30), 'B', 'd')
d.noeud((28, 56), 'D', 'b')
d.save('E2_1_enon_img1', F)


# ------------------------------------------------------------------ E2.2
def droite_22(d, xb, xr):
    d.res((xb, 0), (xb, 38), 'R', 'g'); d.courant((xb, 0), (xb, 10), 'I', 'd')
    d.fil((xb, 0), (xr, 0)); d.res((xr, 0), (xr, 19), 'R', 'd'); d.tension((xr, 38), (xr, 19), 'E_1', 'd')
    d.fil((xb, 38), (xr, 38))
    d.noeud((xb, 0), 'B'); d.noeud((xb, 38), 'C', 'b')


def reseau_22(etape):
    d = Dessin()
    if etape in (0, 1):
        if etape == 0:
            d.tension((0, 38), (0, 19), 'E_2', 'g'); d.res((0, 19), (0, 0), 'R', 'g')
            d.res((17, 0), (17, 38), 'R', 'd')
            d.fil((0, 0), (17, 0)); d.fil((0, 38), (17, 38))
        else:
            d.tension((17, 38), (17, 19), ('E_2', '2'), 'g'); d.res((17, 19), (17, 0), ('R', '2'), 'g')
        d.tension((38, 0), (17, 0), 'E_3', 'h'); d.res((38, 0), (58, 0), 'R')
        d.res((17, 38), (58, 38), 'R')
        marquer = d.noeud if etape == 0 else d.point          # à l'étape 1, A et D ne sont plus des nœuds
        marquer((17, 0), 'A'); marquer((17, 38), 'D', 'b')
        droite_22(d, 58, 74)
    elif etape == 2:
        d.tension((0, 38), (0, 19), 'E_2/2 - E_3', 'g'); d.res((0, 19), (0, 0), ('5R', '2'), 'g')
        d.fil((0, 0), (26, 0)); d.fil((0, 38), (26, 38))
        droite_22(d, 26, 46)
    else:
        d.courant_source((0, 38), (0, 0), ('5E_1 + E_2 - 2E_3', '5R'), 'g')
        d.res((18, 0), (18, 38), ('5R', '7'), 'd'); d.res((38, 0), (38, 38), 'R', 'd')
        d.courant((38, 0), (38, 10), 'I', 'd')
        d.fil((0, 0), (38, 0)); d.fil((0, 38), (38, 38))
        d.noeud((18, 0), 'B'); d.noeud((18, 38), 'C', 'b')
    return d


reseau_22(0).save('E2_2_enon_img1', F)
for k in (1, 2, 3):
    reseau_22(k).save('E2_2_cor_img%d' % k, F)


# ------------------------------------------------------------------ E2.3
def reseau_23(e1=True, e2=True, nom='I'):
    d = Dessin()
    if e1:
        d.tension((0, 32), (0, 0), 'E_1', 'g')
    else:
        d.fil((0, 32), (0, 0))
    if e2:
        d.tension((96, 32), (96, 0), 'E_2', 'd')
    else:
        d.fil((96, 32), (96, 0))
    d.res((0, 0), (30, 0), 'r_1'); d.res((30, 0), (30, 32), 'R_1', 'd')
    d.res((30, 0), (66, 0), 'R'); d.res((66, 0), (66, 32), 'R_2', 'd'); d.res((66, 0), (96, 0), 'r_2')
    d.fil((0, 32), (96, 32))
    d.courant((30, 0), (44, 0), nom, 'b')
    d.noeud((30, 0), 'A'); d.noeud((66, 0), 'B'); d.noeud((30, 32), 'M', 'b'); d.noeud((66, 32))
    return d


reseau_23().save('E2_3_enon_img1', F)

d = Dessin()
d.tension((0, 26), (0, 0), 'e_1', 'g'); d.tension((78, 26), (78, 0), 'e_2', 'd')
d.res((0, 0), (26, 0), 'ρ_1'); d.res((26, 0), (52, 0), 'R'); d.res((52, 0), (78, 0), 'ρ_2')
d.fil((0, 26), (78, 26)); d.courant((26, 0), (34, 0), 'I', 'b', t=.5)
d.point((26, 0), 'A'); d.point((52, 0), 'B')
d.save('E2_3_cor_img1', F)

reseau_23(e2=False, nom='I_1').save('E2_3_cor_img2', F)
reseau_23(e1=False, nom='I_2').save('E2_3_cor_img3', F)


# ------------------------------------------------------------------ E2.4
def reseau_24(e1=True, e2=True, nom='i'):
    d = Dessin()
    d.res((0, 0), (0, 40), '2R', 'g')
    if e1:
        d.res((18, 0), (18, 22), '2R', 'd'); d.tension((18, 40), (18, 22), 'e_1', 'd')
    else:
        d.res((18, 0), (18, 40), '2R', 'd')
    if e2:
        d.res((60, 0), (60, 22), '2R', 'g'); d.tension((60, 40), (60, 22), 'e_2', 'g')
    else:
        d.res((60, 0), (60, 40), '2R', 'g')
    d.res((18, 0), (60, 0), 'R')
    d.res((78, 0), (78, 40), '2R', 'd')
    d.fil((0, 0), (18, 0)); d.fil((60, 0), (78, 0)); d.fil((0, 40), (78, 40))
    d.courant((60, 0), (78, 0), nom, 'h')
    d.noeud((18, 0), 'A'); d.noeud((60, 0), 'B'); d.noeud((60, 40), 'C', 'b')
    d.point((78, 40), 'M', 'b')
    d.noeud((18, 40))
    return d


reseau_24().save('E2_4_enon_img1', F)
reseau_24(e2=False, nom='i_1').save('E2_4_cor_img1', F)
reseau_24(e1=False, nom='i_2').save('E2_4_cor_img2', F)


# ------------------------------------------------------------------ E2.5
d = Dessin()
d.tension((0, 17), (0, 0), 'E_1', 'g'); d.res((0, 17), (0, 34), 'R_1', 'd')
d.tension((48, 17), (48, 0), 'E_2', 'd'); d.res((48, 17), (48, 34), 'R_2', 'g')
d.fil((0, 0), (48, 0)); d.fil((24, 0), (24, 9)); d.borne((24, 9.6), 'A', 'd')
d.res((0, 34), (24, 34), 'R_4'); d.res((24, 34), (48, 34), 'R_3')
d.fil((24, 34), (24, 25)); d.borne((24, 24.4), 'B', 'd')
d.fleche((19, 23), (19, 11), 'u_{AB}', 'g')
d.fil((0, 34), (0, 48)); d.fil((48, 34), (48, 48)); d.tension((48, 48), (0, 48), 'E_3', 'b')
d.noeud((0, 34), 'C', 'g'); d.noeud((48, 34), 'D', 'd'); d.noeud((24, 0)); d.noeud((24, 34))
d.save('E2_5_enon_img1', F)


# ------------------------------------------------------------------ E2.6 : cube
P = {'A': (0, 44), 'D': (40, 44), 'H': (40, 8), 'F': (0, 8),
     'G': (18, 30), 'C': (58, 30), 'B': (58, -6), 'E': (18, -6)}
COTES = {'A': 'bg', 'D': 'bd', 'H': 'bd', 'F': 'g', 'G': 'hg', 'C': 'd', 'B': 'hd', 'E': 'h'}
d = Dessin()
for a, b in ('AD', 'DH', 'HF', 'FA', 'GC', 'CB', 'BE', 'EG', 'AG', 'DC', 'HB', 'FE'):
    d.fil(P[a], P[b])
for n, p in P.items():
    d.noeud(p, n, COTES[n])
d.texte(20, 48.6, 'r'); d.texte(8, 0, 'r', 'end')
d.save('E2_6_enon_img1', F)

d = Dessin()                                                   # alimentation AB
d.borne((-4, 0), 'A'); d.fil((-3.4, 0), (0, 0))
d.res((0, 0), (22, 0), ('r', '3')); d.res((22, 0), (44, 0), ('r', '6')); d.res((44, 0), (66, 0), ('r', '3'))
d.fil((66, 0), (69.4, 0)); d.borne((70, 0), 'B', 'd')
d.point((22, 0), 'D, F, G', 'b'); d.point((44, 0), 'C, E, H', 'b')
d.save('E2_6_cor_img1', F)

d = Dessin()                                                   # alimentation AC
d.borne((-4, 14), 'A'); d.fil((-3.4, 14), (0, 14))
d.fil((0, 0), (0, 28)); d.fil((74, 0), (74, 28))
d.res((0, 0), (37, 0), 'r'); d.res((37, 0), (74, 0), 'r')
d.res((0, 14), (37, 14), 'r'); d.res((37, 14), (74, 14), 'r')
d.res((0, 28), (24, 28), 'r'); d.res((24, 28), (50, 28), 'r'); d.res((50, 28), (74, 28), 'r')
d.fil((74, 14), (77.4, 14)); d.borne((78, 14), 'C', 'd')
d.point((37, 0), 'D'); d.point((37, 14), 'G'); d.point((24, 28), 'F', 'b'); d.point((50, 28), 'B', 'b')
d.noeud((0, 14)); d.noeud((74, 14))
d.save('E2_6_cor_img2', F)

d = Dessin()                                                   # alimentation AD
d.borne((-4, 0), 'A'); d.fil((-3.4, 0), (0, 0))
d.res((0, 0), (84, 0), 'r')
d.fil((0, 0), (0, 20)); d.fil((84, 0), (84, 20))
d.res((0, 20), (22, 20), ('r', '2')); d.res((62, 20), (84, 20), ('r', '2'))
d.res((22, 20), (62, 20), ('r', '2'))
d.fil((22, 20), (22, 36)); d.fil((62, 20), (62, 36))
d.res((22, 36), (36, 36), ('r', '2')); d.res((36, 36), (48, 36), 'r'); d.res((48, 36), (62, 36), ('r', '2'))
d.fil((84, 0), (87.4, 0)); d.borne((88, 0), 'D', 'd')
d.noeud((0, 0)); d.noeud((84, 0)); d.noeud((22, 20), 'F, G', 'h'); d.noeud((62, 20), 'H, C', 'h')
d.point((35, 36), 'E', 'b'); d.point((49, 36), 'B', 'b')
d.save('E2_6_cor_img3', F)


# ------------------------------------------------------------------ E2.7 : treillis
Q = {'A': (0, 16), 'E': (16, 0), 'B': (48, 0), 'F': (80, 0), 'C': (96, 16),
     'G': (16, 32), 'D': (48, 32), 'H': (80, 32), 'M': (32, 16), 'N': (64, 16)}
d = Dessin()
for a, b in ('AE', 'AG', 'EB', 'BF', 'FC', 'HC', 'GD', 'DH', 'ED', 'GB', 'BH', 'DF'):
    d.fil(Q[a], Q[b])
d.borne((-11, 16)); d.fil((-10.4, 16), (0, 16)); 
d.borne((107, 16)); d.fil((96, 16), (106.4, 16))
for n, cote in (('A', 'bg'), ('C', 'bd'), ('E', 'h'), ('B', 'h'), ('F', 'h'), ('G', 'b'), ('D', 'b'),
                ('H', 'b'), ('M', 'h'), ('N', 'h')):
    d.noeud(Q[n], n, cote, 1.8)
d.texte(32, -2.0, 'r√2'); d.texte(26.6, 7.0, 'r', 'start')
d.save('E2_7_enon_img1', F)

d = Dessin()
d.borne((-4, 18), 'A'); d.fil((-3.4, 18), (0, 18))
d.res((0, 18), (26, 18), ('r', '2'))
d.fil((26, 0), (26, 36)); d.fil((58, 0), (58, 36))
d.res((26, 0), (58, 0), 'r√2'); d.res((26, 12), (58, 12), '2r'); d.res((26, 24), (58, 24), 'r√2')
d.res((26, 36), (58, 36), '2r')
d.res((58, 18), (96, 18), 'r(√2 - 1)', 'b'); d.res((96, 18), (118, 18), ('r', '2'))
d.fil((118, 18), (121.4, 18)); d.borne((122, 18), 'C', 'd')
d.noeud((26, 18), 'E, G', 'bg'); d.noeud((58, 18), 'B, D', 'hd'); d.point((96, 18), 'F, H', 'b')
d.save('E2_7_cor_img1', F)


# ------------------------------------------------------------------ E2.8 : grille
def grille(noms=False):
    d = Dessin()
    xs, ys = (0, 26, 52), (0, 22, 44)
    for y in ys:
        for a, b in zip(xs, xs[1:]):
            d.res((a, y), (b, y), 'R')
    for x in xs:
        for a, b in zip(ys, ys[1:]):
            d.res((x, a), (x, b), 'R', 'd')
    d.borne((-9, -5), 'A'); d.fil((-8.4, -4.7), (0, 0))
    d.borne((61, 49), 'B', 'd'); d.fil((52, 44), (60.4, 48.7))
    for p in ((0, 0), (26, 0), (0, 22), (26, 22), (52, 22), (26, 44), (52, 44)):
        d.noeud(p)
    if noms:
        for n, p, c in (('K', (26, 0), 'h'), ('T', (52, 0), 'hd'), ('N', (0, 22), 'g'), ('E', (26, 22), 'hg'),
                        ('L', (52, 22), 'd'), ('S', (0, 44), 'bg'), ('M', (26, 44), 'b')):
            d.etiquette(p, n, c, 1.8)
    return d


grille().save('E2_8_enon_img1', F)
grille(noms=True).save('E2_8_cor_img1', F)

d = Dessin()
d.borne((-4, 18), 'A'); d.fil((-3.4, 18), (0, 18)); d.fil((0, 0), (0, 24)); d.fil((92, 0), (92, 24))
for y0, k, l, via in ((0, 'K', 'L', 'T'), (24, 'N', 'M', 'S')):
    d.res((0, y0), (26, y0), 'R')
    d.fil((26, y0), (26, y0 + 12)); d.fil((66, y0), (66, y0 + 12))
    d.res((26, y0), (46, y0), 'R'); d.res((46, y0), (66, y0), 'R')
    d.res((26, y0 + 12), (46, y0 + 12), 'R'); d.res((46, y0 + 12), (66, y0 + 12), 'R')
    d.res((66, y0), (92, y0), 'R')
    d.noeud((26, y0), k); d.noeud((66, y0), l)
    d.point((46, y0), via, 'h'); d.point((46, y0 + 12), 'E_{.1}' if y0 == 0 else 'E_{.2}', 'b')
d.noeud((0, 18)); d.noeud((92, 18)); d.fil((92, 18), (95.4, 18)); d.borne((96, 18), 'B', 'd')
d.save('E2_8_cor_img2', F)


# ------------------------------------------------------------------ E2.9
def cellule():
    d = Dessin()
    d.borne((0, 0), 'A'); d.borne((0, 34), 'B'); d.fil((.6, 0), (12, 0)); d.fil((.6, 34), (12, 34))
    d.res((12, 0), (12, 34), 'R', 'd'); d.res((12, 0), (42, 0), 'R'); d.res((42, 0), (42, 34), "R'", 'd')
    d.res((12, 34), (42, 34), 'R', 'b')
    d.noeud((12, 0)); d.noeud((12, 34))
    return d


cellule().save('E2_9_enon_img1', F)


def echelle():
    d = Dessin()
    d.borne((0, 0), 'A'); d.borne((0, 34), 'B'); d.fil((.6, 0), (10, 0)); d.fil((.6, 34), (10, 34))
    d.fleche((3.5, 29), (3.5, 5), 'u_0', 'g')
    xs = (10, 36, 62, 82, 108)
    for k, (a, b) in enumerate(zip(xs, xs[1:])):
        d.res((a, 0), (a, 34), 'R', 'd')
        if k == 2:
            d.fil((a, 0), (b, 0), pointille=True); d.fil((a, 34), (b, 34), pointille=True)
        else:
            d.res((a, 0), (b, 0), 'R'); d.res((a, 34), (b, 34), 'R', 'b')
    d.res((108, 0), (108, 34), "R'", 'd'); d.fleche((117, 29), (117, 5), 'u_n', 'd')
    for x, n in ((36, 'A_1'), (62, 'A_2'), (82, 'A_{n-1}'), (108, 'A_n')):
        (d.noeud if x != 108 else d.point)((x, 0), n)
    for x, n in ((36, 'B_1'), (62, 'B_2'), (82, 'B_{n-1}'), (108, 'B_n')):
        (d.noeud if x != 108 else d.point)((x, 34), n, 'bg' if x != 108 else 'bd')
    d.noeud((10, 0)); d.noeud((10, 34))
    return d


echelle().save('E2_9_enon_img2', F)

d = Dessin()
d.fleche((0, 27), (0, 3), 'u_k', 'g'); d.borne((2, 0), 'A_k', 'h'); d.borne((2, 32), 'B_k', 'b')
d.res((2.6, 0), (30, 0), 'R'); d.res((2.6, 32), (30, 32), 'R', 'b')
d.res((30, 0), (30, 32), "R'", 'd'); d.fleche((41, 27), (41, 3), 'u_{k+1}', 'd')
d.point((30, 0), 'A_{k+1}'); d.point((30, 32), 'B_{k+1}', 'b')
d.save('E2_9_cor_img1', F)


# ------------------------------------------------------------------ E2.10
def bornes_210(d, y, xb):
    d.borne((-7, y), 'A', 'h'); d.fil((-6.4, y), (0, y)); d.borne((xb + 7, y), 'B', 'h'); d.fil((xb, y), (xb + 6.4, y))


d = Dessin()
d.res((0, 20), (18, 20), 'r'); d.tension((38, 20), (18, 20), '2e', 'h')
d.fil((38, 20), (42, 20)); d.fil((42, 4), (42, 36)); d.fil((80, 4), (80, 56))
d.courant_source((42, 4), (80, 4), 'η', 'h'); d.res((42, 20), (80, 20), 'r')
d.tension((42, 36), (61, 36), 'e', 'b'); d.res((61, 36), (80, 36), '2r', 'h')
d.fil((0, 20), (0, 56)); d.tension((40, 56), (0, 56), 'e', 'b'); d.res((40, 56), (80, 56), 'r')
bornes_210(d, 20, 80); d.noeud((0, 20)); d.noeud((80, 20)); d.noeud((42, 20), 'C', 'bd')
d.save('E2_10_enon_img1', F)

d = Dessin()
d.res((0, 0), (16, 0), 'r'); d.tension((34, 0), (16, 0), '2e', 'h')
d.res((40, 0), (60, 0), ('2r', '3')); d.tension((60, 0), (80, 0), ('5e', '3'), 'h')
d.fil((34, 0), (40, 0)); d.fil((0, 0), (0, 20)); d.fil((80, 0), (80, 20))
d.tension((40, 20), (0, 20), 'e', 'b'); d.res((40, 20), (80, 20), 'r')
bornes_210(d, 0, 80); d.noeud((0, 0)); d.noeud((80, 0)); d.point((37, 0), 'C', 'b')
d.save('E2_10_cor_img1', F)

d = Dessin()
d.tension((28, 0), (0, 0), ('e', '3'), 'h'); d.res((28, 0), (56, 0), ('5r', '3'))
d.tension((28, 20), (0, 20), 'e', 'b'); d.res((28, 20), (56, 20), 'r')
d.fil((0, 0), (0, 20)); d.fil((56, 0), (56, 20))
bornes_210(d, 10, 56); d.noeud((0, 10)); d.noeud((56, 10))
d.save('E2_10_cor_img2', F)

d = Dessin()
d.borne((0, 0), 'A', 'g'); d.tension((26, 0), (.6, 0), ('3e', '4'), 'h'); d.res((26, 0), (50, 0), ('5r', '8'))
d.borne((50.6, 0), 'B', 'd')
d.save('E2_10_cor_img3', F)


# ------------------------------------------------------------------ E2.11
def bornes_211(d):
    d.borne((0, 0), 'A'); d.borne((0, 34), 'B')


d = Dessin()
bornes_211(d)
d.fil((.6, 0), (42, 0)); d.fil((.6, 34), (100, 34)); d.fil((64, 0), (100, 0))
d.res((9, 0), (9, 17), 'R', 'd'); d.tension((9, 17), (9, 34), 'E', 'd')
d.res((27, 0), (27, 17), 'R', 'd'); d.courant_source((27, 34), (27, 17), 'I_o', 'd')
d.courant_source((42, 34), (42, 0), 'I_o', 'd')
d.res((42, 0), (64, 0), 'R')
d.res((64, 0), (64, 34), 'R', 'g'); d.courant_source((82, 0), (82, 34), 'I_o', 'g')
d.tension((100, 34), (100, 0), 'E', 'd')
for p in ((9, 0), (27, 0), (42, 0), (64, 0), (82, 0), (9, 34), (27, 34), (42, 34), (64, 34), (82, 34)):
    d.noeud(p)
d.save('E2_11_enon_img1', F)

d = Dessin()
bornes_211(d)
d.fil((.6, 0), (26, 0)); d.fil((.6, 34), (56, 34))
d.res((9, 0), (9, 17), 'R', 'd'); d.tension((9, 17), (9, 34), 'E', 'd')
d.courant_source((26, 34), (26, 0), '2I_o', 'd'); d.res((26, 0), (56, 0), 'R')
d.tension((56, 34), (56, 0), 'E', 'd')
d.noeud((9, 0)); d.noeud((26, 0)); d.noeud((9, 34)); d.noeud((26, 34))
d.point((56, 0), 'F', 'h')
d.save('E2_11_cor_img1', F)

d = Dessin()
d.borne((0, 0), 'A'); d.res((.6, 0), (24, 0), ('R', '2')); d.tension((48, 0), (24, 0), 'RI_o', 'h')
d.fil((48, 0), (54, 0)); d.borne((54.6, 0), 'B', 'd')
d.save('E2_11_cor_img2', F)


# ------------------------------------------------------------------ E2.12
def reseau_212(q):
    d = Dessin()
    d.tension((0, 44), (0, 22), 'e', 'g'); d.res((0, 22), (30, 22), 'R')
    d.res((30, 22), (30, 44), '2R', 'd'); d.res((30, 0), (30, 22), 'R', 'g')
    d.fil((30, 0), (62, 0)); d.fil((0, 44), (62, 44)); d.fil((30, 22), (48, 22))
    if q == 1:
        d.courant_source((48, 0), (48, 22), 'η', 'd'); d.noeud((48, 0))
    else:
        d.courant_source((48, 44), (48, 22), 'η', 'd'); d.noeud((48, 44))
    d.borne((62.6, 0), 'A', 'd'); d.borne((62.6, 44), 'B', 'd')
    d.noeud((30, 22), 'N', 'hg'); d.noeud((30, 44))
    return d


reseau_212(1).save('E2_12_enon_img1', F)
reseau_212(2).save('E2_12_enon_img2', F)

d = Dessin()
d.borne((0, 0), 'A'); d.tension((.6, 0), (22, 0), 'Rη', 'h'); d.res((22, 0), (40, 0), 'R')
d.res((40, 0), (62, 0), ('2R', '3')); d.tension((84, 0), (62, 0), ('2e', '3'), 'h'); d.fil((84, 0), (88, 0))
d.borne((88.6, 0), 'B', 'd'); d.point((40, 0), 'N', 'b')
d.save('E2_12_cor_img1', F)


# ------------------------------------------------------------------ E2.13
d = Dessin()
d.tension((0, 44), (0, 0), 'E_1', 'g'); d.tension((68, 44), (68, 0), 'E_2', 'd')
d.res((18, 0), (18, 22), 'R', 'g'); d.res((18, 22), (18, 44), 'R', 'g')
d.res((50, 0), (50, 22), 'R', 'd'); d.res((50, 22), (50, 44), 'R', 'd')
d.res((18, 22), (50, 22), "R'")
d.fil((0, 0), (68, 0)); d.fil((0, 44), (18, 44)); d.fil((50, 44), (68, 44))
d.courant((0, 14), (0, 3), 'I_1', 'd'); d.courant((68, 14), (68, 3), 'I_2', 'g')
d.noeud((18, 0)); d.noeud((50, 0)); d.point((34, 0), 'A')
d.noeud((18, 22), 'C', 'g'); d.noeud((50, 22), 'B', 'd'); d.point((18, 44), 'D', 'b'); d.point((50, 44), 'F', 'b')
d.save('E2_13_enon_img1', F)


# ------------------------------------------------------------------ E2.14
def reseau_214(e=True, ep=True, ind=''):
    d = Dessin()
    if e:
        d.tension((0, 46), (0, 24), 'E', 'g')
    else:
        d.fil((0, 46), (0, 24))
    if ep:
        d.tension((56, 46), (56, 24), "E'", 'd')
    else:
        d.fil((56, 46), (56, 24))
    d.res((0, 24), (0, 0), 'R', 'g'); d.res((56, 0), (56, 24), "R'", 'd')
    d.res((28, 0), (28, 46), 'r', 'd'); d.courant((28, 32), (28, 42), 'I' + ind, 'd')
    d.fil((0, 0), (28, 0)); d.courant_source((56, 0), (28, 0), 'ki' + ind, 'h'); d.fil((0, 46), (56, 46))
    d.courant((0, 29), (0, 16), 'i' + ind, 'd')
    d.courant((56, 29), (56, 17), "i'" + ind, 'g')
    d.noeud((28, 0)); d.noeud((28, 46))
    return d


reseau_214().save('E2_14_enon_img1', F)
reseau_214(ep=False, ind='_1').save('E2_14_cor_img1', F)
reseau_214(e=False, ind='_2').save('E2_14_cor_img2', F)


# ------------------------------------------------------------------ E2.15
d = Dessin()
for y in (0, 13, 26):
    d.pile((22, y), (10, y)); d.fil((22, y), (44, y), pointille=True); d.pile((56, y), (44, y))
d.fil((10, 0), (10, 26)); d.fil((56, 0), (56, 26))
d.fil((10, 13), (-2, 13), (-2, 44)); d.fil((56, 13), (68, 13), (68, 44)); d.res((-2, 44), (68, 44), 'R', 'b')
d.courant((-2, 22), (-2, 34), 'I', 'g')
d.noeud((10, 13), 'A', 'hg'); d.noeud((56, 13), 'B', 'hd')
d.texte(33, -5.4, 'y` piles en série`'); d.fleche((33, -3.6), (12, -3.6)); d.fleche((33, -3.6), (54, -3.6))
d.fleche((76, 13), (76, -1)); d.fleche((76, 13), (76, 27)); d.texte(78, 14, 'x` branches`', 'start')
d.save('E2_15_enon_img1', F)


# ------------------------------------------------------------------ E2.16
def pont(courants=False):
    d = Dessin()
    A, B, C, D = (0, 24), (34, 0), (68, 24), (34, 48)
    d.res(A, B, 'R_1', 'h'); d.res(B, C, 'R_2', 'h'); d.res(D, C, 'R_3', 'b'); d.res(A, D, 'R_4', 'b')
    d.res(B, D, 'R_d', 'g')
    d.fil(A, (-10, 24), (-10, 60)); d.fil(C, (78, 24), (78, 60))
    d.courant_source((78, 60), (-10, 60), 'I_o', 'b')
    d.courant(B, (34, 14), 'i', 'd')
    for n, p, c in (('A', A, 'hg'), ('B', B, 'h'), ('C', C, 'hd'), ('D', D, 'b')):
        d.noeud(p, n, c, 1.8)
    if courants:
        def sur(a, b, t):
            return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
        d.courant(sur(A, B, 0), sur(A, B, .4), 'I', 'hg')
        d.courant(sur(B, C, .55), C, 'I - i', 'hd')
        d.courant(sur(A, D, 0), sur(A, D, .4), 'I_o - I', 'bg')
        d.courant(sur(D, C, .55), C, 'I_o - I + i', 'bd')
    return d


pont().save('E2_16_enon_img1', F)
pont(True).save('E2_16_cor_img1', F)


# ------------------------------------------------------------------ E2.17
def source_217(d, x, i='I', ya=44):
    d.tension((x, ya), (x, 0), 'E', 'g'); d.courant((x + 1, 0), (x + 13, 0), i, 'h')


d = Dessin()
source_217(d, 0)
d.fil((0, 0), (16, 0)); d.res((16, 0), (42, 0), 'r'); d.fil((42, 0), (56, 0))
d.res((16, 0), (16, 20), 'r', 'g'); d.res((42, 0), (42, 20), 'r', 'd'); d.fil((16, 20), (42, 20))
d.res((29, 20), (29, 44), 'r', 'd'); d.res((56, 0), (56, 44), 'R', 'g'); d.fil((0, 44), (56, 44))
d.fleche((62, 36), (62, 8), 'u', 'd')
d.noeud((16, 0), 'A'); d.noeud((42, 0), 'C'); d.noeud((29, 20), 'B', 'h'); d.noeud((29, 44), 'D', 'b')
source_217(d, 86)
d.fil((86, 0), (110, 0)); d.res((110, 0), (110, 44), 'R', 'g'); d.fil((86, 44), (110, 44))
d.point((110, 0), 'A'); d.point((110, 44), 'D', 'b')
d.save('E2_17_enon_img1', F)

d = Dessin()
source_217(d, 0, ya=52)
d.fil((0, 0), (14, 0)); d.res((14, 0), (36, 0), ('r', '3')); d.res((36, 0), (58, 0), ('r', '3'))
d.res((36, 0), (36, 24), ('r', '3'), 'd'); d.res((36, 26), (36, 52), 'r', 'd'); d.fil((36, 24), (36, 26))
d.res((58, 0), (58, 52), 'R', 'd'); d.fil((0, 52), (58, 52))
d.point((14, 0), 'A'); d.noeud((36, 0), 'N'); d.point((36, 25), 'B', 'g'); d.point((58, 0), 'C')
d.noeud((36, 52), 'D', 'b')
d.save('E2_17_cor_img1', F)

d = Dessin()
source_217(d, 0)
d.fil((0, 0), (12, 0)); d.fil((0, 44), (112, 44))
for x, k in ((12, '1'), (68, 'n')):
    d.res((x, 0), (x + 24, 0), 'r')
    d.res((x, 0), (x, 20), 'r', 'd'); d.res((x + 24, 0), (x + 24, 20), 'r', 'd'); d.fil((x, 20), (x + 24, 20))
    d.res((x + 12, 20), (x + 12, 44), 'r', 'd')
    d.noeud((x, 0), 'A_' + k); d.noeud((x + 24, 0), 'C_' + k); d.noeud((x + 12, 20), 'B_' + k)
    d.noeud((x + 12, 44), 'D_' + k, 'b')
d.fil((36, 0), (68, 0), pointille=True)
d.fil((92, 0), (112, 0)); d.res((112, 0), (112, 44), 'r', 'g'); d.fleche((118, 36), (118, 8), 'u', 'd')
d.save('E2_17_cor_img2', F)


# ------------------------------------------------------------------ E2.18
def reseau_218(k=False):
    d = Dessin()
    d.tension((0, 22), (0, 0), 'E', 'g'); d.res((0, 22), (0, 48), 'R', 'g')
    x = 30 if k else 26
    d.res((x, 24), (x, 48), 'r', 'd'); d.courant((x, 6), (x, 18), 'i', 'd'); d.fil((x, 0), (x, 24))
    d.tension((x + 26, 22), (x + 26, 0), "E'", 'd'); d.res((x + 26, 22), (x + 26, 48), "R'", 'd')
    d.fil((0, 0), (x + 26, 0)); d.fil((0, 48), (x + 26, 48))
    if k:
        d.fil((15, 0), (15, 20)); d.fil((15, 30), (15, 48)); d.interrupteur((15, 20), (15, 30), ouvert=False, nom='`K`', cote='d')
        d.courant((15, 36), (15, 46), 'I_{.K}', 'd'); d.noeud((15, 0)); d.noeud((15, 48))
    d.noeud((x, 0)); d.noeud((x, 48))
    return d


reseau_218().save('E2_18_enon_img1', F)

d = Dessin()
d.courant_source((0, 40), (0, 0), 'η_e', 'g'); d.res((20, 0), (20, 40), 'R_e', 'd'); d.res((40, 0), (40, 40), 'r', 'd')
d.courant((40, 0), (40, 11), 'i', 'd'); d.fil((0, 0), (40, 0)); d.fil((0, 40), (40, 40))
d.noeud((20, 0)); d.noeud((20, 40))
d.save('E2_18_cor_img1', F)
reseau_218(k=True).save('E2_18_cor_img2', F)

if '--planche' in sys.argv:
    planche(F, sys.argv[sys.argv.index('--planche') + 1], sys.argv[-1] if sys.argv[-1].startswith('E2') else '')
else:
    print('figures écrites')
