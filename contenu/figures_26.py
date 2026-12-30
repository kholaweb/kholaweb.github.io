"""Figures du lot 40-4 (30 décembre 2026) : thermodynamique, montages et graphes.

    py -X utf8 contenu/figures_26.py [lot ...]

Les diagrammes de l'eau et de l'ammoniac sont dans figures_27.py.
"""
import io, math, os, sys

RACINE = os.path.dirname(os.path.abspath(__file__))
_src = io.open(os.path.join(RACINE, 'figures_19.py'), encoding='utf-8').read()
exec(_src[:_src.index('# =============================================================== EM7.6')])
import schemas
Circuit = schemas.Dessin

LOTS = {}


def fleche_c(d, a, b, couleur, largeur=.35):
    d.brut(kc.arrow(pt(*a), pt(*b), color=couleur, width=largeur), pt(*a), pt(*b))
EAU, GAZ1, GAZ2, MUR, PISTON = '#DDEBF5', '#FBE3D2', '#E3EEF7', '#D9D9D9', '#B9B9B9'


def boite(d, x0, y0, x1, y1, fond_=None, ep=.45):
    if fond_:
        plein(d, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fond_)
    for a, b in (((x0, y0), (x1, y0)), ((x1, y0), (x1, y1)), ((x1, y1), (x0, y1)), ((x0, y1), (x0, y0))):
        segment(d, a, b, couleur='#000000', largeur=ep)


def cote2(d, a, b, t, dx=0.0, dy=0.0):
    m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    fleche_noire(d, m, a)
    fleche_noire(d, m, b)
    nom(d, m, t, dx=dx, dy=dy)


# ---------------------------------------------------------------- clapet
def clapet_geo():
    a, al = 40.0, math.radians(45)
    O = (50.0, a)
    B = (50.0 + a / math.tan(al), 0.0)
    return a, al, O, B


@lot
def t2_22():
    a, al, O, B = clapet_geo()
    h = 25.0
    xh = O[0] + (a - h) / math.tan(al)
    d = Dessin()
    plein(d, [(0, 0), (B[0], 0), (xh, h), (0, h)], EAU)
    trait(d, (0, 0), (B[0], 0), '#000000', .6)
    trait(d, (0, a), O, '#000000', .6)
    trait(d, (0, h), (xh, h), kc.ACIER, .25)
    trait(d, O, B, kc.PRUNE, 1.0)
    cercle_noir(d, O[0], O[1], 1.3)
    disque(d, O, .4)
    nom(d, O, 'Δ', dx=-.6, dy=3.8)
    cote2(d, (5, 0), (5, a), 'a', dx=-2.6)
    cote2(d, (16, 0), (16, h), 'h', dx=2.8)
    nom(d, (36, h / 2), '`eau`')
    segment(d, O, (O[0] + 19, O[1]), largeur=.2, tirets=True)
    arc(d, O, 12.0, 0, -al, None)
    nom(d, (O[0] + 15.0, O[1] - 5.5), 'α', couleur=kc.ORANGE)
    u = (math.cos(al), -math.sin(al))
    n = (math.sin(al), math.cos(al))
    q = lambda s, t: (O[0] + s * u[0] + t * n[0], O[1] + s * u[1] + t * n[1])
    fleche_noire(d, q(0, 12), q(60, 12))
    nom(d, q(60, 12), 'x', dx=2.4)
    fleche_noire(d, (100, 40), (100, 28))
    nom_vecteur(d, (100, 34), 'g', dx=3.2)
    sortie(d, 'thermodynamique/t2', 'T2_22_enon_img1')

    d = Dessin()
    h = 13.0
    xh = O[0] + (a - h) / math.tan(al)
    L = a / math.sin(al)
    q = lambda s, t=0.0: (O[0] + s * u[0] + t * n[0], O[1] + s * u[1] + t * n[1])
    x1 = (a - h) / math.sin(al)
    trait(d, O, B, kc.PRUNE, 1.0)
    segment(d, (xh - 22, h), (xh, h), couleur=kc.ACIER, largeur=.25)
    segment(d, (B[0] - 42, 0), (B[0], 0), couleur='#000000', largeur=.6)
    k = 10.0 / (L - x1)
    for i in range(1, 7):
        s = x1 + (L - x1) * i / 6
        lon = k * (s - x1)
        fleche_c(d, q(s, -lon), q(s, 0), kc.ACIER, .25)
    segment(d, q(x1, 0), q(L, -10.0), couleur=kc.ACIER, largeur=.2)
    xc = (3 * a - h) / (3 * math.sin(al))
    C = q(xc)
    disque(d, C, .6)
    nom(d, C, 'C', dx=2.6, dy=1.2)
    fleche_c(d, C, q(xc, 20), kc.VIEUX_ROSE, .6)
    nom_vecteur(d, q(xc, 20), 'F', dx=3.0)
    G = q(L / 2)
    disque(d, G, .6)
    nom(d, G, 'G', dx=2.6, dy=1.6)
    fleche_c(d, G, (G[0], G[1] - 6.0), kc.VIEUX_ROSE, .6)
    nom_vecteur(d, (G[0], G[1] - 6.0), 'P', dx=-3.4)
    cercle_noir(d, O[0], O[1], 1.3)
    disque(d, O, .4)
    R = (O[0] - 5.5, O[1] + 12.0)
    fleche_c(d, O, R, kc.VIEUX_ROSE, .6)
    nom_vecteur(d, R, 'R', dx=-3.0)
    nom(d, O, 'Δ', dx=3.8, dy=1.6)
    sortie(d, 'thermodynamique/t2', 'T2_22_cor_fig1')

    d, g = graphe(1.15, 3.6, 'h/a', 'M/M_{.poids}', larg=80.0, haut=50.0)
    M = lambda v: v * v * (3 - v) / .625
    d.courbe(g, M, 0, 1.0, ROUGE, 300)
    d.courbe(g, lambda v: 1.0, 0, 1.1, VIOLET, 20)
    d.rappel(g, (.5, 0), (.5, 1.0))
    d.repere(g, x=.5, nom='0,5')
    d.repere(g, x=1, nom='1')
    d.repere(g, y=1, nom='1')
    nommer(d, g, .72, 2.45, '`pression`', COURBES[ROUGE], ancre='end')
    nommer(d, g, .85, .72, '`poids`', COURBES[VIOLET])
    sortie(d, 'thermodynamique/t2', 'T2_22_cor_gr1')


