"""Figures du lot 30-6 (30 décembre 2026) : les neuf derniers exercices.

    py -X utf8 contenu/figures_22.py [lot ...]
"""
import io, os, sys

RACINE = os.path.dirname(os.path.abspath(__file__))
_src = io.open(os.path.join(RACINE, 'figures_19.py'), encoding='utf-8').read()
exec(_src[:_src.index('# =============================================================== EM7.6')])


def ligne(d, pts, couleur, largeur=.5, tirets=False):
    for a, b in zip(pts, pts[1:]):
        segment(d, a, b, couleur=couleur, largeur=largeur, tirets=tirets)


@lot
def t8_15():
    L = 2.5
    d, g = graphe(2.9, 120.0, 'x `(cm)`', 'T − T_{.0} `(K)`', x0=0.0, larg=78.0, haut=44.0)
    d.courbe(g, lambda x: 100 * 4 * x * (L - x) / L ** 2, 0, L, ROUGE, 300)
    d.rappel(g, (0, 100), (L / 2, 100))
    d.rappel(g, (L / 2, 0), (L / 2, 100))
    d.repere(g, x=L / 2, nom='1,25')
    d.repere(g, x=L, nom='2,5')
    d.repere(g, y=100, nom='100')
    sortie(d, 'thermodynamique/t8', 'T8_15_cor_gr1')


@lot
def t6_10():
    # diagramme de Clapeyron, allure
    d = Dessin()
    fleche_noire(d, (0, 0), (92, 0))
    nom(d, (92, 0), 'v', dx=2.0, ancre='start')
    fleche_noire(d, (0, 0), (0, 58))
    nom(d, (0, 58), 'p', dy=2.8)
    g = [(10 + 22 * t, 4 + 49 * math.sin(t * math.pi / 2)) for t in [i / 30 for i in range(31)]]
    dr = [(32 + 52 * t, 4 + 49 * math.cos(t * math.pi / 2) ** 2.2) for t in [i / 30 for i in range(31)]]
    ligne(d, g + dr[1:], '#000000', .3)

    def xg(y):                      # courbe d'ébullition à l'ordonnée y
        return 10 + 22 * (2 / math.pi) * math.asin((y - 4) / 49)

    def xr(y):
        return 32 + 52 * (2 / math.pi) * math.acos(((y - 4) / 49) ** (1 / 2.2))

    yh, yb = 40.0, 9.0
    p0, p1, p1b, p2 = (xg(yb), yb), (xg(yb) - .5, yh), (xg(yh), yh), (xr(yh), yh)
    s2 = p2[0]
    k = (xr(yb) - 9 - s2)
    det = [(s2 + k * t, yh * (yb / yh) ** t) for t in [i / 30 for i in range(31)]]
    p3 = det[-1]
    ligne(d, [p0, p1, p1b, p2], kc.PRUNE, .7)
    ligne(d, det, kc.PRUNE, .7)
    ligne(d, [p3, p0], kc.PRUNE, .7)
    pointe_sur(d, ((p1b[0] + p2[0]) / 2, yh), (1, 0))
    pointe_sur(d, ((p3[0] + p0[0]) / 2, yb), (-1, 0))
    for p, n_, dx, dy in ((p0, '0', -2.4, -2.4), (p1, '1', -2.6, 2.0), (p1b, '1′', -2.0, 3.4),
                          (p2, '2', 2.4, 2.6), (p3, '3', 1.6, -3.0)):
        disque(d, p, .6)
        nom(d, p, n_, dx=dx, dy=dy)
    for y, n_ in ((yh, 'p_1'), (yb, 'p_0')):
        segment(d, (0, y), ((p1 if y == yh else p0)[0] - 1.5, y), tirets=True)
        nom(d, (0, y), n_, dx=-3.4)
    sortie(d, 'thermodynamique/t6', 'T6_10_cor_fig1')

    # diagramme (s, T), courbe de saturation tabulée
    liq = [(0, 0), (.44, 30), (1.31, 100), (1.84, 150), (2.33, 200), (2.79, 250), (3.25, 300), (3.78, 350), (4.41, 374)]
    vap = [(4.41, 374), (5.21, 350), (5.70, 300), (6.07, 250), (6.43, 200), (6.84, 150), (7.35, 100), (8.45, 30), (9.16, 0)]
    d, g = graphe(10.0, 440.0, 's `(kJ/(K·kg))`', 'T `(°C)`', x0=0.0, larg=82.0, haut=52.0)
    ts = [p[1] for p in liq] + [p[1] for p in vap[1:]]
    ss = [p[0] for p in liq] + [p[0] for p in vap[1:]]
    pts = []
    for i in range(len(ts) - 1):
        q = [(ss[max(0, min(len(ss) - 1, i + k))], ts[max(0, min(len(ts) - 1, i + k))]) for k in (-1, 0, 1, 2)]
        for j in range(10):
            u = j / 10
            pts.append(tuple(.5 * (2 * q[1][c] + (q[2][c] - q[0][c]) * u
                                   + (2 * q[0][c] - 5 * q[1][c] + 4 * q[2][c] - q[3][c]) * u ** 2
                                   + (3 * q[1][c] - q[0][c] - 3 * q[2][c] + q[3][c]) * u ** 3) for c in (0, 1)))
    pts.append((ss[-1], ts[-1]))
    P = [g.P(*v) for v in pts]
    d.brut(kc.poly(P, color=COURBES[VIOLET], width=.3), *P)
    cyc = [(.44, 30), (1.31, 100), (1.84, 150), (2.33, 200), (2.79, 250), (3.25, 300), (5.70, 300)]
    for a, b in zip(cyc, cyc[1:]):
        d.courbe(g, lambda x, a=a, b=b: a[1] + (b[1] - a[1]) * (x - a[0]) / (b[0] - a[0]), a[0], b[0], ROUGE, 8)
    d.brut(kc.line(g.P(5.70, 30), g.P(5.70, 300), color=COURBES[ROUGE], width=.35), g.P(5.70, 30), g.P(5.70, 300))
    d.courbe(g, lambda x: 30, .44, 5.70, ROUGE, 8)
    for x, y, n_, dx, dy in ((.44, 30, '0', .25, 16), (3.25, 300, '1′', -.45, 14), (5.70, 300, '2', .35, 14),
                             (5.70, 30, '3', .2, 16)):
        nommer(d, g, x + dx, y + dy, n_, '#000000')
    for y, n_ in ((30, '30'), (300, '300')):
        d.repere(g, y=y, nom=n_)
    for x in (2, 4, 6, 8):
        d.repere(g, x=x, nom=str(x))
    sortie(d, 'thermodynamique/t6', 'T6_10_cor_gr1')


