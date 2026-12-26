"""Schémas des exercices T4.18 et T4.20."""
import io, os, math

ICI = os.path.dirname(os.path.abspath(__file__))
# Les outils de tracé sont ceux des schémas du chapitre M9.
_source = io.open(os.path.join(ICI, '..', '..', 'mecanique', 'm9', 'figures_M9.py'), encoding='utf-8').read()
exec(_source.split('# M9.1 : ascenseur')[0])
F = os.path.join(ICI, 'figures')
from scipy.interpolate import PchipInterpolator   # noqa: E402

# Table de saturation de l'eau : T (°C), P (bar), h_l, h_v (kJ/kg), s_l, s_v (kJ/K/kg).
SAT = [(0.01, .00611, 0.0, 2500.9, 0.000, 9.156), (10, .012281, 42.0, 2519.2, .151, 8.900),
       (20, .023392, 83.9, 2537.4, .296, 8.666), (30, .042470, 125.7, 2555.6, .437, 8.452),
       (40, .073851, 167.5, 2573.5, .572, 8.256), (60, .19947, 251.2, 2608.8, .831, 7.908),
       (80, .47414, 335.0, 2643.0, 1.076, 7.611), (99.61, 1.0000, 417.5, 2674.9, 1.303, 7.359),
       (120, 1.9867, 503.8, 2705.9, 1.528, 7.129), (150, 4.7616, 632.2, 2745.9, 1.842, 6.837),
       (180, 10.028, 763.1, 2777.2, 2.139, 6.584), (200, 15.549, 852.3, 2792.0, 2.331, 6.430),
       (250, 39.762, 1085.8, 2801.0, 2.794, 6.072), (300, 85.879, 1345.0, 2749.6, 3.255, 5.706),
       (340, 146.01, 1594.5, 2621.9, 3.660, 5.336), (360, 186.66, 1761.7, 2481.6, 3.917, 5.054),
       (373.95, 220.64, 2084.3, 2084.3, 4.407, 4.407)]
TK = [r[0] + 273.15 for r in SAT]


def interp(i):
    return PchipInterpolator(TK, [r[i] for r in SAT])


lnP = PchipInterpolator(TK, [math.log10(r[1]) for r in SAT])
HL, HV, SL, SV = interp(2), interp(3), interp(4), interp(5)


def temperatures(n=240):
    a, b = TK[0], TK[-1]
    return [a + (b - a) * (1 - (1 - i / n) ** 2) for i in range(n + 1)]


def trait(d, pts, couleur='#000', ep=.2, tirets=False):
    """Polyligne en repère « mathématique » (mm, y vers le haut), d'un seul tenant."""
    c = [(x, -y) for x, y in pts]
    ch = 'M ' + ' L '.join('%.3f %.3f' % q for q in c)
    d.brut('<path d="%s" fill="none" stroke="%s" stroke-width="%s"%s/>'
           % (ch, couleur, ep, ' stroke-dasharray="1.2 0.8"' if tirets else ''), *c)


def cloche(d, pts):
    c = [(x, -y) for x, y in pts]
    d.brut(kc.poly(c, color='#000', width=.3), *c)


W, H = 82.0, 62.0


# ------------------------------------------------------------ diagramme (P, h)
def xh(h):
    return W * h / 3500


def yp(P):
    return H * (math.log10(P) + 2) / 5


