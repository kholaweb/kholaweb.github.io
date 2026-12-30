"""Figures du lot 30-4 (30 décembre 2026) : O6.7 à O6.11.

    py -X utf8 contenu/figures_20.py [lot ...]
"""
import io, os, sys

RACINE = os.path.dirname(os.path.abspath(__file__))
_src = io.open(os.path.join(RACINE, 'figures_19.py'), encoding='utf-8').read()
exec(_src[:_src.index('# =============================================================== EM7.6')])


def lentille(d, x, h, nom_, noms_bas=True):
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
    m = (a[0] + .55 * v[0], a[1] + .55 * v[1])
    pointe_sur(d, m, (v[0] / n, v[1] / n), kc.ORANGE)


def sinc(v):
    return 1.0 if abs(v) < 1e-9 else math.sin(v) / v


# =============================================================== O6.7
@lot
def o6_7():
    d = Dessin()
    fleche_noire(d, (-4, 0), (98, 0))
    nom(d, (98, 0), 'z', dx=1.8, ancre='start')
    xS, x1, xm, xL, xE = 0.0, 18.0, 36.0, 54.0, 90.0
    for y in (-7.0, 7.0):
        rayon(d, (xS, 0), (x1, y))
        rayon(d, (x1, y), (xm, y))
    # trois ondes planes après la mire, concentrées en trois points
    for yE in (-10.0, 0.0, 10.0):
        pente = yE / (xE - xL)
        for y0 in (-7.0, 7.0):
            y1 = y0 + pente * (xL - xm)
            segment(d, (xm, y0), (xL, y1), couleur=kc.ORANGE, largeur=.2)
            segment(d, (xL, y1), (xE, yE), couleur=kc.ORANGE, largeur=.2)
        disque(d, (xE, yE), .7)
    for y in range(-11, 12, 3):
        segment(d, (xm, y), (xm, y + 1.6), couleur=kc.PRUNE, largeur=1.0)
    nom(d, (xm, -11), '`mire`', dy=-4.0)
    lentille(d, x1, 17, 'L_1')
    lentille(d, xL, 19, 'L')
    segment(d, (xE, -18), (xE, 18), couleur='#000', largeur=.5)
    nom(d, (xE, -18), '`écran`', dy=-4.0)
    disque(d, (xS, 0), .7)
    nom(d, (xS, 0), 'S', dy=-3.4)
    nom(d, (xE, 10), 'λ_0f′/p', dx=8.0)
    nom(d, (xE, -10), '−λ_0f′/p', dx=9.0)
    sortie(d, 'optique/o6', 'O6_7_cor_fig1')

    d, g = graphe(1.2, 1.3, 'x/p', 'ℰ/ℰ_{.max}', x0=-1.1, larg=80.0, haut=40.0)
    d.courbe(g, lambda x: (1 + math.cos(2 * math.pi * x)) ** 2 / 4, -1.05, 1.05, ROUGE, 600)
    d.courbe(g, lambda x: math.cos(2 * math.pi * x) ** 2 / 4, -1.05, 1.05, VIOLET, 600)
    nommer(d, g, .1, 1.08, '`sans cache`', COURBES[ROUGE])
    nommer(d, g, .34, .36, '`avec cache`', COURBES[VIOLET])
    for x, n_ in ((-1, '−1'), (-.5, '−0,5'), (.5, '0,5'), (1, '1')):
        d.repere(g, x=x, nom=n_)
    d.rappel(g, (-.2, .25), (0, .25))
    nommer(d, g, -.34, .33, '0,25', '#000000')
    d.rappel(g, (-.14, 1), (0, 1))
    nommer(d, g, -.22, 1.0, '1', '#000000')
    sortie(d, 'optique/o6', 'O6_7_cor_gr1')


# =============================================================== O6.8
@lot
def o6_8():
    N = 6

    def A(v):                       # v = u p
        return sinc(math.pi * N * v) + .5 * sinc(math.pi * N * (v - 1)) + .5 * sinc(math.pi * N * (v + 1))

    d, g = graphe(1.6, 1.2, 'up', 'ℰ/ℰ(0)', x0=-1.5, larg=82.0, haut=42.0)
    d.courbe(g, lambda v: (A(v) / A(0)) ** 2, -1.45, 1.45, ROUGE, 1400)
    for x, n_ in ((-1, '−1'), (1, '1')):
        d.repere(g, x=x, nom=n_)
    d.repere(g, y=1, nom='1')
    d.rappel(g, (1, .25), (0, .25))
    nommer(d, g, -.3, .27, '0,25', '#000000')
    sortie(d, 'optique/o6', 'O6_8_cor_gr1')