# ---------------------------------------------------------------- piston
def cylindre(d, x0, y0, larg, haut, xp, g=GAZ1, dr=GAZ2):
    plein(d, [(x0, y0), (x0 + xp, y0), (x0 + xp, y0 + haut), (x0, y0 + haut)], g)
    plein(d, [(x0 + xp, y0), (x0 + larg, y0), (x0 + larg, y0 + haut), (x0 + xp, y0 + haut)], dr)
    boite(d, x0, y0, x0 + larg, y0 + haut, ep=.8)
    segment(d, (x0 + xp, y0 + .4), (x0 + xp, y0 + haut - .4), couleur='#7A7A7A', largeur=2.4)


@lot
def t3_18():
    d = Dessin()
    cylindre(d, 0, 0, 80, 24, 40)
    nom(d, (20, 16), 'n_1')
    nom(d, (20, 8), 'P_1, V_1, T_1')
    nom(d, (60, 16), 'n_2')
    nom(d, (60, 8), 'P_2, V_2, T_2')
    nom(d, (40, 24), '`piston bloqué`', dy=3.6)
    sortie(d, 'thermodynamique/t3', 'T3_18_enon_img1')

    d = Dessin()
    for y0, xp, t, a, b in ((34, 40.0, '`état initial`', '10 `L`', '10 `L`'), (0, 80 * 14.1 / 20, '`état final`', '14,1 `L`', '5,9 `L`')):
        cylindre(d, 0, y0, 80, 20, xp)
        nom(d, (xp / 2, y0 + 10), a)
        nom(d, ((xp + 80) / 2, y0 + 10), b)
        nom(d, (40, y0 + 20), t, dy=3.6)
    segment(d, (40, -3), (40, 20), largeur=.2, tirets=True)
    sortie(d, 'thermodynamique/t3', 'T3_18_cor_fig1')


# ---------------------------------------------------------------- deux thermostats
def enceinte(d, xp, t1, t2):
    cylindre(d, 16, 0, 72, 26, xp)
    boite(d, 0, 3, 16, 23, '#F6C9A8')
    boite(d, 88, 3, 104, 23, '#CFE0F0')
    nom(d, (8, 13), t1)
    nom(d, (96, 13), t2)
    nom(d, (4, 3), '`thermostat`', dy=-3.4)
    nom(d, (100, 3), '`thermostat`', dy=-3.4)