def diagramme_ph(d):
    fx(d, (0, 0), (W + 6, 0)); fx(d, (0, 0), (0, H + 6))
    nom(d, (W + 6, 0), 'h', 1.0, -3.6); nom(d, (0, H + 6), 'P (`bar`)', -1.6, 0, 'end')
    nom(d, (W, 0), '`(kJ/kg)`', -2, -8.4)
    for h in range(0, 3501, 500):
        ligne(d, (xh(h), 0), (xh(h), -1.2)); nom(d, (xh(h), 0), '`%d`' % h, 0, -3.8)
    for h in range(100, 3500, 100):
        ligne(d, (xh(h), 0), (xh(h), -.6))
    for e, s in ((-2, '0,01'), (-1, '0,1'), (0, '1'), (1, '10'), (2, '100'), (3, '1 000')):
        ligne(d, (0, yp(10 ** e)), (-1.2, yp(10 ** e))); nom(d, (0, yp(10 ** e)), '`%s`' % s, -2.0, 0, 'end')
    T = temperatures()
    cloche(d, [(xh(HL(t)), yp(10 ** lnP(t))) for t in T] + [(xh(HV(t)), yp(10 ** lnP(t))) for t in reversed(T)])
    # isothermes : liquide (verticale), palier, vapeur
    for t, basse in ((300, ((2551, .01),)), (400, ((2730.5, .01), (2729.5, 1))),
                     (500, ((2929.5, .01), (2928.7, 1), (2912, 5), (2890, 10))),
                     (600, ((3129.5, .01), (3129, 1), (3108, 10), (3002, 50))),
                     (350, ((2644.5, .01),)), (450, ((2832, .01), (2826, 1), (2806, 5)))):
        P, hl, hv = 10 ** lnP(t), float(HL(t)), float(HV(t))
        vap = list(basse) + [(hv, P)]
        pts = [(xh(hl), yp(1000)), (xh(hl), yp(P)), (xh(hv), yp(P))]
        lp = [math.log10(p) for _, p in vap]
        f = PchipInterpolator(lp, [h for h, _ in vap])
        pts += [(xh(f(lp[-1] + (lp[0] - lp[-1]) * i / 30)), yp(10 ** (lp[-1] + (lp[0] - lp[-1]) * i / 30)))
                for i in range(1, 31)]
        trait(d, pts, kc.ORANGE, .2, True)
        if t in (350, 450):                      # isothermes du cycle de T5.19 : nom sur le palier
            nom(d, (xh(1500), yp(P)), '`%d K`' % t, 0, 2.0, couleur=kc.ORANGE)
        else:
            nom(d, (xh(hl), yp(1000)), '`%d K`' % t, -.8 if t == 300 else 0, 2.6 if t in (300, 500) else 6.2,
                'start' if t == 300 else 'middle', couleur=kc.ORANGE)


# ------------------------------------------------------------ diagramme (T, s)
def xs(s):
    return W * s / 10


def yt(T):
    return H * (T - 270) / 530


ISOBARES = [('0,1 bar', 318.96, ((318.96, 8.149), (373.15, 8.449), (473.15, 8.905), (573.15, 9.283), (673.15, 9.609))),
            ('1 bar', 372.76, ((372.76, 7.359), (423.15, 7.615), (473.15, 7.836), (523.15, 8.035),
                               (573.15, 8.217), (673.15, 8.545), (773.15, 8.836))),
            ('10 bar', 453.03, ((453.03, 6.585), (473.15, 6.696), (523.15, 6.927), (573.15, 7.125),
                                (673.15, 7.467), (773.15, 7.764))),
            ('100 bar', 584.15, ((584.15, 5.616), (623.15, 5.945), (673.15, 6.214), (773.15, 6.599)))]


def diagramme_ts(d):
    fx(d, (0, 0), (W + 6, 0)); fx(d, (0, 0), (0, H + 6))
    nom(d, (W + 6, 0), 's', 1.0, -3.6); nom(d, (0, H + 6), 'T (`K`)', 1.6, 0, 'start')
    nom(d, (W, 0), '`(kJ/(K·kg))`', -2, -8.4)
    for s in range(0, 11):
        ligne(d, (xs(s), 0), (xs(s), -1.2 if s % 2 == 0 else -.8))
        nom(d, (xs(s), 0), '`%d`' % s, 0, -3.8)
    for t in range(300, 801, 100):
        ligne(d, (0, yt(t)), (-1.2, yt(t))); nom(d, (0, yt(t)), '`%d`' % t, -2.0, 0, 'end')
    for t in range(350, 800, 100):
        ligne(d, (0, yt(t)), (-.6, yt(t)))
    T = temperatures()
    cloche(d, [(xs(SL(t)), yt(t)) for t in T] + [(xs(SV(t)), yt(t)) for t in reversed(T)])
    for etiq, tsat, pts in ISOBARES:
        f = PchipInterpolator([p[0] for p in pts], [p[1] for p in pts])
        tmax = pts[-1][0]
        sl, sv = float(SL(tsat)), float(SV(tsat))
        seg = [(xs(sl), yt(tsat)), (xs(sv), yt(tsat))]
        seg += [(xs(f(tsat + (tmax - tsat) * i / 30)), yt(tsat + (tmax - tsat) * i / 30)) for i in range(1, 31)]
        trait(d, seg, kc.ORANGE, .2, True)
        nom(d, (xs(4.4), yt(tsat)), '`%s`' % etiq, 0, 1.8, couleur=kc.ORANGE)


