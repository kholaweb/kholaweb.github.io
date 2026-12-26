"""Schémas des exercices T6.11 (diagramme entropique d'un fréon, R12) et T6.17."""
import io, os, math

ICI = os.path.dirname(os.path.abspath(__file__))
# Outils de tracé des schémas de machines T5.19 et T5.23.
_t5 = io.open(os.path.join(ICI, '..', 't5', 'figures_T5b.py'), encoding='utf-8').read()
exec(_t5.split('# ------------------------------------------------------------------ T5.19')[0])
from scipy.interpolate import PchipInterpolator   # noqa: E402
import numpy as np   # noqa: E402

# Saturation du R12 : t (°C), p (bar), h_l, h_v (kJ/kg), s_l, s_v (kJ/K/kg) ; h_l = s_l = 0 à -40 °C.
R12 = [(-50, .3912, -8.81, 164.9, -.0386, .7391), (-40, .6417, 0.0, 169.6, 0.0, .7274),
       (-30, 1.0044, 8.86, 174.2, .0371, .7170), (-20, 1.5093, 17.82, 178.7, .0731, .7087),
       (-10, 2.1912, 26.87, 183.2, .1080, .7020), (0, 3.0861, 36.05, 187.5, .1420, .6965),
       (10, 4.2330, 45.37, 191.7, .1752, .6921), (20, 5.6729, 54.87, 195.8, .2078, .6884),
       (30, 7.4490, 64.59, 199.6, .2400, .6853), (40, 9.6065, 74.59, 203.2, .2718, .6825),
       (50, 12.193, 84.94, 206.4, .3037, .6797), (60, 15.259, 95.74, 209.3, .3358, .6765),
       (70, 18.858, 107.1, 211.5, .3686, .6721), (80, 23.046, 119.4, 212.8, .4027, .6672),
       (90, 27.885, 133.0, 212.7, .4393, .6590), (100, 33.44, 149.0, 209.9, .4807, .6412),
       (105, 36.5, 159.0, 206.0, .5080, .6280), (110, 39.9, 170.0, 197.0, .5450, .6050),
       (112, 41.36, 178.0, 178.0, .5760, .5760)]
t_ = [r[0] for r in R12]


def serie(i):
    return PchipInterpolator(t_, [r[i] for r in R12])


HL12, HV12, SL12, SV12 = serie(2), serie(3), serie(4), serie(5)
lnP12 = serie(1) if False else PchipInterpolator(t_, [math.log(r[1]) for r in R12])
Tsat = PchipInterpolator([math.log(r[1]) for r in R12], t_)

# Vapeur sèche : s = s_v + c ln(T / T_sat), h = h_v + c (T - T_sat), c dépendant de la pression.
_CP = [(.25, .56), (1, .58), (2, .61), (3, .63), (4, .65), (6, .69), (8, .72), (10, .76),
       (15, .86), (20, .98), (25, 1.14), (30, 1.35), (35, 1.7), (40, 2.2)]
CP = PchipInterpolator([math.log(p) for p, _ in _CP], [c for _, c in _CP])


def sature(p):
    if p < .3912:                      # prolongement de la table sous -50 °C
        t = -50 + (math.log(p) - math.log(.3912)) / (math.log(.6417 / .3912) / 10)
        return t, 164.9 + .47 * (t + 50), .7391 - .0011 * (t + 50)
    t = float(Tsat(math.log(p)))
    return t, float(HV12(t)), float(SV12(t))


def vapeur(p, t):
    ts_, hv, sv = sature(p)
    c = float(CP(math.log(p)))
    return hv + c * (t - ts_), sv + c * math.log((t + 273.15) / (ts_ + 273.15))


def etat2(p, s):
    """Température et enthalpie de la vapeur sèche à la pression p et à l'entropie s."""
    ts_, hv, sv = sature(p)
    c = float(CP(math.log(p)))
    t = (ts_ + 273.15) * math.exp((s - sv) / c) - 273.15
    return t, hv + c * (t - ts_)


