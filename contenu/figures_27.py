"""Figures du lot 40-4 (30 décembre 2026) : diagrammes de l'eau et de l'ammoniac
(T3.19, T4.17, T5.21, T5.22) et schémas des machines.

    py -X utf8 contenu/figures_27.py [lot ...]

Ammoniac : saturation et isobare 15,07 bar relevés sur le NIST WebBook
(référence IIF), le 30 décembre 2026.
"""
import io, math, os, sys

RACINE = os.path.dirname(os.path.abspath(__file__))
_t5 = os.path.join(RACINE, 'thermodynamique', 't5', 'figures_T5b.py')
ns = {'__file__': _t5}
exec(io.open(_t5, encoding='utf-8').read().split('def ph(d, cycle_)')[0], ns)

Dessin, kc, nom, trait, cloche, etat = (ns[k] for k in ('Dessin', 'kc', 'nom', 'trait', 'cloche', 'etat'))
fx, ligne, ferme, bloc, conduite, grosse, numero, cercle = (
    ns[k] for k in ('fx', 'ligne', 'ferme', 'bloc', 'conduite', 'grosse', 'numero', 'cercle'))
xh, yp, xs, yt, W, H = (ns[k] for k in ('xh', 'yp', 'xs', 'yt', 'W', 'H'))
diagramme_ph, diagramme_ts, isentrope = ns['diagramme_ph'], ns['diagramme_ts'], ns['isentrope']
PchipInterpolator, temperatures = ns['PchipInterpolator'], ns['temperatures']
HL, HV, SL, SV, lnP = (ns[k] for k in ('HL', 'HV', 'SL', 'SV', 'lnP'))

LOTS = {}


def lot(f):
    LOTS[f.__name__] = f
    return f


def sortie(d, chapitre, nom_):
    d.save(nom_, os.path.join(RACINE, 'thermodynamique', chapitre, 'figures'))


def pointe(d, pts, couleur):
    """Pointe de flèche au milieu d'une ligne brisée."""
    L = [math.dist(a, b) for a, b in zip(pts, pts[1:])]
    reste = sum(L) / 2
    for (a, b), l in zip(zip(pts, pts[1:]), L):
        if reste <= l and l > 0:
            ux, uy = (b[0] - a[0]) / l, (b[1] - a[1]) / l
            m = (a[0] + reste * ux + 1.3 * ux, a[1] + reste * uy + 1.3 * uy)
            ferme(d, [m, (m[0] - 2.6 * ux - uy, m[1] - 2.6 * uy + ux),
                      (m[0] - 2.6 * ux + uy, m[1] - 2.6 * uy - ux)], couleur, .01)
            return
        reste -= l


def chemin(d, pts, couleur=None, ep=.55):
    couleur = couleur or kc.PRUNE
    trait(d, pts, couleur, ep)
    pointe(d, pts, couleur)


# ------------------------------------------------------------ Clapeyron de l'eau
TC = [0.01, 20, 40, 60, 80, 99.61, 120, 150, 180, 200, 250, 300, 340, 360, 373.95]
VL = [.001000, .001002, .001008, .001017, .001029, .001043, .001060, .001091, .001127, .001157, .001252,
      .001404, .001638, .001895, .003106]
VV = [206.0, 57.76, 19.52, 7.667, 3.405, 1.694, .8913, .3925, .19384, .12721, .05008, .021659, .010783, .006949, .003106]


def xv(v):
    return W * (math.log10(v) + 4) / 5