def etat(d, p, s, dx, dy):
    disque(d, p, 1.3); nom(d, p, s, dx, dy)


def rappel(d, p, vx, vy):
    """Pointillés de rappel du point p vers les deux axes, avec les valeurs lues."""
    ligne(d, p, (p[0], 0), True); ligne(d, p, (0, p[1]), True)


for rempli, nom_fichier in ((False, 'enon'), (True, 'cor')):
    d = Dessin()
    diagramme_ph(d)
    if rempli:
        I, Fp = (xh(417.5), yp(1)), (xh(2929), yp(1))
        trait(d, [I, Fp], kc.PRUNE, .5)
        ligne(d, I, (I[0], 0), True); ligne(d, Fp, (Fp[0], 0), True)
        etat(d, I, 'I', -2.6, 2.4); etat(d, Fp, 'F', 3.0, 2.4)
    d.save('T4_20_%s_img1' % nom_fichier, F)
    d = Dessin()
    diagramme_ts(d)
    if rempli:
        I, Fp = (xs(1.303), yt(372.76)), (xs(7.943), yt(500))
        f = PchipInterpolator([372.76, 423.15, 473.15, 523.15], [7.359, 7.615, 7.836, 8.035])
        trait(d, [I, (xs(7.359), yt(372.76))] + [(xs(f(372.76 + 127.24 * i / 20)), yt(372.76 + 127.24 * i / 20))
                                                for i in range(1, 21)], kc.PRUNE, .5)
        ligne(d, I, (I[0], 0), True); ligne(d, Fp, (Fp[0], 0), True); ligne(d, Fp, (0, Fp[1]), True)
        etat(d, I, 'I', -2.6, 2.4); etat(d, Fp, 'F', 3.0, 1.4)
    d.save('T4_20_%s_img2' % nom_fichier, F)


# ------------------------------------------------- T4.18 : chemins dans le diagramme (P, v)
d = Dessin()
fx(d, (0, 0), (84, 0)); fx(d, (0, 0), (0, 56))
nom(d, (84, 0), 'V', 0, -3.6); nom(d, (0, 56), 'P', -2.4, -1.0, 'end')
cl = [(10, 6), (13, 20), (17, 35), (23, 44), (29, 46), (35, 40), (40, 29), (46, 23.7), (52, 20.9),
      (60, 18.1), (68, 16), (78, 13.9)]
f = PchipInterpolator([p[0] for p in cl], [p[1] for p in cl])
cloche(d, [(10 + 68 * i / 120, float(f(10 + 68 * i / 120))) for i in range(121)])
P1 = 16.0
xB, xBp, xN = 12.0, 68.0, 52.0
P2 = 25.0
ligne(d, (0, P1), (xB, P1), True); ligne(d, (xN, 0), (xN, P2), True); ligne(d, (xBp, 0), (xBp, P1), True)
ligne(d, (0, P2), (xN, P2), True)
trait(d, [(xB, P1), (xBp, P1)], kc.PRUNE, .35)
trait(d, [(xBp, P1), (xN, P2)], kc.PRUNE, .35)
d.brut(kc.arrow((xN + 2, -P1), (xN + 9, -P1), color=kc.PRUNE, width=.35), (xN + 2, -P1), (xN + 9, -P1))
m = ((xBp + xN) / 2, (P1 + P2) / 2)
d.brut(kc.arrow((xBp, -P1), (m[0], -m[1]), color=kc.PRUNE, width=.35), (xBp, -P1), (m[0], -m[1]))
for p, s, dx, dy in (((xN, P1), 'N', -2.6, -3.2), ((xBp, P1), "B'", 3.0, 1.6),
                     ((xN, P2), 'E', 2.8, 1.6)):
    etat(d, p, s, dx, dy)
nom(d, (0, P1), 'P_s(T_1)', -1.6, 0, 'end'); nom(d, (0, P2), 'P_2', -1.6, 1.0, 'end')
nom(d, (xN, 0), 'V_o', 0, -3.6); nom(d, (xBp, 0), "V'", 0, -3.6)
d.save('T4_18_cor_img1', F)

planche(F, os.path.join(os.environ.get('TEMP', ICI), 'planche_T4b.png'))
print('figures écrites')
