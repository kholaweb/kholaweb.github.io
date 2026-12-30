"""Figures du lot 40-3 (30 décembre 2026) : optique géométrique, O4.13 à O4.16.

    py -X utf8 contenu/figures_25.py [lot ...]
"""
import io, math, os, sys

RACINE = os.path.dirname(os.path.abspath(__file__))
_src = io.open(os.path.join(RACINE, 'figures_19.py'), encoding='utf-8').read()
exec(_src[:_src.index('# =============================================================== EM7.6')])

LOTS = {}
CH = 'optique/o4'


def fr(v):
    return ('%g' % v).replace('.', ',').replace('-', '−')


def conv(d, x, h, nom_=None):
    composant_fleche(d, (x, 0), (x, h))
    composant_fleche(d, (x, 0), (x, -h))
    if nom_:
        nom(d, (x, h), nom_, dy=3.6)


def div(d, x, h, nom_=None):
    composant(d, (x, -h), (x, h))
    pointe_sur(d, (x, h - 1.6), (0, -1), kc.PRUNE)
    pointe_sur(d, (x, -h + 1.6), (0, 1), kc.PRUNE)
    if nom_:
        nom(d, (x, h), nom_, dy=3.6)


def axe(d, x0, x1):
    fleche_noire(d, (x0, 0), (x1, 0))


def cote(d, x0, x1, y, t, dy=-3.4):
    m = (x0 + x1) / 2
    fleche_noire(d, (m, y), (x0, y))
    fleche_noire(d, (m, y), (x1, y))
    nom(d, (m, y), t, dy=dy)


def point_axe(d, x, t, dy=-3.6, dx=0.0):
    disque(d, (x, 0), .5)
    nom(d, (x, 0), t, dx=dx, dy=dy)


@lot
def o4_13():
    d = Dessin()
    axe(d, -8, 100)
    vect(d, (0, 0), (0, 10))
    nom(d, (0, 10), 'B', dy=3.0)
    nom(d, (0, 0), 'A', dy=-3.4, dx=-2.6)
    conv(d, 30, 15, '`position 1`')
    conv(d, 60, 15, '`position 2`')
    segment(d, (90, -15), (90, 15), largeur=.6)
    nom(d, (90, 15), '`écran`', dy=3.6)
    cote(d, 30, 60, -20, 'd')
    cote(d, 0, 90, -30, 'D')
    for x in (0, 30, 60, 90):
        segment(d, (x, -16 if x in (30, 60) else (-2 if x == 0 else -16)), (x, -31 if x in (0, 90) else -21), largeur=.15, tirets=True)
    sortie(d, CH, 'O4_13_enon_img1')

    d, g = graphe(2.75, 2.6, 'p/f\'', 'ℓ/f\'', y0=-2.6, larg=88.0, haut=70.0)

    def delta(x):
        return 2 * x * (x - 1) / (2 * x - 1)

    d.courbe(g, delta, 0, .415, ROUGE, 200)
    d.courbe(g, delta, .59, 2.4, ROUGE, 400)
    d.rappel(g, (.5, -2.5), (.5, 2.4))
    for x, n in ((1, '1'), (2, '2')):
        d.repere(g, x=x, nom=n)
    for y, n in ((-2, '−2'), (2, '2')):
        d.repere(g, y=y, nom=n)
    nommer(d, g, .53, 2.25, '0,5', '#000')
    sortie(d, CH, 'O4_13_cor_gr1')


@lot
def o4_13_miroir():
    d = Dessin()
    f, p = 20.0, 36.0
    pp = p * f / (2 * p - f)
    axe(d, -52, 18)
    conv(d, 0, 18, '`L`')
    segment(d, (1.6, -16), (1.6, 16), largeur=.7)
    for k in range(-15, 16, 3):
        segment(d, (1.6, k), (3.4, k - 1.8), largeur=.2)
    nom(d, (3, 16), '`M`', dx=3.4)
    point_axe(d, -p, 'A', dy=3.6)
    point_axe(d, -pp, "A'", dy=3.6)
    nom(d, (0, 0), 'O', dx=-3.0, dy=-3.4)
    cote(d, -p, 0, -23, 'p')
    for x in (-p, 0):
        segment(d, (x, -1.5 if x else -19), (x, -24), largeur=.15, tirets=True)
    h = 10.0
    for s_ in (1, -1):
        rayon(d, (-p, 0), (0, s_ * h), .5)
        rayon(d, (0, s_ * h), (-pp, 0), .45)
        rayon(d, (-pp, 0), (-pp - 14, -s_ * h * 14 / pp), .7)
    sortie(d, CH, 'O4_13_cor_fig1')