def pv(d):
    fx(d, (0, 0), (W + 6, 0)); fx(d, (0, 0), (0, H + 6))
    nom(d, (W + 6, 0), 'v', 1.0, -3.6); nom(d, (0, H + 6), 'P (`bar`)', -1.6, 0, 'end')
    nom(d, (W, 0), '`(m`^{3}`/kg)`', -2, -8.4)
    for e, s in ((-4, '10^{−4}'), (-3, '10^{−3}'), (-2, '10^{−2}'), (-1, '10^{−1}'), (0, '1'), (1, '10')):
        ligne(d, (xv(10 ** e), 0), (xv(10 ** e), -1.2)); nom(d, (xv(10 ** e), 0), s, 0, -3.8)
    for e, s in ((-1, '0,1'), (0, '1'), (1, '10'), (2, '100'), (3, '1 000')):
        ligne(d, (0, yp(10 ** e)), (-1.2, yp(10 ** e))); nom(d, (0, yp(10 ** e)), '`%s`' % s, -2.0, 0, 'end')
    TK = [t + 273.15 for t in TC]
    fl = PchipInterpolator(TK, [math.log10(v) for v in VL])
    fv = PchipInterpolator(TK, [math.log10(v) for v in VV])
    T = [t for t in temperatures() if lnP(t) >= -1]
    cloche(d, [(xv(10 ** fl(t)), yp(10 ** lnP(t))) for t in T] + [(xv(10 ** fv(t)), yp(10 ** lnP(t))) for t in reversed(T)])
    for t, P, vl, vv in ((373, 1.0, 1.04e-3, 1.72), (450, 9.3, 1.12e-3, .208)):
        pts = [(xv(vl), yp(400)), (xv(vl), yp(P)), (xv(vv), yp(P))]
        v = vv
        while v < 9.9:
            v = min(10, v * 1.12)
            p = 461.9 * t / v / 1e5
            if p >= .1:
                pts.append((xv(v), yp(p)))
        trait(d, pts, kc.ORANGE, .2, True)
        nom(d, (xv(.008), yp(P)), '`%d K`' % t, 0, 2.2, couleur=kc.ORANGE)


def ph_eau(d, avec373=True):
    diagramme_ph(d)
    if avec373:
        pts = [(xh(418), yp(1000)), (xh(418), yp(1.0)), (xh(2676), yp(1.0)), (xh(2676), yp(.01))]
        trait(d, pts, kc.ORANGE, .2, True)
        nom(d, (xh(1900), yp(1.0)), '`373 K`', 0, 2.0, couleur=kc.ORANGE)


@lot
def t3_19():
    for cor in (False, True):
        d = Dessin()
        pv(d)
        I, V, J, F = ((xv(2.0), yp(.86)), (xv(1.72), yp(1.0)), (xv(.1), yp(1.0)), (xv(.1), yp(9.3)))
        if cor:
            trait(d, [I, V], kc.PRUNE, .55)
            chemin(d, [V, J])
            chemin(d, [J, F])
            for p, s, dx, dy in ((I, 'I', -.6, -3.6), (V, 'V', 1.0, 3.2), (J, 'J', -2.6, -2.8), (F, 'F', -2.8, 2.6)):
                etat(d, p, s, dx, dy)
        sortie(d, 't3', 'T3_19_cor_img1' if cor else 'T3_19_enon_img1')

        d = Dessin()
        ph_eau(d)
        if cor:
            I, V, J, F = ((xh(2676), yp(.86)), (xh(2676), yp(1.0)), (xh(548), yp(1.0)), (xh(1719), yp(9.3)))
            chemin(d, [V, J])
            v = 0.1
            pts = [J]
            for t in [373 + (450 - 373) * i / 30 for i in range(1, 31)]:
                P = 10 ** float(lnP(t))
                x = (v - 1.08e-3) / (461.9 * t / (P * 1e5) - 1.08e-3) if t > 373 else 0
                pts.append((xh(float(HL(t)) + x * float(HV(t) - HL(t))), yp(P)))
            pts.append(F)
            chemin(d, pts)
            for p, s, dx, dy in ((I, 'I', -2.6, -3.0), (V, 'V', 2.6, 2.6), (J, 'J', -1.4, -3.2), (F, 'F', 1.0, 3.2)):
                etat(d, p, s, dx, dy)
        sortie(d, 't3', 'T3_19_cor_img2' if cor else 'T3_19_enon_img2')


