"""Schémas des exercices T5.19 (cycle de Rankine) et T5.23 (cycle de Brayton)."""
import io, os, math

ICI = os.path.dirname(os.path.abspath(__file__))
# Diagrammes de l'eau et outils de tracé : ceux des schémas T4.18 et T4.20.
_t4 = io.open(os.path.join(ICI, '..', 't4', 'figures_T4b.py'), encoding='utf-8').read()
exec(_t4.split('def etat(')[0])


def etat(d, p, s, dx, dy):
    disque(d, p, 1.2); nom(d, p, s, dx, dy)


def ferme(d, pts, fond='#ECECEC', ep=.2):
    """Polygone rempli, en repère « mathématique »."""
    c = [(x, -y) for x, y in pts]
    d.brut('<polygon points="%s" fill="%s" stroke="#000" stroke-width="%s"/>'
           % (' '.join('%.3f,%.3f' % q for q in c), fond, ep), *c)


def bloc(d, x0, y0, x1, y1, texte=None):
    ferme(d, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)])
    if texte:
        nom(d, ((x0 + x1) / 2, (y0 + y1) / 2), '`%s`' % texte, 0, 0)


def conduite(d, pts, fleches=()):
    """Tuyauterie : trait épais, avec une pointe au milieu des tronçons désignés."""
    trait(d, pts, '#000', .5)
    for i in fleches:
        (x0, y0), (x1, y1) = pts[i], pts[i + 1]
        L = math.hypot(x1 - x0, y1 - y0)
        ux, uy = (x1 - x0) / L, (y1 - y0) / L
        mx, my = (x0 + x1) / 2 + 1.4 * ux, (y0 + y1) / 2 + 1.4 * uy
        ferme(d, [(mx, my), (mx - 2.8 * ux - 1.1 * uy, my - 2.8 * uy + 1.1 * ux),
                  (mx - 2.8 * ux + 1.1 * uy, my - 2.8 * uy - 1.1 * ux)], '#000', .01)


def grosse(d, p, q):
    """Flèche évidée d'un transfert d'énergie."""
    (x0, y0), (x1, y1) = p, q
    L = math.hypot(x1 - x0, y1 - y0)
    ux, uy, vx, vy = (x1 - x0) / L, (y1 - y0) / L, -(y1 - y0) / L, (x1 - x0) / L
    b = L - 2.6

    def pt_(s, t):
        return (x0 + s * ux + t * vx, y0 + s * uy + t * vy)

    ferme(d, [pt_(0, .8), pt_(b, .8), pt_(b, 1.9), pt_(L, 0), pt_(b, -1.9), pt_(b, -.8), pt_(0, -.8)], '#FFFFFF', .3)


def numero(d, p, s):
    cercle(d, p, 2.3); nom(d, p, s, 0, 0)


# ------------------------------------------------------------------ T5.19
# États : liquide saturant et vapeur saturante à 450 K, puis mélanges à 350 K.
H1, H2, H3, H4 = 749.0, 2774.0, 2272.0, 697.0
P1, P3 = 9.32, .416
S1, S2 = 2.109, 6.610


def isentropes(d):
    for k_, s in enumerate((0.9, 1.5, 2.1, 2.7, 3.3, 3.9, 4.5, 5.1, 5.7, 6.3, 6.9, 7.5, 8.1)):
        pts = []
        for t in temperatures(400):
            sl, sv = float(SL(t)), float(SV(t))
            if sl - 1e-9 <= s <= sv + 1e-9 and sv > sl:
                x = (s - sl) / (sv - sl)
                pts.append((xh(HL(t) + x * (HV(t) - HL(t))), yp(10 ** lnP(t))))
        if len(pts) > 2:
            trait(d, pts, kc.ACIER, .18, True)
            if k_ % 2 == 0:
                t = 319.0
                x = (s - float(SL(t))) / (float(SV(t)) - float(SL(t)))
                q = (xh(HL(t) + x * (HV(t) - HL(t))), yp(.11))
                if 0 <= x <= 1:
                    ferme(d, [(q[0] - 2.6, q[1] - 1.7), (q[0] + 2.6, q[1] - 1.7), (q[0] + 2.6, q[1] + 1.7),
                              (q[0] - 2.6, q[1] + 1.7)], '#FFFFFF', 0)
                    nom(d, q, '`%s`' % ('%.1f' % s).replace('.', ','), 0, 0, couleur=kc.ACIER)