@lot
def o4_14():
    d = Dessin()
    axe(d, -15, 75)
    conv(d, 0, 16, 'L_1')
    div(d, 30, 16, 'L_2')
    nom(d, (0, 0), 'O_1', dx=-4.0, dy=-3.4)
    nom(d, (30, 0), 'O_2', dx=4.2, dy=-3.4)
    cote(d, 0, 30, -21, 'e')
    for x in (0, 30):
        segment(d, (x, -17), (x, -22), largeur=.15, tirets=True)
    sortie(d, CH, 'O4_14_enon_img1')

    k_, y0 = .5, 18.0
    X = lambda v: v * k_
    d = Dessin()
    axe(d, X(-140), X(155))
    conv(d, X(0), 24, 'L_1')
    div(d, X(30), 24, 'L_2')
    rayon(d, (X(-60), y0), (X(0), y0), .5)
    rayon(d, (X(0), y0), (X(30), .4 * y0), .6)
    rayon(d, (X(30), .4 * y0), (X(130), 0), .6)
    rayon_trait(d, (X(30), .4 * y0), (X(50), 0), True)
    rayon_trait(d, (X(30), .4 * y0), (X(-120), y0), True)
    rayon_trait(d, (X(-60), y0), (X(-120), y0), True)
    point_axe(d, X(50), "F_1'", dy=-4.0)
    point_axe(d, X(130), "F'", dy=-4.0)
    segment(d, (X(-120), y0), (X(-120), -30), largeur=.15, tirets=True)
    segment(d, (X(130), -6), (X(130), -30), largeur=.15, tirets=True)
    cote(d, X(-120), X(130), -29, "f' = 250 `mm`")
    sortie(d, CH, 'O4_14_cor_fig1')


@lot
def o4_15():
    d = Dessin()
    axe(d, -15, 92)
    conv(d, 0, 22, 'L_1')
    div(d, 70, 22, 'L_2')
    nom(d, (0, 0), 'O_1', dx=-4.0, dy=-3.4)
    nom(d, (70, 0), 'O_2', dx=4.2, dy=-3.4)
    cote(d, 0, 70, 16, 'D', dy=3.4)
    sortie(d, CH, 'O4_15_enon_img1')

    d = Dessin()
    axe(d, -12, 58)
    O, h, x = 45.0, 12.0, 10.0
    for s_ in (1, -1):
        segment(d, (O, 0), (O - 1.3 * (O - x), s_ * 1.3 * h), couleur=kc.ACIER, largeur=.3)
        composant(d, (x, s_ * h), (x, s_ * (h + 7)), .8)
    disque(d, (O, 0), .6)
    nom(d, (O, 0), 'O_2', dy=-3.6, dx=2.0)
    nom(d, (x, h + 7), '`cercle oculaire`', dy=3.4)
    fleche_noire(d, (x, h / 2), (x, h))
    fleche_noire(d, (x, h / 2), (x, 0))
    nom(d, (x, h / 2), "d'/2", dx=-5.4)
    a0 = math.pi
    b = math.atan(h / (O - x))
    d.brut(kc.arc(pt(O, 0), 16.0, 180 - math.degrees(b), 180 + math.degrees(b), color=kc.ORANGE, width=.25), pt(O - 17, -8), pt(O, 8))
    nom(d, (O - 20, 0), 'θ', dy=3.0, couleur=kc.ORANGE)
    sortie(d, CH, 'O4_15_enon_img2')

    d = Dessin()
    axe(d, -34, 120)
    conv(d, 0, 22, 'L_1')
    div(d, 70, 22, 'L_2')
    J = (100.0, -10.0)
    segment(d, (100, 8), (100, -16), largeur=.15, tirets=True)
    point_axe(d, 100, "F_1' = F_2", dy=3.6)
    disque(d, J, .6)
    nom(d, J, 'J', dx=3.0)
    rayon(d, (-30, 3), (0, 0), .5)
    rayon(d, (0, 0), (70, -7), .6)
    rayon(d, (-30, 15), (0, 12), .5)
    rayon(d, (0, 12), (70, -3.4), .4)
    for y1 in (-7, -3.4):
        rayon_trait(d, (70, y1), J, True)
        rayon(d, (70, y1), (112, y1 - 42 / 3), .6)
    rayon_trait(d, (70, 0), J, True)
    nom(d, (0, 0), 'O_1', dx=-3.6, dy=-3.6)
    nom(d, (70, 0), 'O_2', dx=-3.8, dy=3.4)
    arc(d, (0, 0), 34.0, 0, -math.atan(.1), None)
    nom(d, (37, -1.8), 'α', couleur=kc.ORANGE)
    arc(d, (70, 0), 17.0, 0, -math.atan(1 / 3), None)
    nom(d, (90, -2.9), 'β', couleur=kc.ORANGE)
    sortie(d, CH, 'O4_15_cor_fig1')