# =============================================================== O6.9
@lot
def o6_9():
    d, g = graphe(3.5, 1.3, 'ua', 'A/A(0) `et` ℰ/ℰ_0', y0=-.35, x0=-3.3, larg=82.0, haut=48.0)
    d.courbe(g, lambda v: sinc(math.pi * v), -3.2, 3.2, VIOLET, 700)
    d.courbe(g, lambda v: sinc(math.pi * v) ** 2, -3.2, 3.2, ROUGE, 700)
    nommer(d, g, .62, .72, '`amplitude`', COURBES[VIOLET])
    nommer(d, g, -1.95, .5, '`éclairement`', COURBES[ROUGE])
    for x, n_ in ((-3, '−3'), (-2, '−2'), (-1, '−1'), (1, '1'), (2, '2'), (3, '3')):
        d.repere(g, x=x, nom=n_)
    d.repere(g, y=1, nom='1')
    sortie(d, 'optique/o6', 'O6_9_cor_gr1')


@lot
def o6_9m():
    d = Dessin()
    fleche_noire(d, (-4, 0), (98, 0))
    nom(d, (98, 0), 'z', dx=1.8, ancre='start')
    x1, xT, xL, xE = 18.0, 36.0, 58.0, 90.0
    yM, h = 12.0, 5.0
    pente = yM / (xE - xL)
    for y in (h, -h):
        rayon(d, (0, 0), (x1, y))
        rayon(d, (x1, y), (xT, y))
        y1 = y + pente * (xL - xT)
        rayon(d, (xT, y), (xL, y1))
        rayon(d, (xL, y1), (xE, yM))
    for a, b in ((-19.0, -h), (h, 19.0)):
        segment(d, (xT, a), (xT, b), couleur=kc.PRUNE, largeur=.9)
    cote(d, (31, -h), (31, h), 'a', -2.8, 2.4)
    segment(d, (xL - 9, -9 * pente), (xE, yM), tirets=True)
    arc(d, (xL, 0), 5.5, 0, math.atan(pente), 'θ', ecart=2.4)
    lentille(d, x1, 20, 'L_1')
    lentille(d, xL, 24, 'L')
    segment(d, (xE, -18), (xE, 18), couleur='#000', largeur=.5)
    fleche_noire(d, (xE, 18), (xE, 27))
    nom(d, (xE, 27), 'x_M', dx=3.6)
    cote(d, (xL, -22), (xE, -22), 'f′', 0.0, -3.6)
    disque(d, (0, 0), .7)
    nom(d, (0, 0), 'S', dy=-3.4)
    disque(d, (xE, yM), .7)
    nom(d, (xE, yM), 'M', dx=3.4)
    sortie(d, 'optique/o6', 'O6_9_cor_fig1')


# =============================================================== O6.10 et O6.11
def cote(d, p, q, texte, dx=0.0, dy=0.0):
    """Cote à deux pointes entre p et q."""
    m = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
    for a in (p, q):
        d.brut(kc.arrow(pt(*m), pt(*a), color=kc.ORANGE, width=.25), pt(*p), pt(*q))
    nom(d, m, texte, dx=dx, dy=dy, couleur=kc.ORANGE)


def montage(d, trous, noms, code):
    """S, L1, plan des ouvertures, L2, écran ; rayons parallèles après les ouvertures."""
    fleche_noire(d, (-4, 0), (98, 0))
    nom(d, (98, 0), 'z', dx=1.8, ancre='start')
    x1, xT, xL, xE = 18.0, 34.0, 58.0, 90.0
    yM = 12.0
    pente = yM / (xE - xL)
    for y, n_ in zip(trous, noms):
        rayon(d, (0, 0), (x1, y))
        rayon(d, (x1, y), (xT, y))
        y1 = y + pente * (xL - xT)
        rayon(d, (xT, y), (xL, y1))
        rayon(d, (xL, y1), (xE, yM))
        nom(d, (xT, y), n_, dx=-3.0, dy=2.6)
    bords = sorted(trous)
    ys = [-19.0] + [v for y in bords for v in (y - 1.0, y + 1.0)] + [19.0]
    for a, b in zip(ys[::2], ys[1::2]):
        segment(d, (xT, a), (xT, b), couleur=kc.PRUNE, largeur=.9)
    segment(d, (xL - 9, -9 * pente), (xE, yM), tirets=True)
    arc(d, (xL, 0), 5.5, 0, math.atan(pente), 'θ', ecart=2.4)
    fleche_noire(d, (xE, 18), (xE, 27))
    nom(d, (xE, 27), 'x', dx=3.0)
    cote(d, (xL, -22), (xE, -22), 'f′', 0.0, -3.6)
    lentille(d, x1, 20, 'L_1')
    lentille(d, xL, 24, 'L_2')
    segment(d, (xE, -18), (xE, 18), couleur='#000', largeur=.5)
    disque(d, (0, 0), .7)
    nom(d, (0, 0), 'S', dy=-3.4)
    disque(d, (xE, yM), .7)
    nom(d, (xE, yM), 'M', dx=3.4)


