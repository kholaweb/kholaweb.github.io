"""Schémas et chronogrammes des exercices AO5.1 à AO5.3.  py contenu/electronique/ao5/figures_AO5.py"""
import math, os, sys
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, '..'))
from outils_ao import Dessin, planche, chrono, cycle_inverseur, head   # noqa: E402
from schemas import var_arrow   # noqa: E402

F = os.path.join(ICI, 'figures')

# ------------------------------------------------------------------ AO5.1
d = Dessin()
a = d.aop(26, 16)
d.borne((0, 12), None); d.fil((0.7, 12), a['m']); d.texte(31, 17.2, 'A_3', 'start')
d.fil(a['s'], (57.4, 16)); d.borne((58, 16), None)
d.fil(a['p'], (22, 20), (22, 32)); d.noeud((22, 32))
d.res((22, 32), (22, 46), 'R_3', 'd'); d.res((22, 32), (52, 32), 'R_4', 'b'); d.fil((52, 32), (52, 16)); d.noeud((52, 16))
d.fil((0, 46), (58, 46)); d.masse((22, 46))
d.fleche((0, 45), (0, 13.4), 'v_2', 'd'); d.fleche((58, 45), (58, 17.4), 'v_s', 'd')
d.save('AO5_1_enon_img1', F)

d = Dessin()
a1 = d.aop(24, 14); a2 = d.aop(62, 18); a3 = d.aop(90, 22)
for x, y, n in ((29, 15.2, 'A_1'), (67, 19.2, 'A_2'), (95, 23.2, 'A_3')):
    d.texte(x, y, n, 'start')
d.res((0, 10), (18, 10), 'R_1', 'b'); d.noeud((20, 10)); d.fil((18, 10), a1['m'])
d.fil((20, 10), (20, -2)); d.res((20, -2), (40, -2), 'R_2'); d.fil((40, -2), (40, 14)); d.noeud((40, 14))
d.fil(a1['p'], (21, 18), (21, 50)); d.fil(a1['s'], (40, 14))
d.res((40, 14), (58, 14), 'R'); d.noeud((58, 14)); d.fil((58, 14), a2['m'])
d.fil((58, 14), (58, 0)); d.cond((58, 0), (78, 0), 'C', 'h'); d.fil((78, 0), (78, 18)); d.noeud((78, 18))
d.courant((58, 0), (67, 0), 'i', 'h')
d.fil(a2['p'], (60, 22), (60, 50))
d.fil(a2['s'], a3['m']); d.fil(a3['p'], (87, 26), (87, 36)); d.noeud((87, 36))
d.res((87, 36), (87, 50), 'R_3', 'd'); d.res((87, 36), (108, 36), 'R_4', 'b'); d.fil((108, 36), (108, 22)); d.noeud((108, 22))
d.fil(a3['s'], (117.4, 22)); d.borne((118, 22), None)
d.fil((118, 21.4), (118, -10), (0, -10), (0, 10))
d.fil((0, 50), (118, 50)); d.masse((60, 50))
d.fleche((0, 49), (0, 11.4), 'v_e', 'd'); d.fleche((44, 49), (44, 15.4), 'v_1', 'd')
d.fleche((79, 49), (79, 19.4), 'v_2', 'g'); d.fleche((118, 49), (118, 23.4), 'v_s', 'd')
d.save('AO5_1_enon_img2', F)

cycle_inverseur('v_2', 'v_s', ('βV_{.sat}') , '-βV_{.sat}', 'V_{.sat}').save('AO5_1_cor_img1', F)


def carre(T0, T1, d_, debut=1.0, fin=None):
    pts, t, s = [], 0.0, debut
    for tf in d_:
        pts += [(t, s), (tf, s)]
        t, s = tf, -s
    return pts


d = Dessin()
chrono(d, 0, 10, 16, 5.2, [(0, 0), (1, 1), (3, -1), (5, 1)], 'v_2',
       niveaux=((1, 'βV_{.sat}'), (-1, '-βV_{.sat}')), rappels=((1, 1), (3, -1), (5, 1)))
chrono(d, 34, 9, 16, 5.2, carre(0, 0, (1, 3, 5)), 'v_s', niveaux=((1, 'V_{.sat}'), (-1, '-V_{.sat}')),
       graduations=((1, 't_1'), (3, '3t_1'), (5, '5t_1')))
d.save('AO5_1_cor_img2', F)

# ------------------------------------------------------------------ AO5.2
d = Dessin()
a1 = d.aop(14, 18); a2 = d.aop(60, 14)
d.texte(19, 19.2, '1', 'start'); d.texte(65, 15.2, '2', 'start')
d.noeud((0, 14), '`E`', 'bd'); d.fil((0, 14), a1['m'])
d.fil(a1['p'], (10, 22), (10, 32)); d.noeud((10, 32))
d.res((10, 32), (10, 46), 'R_1', 'd'); d.res((10, 32), (32, 32), 'R_2', 'b'); d.fil((32, 32), (32, 18))
d.fil(a1['s'], (32, 18)); d.noeud((32, 18), '`S`', 'h')
d.res((32, 18), (52, 18), 'R', 'b'); d.noeud((52, 18)); d.fil((52, 18), a2['p'])
d.cond((52, 18), (52, 46), 'C', 'd')
d.res((36, 2), (54, 2), 'R'); d.masse((36, 2)); d.noeud((54, 2)); d.fil((54, 2), (54, 10), a2['m'])
d.fil((54, 2), (54, -8)); d.cond((54, -8), (78, -8), 'C', 'h'); d.fil((78, -8), (78, 14)); d.noeud((78, 14))
d.fil(a2['s'], (86, 14)); d.noeud((86, 14)); d.fil((86, 14), (86, -17), (0, -17), (0, 14))
d.fil((0, 46), (86, 46)); d.masse((30, 46))
d.fleche((0, 45), (0, 15), 'v_e', 'd'); d.fleche((36, 45), (36, 20), 'v_s', 'd'); d.fleche((86, 45), (86, 15), 'v_e', 'd')
d.save('AO5_2_enon_img1', F)