@lot
def t6_11():
    d = Dessin()                                  # turboréacteur en coupe schématique
    for a, b in (((0, 14), (22, 10)), ((22, 10), (58, 10)), ((58, 10), (80, 14)), ((80, 14), (104, 7))):
        segment(d, a, b, couleur=kc.PRUNE, largeur=.6)
        segment(d, (a[0], -a[1]), (b[0], -b[1]), couleur=kc.PRUNE, largeur=.6)
    fleche_noire(d, (-12, 0), (118, 0))
    for x in (8, 14, 20):
        segment(d, (x, -8), (x, 8), couleur=kc.ACIER, largeur=1.0)
    for x in (66, 72):
        segment(d, (x, -9), (x, 9), couleur=kc.ORANGE, largeur=1.0)
    for x in (35, 45):
        nom(d, (x + 1, 4.5), '`*`', couleur=kc.ORANGE)
    nom(d, (14, -16), '`compresseur`')
    nom(d, (41, -16), '`combustion`')
    nom(d, (69, -18), '`turbine`')
    nom(d, (92, -16), '`tuyère`')
    for x, n_ in ((2, '1'), (27, '2'), (59, '3'), (79, '4'), (106, '5')):
        segment(d, (x, -6), (x, 6), tirets=True)
        nom(d, (x, 17.5), n_)
    sortie(d, 'thermodynamique/t6', 'T6_11_enon_img1')

    cp, r = 1000.0, 1000 * .4 / 1.4
    lp = math.log
    s = lambda T, p: (cp * lp(T / 288) - r * lp(p)) / 1000
    d, g = graphe(2.25, 2150.0, 's − s_1 `(kJ/(K·kg))`', 'T `(K)`', x0=0.0, larg=82.0, haut=58.0)

    def iso(p, Ta, Tb, teinte):
        d.courbe(g, lambda x: 288 * math.exp((x * 1000 + r * lp(p)) / cp), s(Ta, p), s(Tb, p), teinte, 80)

    def vert(x, y1, y2, teinte, larg=.35):
        d.brut(kc.line(g.P(x, y1), g.P(x, y2), color=COURBES[teinte], width=larg), g.P(x, y1), g.P(x, y2))

    s3, s5 = s(1250, 6.15), s(1930, 3.386)
    iso(6.15, 484, 1250, ROUGE)
    iso(1.0, 288, 744, ROUGE)
    iso(1.0, 744, 1362, VIOLET)
    iso(3.386, 1054, 1930, VIOLET)
    vert(0.0, 288, 484, ROUGE)
    vert(s3, 744, 1250, ROUGE)
    vert(s5, 1362, 1930, VIOLET)
    for x, y, n_, dx, dy in ((0, 288, '1', .07, -90), (0, 484, '2', .07, -40), (s3, 1250, '3', -.07, 90),
                             (s3, 1054, '4', .09, -40), (s3, 744, '5', .03, -130), (s5, 1930, '5′', 0, 130),
                             (s5, 1362, '6', .09, -40)):
        nommer(d, g, x + dx, y + dy, n_, '#000000')
    for y in (500, 1000, 1500, 2000):
        d.repere(g, y=y, nom=str(y))
    for x, n_ in ((.5, '0,5'), (1, '1'), (1.5, '1,5'), (2, '2')):
        d.repere(g, x=x, nom=n_)
    sortie(d, 'thermodynamique/t6', 'T6_11_cor_gr1')