@lot
def o6_10():
    d = Dessin()
    montage(d, (7.5, 0.0, -7.5), ('T_1', 'T_2', 'T_3'), 'o6_10')
    sortie(d, 'optique/o6', 'O6_10_cor_fig1')

    d = Dessin()                                  # voisinage des trous
    th = math.radians(28)
    u = (math.cos(th), math.sin(th))
    A = 16.0
    fleche_noire(d, (-22, 0), (48, 0))
    nom(d, (48, 0), 'z', dx=1.8, ancre='start')
    for a, b in ((-28.0, -A - 1.6), (-A + 1.6, -1.6), (1.6, A - 1.6), (A + 1.6, 28.0)):
        segment(d, (0, a), (0, b), couleur=kc.PRUNE, largeur=.9)
    pieds = []
    for y, n_ in ((A, 'T_1'), (0.0, 'T_2'), (-A, 'T_3')):
        segment(d, (-20, y), (0, y), couleur=kc.ORANGE, largeur=.3)
        rayon(d, (0, y), (40 * u[0], y + 40 * u[1]))
        nom(d, (0, y), n_, dx=-3.6, dy=2.8)
        s = y * u[1]                              # pied de la perpendiculaire issue de T2
        pieds.append((-s * u[0], y - s * u[1]))
    segment(d, pieds[0], pieds[2], tirets=True)
    segment(d, pieds[0], (0, A), couleur='#A10808', largeur=.7, tirets=True)
    segment(d, (0, -A), pieds[2], couleur='#A10808', largeur=.7)
    nom(d, pieds[0], 'a `sin` θ', dx=-7.0, dy=-2.6, couleur='#A10808')
    nom(d, pieds[2], 'a `sin` θ', dx=8.5, dy=-2.0, couleur='#A10808')
    arc(d, (0, 0), 13.0, 0, th, 'θ', ecart=2.8)
    cote(d, (-14, -A), (-14, 0), 'a', -2.8, 0.0)
    sortie(d, 'optique/o6', 'O6_10_cor_fig2')

    d, g = graphe(1.35, 11.0, 'φ/2π', 'ℰ/ℰ_1', x0=-1.25, larg=82.0, haut=44.0)
    d.courbe(g, lambda v: (1 + 2 * math.cos(2 * math.pi * v)) ** 2, -1.2, 1.2, ROUGE, 800)
    pts = [(-1.2 + 2.4 * i / 600) for i in range(601)]
    for i in range(0, 600, 10):
        a, b = pts[i], pts[i + 5]
        d.courbe(g, lambda v: 2 + 2 * math.cos(2 * math.pi * v), a, b, VIOLET, 8)
    for x, n_ in ((-1, '−1'), (-.5, '−0,5'), (.5, '0,5'), (1, '1')):
        d.repere(g, x=x, nom=n_)
    for y in (1, 9):
        d.repere(g, y=y, nom=str(y))
    sortie(d, 'optique/o6', 'O6_10_cor_gr1')


@lot
def o6_11():
    d = Dessin()
    montage(d, (12.0, 6.0, 0.0, -6.0, -12.0), ('A_1', 'A_2', 'A_3', 'A_4', 'A_5'), 'o6_11')
    cote(d, (27, 0), (27, 6), 'a', -2.6, 0.0)
    sortie(d, 'optique/o6', 'O6_11_cor_fig1')

    d = Dessin()
    L = 8.0
    for x0, phi, titre in ((0.0, 0.0, 'φ = 0'), (50.0, math.pi / 5, 'φ = π/5'), (90.0, 2 * math.pi / 5, 'φ = 2π/5')):
        p = (x0, 0.0)
        for m in range(5):
            q = (p[0] + L * math.cos(m * phi), p[1] + L * math.sin(m * phi))
            vect(d, p, q, ['#A10115', '#C77700', '#2F7D32', '#1F5AA6', '#6A1B9A'][m])
            p = q
        if 0 < phi < 1:
            vect(d, (x0, 0), p, '#000000')
        disque(d, (x0, 0), .5)
        nom(d, (x0 + (20 if phi == 0 else 6 if phi < 1 else 4), -5.0), titre)
    sortie(d, 'optique/o6', 'O6_11_cor_fig2')

    N = 5

    def E(v):
        s = math.sin(math.pi * v)
        return 1.0 if abs(s) < 1e-9 else (math.sin(math.pi * N * v) / (N * s)) ** 2

    d, g = graphe(1.45, 1.25, 'φ/2π', 'ℰ/ℰ_{.max}', x0=-.3, larg=82.0, haut=42.0)
    d.courbe(g, E, -.25, 1.3, ROUGE, 900)
    for x, n_ in ((.2, '0,2'), (.4, '0,4'), (.6, '0,6'), (.8, '0,8'), (1, '1')):
        d.repere(g, x=x, nom=n_)
    d.rappel(g, (0, 1), (1, 1))
    nommer(d, g, -.12, 1.03, '1', '#000000')
    sortie(d, 'optique/o6', 'O6_11_cor_gr1')


for nom_lot in (sys.argv[1:] or LOTS):
    LOTS[nom_lot]()
    print('lot', nom_lot, 'fait')