def isentrope(s, Tbas, Thaut, n=60):
    pts = []
    for i in range(n + 1):
        t = Tbas + (Thaut - Tbas) * i / n
        x = (s - float(SL(t))) / (float(SV(t)) - float(SL(t)))
        pts.append((xh(HL(t) + x * (HV(t) - HL(t))), yp(10 ** lnP(t))))
    return pts


def ph(d, cycle_):
    W0 = W
    diagramme_ph(d)
    isentropes(d)
    nom(d, (xh(2300), yp(500)), 's` en kJ/(K·kg)`', 0, 0, 'start', couleur=kc.ACIER)
    if cycle_:
        p1, p2, p3, p4 = (xh(H1), yp(P1)), (xh(H2), yp(P1)), (xh(H3), yp(P3)), (xh(H4), yp(P3))
        trait(d, [p1, p2], kc.PRUNE, .55)
        trait(d, isentrope(S2, 350, 450)[::-1], kc.PRUNE, .55)
        trait(d, [p3, p4], kc.PRUNE, .55)
        trait(d, isentrope(S1, 350, 450), kc.PRUNE, .55)
        for p, s, dx, dy in ((p1, '1', -2.6, 2.4), (p2, '2', 3.0, 2.4), (p3, '3', 3.0, -2.6), (p4, '4', -2.8, -2.6)):
            etat(d, p, s, dx, dy)


def ts(d, cycle_):
    diagramme_ts(d)
    if cycle_:
        p1, p2 = (xs(S1), yt(450)), (xs(S2), yt(450))
        p3, p4 = (xs(S2), yt(350)), (xs(S1), yt(350))
        trait(d, [p1, p2, p3, p4, p1], kc.PRUNE, .55)
        for p, s, dx, dy in ((p1, '1', -2.6, 1.8), (p2, '2', 2.8, 1.8), (p3, '3', 2.8, -2.4), (p4, '4', -2.6, -2.4)):
            etat(d, p, s, dx, dy)


for cycle_, n_ in ((False, ('T5_19_enon_img1', 'T5_19_enon_img2')), (True, ('T5_19_cor_img2', 'T5_19_cor_img3'))):
    d = Dessin(); ph(d, cycle_); d.save(n_[0], F)
    d = Dessin(); ts(d, cycle_); d.save(n_[1], F)

# schéma-bloc de la machine à vapeur
d = Dessin()
bloc(d, 26, 36, 54, 46, 'évaporateur')
bloc(d, 26, 0, 54, 10, 'condenseur')
ferme(d, [(2, 28), (16, 34), (16, 12), (2, 18)])
nom(d, (9, 23), '`turbine`', 0, 0)
cercle(d, (72, 23), 6)
nom(d, (72, 23), '`pompe`', 8, 0, 'start')
ferme(d, [(72, 29), (68.6, 21.5), (75.4, 21.5)], '#000', .01)
conduite(d, [(72, 29), (72, 41), (54, 41)], (1,))
conduite(d, [(26, 41), (9, 41), (9, 31)], (0, 1))
conduite(d, [(9, 15), (9, 5), (26, 5)], (1,))
conduite(d, [(54, 5), (72, 5), (72, 17)], (0, 1))
numero(d, (66, 45), '1'); numero(d, (13, 45), '2'); numero(d, (13, 1), '3'); numero(d, (66, 1), '4')
grosse(d, (40, 55), (40, 46.6)); nom(d, (40, 52), 'q_c', 4.6, 0, 'start')
grosse(d, (40, -.6), (40, -9)); nom(d, (40, -5), '−q_f', 4.6, 0, 'start')
grosse(d, (2, 23), (-9, 23)); nom(d, (-5, 23), '`travail`', 0, 4.4)
d.save('T5_19_cor_img1', F)