@lot
def t2_21():
    th = math.radians(34.3)
    for nom_, forces in (('T2_21_enon_img1', False), ('T2_21_cor_fig1', True)):
        d = Dessin()
        A = (78.0, 24.0)
        L = 72.0
        u = (-math.cos(th), -math.sin(th))
        B = (A[0] + L * u[0], A[1] + L * u[1])
        E = (A[0] + 24 / math.sin(th) * u[0], 0.0)
        plein(d, [(0, -30), (84, -30), (84, 0), (0, 0)], '#DCE8F2')
        segment(d, (0, 0), (84, 0), couleur=kc.ACIER, largeur=.35)
        segment(d, (84, -30), (84, 32), couleur='#000', largeur=.6)
        segment(d, (0, -30), (84, -30), couleur='#000', largeur=.4)
        segment(d, A, (84, 24), couleur='#000', largeur=.4)
        segment(d, B, A, couleur=kc.PRUNE, largeur=1.2)
        segment(d, (A[0] - 24, A[1]), A, tirets=True)
        arc(d, A, 12.0, math.pi, math.pi + th, 'θ', ecart=3.2)
        disque(d, A, .9)
        nom(d, A, 'A', dx=2.0, dy=3.4)
        if not forces:
            fleche_noire(d, (90, 0), (90, 24))
            fleche_noire(d, (90, 24), (90, 0))
            segment(d, (80, 24), (92, 24), tirets=True)
            nom(d, (90, 12), 'h', dx=3.4)
        else:
            G = (A[0] + L / 2 * u[0], A[1] + L / 2 * u[1])
            C = ((B[0] + E[0]) / 2, (B[1] + E[1]) / 2)
            vect(d, G, (G[0], G[1] - 20), kc.VIEUX_ROSE)
            vect(d, C, (C[0], C[1] + 12.6), kc.VIEUX_ROSE)
            vect(d, A, (A[0], A[1] + 7.4), kc.VIEUX_ROSE)
            disque(d, G, .8)
            disque(d, C, .8)
            nom_vecteur(d, (G[0], G[1] - 20), 'P', dx=4.0, couleur=kc.VIEUX_ROSE)
            nom_vecteur(d, (C[0], C[1] + 12.6), 'Π', dx=-4.5, couleur=kc.VIEUX_ROSE)
            nom_vecteur(d, (A[0], A[1] + 7.4), 'R', dx=-3.6, couleur=kc.VIEUX_ROSE)
            nom(d, G, 'G', dx=3.0, dy=2.4)
            nom(d, C, 'C', dx=3.0, dy=-3.0)
        sortie(d, 'thermodynamique/t2', nom_)

    k = math.sqrt(.35)
    d, g = graphe(1.1, 108.0, 'h/L', 'θ_{.e} `(°)`', x0=0.0, larg=78.0, haut=46.0)
    d.courbe(g, lambda v: math.degrees(math.asin(min(1, v / k))), 0, k, ROUGE, 400)
    d.courbe(g, lambda v: 90, k, 1.0, ROUGE, 10)
    d.rappel(g, (0, 90), (k, 90))
    d.rappel(g, (k, 0), (k, 90))
    d.repere(g, x=k, nom='0,59')
    d.repere(g, x=1, nom='1')
    d.repere(g, y=90, nom='90')
    sortie(d, 'thermodynamique/t2', 'T2_21_cor_gr1')