LW, LH = 110.0, 100.0


def X(s):
    return LW * (s + .06) / 1.08


def Y(t):
    return LH * (t + 50) / 190


def fin(d, pts, couleur, ep=.14, tirets=False):
    trait(d, pts, couleur, ep, tirets)


def etiquette(d, q, s, couleur='#000', larg=None):
    w = larg or (1.55 * len(s) + .8)
    ferme(d, [(q[0] - w / 2, q[1] - 1.6), (q[0] + w / 2, q[1] - 1.6), (q[0] + w / 2, q[1] + 1.6),
              (q[0] - w / 2, q[1] + 1.6)], '#FFFFFF', 0)
    nom(d, q, '`%s`' % s, 0, 0, couleur=couleur)


def virgule(v):
    return ('%g' % v).replace('.', ',')


def diagramme_ts12(d):
    fx(d, (X(-.06), 0), (X(1.06), 0)); fx(d, (X(-.06), 0), (X(-.06), Y(146)))
    nom(d, (X(1.06), 0), 's', 1.0, -3.6)
    nom(d, (X(-.06), Y(146)), 't (`°C`)', 1.6, 0, 'start')
    nom(d, (X(.5), 0), '`entropie massique en kJ/(K·kg)`', 0, -8.4)
    for i in range(0, 21):
        s = i / 20
        ligne(d, (X(s), 0), (X(s), -1.2 if i % 2 == 0 else -.7))
        if i % 2 == 0:
            nom(d, (X(s), 0), '`%s`' % ('%.1f' % s).replace('.', ','), 0, -3.8)
            trait(d, [(X(s), 0), (X(s), Y(140))], '#C9C9C9', .08)
    for t in range(-50, 141, 10):
        ligne(d, (X(-.06), Y(t)), (X(-.06) - 1.1, Y(t)))
        if t % 20 == 0:
            nom(d, (X(-.06), Y(t)), '`%d`' % t, -1.8, 0, 'end')
        trait(d, [(X(-.06), Y(t)), (X(1.0), Y(t))], '#C9C9C9', .08)

    ts_ = [-50 + 162 * (1 - (1 - i / 300) ** 2) for i in range(301)]
    cloche(d, [(X(SL12(t)), Y(t)) for t in ts_] + [(X(SV12(t)), Y(t)) for t in reversed(ts_)])
    # isotitres
    for k_ in range(1, 10):
        x = k_ / 10
        fin(d, [(X(SL12(t) + x * (SV12(t) - SL12(t))), Y(t)) for t in ts_], '#8A8A8A', .1, True)
        nom(d, (X(SL12(-34) + x * (SV12(-34) - SL12(-34))), Y(-34)), '`%s`' % virgule(x), 0, 0, couleur='#555555')
    nom(d, (X(.36), Y(-44)), '`titre en vapeur`', 0, 0, couleur='#555555')
    # isenthalpes du domaine diphasé
    for h in range(20, 161, 20):
        pts = []
        for t in ts_:
            hl, hv = float(HL12(t)), float(HV12(t))
            if hl <= h <= hv and hv > hl:
                x = (h - hl) / (hv - hl)
                pts.append((X(SL12(t) + x * (SV12(t) - SL12(t))), Y(t)))
        fin(d, pts, kc.ACIER, .2)
        t = 56 if h <= 80 else 12
        if h == 100:
            t = -22
        hl, hv = float(HL12(t)), float(HV12(t))
        if h < hl:                       # étiquette au bas de la courbe
            t = -22
            hl, hv = float(HL12(t)), float(HV12(t))
        if h < hl:
            t = -45; hl, hv = float(HL12(t)), float(HV12(t))
        if hl <= h <= hv:
            x = (h - hl) / (hv - hl)
            etiquette(d, (X(SL12(t) + x * (SV12(t) - SL12(t))), Y(t)), str(h), kc.ACIER)
    # isobares de la vapeur sèche
    for p in (.25, .5, 1, 2, 3, 4, 6, 8, 10, 15, 20, 25, 35):
        t0 = sature(p)[0]
        pts = []
        for i in range(81):
            t = t0 + (132 - t0) * i / 80
            s = vapeur(p, t)[1]
            if s > 1.0:
                break
            pts.append((X(s), Y(t)))
        fin(d, pts, kc.PRUNE, .16)
        q = pts[-1]
        if p not in (.25, .5, 1, 2, 6, 15, 35):
            continue
        nom(d, q, '`%s`' % virgule(p), .6, 2.0 if q[1] > Y(120) else 0, 'middle' if q[1] > Y(120) else 'start',
            couleur=kc.PRUNE)
    nom(d, (X(.70), Y(137)), '`p (bar)`', 0, 0, couleur=kc.PRUNE)
    # repères d'isobares sur le liquide saturant
    for p in (2, 3, 4, 6, 8, 10, 15, 20, 25, 30, 35):
        t = sature(p)[0]
        x = X(SL12(t))
        trait(d, [(x - 2.6, Y(t)), (x + 1.6, Y(t))], kc.PRUNE, .55)
        nom(d, (x - 2.6, Y(t)), '`%s bar`' % virgule(p), -.8, 0, 'end', couleur=kc.PRUNE)
    # isenthalpes de la vapeur sèche
    isob = [.25, .35, .5, .7, 1, 1.5, 2, 3, 4, 5, 6, 8, 10, 12, 15, 18, 20, 25, 30, 35]
    for h in range(170, 261, 10):
        pts = []
        for p in isob:
            if p > (20 if h >= 220 else 35):
                continue
            ts0, hv, sv = sature(p)
            if hv > h:           # au-delà, la courbe retraverserait le domaine diphasé
                break
            if True:
                c = float(CP(math.log(p)))
                t = ts0 + (h - hv) / c
                s = vapeur(p, t)[1]
                if t <= 132 and s <= 1.0:
                    pts.append((X(s), Y(t)))
        # raccord à la vapeur saturante
        for t in reversed(ts_[:-1]):
            if abs(float(HV12(t)) - h) < .25 and t < 90:
                pts.append((X(SV12(t)), Y(t)))
                break
        pts.sort(key=lambda q: q[0], reverse=True)
        if len(pts) > 2:
            if h >= 220:                 # lissage du modèle aux fortes pressions
                xs_ = np.array([q[0] for q in pts]); ys_ = np.array([q[1] for q in pts])
                poly = np.polyfit(xs_, ys_, min(3, len(pts) - 1))
                grille = np.linspace(xs_.max(), xs_.min(), 30)
                pts = [(float(a), float(np.polyval(poly, a))) for a in grille]
            fin(d, pts, kc.ACIER, .2)
            q = pts[len(pts) // 5]
            etiquette(d, q, str(h), kc.ACIER)
    etat(d, (X(.576), Y(112)), '`point critique`', -9, 3.0)


def marque(d, p, s, dx, dy):
    disque(d, p, .9); nom(d, p, s, dx, dy)


def pt_(s, t):
    return (X(s), Y(t))


# ------------------------------------------------------------- données du cycle
TF, T60 = -10.0, float(Tsat(math.log(15)))
S1 = float(SV12(TF))
T2, H2 = etat2(15, S1)
S3 = float(SL12(T60))
H3 = float(HL12(T60))
x4 = (H3 - float(HL12(TF))) / (float(HV12(TF)) - float(HL12(TF)))
S4 = float(SL12(TF)) + x4 * (S1 - float(SL12(TF)))
P3p = math.sqrt(15 * float(math.exp(lnP12(TF))))
T3p = float(Tsat(math.log(P3p)))
x3p = (H3 - float(HL12(T3p))) / (float(HV12(T3p)) - float(HL12(T3p)))
S3p = float(SL12(T3p)) + x3p * (float(SV12(T3p)) - float(SL12(T3p)))
S3q = float(SL12(T3p))
x4p = (float(HL12(T3p)) - float(HL12(TF))) / (float(HV12(TF)) - float(HL12(TF)))
S4p = float(SL12(TF)) + x4p * (S1 - float(SL12(TF)))


def isenthalpe(h, ta, tb, n=40):
    pts = []
    for i in range(n + 1):
        t = ta + (tb - ta) * i / n
        x = (h - float(HL12(t))) / (float(HV12(t)) - float(HL12(t)))
        x = max(0.0, x)
        pts.append(pt_(float(SL12(t)) + x * (float(SV12(t)) - float(SL12(t))), t))
    return pts


d = Dessin(); diagramme_ts12(d); d.save('T6_11_enon_img3', F)

d = Dessin(); diagramme_ts12(d)
c = kc.VIEUX_ROSE
compression = [pt_(S1, TF), pt_(S1, T2)]
refroid = [pt_(vapeur(15, T60 + (T2 - T60) * i / 12)[1], T60 + (T2 - T60) * i / 12) for i in range(12, -1, -1)]
trait(d, compression, c, .55)
trait(d, refroid + [pt_(S3, T60)], c, .55)
trait(d, isenthalpe(H3, T60, TF), c, .55)
trait(d, [pt_(S4, TF), pt_(S1, TF)], c, .55)
trait(d, [pt_(S3p, T3p), pt_(S3q, T3p)], c, .4, True)
trait(d, isenthalpe(float(HL12(T3p)), T3p, TF), c, .55)
trait(d, [pt_(S4p, TF), pt_(S4, TF)], c, .55)
for p, s, dx, dy in ((pt_(S1, TF), '1', 2.6, -2.4), (pt_(S1, T2), '2', 2.4, 1.8), (pt_(S3, T60), '3', -1.6, 2.8),
                     (pt_(S4, TF), '4', 1.8, -2.8), (pt_(S3p, T3p), "3'", 2.8, 1.8),
                     (pt_(S3q, T3p), "L'", -.4, 2.9), (pt_(S4p, TF), "4'", -2.6, -2.8)):
    marque(d, p, s, dx, dy)
d.save('T6_11_cor_img2', F)

# cycle de Carnot entre -10 °C et 60 °C
d = Dessin()
fx(d, (0, 0), (78, 0)); fx(d, (0, 0), (0, 56))
nom(d, (78, 0), 's', 0, -3.6); nom(d, (0, 56), 't (`°C`)', 1.6, 0, 'start')
A, B, C, D = (58, 10), (58, 42), (18, 42), (18, 10)
for p, q in ((A, B), (B, C), (C, D), (D, A)):
    trait(d, [p, q], kc.VIEUX_ROSE, .5)
    m = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
    L = math.hypot(q[0] - p[0], q[1] - p[1])
    u = ((q[0] - p[0]) / L, (q[1] - p[1]) / L)
    ferme(d, [(m[0] + 1.6 * u[0], m[1] + 1.6 * u[1]), (m[0] - 1.4 * u[0] - 1.2 * u[1], m[1] - 1.4 * u[1] + 1.2 * u[0]),
              (m[0] - 1.4 * u[0] + 1.2 * u[1], m[1] - 1.4 * u[1] - 1.2 * u[0])], kc.VIEUX_ROSE, .01)
for p, s, dx, dy in ((A, 'A', 2.8, -2.4), (B, 'B', 2.8, 2.0), (C, 'C', -2.8, 2.0), (D, 'D', -2.8, -2.4)):
    marque(d, p, s, dx, dy)
ligne(d, (0, 10), D, True); ligne(d, (0, 42), C, True); ligne(d, D, (18, 0), True); ligne(d, A, (58, 0), True)
nom(d, (0, 10), '`–10`', -1.6, 0, 'end'); nom(d, (0, 42), '`59`', -1.6, 0, 'end')
nom(d, (18, 0), '`0,33`', 0, -3.6); nom(d, (58, 0), '`0,68`', 0, -3.6)
d.save('T6_11_cor_img3', F)

# le circuit de la machine frigorifique
d = Dessin()
bloc(d, 24, 36, 58, 48, 'condenseur')
bloc(d, 24, 0, 58, 12, 'évaporateur')
ferme(d, [(5, 29), (13, 29), (9, 24)]); ferme(d, [(5, 19), (13, 19), (9, 24)])
nom(d, (5, 24), '`vanne`', -.8, 0, 'end')
cercle(d, (73, 24), 6)
nom(d, (73, 24), '`compresseur`', 7.6, 0, 'start')
ferme(d, [(73, 30), (69.6, 22.5), (76.4, 22.5)], '#000', .01)
conduite(d, [(73, 30), (73, 42), (58, 42)], (1,))
conduite(d, [(24, 42), (9, 42), (9, 29)], (0, 1))
conduite(d, [(9, 19), (9, 6), (24, 6)], (1,))
conduite(d, [(58, 6), (73, 6), (73, 18)], (0, 1))
numero(d, (78, 40), '2'); numero(d, (4, 40), '3'); numero(d, (4, 7), '4'); numero(d, (78, 7), '1')
nom(d, (41, 54), '`source chaude`', 0, 0); nom(d, (41, -6), '`source froide`', 0, 0)
d.save('T6_11_enon_img1', F)

# volume de contrôle d'un élément en écoulement permanent
d = Dessin()
bloc(d, 20, 0, 54, 22, 'élément')
for y0, y1 in ((8, 14),):
    ligne(d, (2, y0), (20, y0)); ligne(d, (2, y1), (20, y1)); ligne(d, (54, y0), (72, y0)); ligne(d, (54, y1), (72, y1))
ligne(d, (8, 6), (8, 16), True); ligne(d, (66, 6), (66, 16), True)
fx(d, (10, 11), (18, 11)); fx(d, (56, 11), (64, 11))
nom(d, (8, 6), 'A', 0, -3.2); nom(d, (66, 6), 'B', 0, -3.2)
nom(d, (8, 16), 'p_A, h_A', 0, 3.2); nom(d, (66, 16), 'p_B, h_B', 0, 3.2)
grosse(d, (30, 33), (30, 22.6)); nom(d, (30, 30), 'q', 3.4, 0, 'start')
grosse(d, (44, 33), (44, 22.6)); nom(d, (44, 30), 'w_u', 3.4, 0, 'start')
d.save('T6_11_enon_img2', F)

# ------------------------------------------------- T6.17 : ammoniac, diagramme (ln p, h)
# t (°C), p (bar), h_l, h_v (kJ/kg), s_l, s_v (kJ/K/kg) ; h_l = 200 et s_l = 1 à 0 °C.
R717 = [(-50, .4084, -24.7, 1391.2, .0945, 6.4396), (-40, .7171, 19.2, 1407.8, .2867, 6.2425),
        (-30, 1.1945, 63.6, 1423.3, .4730, 6.0651), (-20, 1.9019, 108.6, 1437.7, .6538, 5.9041),
        (-10, 2.9077, 154.0, 1450.7, .8293, 5.7569), (0, 4.2941, 200.0, 1462.2, 1.0000, 5.6210),
        (10, 6.1505, 246.6, 1472.1, 1.1664, 5.4946), (20, 8.5748, 293.8, 1480.0, 1.3289, 5.3759),
        (30, 11.672, 341.8, 1486.2, 1.4881, 5.2631), (40, 15.554, 390.6, 1490.4, 1.6446, 5.1551),
        (50, 20.340, 440.6, 1492.3, 1.7989, 5.0497), (60, 26.156, 492.0, 1491.3, 1.9523, 4.9456),
        (70, 33.135, 545.3, 1486.9, 2.1054, 4.8404), (80, 41.420, 601.1, 1478.3, 2.2596, 4.7322)]
tN = [r[0] for r in R717]


def serN(i):
    return PchipInterpolator(tN, [r[i] for r in R717])


HLN, HVN, SLN, SVN = serN(2), serN(3), serN(4), serN(5)
lnPN = PchipInterpolator(tN, [math.log10(r[1]) for r in R717])
TsatN = PchipInterpolator([math.log10(r[1]) for r in R717], tN)
CPN = PchipInterpolator([-.4, 0, .46, .93, 1.18, 1.48, 1.62], [2.25, 2.3, 2.45, 2.63, 2.9, 3.5, 3.9])


def satN(p):
    t = float(TsatN(math.log10(p)))
    return t, float(HVN(t)), float(SVN(t)), float(CPN(math.log10(p)))


NW, NH = 130.0, 80.0


def XN(h):
    return NW * h / 1900


def YN(P):
    return NH * (math.log10(P) - math.log10(.5)) / (math.log10(40) - math.log10(.5))


PN = [.5 * (40 / .5) ** (i / 120) for i in range(121)]


def diagramme_nh3(d):
    fx(d, (0, 0), (NW + 6, 0)); fx(d, (0, 0), (0, NH + 7))
    nom(d, (NW + 6, 0), 'h', 1.0, -3.6); nom(d, (0, NH + 7), 'p (`bar`)', 1.6, 0, 'start')
    nom(d, (NW / 2, 0), '`enthalpie massique en kJ/kg`', 0, -8.4)
    for h in range(0, 1901, 100):
        ligne(d, (XN(h), 0), (XN(h), -1.2 if h % 200 == 0 else -.7))
        if h % 200 == 0:
            nom(d, (XN(h), 0), '`%d`' % h, 0, -3.8)
            if h:
                trait(d, [(XN(h), 0), (XN(h), NH)], '#C9C9C9', .08)
    for P in (.5, 1, 2, 3, 4, 6, 8, 10, 20, 30, 40):
        ligne(d, (0, YN(P)), (-1.1, YN(P))); nom(d, (0, YN(P)), '`%s`' % virgule(P), -1.8, 0, 'end')
        trait(d, [(0, YN(P)), (NW, YN(P))], '#C9C9C9', .08)
    ts_ = [-50 + 130 * i / 130 for i in range(131)]
    for t in ts_:
        pass
    g = [(XN(HLN(t)), YN(10 ** float(lnPN(t)))) for t in ts_ if 10 ** float(lnPN(t)) >= .5]
    dr = [(XN(HVN(t)), YN(10 ** float(lnPN(t)))) for t in ts_ if 10 ** float(lnPN(t)) >= .5]
    trait(d, g, '#000', .3); trait(d, dr, '#000', .3)
    for k_ in range(1, 10):
        x = k_ / 10
        pts = [(XN(HLN(t) + x * (HVN(t) - HLN(t))), YN(10 ** float(lnPN(t)))) for t in ts_ if 10 ** float(lnPN(t)) >= .5]
        fin(d, pts, '#8A8A8A', .1, True)
        etiquette(d, pts[6], virgule(x), '#555555')
    for t in (-20, 40):
        P = 10 ** float(lnPN(t))
        etiquette(d, (XN(HLN(t)) + 6.0, YN(P)), '%d °C' % t, kc.ORANGE, 9)
    etiquettes_t = []
    # isothermes de la vapeur sèche
    for t in (0, 20, 40, 60, 80, 100, 120):
        pmax = min(40, 10 ** float(lnPN(t))) if t <= 80 else 40
        pts = []
        for i in range(81):
            P = .5 * (pmax / .5) ** (i / 80)
            ts0, hv, sv, c = satN(P)
            if t >= ts0 - 1e-6:
                pts.append((XN(hv + c * (t - ts0)), YN(P)))
        trait(d, pts, kc.ORANGE, .14, True)
        P = .62 if t % 40 == 0 else .8
        ts0, hv, sv, c = satN(P)
        etiquettes_t.append(((XN(hv + c * (t - ts0)), YN(P)), '%d' % t))
    # isentropes de la vapeur sèche
    for s, Pet in ((5.25, 30), (5.5, 21), (5.75, 14.5), (6.0, 40), (6.25, 40)):
        pts = []
        for P in PN:
            ts0, hv, sv, c = satN(P)
            if s >= sv - .004:
                T = (ts0 + 273.15) * math.exp((s - sv) / c) - 273.15
                h = hv + c * (T - ts0)
                if h <= 1900:
                    pts.append((XN(h), YN(P)))
        fin(d, pts, kc.ACIER, .2)
        q = min(pts, key=lambda q_: abs(q_[1] - YN(Pet))) if Pet < 40 else pts[-1]
        etiquette(d, q, ('%.2f' % s).replace('.', ','), kc.ACIER, 6.4)
    for q, texte in etiquettes_t:
        etiquette(d, q, texte, kc.ORANGE, 4.6)
    nom(d, (XN(1885), YN(1.0)), '`t en °C`', 0, 0, couleur=kc.ORANGE)
    nom(d, (XN(1750), YN(46)), '`s en kJ/(K·kg)`', 0, 0, couleur=kc.ACIER)


d = Dessin(); diagramme_nh3(d); d.save('T6_17_enon_img1', F)

d = Dessin(); diagramme_nh3(d)
ts0, hv, sv, c = satN(8.6)
sA = float(SVN(-10))
TB = (ts0 + 273.15) * math.exp((sA - sv) / c) - 273.15
hB = hv + c * (TB - ts0)
A = (XN(float(HVN(-10))), YN(float(10 ** lnPN(-10))))
B = (XN(hB), YN(8.6))
C = (XN(float(HLN(20))), YN(8.6))
D = (XN(float(HLN(20))), A[1])
E = (XN(hv), YN(8.6))
montee = []
for i in range(31):
    P = float(10 ** lnPN(-10)) * (8.6 / float(10 ** lnPN(-10))) ** (i / 30)
    t0_, hv_, sv_, c_ = satN(P)
    T = (t0_ + 273.15) * math.exp((max(sA, sv_) - sv_) / c_) - 273.15
    montee.append((XN(hv_ + c_ * (T - t0_)), YN(P)))
trait(d, montee, kc.VIEUX_ROSE, .55)
trait(d, [B, C], kc.VIEUX_ROSE, .55); trait(d, [C, D], kc.VIEUX_ROSE, .55); trait(d, [D, A], kc.VIEUX_ROSE, .55)
for q, s, dx, dy in ((A, 'A', 2.4, -2.4), (B, 'B', 2.6, 2.0), (C, 'C', -2.2, 2.4), (D, 'D', -2.2, -2.6), (E, 'E', -1.6, 2.6)):
    marque(d, q, s, dx, dy)
d.save('T6_17_cor_img1', F)
print('T6.17 : p(-10)=%.2f TB=%.1f hB=%.0f hA=%.0f hC=%.0f x=%.3f'
      % (10 ** float(lnPN(-10)), TB, hB, float(HVN(-10)), float(HLN(20)),
         (float(HLN(20)) - float(HLN(-10))) / (float(HVN(-10)) - float(HLN(-10)))))


planche(F, os.path.join(os.environ.get('TEMP', ICI), 'planche_T6b.png'))
print('figures écrites')
print('t2=%.1f h2=%.1f h3=%.1f h4=%.1f x4=%.3f s4=%.3f' % (T2, H2, H3, H3, x4, S4))
print('t_sat(15)=%.1f p3\'=%.2f t3\'=%.1f x3\'=%.3f h_l=%.1f s4\'=%.3f' % (T60, P3p, T3p, x3p, float(HL12(T3p)), S4p))