def transparent(d, x, h, t='I'):
    composant(d, (x, -h), (x, h), .7)
    nom(d, (x, 0), t, dx=2.8, dy=-3.4)


@lot
def o4_16():
    d = Dessin()
    axe(d, -10, 112)
    transparent(d, 0, 9)
    conv(d, 28, 18, '`L`')
    nom(d, (28, 0), 'O', dx=3.0, dy=-3.4)
    segment(d, (100, -24), (100, 24), largeur=.6)
    nom(d, (100, 24), 'E', dy=3.6)
    cote(d, 0, 28, -23, 'd')
    cote(d, 0, 100, -31, 'D')
    for x, y1 in ((0, -32), (28, -24), (100, -32)):
        segment(d, (x, -19 if x == 28 else (-10 if x == 0 else -25)), (x, y1), largeur=.15, tirets=True)
    sortie(d, CH, 'O4_16_enon_img1')

    def eclairage(nomfig, ecran):
        d = Dessin()
        S, LS, I, O, a = 0.0, 23.0, 50.0, 109.0, 14.0
        b = a * (O - I) / (O - LS)
        axe(d, -10, 184 if ecran else 122)
        fin = 170.0
        for s_ in (1, -1):
            rayon(d, (S, 0), (LS, s_ * a), .6)
            rayon(d, (LS, s_ * a), (O, 0), .55)
            if ecran:
                rayon(d, (O, 0), (fin, -s_ * a / (O - LS) * (fin - O)), .6)
        conv(d, LS, 20, '`L`_{.S}')
        transparent(d, I, b - .6)
        conv(d, O, 20, '`L`')
        disque(d, (S, 0), .8)
        nom(d, (S, 0), 'S', dx=-3.2)
        nom(d, (LS, 0), 'O_{S}', dx=4.2, dy=-3.6)
        nom(d, (O, 0), 'O', dx=3.0, dy=-3.6)
        if ecran:
            h = a / (O - LS) * (fin - O)
            segment(d, (fin, -h - 5), (fin, h + 5), largeur=.6)
            nom(d, (fin, h + 5), 'E', dy=3.6)
        sortie(d, CH, nomfig)

    eclairage('O4_16_enon_img2', False)
    eclairage('O4_16_cor_fig2', True)

    d, g = graphe(3.7, 25.0, 'd − f\' (`mm`)', 'D (`m`)', larg=86.0, haut=72.0)
    f_ = 3000 * 50 / 51 ** 2
    d0 = 3000 / 51
    Dd = lambda u: (u + f_) ** 2 / u / 1000
    d.courbe(g, Dd, .15, 3.4, ROUGE, 600)
    for u, D in ((w, Dd(w)) for w in (d0 - 1 - f_, d0 - f_, d0 + 1 - f_)):
        d.rappel(g, (u, 0), (u, D))
        d.rappel(g, (0, D), (u, D))
        d.repere(g, x=u, nom=fr(round(u, 2)))
    for y, n in ((Dd(d0 + 1 - f_), '1,7'), (3, '3'), (Dd(d0 - 1 - f_), '22')):
        d.repere(g, y=y, nom=n)
    sortie(d, CH, 'O4_16_cor_gr1')

    d = Dessin()
    axe(d, -10, 70)
    segment(d, (0, -22), (0, 0), largeur=.15, tirets=True)
    nom(d, (0, 0), 'I', dx=2.6, dy=-3.4)
    conv(d, 20, 24, '`L`_1')
    div(d, 40, 24, '`L`_2')
    vect(d, (0, 0), (0, 8))
    vect(d, (-8, 0), (-8, 16))
    segment(d, (-8, 16), (0, 16), largeur=.15, tirets=True)
    nom(d, (0, 4), 'y', dx=2.4)
    nom(d, (-8, 8), '2y', dx=-3.8)
    rayon(d, (0, 8), (20, 8), .55)
    rayon(d, (20, 8), (40, 0), .5)
    rayon(d, (40, 0), (60, -8), .6)
    rayon(d, (0, 8), (20, 0), .5)
    rayon(d, (20, 0), (40, -8), .5)
    rayon(d, (40, -8), (60, -20), .6)
    rayon_trait(d, (40, 0), (0, 16), True)
    rayon_trait(d, (40, -8), (0, 16), True)
    nom(d, (20, 0), 'O_1', dx=-3.6, dy=-3.4)
    nom(d, (40, 0), 'O_2', dx=3.8, dy=2.8)
    sortie(d, CH, 'O4_16_cor_fig1')


for nom_lot in (sys.argv[1:] or LOTS):
    LOTS[nom_lot]()
    print('lot', nom_lot, 'fait')