@lot
def em3_14():
    b, Q, A, eps = 1.1447e-3, 1.11265e-9, .07, 8.854e-12
    es = lambda n: 4 * math.pi * A * b * b * n ** (1 / 3) * 1e6
    el = lambda n: Q * Q * n ** (-2 / 3) / (8 * math.pi * eps * b) * 1e6
    d, g = graphe(22.0, 6.8, 'N', '`énergie (µJ)`', x0=0.0, larg=80.0, haut=50.0)
    d.courbe(g, lambda n: es(n) + el(n), 1, 20, ROUGE, 400)
    d.courbe(g, es, 1, 20, VIOLET, 300)
    d.courbe(g, el, 1, 20, VIOLET, 300)
    nommer(d, g, 9.0, es(9) + el(9) + .55, '`totale`', COURBES[ROUGE])
    nommer(d, g, 14.5, es(14.5) - .4, '`superficielle`', COURBES[VIOLET])
    nommer(d, g, 10.0, el(10) - .55, '`électrostatique`', COURBES[VIOLET])
    d.rappel(g, (8.4, 0), (8.4, es(8.4) + el(8.4)))
    d.repere(g, x=1, nom='1')
    d.repere(g, x=8.4, nom='8,4')
    d.repere(g, x=20, nom='20')
    for y in (2, 4, 6):
        d.repere(g, y=y, nom=str(y))
    sortie(d, 'electromagnetisme/em3', 'EM3_14_cor_gr1')


def lentille_c(d, x, h, nom_):
    d.brut(kc.line(pt(x, -h), pt(x, h), color='#000', width=.4), pt(x, -h), pt(x, h))
    pointe_sur(d, (x, h), (0, 1), '#000')
    pointe_sur(d, (x, -h), (0, -1), '#000')
    nom(d, (x, -h), nom_, dy=-4.0)


def rayon(d, *p):
    for a, b in zip(p, p[1:]):
        segment(d, a, b, couleur=kc.ORANGE, largeur=.3)
    a, b = p[0], p[1]
    v = (b[0] - a[0], b[1] - a[1])
    n = math.hypot(*v)
    pointe_sur(d, (a[0] + .55 * v[0], a[1] + .55 * v[1]), (v[0] / n, v[1] / n), kc.ORANGE)


@lot
def o5_11():
    d = Dessin()
    S, H = (0.0, 14.0), (16.0, 14.0)
    disque(d, S, .7)
    nom(d, S, 'S', dy=3.4)
    segment(d, (12, 18), (20, 10), couleur='#000', largeur=.6)          # lame
    nom(d, (16, 19), '`lame`', dy=3.0)
    rayon(d, S, H)
    rayon(d, H, (30, 14))
    rayon(d, H, (16, -14), (30, -14))
    for y, n_, c, s_ in ((14, 'C_1', 1, 'S_1'), (-14, 'C_2', -1, 'S_2')):
        segment(d, (30, y), (38, y), couleur=kc.ORANGE, largeur=.3)
        for a, b in (((38, y - 3), (68, y - 3)), ((68, y - 3), (68, y + 3)), ((68, y + 3), (38, y + 3)), ((38, y + 3), (38, y - 3))):
            segment(d, a, b, couleur=kc.ACIER, largeur=.5)
        nom(d, (53, y + 3 * c), n_, dy=3.0 * c)
        ligne(d, [(38, y), (68, y), (76, c * 6), (84, c * 6)], kc.ORANGE, .3)
        disque(d, (84, c * 6), .8)
        nom(d, (84, c * 6), s_, dy=3.4 * c)
    fleche_noire(d, (84, 0), (140, 0))
    segment(d, (130, -22), (130, 22), couleur='#000', largeur=.5)
    fleche_noire(d, (130, 22), (130, 28))
    nom(d, (130, 28), 'x', dx=3.0)
    disque(d, (130, 10), .7)
    nom(d, (130, 10), 'M', dx=3.4)
    fleche_noire(d, (92, 0), (92, 6))
    fleche_noire(d, (92, 0), (92, -6))
    for y in (6, -6):
        segment(d, (85.5, y), (94, y), tirets=True)
    nom(d, (92, 3), 'a', dx=2.8)
    fleche_noire(d, (107, -18), (84, -18))
    fleche_noire(d, (107, -18), (130, -18))
    nom(d, (107, -18), 'D', dy=-3.4)
    sortie(d, 'optique/o5', 'O5_11_enon_img1')

    d, g = graphe(1.8, 2.6, 'x/i', 'ℰ/ℰ_{.m}', x0=-1.6, larg=82.0, haut=42.0)
    d.courbe(g, lambda v: 1 + math.cos(2 * math.pi * v), -1.55, 1.55, ROUGE, 600)
    d.courbe(g, lambda v: 1 + math.cos(2 * math.pi * (v + .25)), -1.55, 1.55, VIOLET, 600)
    nommer(d, g, .72, 2.3, '`air`', COURBES[ROUGE])
    nommer(d, g, -.95, 2.3, '`mélange`', COURBES[VIOLET])
    for x, n_ in ((-1, '−1'), (-.25, '−0,25'), (1, '1')):
        d.repere(g, x=x, nom=n_)
    d.repere(g, y=2, nom='2')
    sortie(d, 'optique/o5', 'O5_11_cor_gr1')