@lot
def t4_16():
    d = Dessin()
    enceinte(d, 36, 'T_1', 'T_0')
    nom(d, (34, 17), '`gaz 1`')
    nom(d, (70, 17), '`gaz 2`')
    nom(d, (34, 9), 'n')
    nom(d, (70, 9), 'n')
    sortie(d, 'thermodynamique/t4', 'T4_16_enon_img1')

    d = Dessin()
    enceinte(d, 39, 'T_1', 'T_0')
    for a, b, t, x in (((8, -7), (30, -7), 'Q_1 = 823 `J`', 19), ((42, -7), (66, -7), '−W_1 = W_2 = 200 `J`', 55),
                       ((78, -7), (98, -7), '−Q_2 = 200 `J`', 90)):
        fleche_c(d, a, b, kc.ORANGE, .6)
        nom(d, (x, -7), t, dy=-4.0, couleur=kc.ORANGE)
    nom(d, (35, 13), '`gaz 1`')
    nom(d, (72, 13), '`gaz 2`')
    sortie(d, 'thermodynamique/t4', 'T4_16_cor_fig1')

    R, T0 = 8.314, 298.0

    def Sc(T):
        return 1.5 * R * (math.log(T / T0) + T0 / T - 1) + R * math.log(2 * T / (T0 + T)) + R * T0 / T * math.log(2 * T0 / (T0 + T))

    d, g = graphe(350.0, 3.0, 'T_1 `(K)`', 'S_{.c} `(J/K)`', larg=82.0, haut=50.0)
    d.courbe(g, lambda t: Sc(t + 170), 7, 330, ROUGE, 300)
    d.rappel(g, (178, 0), (178, Sc(348)))
    for T in (200, 298, 348, 500):
        d.repere(g, x=T - 170, nom=str(T))
    for y in (1, 2):
        d.repere(g, y=y, nom=str(y))
    sortie(d, 'thermodynamique/t4', 'T4_16_cor_gr1')


# ---------------------------------------------------------------- compression puis isobare
@lot
def t4_18():
    d, g = graphe(1.25, 2.5, 'V/V_i', 'P/P_i', larg=80.0, haut=58.0)
    V1 = 2 ** (-1 / 1.4)
    d.courbe(g, lambda v: v ** -1.4, V1, 1.0, ROUGE, 200)
    d.courbe(g, lambda v: 2.0, .5, V1, ROUGE, 20)
    d.courbe(g, lambda v: 1.0 / v, .5, 1.0, VIOLET, 200)
    for v, p in ((1.0, 1.0), (V1, 2.0), (.5, 2.0)):
        d.rappel(g, (v, 0), (v, p))
        disque(d, tuple(q * s for q, s in zip(g.P(v, p), (1, -1))), .7)
    d.rappel(g, (0, 1.0), (1.0, 1.0))
    d.rappel(g, (0, 2.0), (.5, 2.0))
    for v, t in ((.5, '0,5'), (V1, '0,61'), (1.0, '1')):
        d.repere(g, x=v, nom=t)
    for p in (1, 2):
        d.repere(g, y=p, nom=str(p))
    nommer(d, g, 1.03, 1.06, '`i`', '#000000')
    nommer(d, g, V1 + .02, 2.1, '1', '#000000')
    nommer(d, g, .46, 2.12, '`f`', '#000000')
    nommer(d, g, .84, 1.55, '`adiabatique`', COURBES[ROUGE])
    nommer(d, g, .59, 1.04, '`isotherme`', COURBES[VIOLET])
    sortie(d, 'thermodynamique/t4', 'T4_18_cor_gr1')


# ---------------------------------------------------------------- atmosphère
@lot
def t8_16():
    d = Dessin()
    fleche_noire(d, (0, 0), (62, 0))
    nom(d, (62, 0), 'n', dx=2.4)
    fleche_noire(d, (0, 0), (0, 48))
    nom(d, (0, 48), 'z', dy=2.6)
    pts = [(56 * math.exp(-z / 18.0), z) for z in [i * 44 / 60 for i in range(61)]]
    d.brut(kc.poly([pt(*p) for p in pts], color=kc.PRUNE, width=.6), *[pt(*p) for p in pts])
    nom(d, (56, 0), 'n(0)', dy=-3.6)
    nom(d, (25, 15), 'n(z)', dx=3.0, dy=1.5)
    z = 26.0
    segment(d, (0, z), (80, z), largeur=.2, tirets=True)
    fleche_c(d, (52, z - 7), (52, z + 7), kc.ORANGE, .6)
    nom_vecteur(d, (52, z + 7), 'j_{.d}', dy=3.6, couleur=kc.ORANGE)
    fleche_c(d, (68, z + 7), (68, z - 7), kc.ACIER, .6)
    nom_vecteur(d, (68, z - 7), 'j_{.m}', dy=-4.0, couleur=kc.ACIER)
    sortie(d, 'thermodynamique/t8', 'T8_16_cor_gr1')