@lot
def t4_17():
    s1, s3 = 2.139, 7.222
    for cor in (False, True):
        d = Dessin()
        diagramme_ts(d)
        if cor:
            p1, p2 = (xs(s1), yt(300)), (xs(s1), yt(453))
            iso = [p2, (xs(6.585), yt(453))] + [(xs(s), yt(t)) for t, s in ((473.15, 6.696), (523.15, 6.927), (573.15, 7.125), (600, 7.222))]
            p3, p4 = (xs(s3), yt(600)), (xs(s3), yt(300))
            chemin(d, [p1, p2]); chemin(d, iso); chemin(d, [p3, p4]); chemin(d, [p4, p1])
            for p, s, dx, dy in ((p1, '1', -2.8, 0.0), (p2, '2', -2.6, 2.0), (p3, '3', 2.8, 1.6), (p4, '4', 2.8, 0.0)):
                etat(d, p, s, dx, dy)
        sortie(d, 't4', 'T4_17_cor_img1' if cor else 'T4_17_enon_img1')

        d = Dessin()
        diagramme_ph(d)
        if cor:
            p1, p2 = (xh(636), yp(.0354)), (xh(763), yp(10))
            p3, p4 = (xh(3109), yp(10)), (xh(2160), yp(.0354))
            chemin(d, isentrope(s1, 300, 453))
            chemin(d, [p2, p3])
            det = [p3, (xh(2935), yp(5)), (xh(2745), yp(2))] + isentrope(s3, 300, 384)[::-1]
            chemin(d, det)
            chemin(d, [p4, p1])
            for p, s, dx, dy in ((p1, '1', -2.6, -2.4), (p2, '2', -2.6, 2.4), (p3, '3', 2.8, 2.4), (p4, '4', 2.8, -2.4)):
                etat(d, p, s, dx, dy)
        sortie(d, 't4', 'T4_17_cor_img2' if cor else 'T4_17_enon_img2')


@lot
def t5_22():
    s3 = 5.877
    iso = [(xh(2882), yp(100)), (xh(2838), yp(80)), (xh(2783), yp(60))] + isentrope(s3, 333.2, 548.7)[::-1]
    for cor in (False, True):
        d = Dessin()
        diagramme_ph(d)
        trait(d, iso, kc.ACIER, .25, True)
        nom(d, (xh(3000), yp(420)), 's = 5,88 `kJ/(K·kg)`', 0, 0, couleur=kc.ACIER)
        if cor:
            p1, p2 = (xh(251), yp(.2)), (xh(262), yp(100))
            p3, p4 = (xh(2882), yp(100)), (xh(1932), yp(.2))
            chemin(d, [p1, p2]); chemin(d, [p2, p3]); chemin(d, iso); chemin(d, [p4, p1])
            for p, s, dx, dy in ((p1, '1', 2.2, -3.0), (p2, '2', -2.6, 2.4), (p3, '3', 2.8, 2.2), (p4, '4', 2.8, -2.4)):
                etat(d, p, s, dx, dy)
        sortie(d, 't5', 'T5_22_cor_img1' if cor else 'T5_22_enon_img2')

    d = Dessin()                                              # schéma de la centrale
    bloc(d, 24, 36, 56, 48, 'chaudière')
    ferme(d, [(66, 32), (80, 38), (80, 14), (66, 20)])
    nom(d, (73, 26), '`turbine`', 0, 0)
    cercle(d, (10, 16), 6)
    nom(d, (10, 16), '`pompe`', 8, 0, 'start')
    ferme(d, [(10, 22), (6.6, 14.5), (13.4, 14.5)], '#000', .01)
    cercle(d, (58, 2), 7)
    nom(d, (58, 2), '`condenseur`', -9, -4, 'end')
    conduite(d, [(10, 22), (10, 42), (24, 42)], (0, 1))
    conduite(d, [(56, 42), (73, 42), (73, 35)], (0, 1))
    conduite(d, [(73, 17), (73, 2), (65, 2)], (0,))
    conduite(d, [(51, 2), (10, 2), (10, 10)], (0, 1))
    numero(d, (5.5, 32), '2'); numero(d, (77.5, 45), '3'); numero(d, (77.5, 8), '4'); numero(d, (30, 6.5), '1')
    grosse(d, (40, 57), (40, 48.6)); nom(d, (40, 54), 'q_{ch}', 4.8, 0, 'start')
    grosse(d, (58, -14), (58, -5.6)); nom(d, (58, -10), 'q_{fr}', 4.8, 0, 'start')
    grosse(d, (91, 26), (80.6, 26)); nom(d, (86, 26), 'w_{t}', 0, 3.8)
    grosse(d, (-7, 16), (3, 16)); nom(d, (-2, 16), 'w_{p}', 0, 3.8)
    sortie(d, 't5', 'T5_22_enon_img1')