@lot
def o4_12():
    d = Dessin()
    x2, x1, f1, f2, x0 = 0.0, 20.0, 30.0, 40.0, -28.0
    K = 1.8                                   # agrandissement vertical
    B, B1, Bp = (x0, 6.0 * K), (-93.33, 20.0 * K), (60.8, -7.2 * K)
    fleche_noire(d, (-100, 0), (76, 0))
    lentille_c(d, x2, 24, 'L_2')
    lentille_c(d, x1, 24, 'L_1')
    segment(d, (Bp[0], -18), (Bp[0], 18), couleur=kc.PRUNE, largeur=1.0)
    nom(d, (Bp[0], 18), '`pellicule`', dy=3.6)
    # construction de B1 par L2
    segment(d, B, (x2, 6.0 * K), couleur=kc.ACIER, largeur=.3)
    segment(d, (x2, 6.0 * K), (f2, 0), couleur=kc.ACIER, largeur=.3)
    segment(d, B1, (x2, 6.0 * K), couleur=kc.ACIER, largeur=.2, tirets=True)
    segment(d, B, (x2, 0), couleur=kc.ACIER, largeur=.3)
    segment(d, B1, B, couleur=kc.ACIER, largeur=.2, tirets=True)
    # les deux rayons qui donnent B'
    ya, yb = 3.53 * K, -2.4 * K
    rayon(d, B, (x2, ya), (x1, 0), Bp)
    rayon(d, B, (x2, yb), (x1, Bp[1]), Bp)
    for y in (ya, yb):
        segment(d, B1, (x2, y), couleur=kc.ORANGE, largeur=.2, tirets=True)
    vect(d, (x0, 0), B)
    vect(d, (Bp[0], 0), Bp)
    vect(d, (B1[0], 0), B1, kc.ACIER)
    nom(d, (x0, 0), 'A', dy=-3.4)
    nom(d, B, 'B', dy=3.4)
    nom(d, (Bp[0], 0), 'A′', dx=3.4, dy=3.0)
    nom(d, Bp, 'B′', dx=3.6)
    nom(d, (B1[0], 0), 'A_1', dy=-3.4)
    nom(d, B1, 'B_1', dy=3.4)
    for x, n_, dy in ((x1 - f1, 'F_1', -3.6), (x1 + f1, 'F′_1', 3.6), (f2, 'F′_2', -3.6)):
        disque(d, (x, 0), .6)
        nom(d, (x, 0), n_, dy=dy)
    for x, n_ in ((x2, 'O_2'), (x1, 'O_1')):
        nom(d, (x, 0), n_, dx=3.4, dy=-3.6)
    sortie(d, 'optique/o4', 'O4_12_cor_fig1')


for nom_lot in (sys.argv[1:] or LOTS):
    LOTS[nom_lot]()
    print('lot', nom_lot, 'fait')