d = Dessin()
chrono(d, 0, 10, 16, 5.2, [(0, 1), (2, -1), (4, 1), (5, 0)], 'v_e',
       niveaux=((1, 'kV_{.sat}'), (-1, '-kV_{.sat}')), rappels=((2, -1), (4, 1)))
chrono(d, 34, 9, 16, 5.2, [(0, -1), (2, -1), (2, 1), (4, 1), (4, -1), (5, -1)], 'v_s',
       niveaux=((1, 'V_{.sat}'), (-1, '-V_{.sat}')), graduations=((2, 'T/2'), (4, 'T')))
d.save('AO5_2_cor_img1', F)


# ------------------------------------------------------------------ AO5.3
def comparateur(d, x, y):
    """A.O. inverseur à hystérésis : entrées en (x, y ∓ 4), R1 et R2."""
    a = d.aop(x, y)
    d.fil(a['p'], (x - 4, y + 4), (x - 4, y + 16)); d.noeud((x - 4, y + 16))
    d.res((x - 4, y + 16), (x - 4, y + 30), 'R_1', 'd')
    d.res((x - 4, y + 16), (x + 22, y + 16), 'R_2', 'b'); d.fil((x + 22, y + 16), (x + 22, y))
    d.noeud((x + 22, y)); d.fil(a['s'], (x + 30, y))
    d.borne((x + 30.6, y), '`S`', 'h')
    d.fleche((x + 30.6, y + 29), (x + 30.6, y + 1.4), 'v_s', 'd')
    return a


d = Dessin()
a = comparateur(d, 20, 14)
d.borne((0, 10), '`E`', 'h'); d.fil((0.7, 10), a['m'])
d.fil((0, 44), (50.6, 44)); d.masse((16, 44))
d.fleche((0, 43), (0, 11.4), 'v_e', 'd')
d.save('AO5_3_enon_img1', F)

d = Dessin()
a = comparateur(d, 30, 14)
d.noeud((14, 10), '`E`', 'bd'); d.fil((14, 10), a['m'])
d.fil((14, 10), (14, -4)); d.res((14, -4), (52, -4), 'R'); d.fil((52, -4), (52, 14))
d.cond((14, 10), (14, 44), 'C', 'd')
d.fil((0, 44), (60.6, 44)); d.masse((26, 44))
d.fleche((0, 43), (0, 11), 'v_e', 'd'); d.fil((0, 10), (14, 10), pointille=True)
d.save('AO5_3_enon_img2', F)

d = Dessin()
a = comparateur(d, 30, 50)
d.noeud((14, 46), '`E`', 'bg'); d.fil((14, 46), a['m'])
d.cond((14, 46), (14, 80), 'C', 'd'); d.brut(var_arrow((14, 63)), (9, 59), (19, 67))
# potentiomètre et diodes
d.fil((14, 46), (14, 14), (24.6, 14)); d.brut(head((26.4, 14), (1, 0)), (24.6, 13), (26.4, 15))
d.res((28, 2), (28, 26), None); d.texte(25.4, 9, 'xR', 'end'); d.texte(25.4, 21.5, '(1-x)R', 'end'); d.texte(31.2, 15, 'R', 'start')
d.fil((28, 2), (28, -4)); d.res((28, -4), (46, -4), 'r', 'h'); d.diode((46, -4), (60, -4), 'D_1', 'h'); d.fil((60, -4), (64, -4))
d.fil((28, 26), (28, 32)); d.res((28, 32), (46, 32), 'r', 'b'); d.diode((60, 32), (46, 32), 'D_2', 'b'); d.fil((60, 32), (64, 32))
d.fil((64, -4), (64, 32)); d.noeud((64, 14)); d.fil((64, 14), (68, 14), (68, 39), (52, 39), (52, 50)); d.noeud((52, 50))
d.fil((0, 80), (60.6, 80)); d.masse((26, 80))
d.fleche((0, 79), (0, 47), 'v_e', 'd'); d.fil((0, 46), (14, 46), pointille=True)
d.save('AO5_3_enon_img3', F)

cycle_inverseur('v_e', 'v_s', 'kV_{.sat}', '-kV_{.sat}', 'V_{.sat}').save('AO5_3_cor_img1', F)

k = .5
t1 = math.log((1 + k) / (1 - k))
ve = []
for n in range(4):
    for j in range(61):
        t = j / 60 * t1
        ve.append((n * t1 + t, (1 - (1 + k) * math.exp(-t)) * (1 if n % 2 == 0 else -1)))
vs = []
for n in range(4):
    s = 1 if n % 2 == 0 else -1
    vs += [(n * t1, s), ((n + 1) * t1, s)]
d = Dessin()
chrono(d, 0, 14, 17, 4.5 * t1, ve, 'v_e', niveaux=((k, 'kV_{.sat}'), (-k, '-kV_{.sat}')),
       rappels=((t1, k), (2 * t1, -k), (3 * t1, k)))
chrono(d, 38, 9, 17, 4.5 * t1, vs, 'v_s', niveaux=((1, 'V_{.sat}'), (-1, '-V_{.sat}')),
       graduations=((t1, 'T/2'), (2 * t1, 'T'), (4 * t1, '2T')))
d.save('AO5_3_cor_img2', F)
if __name__ == '__main__':
    planche(F, os.path.join(os.environ['TEMP'], 'planche_AO.png'))