# ------------------------------------------------------------ ammoniac
# P (bar), h liquide, h vapeur (kJ/kg)
NH3 = [(.5, -9.8, 1397.7), (1, 47.6, 1418.0), (2, 113.8, 1439.0), (5, 219.2, 1466.1), (10, 317.1, 1483.3),
       (15.07, 384.9, 1489.8), (20, 437.3, 1491.4), (40, 591.4, 1476.5), (60, 707.5, 1442.2), (80, 811.8, 1390.8),
       (100, 923.2, 1307.7)]
CRIT = (113.3, 1115.0)


def xa(h):
    return W * h / 2000


def ya(P):
    return H * (math.log10(P) - math.log10(.5)) / (math.log10(200) - math.log10(.5))


def spline(pts, n=14):
    out = []
    for i in range(len(pts) - 1):
        q = [pts[max(0, min(len(pts) - 1, i + k))] for k in (-1, 0, 1, 2)]
        for j in range(n):
            u = j / n
            out.append(tuple(.5 * (2 * q[1][c] + (q[2][c] - q[0][c]) * u
                                   + (2 * q[0][c] - 5 * q[1][c] + 4 * q[2][c] - q[3][c]) * u ** 2
                                   + (3 * q[1][c] - q[0][c] - 3 * q[2][c] + q[3][c]) * u ** 3) for c in (0, 1)))
    out.append(pts[-1])
    return out


ISO_A = [(1466.1, 5), (1565, 10), (1622.5, 15.07), (1668, 20)]        # s = 5,57
ISO_B = [(1356, 5), (1438, 10), (1489.8, 15.07), (1528, 20)]          # s = 5,17
# isothermes en vapeur surchauffée (h, P), de la saturation vers les basses pressions
ISOT = {60: [(1490.7, 26), (1517.4, 22), (1541.1, 18), (1562.8, 14), (1582.6, 10), (1601.2, 6), (1618.5, 2)],
        80: [(1475, 41), (1498.1, 38), (1534, 32), (1565.2, 26), (1593, 20), (1618.2, 14), (1641.5, 8), (1663.2, 2)],
        100: [(1437, 62), (1471.8, 58), (1521.4, 50), (1562.1, 42), (1597.3, 34), (1628.7, 26), (1657.3, 18),
              (1683.7, 10), (1708.2, 2)]}