# ---------------------------------------------------------------- barres
def recipients(d, y, long_=44.0):
    for x0, f, t1, t2 in ((0, '#F6C9A8', '`eau`', '100 `°C`'), (18 + long_, '#CFE0F0', '`eau + glace`', '0 `°C`')):
        boite(d, x0, y - 9, x0 + 18, y + 9, MUR, ep=.4)
        boite(d, x0 + 2, y - 7, x0 + 16, y + 7, f, ep=.3)
        nom(d, (x0 + 9, y + 9), t1, dy=3.2)
    nom(d, (9, y), '100 `°C`')
    nom(d, (27 + long_, y), '0 `°C`')


def barre_(d, x0, x1, y, mat, haut=3.2):
    boite(d, x0, y - haut / 2, x1, y + haut / 2, '#E8A97E' if mat == 'Cu' else '#A9B4BF', ep=.3)
    nom(d, ((x0 + x1) / 2, y), '`cuivre`' if mat == 'Cu' else '`acier`', dy=haut / 2 + 3.0)


@lot
def t8_17():
    d = Dessin()
    recipients(d, 60)
    barre_(d, 18, 62, 60, 'Cu')
    nom(d, (40, 60), '`une barre`', dy=-6.0)
    recipients(d, 30, 88)
    barre_(d, 18, 62, 30, 'Cu')
    barre_(d, 62, 106, 30, 'Fe')
    nom(d, (62, 30), '`bout à bout`', dy=-6.0)
    recipients(d, 0)
    barre_(d, 18, 62, 4.5, 'Cu', 2.6)
    boite(d, 18, -5.8, 62, -3.2, '#A9B4BF', ep=.3)
    nom(d, (40, -4.5), '`acier`', dy=-4.4)
    nom(d, (40, 0), '`côte à côte`')
    sortie(d, 'thermodynamique/t8', 'T8_17_enon_img1')

    d = Circuit()
    d.borne((0, 8))
    d.res((0, 8), (22, 8), 'R_{.Cu}', 'h')
    d.res((22, 8), (44, 8), '2R_{.Cu}', 'h')
    d.borne((44, 8))
    d.point((22, 8))
    d.texte(0, 3.5, '100 `°C`')
    d.texte(22, 3.5, 'θ_j')
    d.texte(44, 3.5, '0 `°C`')
    x = 66
    d.borne((x, 8))
    d.fil((x, 8), (x + 8, 8))
    d.fil((x + 8, 0), (x + 8, 16))
    d.res((x + 8, 0), (x + 32, 0), 'R_{.Cu}', 'h')
    d.res((x + 8, 16), (x + 32, 16), '2R_{.Cu}', 'h')
    d.fil((x + 32, 0), (x + 32, 16))
    d.fil((x + 32, 8), (x + 40, 8))
    d.borne((x + 40, 8))
    d.noeud((x + 8, 8))
    d.noeud((x + 32, 8))
    d.texte(x, 3.5, '100 `°C`')
    d.texte(x + 40, 3.5, '0 `°C`')
    sortie(d, 'thermodynamique/t8', 'T8_17_cor_fig1')

    d, g = graphe(2.3, 115.0, 'x/L', 'θ `(°C)`', larg=80.0, haut=50.0)
    d.courbe(g, lambda x: 100 - 100 * x / 3, 0, 1, ROUGE, 20)
    d.courbe(g, lambda x: 200 / 3 * (2 - x), 1, 2, VIOLET, 20)
    d.rappel(g, (1, 0), (1, 200 / 3))
    d.rappel(g, (0, 200 / 3), (1, 200 / 3))
    for x in (1, 2):
        d.repere(g, x=x, nom=str(x))
    for y, t in ((100, '100'), (200 / 3, '67')):
        d.repere(g, y=y, nom=t)
    nommer(d, g, .4, 98, '`cuivre`', COURBES[ROUGE])
    nommer(d, g, 1.45, 52, '`acier`', COURBES[VIOLET])
    sortie(d, 'thermodynamique/t8', 'T8_17_cor_gr1')


for nom_lot in (sys.argv[1:] or LOTS):
    LOTS[nom_lot]()
    print('lot', nom_lot, 'fait')