# ------------------------------------------------------------------ T5.23
def turbomachines(d, xt):
    ferme(d, [(0, 20), (0, 44), (18, 39), (18, 25)])
    nom(d, (9, 32), '`compr.`', 0, 0)
    ferme(d, [(xt, 25), (xt, 39), (xt + 18, 44), (xt + 18, 20)])
    nom(d, (xt + 9, 32), '`turbine`', 0, 0)
    ferme(d, [(18, 31), (xt, 31), (xt, 33), (18, 33)], '#FFFFFF')
    ferme(d, [(xt + 18, 31), (xt + 24, 31), (xt + 24, 33), (xt + 18, 33)], '#FFFFFF')
    grosse(d, (xt + 24.5, 32), (xt + 33, 32)); nom(d, (xt + 28, 32), 'w_{al}', 1.0, 4.4)


d = Dessin()
turbomachines(d, 54)
bloc(d, 22, 52, 50, 64, 'échangeur')
bloc(d, 22, 0, 50, 12, 'échangeur')
conduite(d, [(12, 40.7), (12, 58), (22, 58)], (0,))
conduite(d, [(50, 58), (62, 58), (62, 41.2)], (0,))
conduite(d, [(68, 21.1), (68, 6), (50, 6)], (0,))
conduite(d, [(22, 6), (6, 6), (6, 21.7)], (0,))
grosse(d, (36, 72), (36, 61)); nom(d, (36, 69), 'q_{23}', 3.4, 0, 'start')
grosse(d, (36, -.4), (36, -10)); nom(d, (36, -6), '−q_{41}', 3.4, 0, 'start')
numero(d, (7.5, 51), '2'); numero(d, (66.5, 51), '3'); numero(d, (72.5, 13), '4'); numero(d, (12, 1.5), '1')
d.save('T5_23_enon_img1', F)

d = Dessin()
turbomachines(d, 66)
bloc(d, 52, 56, 76, 68, 'échangeur')
bloc(d, 6, -2, 26, 10, 'échangeur')
bloc(d, 42, -2, 60, 14)


def dents(y):
    pts = [(42, y)]
    for i in range(1, 12):
        pts.append((42 + 18 * i / 12, y + (1.8 if i % 2 else -1.8)))
    return pts + [(60, y)]


trait(d, dents(10), '#000', .4); trait(d, dents(2), '#000', .4)
conduite(d, [(12, 40.7), (12, 50), (30, 50), (30, 10), (42, 10)], (1, 3))
conduite(d, [(60, 10), (64, 10), (64, 20), (46, 20), (46, 62), (52, 62)], (2, 4))
conduite(d, [(76, 62), (80, 62), (80, 42.9)], (0,))
conduite(d, [(78, 21.7), (78, 2), (60, 2)], (0, 1))
conduite(d, [(42, 2), (26, 2)], ())
conduite(d, [(6, 2), (3, 2), (3, 20.85)], (1,))
grosse(d, (64, 76), (64, 65)); nom(d, (64, 73), 'q_{x3}', 3.4, 0, 'start')
grosse(d, (16, -2.6), (16, -12)); nom(d, (16, -9), '−q_{y1}', 3.4, 0, 'start')
nom(d, (51, -5.5), '`régénérateur`', 0, 0)
numero(d, (21, 54), '2'); numero(d, (84.5, 52), '3'); numero(d, (82.5, 12), '4'); numero(d, (-1.6, 9), '1')
numero(d, (50, 23.5), '`x`'); numero(d, (38, -2), '`y`')
d.save('T5_23_enon_img2', F)

planche(F, os.path.join(os.environ.get('TEMP', ICI), 'planche_T5b.png'))
print('figures écrites')