def ph_nh3(d):
    fx(d, (0, 0), (W + 6, 0)); fx(d, (0, 0), (0, H + 6))
    nom(d, (W + 6, 0), 'h', 1.0, -3.6); nom(d, (0, H + 6), 'P (`bar`)', -1.6, 0, 'end')
    nom(d, (W, 0), '`(kJ/kg)`', -2, -8.4)
    for h in range(0, 2001, 500):
        ligne(d, (xa(h), 0), (xa(h), -1.2)); nom(d, (xa(h), 0), '`%d`' % h, 0, -3.8)
    for h in range(100, 2000, 100):
        ligne(d, (xa(h), 0), (xa(h), -.6))
    for P, s in ((1, '1'), (5, '5'), (10, '10'), (15, '15'), (100, '100')):
        ligne(d, (0, ya(P)), (-1.2, ya(P)))
        nom(d, (0, ya(P)), '`%s`' % s, -2.0, 1.2 if P == 15 else (-1.0 if P == 10 else 0), 'end')
    bulle = [(hl, math.log10(P)) for P, hl, _ in NH3]
    rosee = [(hv, math.log10(P)) for P, _, hv in NH3]
    dome = spline(bulle + [(CRIT[1], math.log10(CRIT[0]))] + rosee[::-1])
    cloche(d, [(xa(h), ya(10 ** p)) for h, p in dome])
    for P, hl, hv, t in ((5, 219.2, 1466.1, '4'), (15.07, 384.9, 1489.8, '39')):
        trait(d, [(xa(hl), ya(P)), (xa(hv), ya(P))], kc.ORANGE, .2, True)
        nom(d, (xa(850), ya(P)), '`%s °C`' % t, 0, 2.0, couleur=kc.ORANGE)
    for t in (60, 80, 100):
        pts = spline([(h, math.log10(P)) for h, P in ISOT[t]])
        trait(d, [(xa(h), ya(10 ** p)) for h, p in pts], kc.ORANGE, .2, True)
    nom(d, (xa(1663), ya(2)), '`60, 80, 100 °C`', 4.0, -3.0, couleur=kc.ORANGE)
    for iso, s, dx in ((ISO_A, '5,57', 7.0), (ISO_B, '5,17', -11.0)):
        pts = spline([(h, math.log10(P)) for h, P in iso])
        trait(d, [(xa(h), ya(10 ** p)) for h, p in pts], kc.ACIER, .25, True)
        h, P = iso[-1]
        nom(d, (xa(h), ya(P)), 's = %s' % s, dx, 3.0, couleur=kc.ACIER)


@lot
def t5_21():
    for cor in (False, True):
        d = Dessin()
        ph_nh3(d)
        if cor:
            p1, p2, p3 = (xa(1466.1), ya(5)), (xa(1622.5), ya(15.07)), (xa(1489.8), ya(15.07))
            p4, p5 = (xa(384.9), ya(15.07)), (xa(384.9), ya(5))
            det = spline([(h, math.log10(P)) for h, P in ISO_A[:3]])
            chemin(d, [(xa(h), ya(10 ** p)) for h, p in det])
            trait(d, [p2, p3], kc.PRUNE, .55)
            chemin(d, [p3, p4]); chemin(d, [p4, p5]); chemin(d, [p5, p1])
            for p, s, dx, dy in ((p1, '1', 1.4, -3.0), (p2, '2', 3.0, 0.4), (p3, '3', -2.4, 2.8),
                                 (p4, '4', -2.6, 2.4), (p5, '5', -2.6, -2.4)):
                etat(d, p, s, dx, dy)
        sortie(d, 't5', 'T5_21_cor_img1' if cor else 'T5_21_enon_img2')

    d = Dessin()                                              # schéma de la pompe à chaleur
    bloc(d, 12, 36, 42, 46, 'condenseur')
    bloc(d, 50, 36, 86, 46, 'désurchauffeur')
    bloc(d, 28, -4, 62, 6, 'évaporateur')
    ferme(d, [(78, 12), (92, 18), (92, 24), (78, 30)])
    nom(d, (76, 21), '`compresseur`', 0, 0, 'end')
    ferme(d, [(2, 26), (10, 26), (2, 16), (10, 16)])
    nom(d, (12, 21), '`détendeur`', 0, 0, 'start')
    conduite(d, [(62, 1), (85, 1), (85, 15)], (0, 1))
    conduite(d, [(85, 27), (92, 27), (92, 41), (86, 41)], (2,))
    conduite(d, [(50, 41), (42, 41)], (0,))
    conduite(d, [(12, 41), (6, 41), (6, 26)], (1,))
    conduite(d, [(6, 16), (6, 1), (28, 1)], (0, 1))
    numero(d, (81, -3.5), '1'); numero(d, (88, 45), '2'); numero(d, (46, 46), '3'); numero(d, (2, 45), '4'); numero(d, (2, 1), '5')
    sortie(d, 't5', 'T5_21_enon_img1')


for nom_lot in (sys.argv[1:] or LOTS):
    LOTS[nom_lot]()
    print('lot', nom_lot, 'fait')
