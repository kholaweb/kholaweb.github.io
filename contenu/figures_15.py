"""Figures des exercices rédigés le 29 décembre 2026 (MF3.5, MF3.6, MF7.6, MF7.8,
O1, O5, O6, T2 et T8).

    py -X utf8 contenu/figures_15.py [lot ...]
"""
import io, os, sys

RACINE = os.path.dirname(os.path.abspath(__file__))
# mêmes outils que figures_graphes.py : ceux des schémas du chapitre M9
_moi, __file__ = __file__, os.path.join(RACINE, 'mecanique', 'm9', 'figures_M9.py')
ICI = os.path.dirname(__file__)
_source = io.open(os.path.join(ICI, 'figures_M9.py'), encoding='utf-8').read()
exec(_source.split('# M9.1 : ascenseur')[0])
__file__ = _moi
colorer(globals(), vecteurs=(), vitesses=('v', 'v_A', 'v_B', 'v_1', 'v_2'), materiels=())

ROUGE, OCRE, ORANGE, VIOLET, OLIVE = 0, 1, 2, 3, 4
LOTS = {}


def lot(f):
    LOTS[f.__name__] = f
    return f


def sortie(d, chapitre, nom):
    d.save(nom, os.path.join(RACINE, *chapitre.split('/'), 'figures'))


def fr(v):
    return ('%g' % v).replace('.', ',').replace('-', '−')


def graphe(x1, y1, nom_x, nom_y, y0=0.0, x0=0.0, larg=72.0, haut=44.0):
    d = Dessin()
    g = d.graphe(0, 0, larg / (x1 - x0), haut / (y1 - y0))
    d.axes(g, x1, y0, y1, nom_x, nom_y, x0)
    return d, g


def point(d, g, x, y):
    d.brut(kc.point(g.P(x, y), 1.1), g.P(x, y), g.P(x, y))


def repere_xy(d, g, x, y, nx=None, ny=None):
    """Point remarquable avec ses pointillés de rappel et ses graduations."""
    d.rappel(g, (x, 0), (x, y))
    d.rappel(g, (0, y), (x, y))
    d.repere(g, x=x, nom=nx or fr(x))
    d.repere(g, y=y, nom=ny or fr(y))
    point(d, g, x, y)


def vitesse_it(d, p, indice):
    """Nom d'une vitesse dont l'indice est une lettre de point, en italique."""
    w = kc._width('v', 'i', kc.FS) + kc._width(indice, 'i', kc.FSS)
    x, y = p[0] - w / 2, -p[1] + 1.1
    d.brut(kc.vlabel(x, y, 'v', indice, color=kc.PRUNE, it=True, sub_it=True), (x - .4, y - 4.4), (x + w + .4, y + 1.6))


def tirets(d, a, b):
    d.fil(pt(*a), pt(*b), pointille=True)


def tuyau(d, centres, largeurs):
    """Conduite pleine d'eau le long d'une ligne brisée."""
    hauts, bas = [], []
    for i, (p, w) in enumerate(zip(centres, largeurs)):
        a, b = centres[max(i - 1, 0)], centres[min(i + 1, len(centres) - 1)]
        u = math.hypot(b[0] - a[0], b[1] - a[1])
        n = (-(b[1] - a[1]) / u, (b[0] - a[0]) / u)
        hauts.append((p[0] + n[0] * w / 2, p[1] + n[1] * w / 2))
        bas.append((p[0] - n[0] * w / 2, p[1] - n[1] * w / 2))
    liquide(d, *(hauts + bas[::-1]))


def ouvrir(d, a, b, larg=.5):
    """Efface le trait de contour qui fermerait une ouverture entre deux liquides."""
    d.brut(kc.line(pt(*a), pt(*b), color=kc.FOND_ASTRE, width=larg), pt(*a), pt(*b))


def piezometre(d, x, pied, niveau, haut, larg=3.0):
    """Tube vertical ouvert, rempli jusqu'au niveau."""
    liquide(d, (x - larg / 2, pied), (x + larg / 2, pied), (x + larg / 2, niveau), (x - larg / 2, niveau))
    ouvrir(d, (x - larg / 2 + .2, pied), (x + larg / 2 - .2, pied), .7)
    for dx in (-larg / 2, larg / 2):
        composant(d, (x + dx, pied), (x + dx, haut))


def cote_double(d, p, q, texte, cote='d'):
    m = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
    d.fleche(pt(*m), pt(*p))
    d.fleche(pt(*m), pt(*q))
    nom(d, m, texte, dx=1.8 if cote == 'd' else -1.8, ancre='start' if cote == 'd' else 'end')


# ------------------------------------------------------------------ mécanique des fluides
@lot
def fluides():
    # MF7.6 : tube de courant et hélice
    R, RA, RB = 12.0, 14.7, 10.4

    def r(x):
        return (RA + RB) / 2 - (RA - RB) / 2 * math.tanh((x - 37) / 12)

    d = Dessin()
    xs = [2 + 80 * i / 160 for i in range(161)]
    tirets(d, (-6, 0), (90, 0))
    nom(d, (-8, 0), "x'")
    nom(d, (92, 0), 'x')
    for s in (1, -1):
        trajectoire(d, [(x, s * r(x)) for x in xs])
    for x in (2, 82):
        tirets(d, (x, -r(x)), (x, r(x)))
    for s in (1, -1):
        cercle(d, (40, s * R / 2), 1.7, R / 2, plein=True)
    disque(d, (40, 0), .8)
    for x, n_ in ((36, 'I'), (44, 'J')):
        tirets(d, (x, -15.5), (x, -1))
        nom(d, (x, -18), n_)
    vect(d, (7, 4.5), (19, 4.5), kc.PRUNE); vitesse_it(d, (13, 7.8), 'A')
    vect(d, (42.6, 4.0), (53, 4.0), kc.PRUNE); nom_vecteur(d, (46.5, 7.2), 'v', couleur=kc.PRUNE)
    vect(d, (65, 4.0), (81, 4.0), kc.PRUNE); vitesse_it(d, (73, 7.2), 'B')
    for x, n_ in ((5, 'A'), (78, 'B')):
        d.point(pt(x, 0), n_, 'b', 1.6)
    nom(d, (29.5, -5.5), 'p_1'); nom(d, (50.5, -5.5), 'p_2')
    nom(d, (1, 18.5), 'S_A'); nom(d, (40, 17), 'S'); nom(d, (83, 14.5), 'S_B')
    nom(d, (19, 18.5), 'p_0'); nom(d, (19, -18.5), 'p_0')
    d.fleche(pt(60, -17), pt(69, -17)); nom_vecteur(d, (71.5, -17), 'u_x', ancre='start')
    sortie(d, 'mecanique/mf7', 'MF7_6_enon_img1')

    # MF7.6 : le système fermé aux dates t et t + dt
    d = Dessin()
    for base, x0, x1, date in ((0, 2, 74, '`date` t'), (-34, 9, 80, '`date` t + `d`t')):
        for s_ in (1, -1):
            trajectoire(d, [(x, base + s_ * r(x)) for x in xs])
        pts = [x0 + (x1 - x0) * i / 80 for i in range(81)]
        solide(d, *([(x, base + r(x) - .2) for x in pts] + [(x, base - r(x) + .2) for x in pts[::-1]]))
        nom(d, (42, base), '`système` Σ')
        nom(d, (86, base), date, ancre='start')
    for x in (2, 9, 74, 80):
        tirets(d, (x, -34 - r(x) - 1), (x, r(x) + 1))
    nom(d, (2, 18), 'A'); nom(d, (74, 15), 'B')
    nom(d, (5.5, -34), '1'); nom(d, (77, -34), '2')
    nom(d, (42, -51), '`1 : tranche quittée ; 2 : tranche gagnée`')
    sortie(d, 'mecanique/mf7', 'MF7_6_cor_img1')

    # MF7.6 : coefficient de puissance d'une éolienne
    d, g = graphe(1.12, .72, 'x = v_B / v_A', 'C_p')
    d.courbe(g, lambda x: (1 + x) * (1 - x * x) / 2, 0, 1, ROUGE)
    repere_xy(d, g, 1 / 3, 16 / 27, '1/3', '16/27')
    d.repere(g, x=1, nom='1')
    sortie(d, 'mecanique/mf7', 'MF7_6_cor_gr1')

    # MF7.8 : la microcentrale
    d = Dessin()
    liquide(d, (0, 24), (18, 24), (18, 40), (0, 40))
    composant(d, (0, 24), (18, 24), .5)
    composant(d, (18, 29), (18, 44), .7)
    tuyau(d, [(18, 26.6), (56, 23.2)], [4.6, 4.6])
    tuyau(d, [(56, 23.2), (60, 22.9)], [4.6, 2.6])
    tuyau(d, [(60, 22.9), (70, 22.3), (94, -18), (98, -20), (104.5, -20)], [2.6] * 5)
    piezometre(d, 65, 23.8, 37, 43, 2.2)
    for y in (25.2, 26.6, 28.0):
        composant(d, (17.2, y - .6), (18.8, y + .6))
    cercle(d, (108, -20), 3.6, plein=True)
    disque(d, (108, -20), .8)
    tuyau(d, [(111.6, -20), (123, -20)], [2.6, 5.6])
    tirets(d, (19, 40), (63.7, 40)); tirets(d, (66.3, 40), (131, 40)); tirets(d, (66.2, 37), (131, 37)); tirets(d, (125, -20), (131, -20))
    d.fleche(pt(132, -25), pt(132, 47)); nom(d, (134, 46), 'z', ancre='start')
    for y, n_, dy in ((40, 'z_h', 1.4), (37, 'z_{ch}', -1.6), (-20, 'z_0', 0)):
        d.fil(pt(131.2, y), pt(132.8, y))
        nom(d, (134, y + dy), n_, ancre='start')
    nom(d, (18, 19), '`grille`')
    nom(d, (38, 29.6), 'C_a')
    nom(d, (58, 17), '`rétrécissement`')
    nom(d, (63, 45), '`cheminée`', ancre='end')
    nom(d, (74, 24.5), '`coude 1`', ancre='start')
    nom(d, (85.5, 2), 'C_b', ancre='start')
    nom(d, (93, -25), '`coude 2`', ancre='end')
    nom(d, (108, -27.5), '`turbine`')
    nom(d, (119, -13.5), '`diffuseur`')
    vect(d, (30, 16), (30, 6))
    nom_vecteur(d, (31.6, 11), 'g', ancre='start', couleur=kc.VIEUX_ROSE)
    sortie(d, 'mecanique/mf7', 'MF7_8_enon_img1')

    # MF7.8 : énergie perdue à la sortie, sans puis avec diffuseur (J/kg, 1 J/kg = 11 mm)
    E = 11.0
    d = Dessin()
    d.fil(pt(0, 0), pt(70, 0))
    d.fleche(pt(0, 0), pt(0, 4.5 * E)); nom(d, (1.8, 4.4 * E), '`J·kg`^{-1}', ancre='start')
    for v in (1, 2, 3, 4):
        d.fil(pt(-.8, v * E), pt(.8, v * E))
        nom(d, (-2, v * E), str(v), ancre='end')
    solide(d, (10, 0), (26, 0), (26, 3.645 * E), (10, 3.645 * E))
    solide(d, (46, 0), (62, 0), (62, .72 * E), (46, .72 * E))
    liquide(d, (46, .72 * E), (62, .72 * E), (62, 1.376 * E), (46, 1.376 * E))
    nom(d, (18, 3.645 * E + 2.6), '3,65')
    nom(d, (54, .72 * E / 2), '`cinétique`')
    nom(d, (54, (.72 + 1.376) * E / 2), '`perte`')
    nom(d, (44, 1.376 * E + 2.6), '1,38', ancre='end')
    tirets(d, (26, 3.645 * E), (68, 3.645 * E))
    tirets(d, (62, 1.376 * E), (68, 1.376 * E))
    cote_double(d, (66, 1.376 * E), (66, 3.645 * E), '`gain 2,27`')
    nom(d, (18, -4), '`sans diffuseur`'); nom(d, (54, -4), '`avec diffuseur`')
    sortie(d, 'mecanique/mf7', 'MF7_8_cor_gr1')

    # MF3.5 : débitmètre de Venturi
    d = Dessin()
    liquide(d, (0, -11), (34, -11), (44, -7.5), (84, -7.5), (84, 7.5), (44, 7.5), (34, 11), (0, 11))
    piezometre(d, 18, 11, 29, 35)
    piezometre(d, 62, 7.5, 18, 35)
    tirets(d, (-3, 0), (87, 0))
    tirets(d, (19.5, 29), (42, 29)); tirets(d, (38, 18), (60.5, 18))
    cote_double(d, (40, 18), (40, 29), 'h')
    nom(d, (18, 37.5), 'P_0'); nom(d, (62, 37.5), 'P_0')
    vect(d, (3, 3.2), (12, 3.2), kc.PRUNE); nom_vecteur(d, (7.5, 6.8), 'v_1', couleur=kc.PRUNE)
    vect(d, (68, 2.0), (81, 2.0), kc.PRUNE); nom_vecteur(d, (74.5, 5.0), 'v_2', couleur=kc.PRUNE)
    nom(d, (7, -6.5), 'S_1'); nom(d, (76, -11), 'S_2')
    d.point(pt(18, 0), 'A_1', 'b', 1.4); d.point(pt(62, 0), 'A_2', 'b', 1.1)
    sortie(d, 'mecanique/mf3', 'MF3_5_enon_img1')

    # MF3.5 : débit en fonction de la dénivellation (cm, L/s)
    d, g = graphe(46, 1.75, 'h `(cm)`', 'D_v `(L·s`^{-1}`)`')
    d.courbe(g, lambda x: .7233 * math.sqrt(x / 10), 0, 42, ROUGE, 800)
    repere_xy(d, g, 10, .7233, '10', '0,72')
    repere_xy(d, g, 40, 1.4466, '40', '1,45')
    sortie(d, 'mecanique/mf3', 'MF3_5_cor_gr1')

    # MF3.6 : tube de Pitot
    d = Dessin()
    liquide(d, (0, -10), (80, -10), (80, 10), (0, 10))
    piezometre(d, 20, 10, 19, 36)
    liquide(d, (44, -1.5), (53.5, -1.5), (53.5, 29), (50.5, 29), (50.5, 1.5), (44, 1.5))
    ouvrir(d, (44, -1.25), (44, 1.25))
    ouvrir(d, (50.75, 10), (53.25, 10), .6)
    for chemin in (((44, -1.5), (53.5, -1.5), (53.5, 36)), ((44, 1.5), (50.5, 1.5), (50.5, 36))):
        for a, b in zip(chemin, chemin[1:]):
            composant(d, a, b)
    tirets(d, (-3, 0), (43.5, 0))
    tirets(d, (21.5, 19), (38, 19)); tirets(d, (34, 29), (50.5, 29))
    cote_double(d, (36, 19), (36, 29), 'h', 'g')
    nom(d, (20, 38.5), 'P_0'); nom(d, (52, 38.5), 'P_0')
    vect(d, (3, 4.5), (15, 4.5), kc.PRUNE); nom_vecteur(d, (9, 7.6), 'v', couleur=kc.PRUNE)
    d.point(pt(20, 0), 'A_1', 'b', 1.4); d.point(pt(43, 0), 'A_2', 'b', 2.4)
    sortie(d, 'mecanique/mf3', 'MF3_6_enon_img1')

    # MF3.6 : dénivellation en fonction de la vitesse (m/s, cm)
    d, g = graphe(1.2, 7.0, 'v `(m·s`^{-1}`)`', 'h `(cm)`')
    d.courbe(g, lambda v: 100 * v * v / (2 * 9.81), 0, 1.1, ROUGE)
    repere_xy(d, g, .5, 1.274, '0,5', '1,3')
    repere_xy(d, g, 1.0, 5.097, '1', '5,1')
    sortie(d, 'mecanique/mf3', 'MF3_6_cor_gr1')


# ------------------------------------------------------------------ optique
rad = math.radians


def direction(a):
    return (math.cos(rad(a)), math.sin(rad(a)))


def plus(p, a, L):
    u = direction(a)
    return (p[0] + L * u[0], p[1] + L * u[1])


def miroir(d, p, q, dos=1):
    """Miroir [pq] ; hachures du côté dos (±1) de la normale."""
    composant(d, p, q, .6)
    u = math.hypot(q[0] - p[0], q[1] - p[1])
    t = ((q[0] - p[0]) / u, (q[1] - p[1]) / u)
    n = (-t[1] * dos, t[0] * dos)
    k = int(u / 1.8)
    for i in range(k + 1):
        x, y = p[0] + t[0] * u * i / k, p[1] + t[1] * u * i / k
        ligne(d, (x, y), (x + 1.7 * n[0] + 1.2 * t[0], y + 1.7 * n[1] + 1.2 * t[1]))


def lentille(d, x, h):
    composant_fleche(d, (x, 0), (x, h)); composant_fleche(d, (x, 0), (x, -h))


def michelson(d, alpha, source=True):
    """Séparatrice en J = (0, 0), M1 en haut, M2 à droite incliné de alpha degrés."""
    composant(d, (-8, -8), (8, 8), .5)
    miroir(d, (-10, 32), (10, 32), 1)
    a2 = (32, 0)
    miroir(d, plus(a2, 90 + alpha, -10), plus(a2, 90 + alpha, 10), -1)
    tirets(d, (32, -12), (32, 17))
    arc(d, a2, 13, rad(90), rad(90 + alpha))
    nom(d, plus(a2, 90 + alpha / 2, 15.6), 'α', couleur=kc.ORANGE)
    rayon(d, (0, 0), (0, 32), .7)
    rayon(d, (0, 0), (32, 0), .55)
    disque(d, (0, 0), .8); nom(d, (0, 0), 'J', 2.8, -3.2)
    disque(d, (0, 32), .8); nom(d, (0, 32), 'A_1', -3.6, -3.0)
    disque(d, a2, .8); nom(d, a2, 'A_2', -4.4, -3.4)
    nom(d, (-10, 32), 'M_1', -4.2, .4)
    nom(d, plus(a2, 90 + alpha, -10), 'M_2', 4.6, -.6)
    nom(d, (8, 8), '`séparatrice`', 1.0, 2.6, 'start')


@lot
def optique():
    # O1.6 : coupe de la fibre
    th = 28.0
    r = math.degrees(math.asin(math.sin(rad(th)) / 1.5))
    t = math.tan(rad(r))
    O = (0, 0)
    H = (9 / t, 9)
    K = (H[0] + 18 / t, -9)
    d = Dessin()
    for s_ in (1, -1):
        solide(d, (0, s_ * 9), (92, s_ * 9), (92, s_ * 14), (0, s_ * 14))
    composant(d, (0, -14), (0, 14))
    tirets(d, (-26, 0), (97, 0))
    rayon(d, plus(O, 180 + th, 26), O, .22)
    rayon(d, O, H, .6); rayon(d, H, K, .5); rayon(d, K, (92, -9 + (92 - K[0]) * t), .7)
    tirets(d, H, (H[0], -3))
    arc(d, O, 13, rad(180), rad(180 + th)); nom(d, plus(O, 180 + th / 2, 16), 'θ', couleur=kc.ORANGE)
    arc(d, H, 6.5, rad(-90), rad(-180 + r)); nom(d, plus(H, -90 - (90 - r) / 2, 9.2), 'i', couleur=kc.ORANGE)
    nom(d, (0, 0), 'O', -2.4, 2.8)
    nom(d, (99, 0), 'x')
    nom(d, (-16, 9), '`air,` n_0')
    nom(d, (60, 11.5), '`gaine,` n_2')
    nom(d, (60, -11.5), '`gaine,` n_2')
    nom(d, (40, -5.5), '`cœur,` n_1')
    cote(d, (74, 0), (74, 9), 'R', 'd')
    sortie(d, 'optique/o1', 'O1_6_enon_img1')

    # O1.6 : les deux trajets extrêmes
    r0 = 20.0
    t = math.tan(rad(r0))
    H = (9 / t, 9)
    K = (H[0] + 18 / t, -9)
    d = Dessin()
    for s_ in (1, -1):
        solide(d, (0, s_ * 9), (92, s_ * 9), (92, s_ * 13), (0, s_ * 13))
    composant(d, (0, -13), (0, 13))
    rayon(d, (0, 0), (92, 0), .72)
    rayon(d, (0, 0), H, .6); rayon(d, H, K, .3); rayon(d, K, (92, -9 + (92 - K[0]) * t), .7)
    tirets(d, H, (H[0], 1))
    arc(d, H, 5, rad(-90), rad(-180 + r0))
    nom(d, plus(H, -90 - (90 - r0) / 2, 8), 'i_0', couleur=kc.ORANGE)
    nom(d, (0, 0), 'O', -2.6, 0)
    nom(d, (81, 3.4), 'τ_{.min}')
    nom(d, (56, -6.4), 'τ_{.max}')
    d.fleche(pt(0, -17), pt(92, -17)); d.fleche(pt(92, -17), pt(0, -17)); nom(d, (46, -20), 'l')
    sortie(d, 'optique/o1', 'O1_6_cor_img1')

    # O1.6 : débit maximal selon la longueur (km, Mb/s)
    D = lambda l: 3.0e8 * 1.410 / (1.456 * .046 * l * 1000) / 1e6
    d, g = graphe(1.1, 140, 'l `(km)`', 'D_{.max} `(Mb·s`^{-1}`)`', larg=84.0)
    d.courbe(g, D, D(1) / 130, 1.04, ROUGE, 600)
    d.asymptote(g, (0, 100), (1.04, 100))
    l100 = D(1) / 100
    d.rappel(g, (l100, 0), (l100, 100)); point(d, g, l100, 100)
    d.repere(g, x=l100, nom='0,063'); d.repere(g, x=.5, nom='0,5'); d.repere(g, x=1, nom='1')
    d.repere(g, y=100, nom='100')
    point(d, g, 1, D(1)); d.texte(g.X(1), g.Y(D(1)) - 2.4, '6,3', 'middle')
    sortie(d, 'optique/o1', 'O1_6_cor_gr1')

    # O1.8 : réfractomètre d'Abbe
    H_, W = 30.0, 30.0 * math.tan(rad(60))
    a_, b_, c_ = (0, H_), (0, 0), (W, H_)
    g_ = (2.6, -4.5)
    b2, c2, d2 = (g_[0], g_[1]), (W + g_[0], H_ + g_[1]), (W + g_[0], g_[1])
    E = (0, 22.0)
    i = 30.0
    r = math.degrees(math.asin(math.sin(rad(i)) / math.sqrt(3)))
    u = direction(-r)
    k = math.tan(rad(30))
    t1 = E[1] / (-u[1] + u[0] * k)
    F_ = (E[0] + t1 * u[0], E[1] + t1 * u[1])
    n_ = 1.321
    r2 = math.degrees(math.asin(math.sqrt(3) * math.sin(rad(60 - r)) / n_))
    v = direction(-60 + r2)
    t2 = (k * (F_[0] - g_[0]) + g_[1] - F_[1]) / (v[1] - k * v[0])
    G = (F_[0] + t2 * v[0], F_[1] + t2 * v[1])
    Hs = (c2[0], G[1] + (c2[0] - G[0]) * u[1] / u[0])

    def prismes(d):
        solide(d, a_, b_, c_)
        liquide(d, b_, c_, c2, b2)
        solide(d, b2, d2, c2)

    d = Dessin()
    prismes(d)
    rayon(d, plus(E, 180 - i, 22), E, .55)
    tirets(d, (-20, E[1]), (9, E[1]))
    arc(d, E, 11, rad(180), rad(180 - i)); nom(d, plus(E, 180 - i / 2, 14), 'i', couleur=kc.ORANGE)
    arc(d, b_, 9, rad(90), rad(30), pointe=False); nom(d, plus(b_, 62, 11.8), 'A', couleur=kc.ORANGE)
    nom(d, a_, 'a', -2.6, 1.0); nom(d, b_, 'b', -2.8, -.8); nom(d, c2, 'c', 2.8, -.4); nom(d, d2, 'd', 2.8, -.8)
    nom(d, (14, 25), 'N'); nom(d, (42, 3.5), 'N')
    ligne(d, (48, 25.5), (60, 33)); nom(d, (60, 33), '`liquide,` n', 1.0, 1.6, 'start')
    sortie(d, 'optique/o1', 'O1_8_enon_img1')

    d = Dessin()
    prismes(d)
    rayon(d, plus(E, 180 - i, 20), E, .55)
    rayon(d, E, F_, .6); rayon_trait(d, F_, G); rayon(d, G, Hs, .5); rayon(d, Hs, plus(Hs, -i, 17), .7)
    tirets(d, (-16, E[1]), (10, E[1]))
    tirets(d, plus(F_, 120, 9), plus(F_, -60, 8))
    tirets(d, (Hs[0] - 6, Hs[1]), (Hs[0] + 16, Hs[1]))
    arc(d, E, 11, rad(180), rad(180 - i)); nom(d, plus(E, 180 - i / 2, 13.8), 'i', couleur=kc.ORANGE)
    arc(d, E, 10, 0, rad(-r)); nom(d, plus(E, -r / 2, 12.4), 'r', couleur=kc.ORANGE)
    arc(d, F_, 6, rad(120), rad(180 - r)); nom(d, plus(F_, 120 + (60 - r) / 2, 8.8), "r'", couleur=kc.ORANGE)
    arc(d, Hs, 10, 0, rad(-i)); nom(d, plus(Hs, -i / 2, 12.6), 'i', couleur=kc.ORANGE)
    nom(d, a_, 'a', -2.6, 1.0); nom(d, b_, 'b', -2.8, -.8); nom(d, c2, 'c', 2.8, -.4); nom(d, d2, 'd', 2.8, -.8)
    nom(d, (26, 24), 'N'); nom(d, (42, 1.5), 'N')
    sortie(d, 'optique/o1', 'O1_8_cor_img1')

    # O1.8 : indice en fonction de l'angle limite (ordonnée n − 1)
    ni = lambda il: math.sqrt(3) * math.sin(rad(60) - math.asin(math.sin(rad(il)) / math.sqrt(3)))
    il1 = math.degrees(math.asin(math.sqrt(3) * math.sin(rad(60) - math.asin(1 / math.sqrt(3)))))
    d, g = graphe(56, .86, 'i_{ℓ} `(°)`', 'n', x0=-68, larg=84.0, haut=48.0)
    d.courbe(g, lambda x: ni(x) - 1, -60, il1, ROUGE, 400)
    d.rappel(g, (-60, 0), (-60, ni(-60) - 1)); d.rappel(g, (-60, ni(-60) - 1), (0, ni(-60) - 1))
    d.rappel(g, (18, 0), (18, ni(18) - 1)); d.rappel(g, (0, ni(18) - 1), (18, ni(18) - 1))
    for x in (-60, 0, 18, il1):
        point(d, g, x, ni(x) - 1)
    d.repere(g, x=-60, nom='−60'); d.repere(g, x=18, nom='18'); d.repere(g, x=il1, nom='46')
    d.repere(g, y=ni(-60) - 1, nom='1,73', cote='d'); d.repere(g, y=.5, nom='1,50'); d.repere(g, y=ni(18) - 1, nom='1,32')
    d.texte(g.X(0) - 1.6, g.Y(0) - 0.8, '`1`', 'end')
    sortie(d, 'optique/o1', 'O1_8_cor_gr1')

    # O5.8 : Michelson et lampe au sodium
    d = Dessin()
    michelson(d, 14.0)
    composant(d, (-34, -6), (-34, 6), 1.2); nom(d, (-34, 6), 'S', 0, 3.4)
    rayon(d, (-34, 0), (0, 0), .5)
    rayon(d, (0, 0), (0, -24), .6)
    composant(d, (-12, -24), (12, -24), .6); nom(d, (12, -24), '(E)', 5.0, 0)
    sortie(d, 'optique/o5', 'O5_8_enon_img1')

    # O5.8 : coin d'air équivalent
    al = 12.0
    d = Dessin()
    miroir(d, (-24, 0), (44, 0), -1)
    k = math.tan(rad(al))
    virtuel(d, (-24, -24 * k), (44, 44 * k))
    disque(d, (0, 0), .9); nom(d, (0, 0), 'A_1', -.5, 4.0)
    arc(d, (0, 0), 17, 0, rad(al)); nom(d, plus((0, 0), al / 2, 20), 'α', couleur=kc.ORANGE)
    cote(d, (32, 0), (32, 32 * k), 'e', 'd')
    tirets(d, (32, 0), (32, -9)); tirets(d, (0, 0), (0, -9))
    cote(d, (0, -9), (32, -9), 'x', 'b')
    nom(d, (44, 0), 'M_1', 4.4, -.4); nom(d, (44, 44 * k), "M'_2", 4.6, .6)
    sortie(d, 'optique/o5', 'O5_8_cor_img1')

    # O5.8 : contraste en fonction de la différence de marche (mm)
    d, g = graphe(1.38, 1.25, 'δ `(mm)`', 'C', larg=86.0)
    d.courbe(g, lambda x: abs(math.cos(math.pi * x / .6)), 0, 1.32, ROUGE, 800)
    for x, s_ in ((.3, '0,30'), (.6, '0,60'), (.9, '0,90'), (1.2, '1,20')):
        d.repere(g, x=x, nom=s_)
    d.repere(g, y=1, nom='1')
    for x in (.6, 1.2):
        d.rappel(g, (x, 0), (x, 1))
    sortie(d, 'optique/o5', 'O5_8_cor_gr1')

    # O5.9 : Michelson avec cuve
    d = Dessin()
    michelson(d, 14.0)
    solide(d, (-5, 12), (5, 12), (5, 24), (-5, 24))
    rayon_trait(d, (0, 12), (0, 24))
    cote(d, (-9, 12), (-9, 24), 'e', 'g')
    nom(d, (5, 18), '`cuve`', 2.0, 0, 'start')
    composant(d, (-44, -3.5), (-30, -3.5), .5); composant(d, (-44, 3.5), (-30, 3.5), .5)
    composant(d, (-44, -3.5), (-44, 3.5), .5); composant(d, (-30, -3.5), (-30, 3.5), .5)
    nom(d, (-37, 3.5), '`laser`', 0, 3.6)
    rayon(d, (-30, 0), (0, 0), .5)
    rayon(d, (0, 0), (0, -24), .6)
    composant(d, (-12, -24), (12, -24), .6); nom(d, (12, -24), '`écran`', 2.0, 0, 'start')
    sortie(d, 'optique/o5', 'O5_9_enon_img1')

    # O5.9 : franges défilées en fonction de la pression
    d, g = graphe(1100, 34, 'P `(hPa)`', 'N')
    d.courbe(g, lambda P: 29 * (P - 113) / 900, 113, 1013, ROUGE)
    d.rappel(g, (1013, 0), (1013, 29)); d.rappel(g, (0, 29), (1013, 29))
    point(d, g, 113, 0); point(d, g, 1013, 29)
    d.repere(g, x=113, nom='113'); d.repere(g, x=1013, nom='1013'); d.repere(g, y=29, nom='29')
    sortie(d, 'optique/o5', 'O5_9_cor_gr1')

    # O5.13 : gravimètre
    d = Dessin()
    solide(d, (28, 8), (28, -8), (36, 0))
    solide(d, (-7, -30), (7, -30), (0, -37.5))
    composant(d, (-7, 7), (7, -7), .5)
    for a, b, t in (((-24, 3), (-3, 3), .5), ((-3, 3), (31, 3), .6), ((31, -3), (3, -3), .5),
                    ((-3, 3), (-3, -33), .55), ((3, -33), (3, -3), .5), ((3, -3), (3, 17), .65)):
        rayon(d, a, b, t)
    rayon_trait(d, (31, 3), (31, -3)); rayon_trait(d, (-3, -33), (3, -33))
    for a, b in (((-38, -1), (-24, -1)), ((-38, 7), (-24, 7)), ((-38, -1), (-38, 7)), ((-24, -1), (-24, 7))):
        composant(d, a, b, .5)
    nom(d, (-31, 3), '`laser`')
    solide(d, (-2, 17), (8, 17), (8, 21), (-2, 21)); nom(d, (8, 19), 'R', 3.0, 0)
    for a, b in (((-14, -14), (-5, -14)), ((-1, -14), (1, -14)), ((5, -14), (14, -14)),
                 ((-14, -14), (-14, -48)), ((-14, -48), (14, -48)), ((14, -48), (14, -14))):
        composant(d, a, b, .7)
    ligne(d, (-5, -14), (-1, -14)); ligne(d, (1, -14), (5, -14))      # hublots
    nom(d, (0, -44), '`vide`')
    nom(d, (36, 0), 'T_f', 4.2, 0); nom(d, (7, -32), 'T_m', 3.4, -2.0)
    nom(d, (7, -7), '`séparatrice`', 2.0, -3.0, 'start')
    d.fleche(pt(-24, -48), pt(-24, -10))
    nom(d, (-24, -10), 'z', -2.8, -1.0)
    tirets(d, (-24, -30), (-7, -30))
    vect(d, (22, -20), (22, -31)); nom_vecteur(d, (23.6, -26), 'g', ancre='start', couleur=kc.VIEUX_ROSE)
    sortie(d, 'optique/o5', 'O5_13_enon_img1')

    # O5.13 : signal au cours du temps (longueur d'onde exagérée)
    d, g = graphe(.235, 2.6, 't `(s)`', 'E `(u. a.)`', x0=-.235, larg=96.0, haut=36.0)
    d.courbe(g, lambda x: 1 + math.cos(2 * math.pi * 200 * x * x), -.2, .2, ROUGE, 2400)
    d.repere(g, x=-.2, nom='−0,20'); d.repere(g, x=.2, nom='0,20')
    sortie(d, 'optique/o5', 'O5_13_cor_gr1')

    # O6.10 : réseau sous incidence normale
    d = Dessin()
    for k in range(-5, 6):
        composant(d, (0, 4 * k - 1.3), (0, 4 * k + 1.3), 1.0)
    for y in (-10, -2, 6, 14):
        rayon(d, (-24, y), (-.6, y), .6)
    tirets(d, (0, 2), (40, 2))
    O = (0, 2)
    for a in (25, 0, -25):
        rayon(d, O, plus(O, a, 34), .75)
    arc(d, O, 15, 0, rad(25)); nom(d, plus(O, 12.5, 18), 'θ', couleur=kc.ORANGE)
    nom(d, plus(O, 25, 34), '+1', 3.4, 1.0); nom(d, plus(O, 0, 40), '0', 2.6, 0); nom(d, plus(O, -25, 34), '−1', 3.4, -1.0)
    cote(d, (4, -20), (4, -16), 'a', 'd')
    sortie(d, 'optique/o6', 'O6_10_enon_img1')

    # O6.10 : angle de l'ordre 1 selon le pas (µm, rad)
    d, g = graphe(5.4, 1.9, 'a `(µm)`', 'θ_1 `(rad)`', larg=86.0, haut=60.0)
    d.courbe(g, lambda a: math.asin(min(1, .400 / a)), .400, 5.0, VIOLET, 800)
    d.courbe(g, lambda a: math.asin(min(1, .750 / a)), .750, 5.0, ROUGE, 800)
    a2 = .400 / math.sin(.10)
    d.asymptote(g, (0, .10), (5.0, .10))
    d.rappel(g, (.75, 0), (.75, math.pi / 2)); d.rappel(g, (a2, 0), (a2, .10))
    point(d, g, .75, math.pi / 2); point(d, g, a2, .10)
    d.repere(g, x=.75, nom='0,75'); d.repere(g, x=2, nom='2'); d.repere(g, x=a2, nom='4,0')
    d.repere(g, y=math.pi / 2, nom='π/2'); d.repere(g, y=.10, nom='0,10'); d.repere(g, y=1, nom='1')
    d.texte(g.X(1.5), g.Y(.66), '`750 nm`', 'start', COURBES[ROUGE])
    d.texte(g.X(.86), g.Y(.165), '`400 nm`', 'start', COURBES[VIOLET])
    sortie(d, 'optique/o6', 'O6_10_cor_gr1')

    # O6.11 : monochromateur
    ii, th = 33.4, 12.0
    d = Dessin()
    for k in range(-5, 6):
        composant(d, (0, 4 * k - 1.3), (0, 4 * k + 1.3), 1.0)
    yy = 24 * math.tan(rad(th))      # chaque rayon diffracté part d'un point éclairé
    for y in (yy, 0, -yy):
        rayon(d, plus((-.5, y), 180 - ii, 24), (-.5, y), .55)
    tirets(d, (-30, 0), (58, 0)); nom(d, (60.5, 0), 'z')
    arc(d, (0, 0), 6.4, rad(180), rad(180 - ii)); nom(d, plus((0, 0), 180 - ii / 2, 9.0), 'i', couleur=kc.ORANGE)
    f = 22.0
    yf = f * math.tan(rad(th))
    lentille(d, 24, 16); nom(d, (24, -16), 'L', 0, -3.4)
    xF = 24 + f
    for y0 in (0.0, -24 * math.tan(rad(th))):
        h = y0 + 24 * math.tan(rad(th))
        rayon(d, (0, y0), (24, h), .6); rayon(d, (24, h), (xF, yf), .6)
    arc(d, (0, 0), 15, 0, rad(th)); nom(d, plus((0, 0), th / 2, 18), 'θ', couleur=kc.ORANGE)
    composant(d, (xF, 1.4), (xF, 15), .7); composant(d, (xF, -15), (xF, -1.4), .7)
    nom(d, (xF, 0), "F'", -3.0, -3.0); nom(d, (xF, -15), '`fente`', 0, -3.4)
    disque(d, (xF, yf), .7)
    fx(d, (xF + 6, -10), (xF + 6, 13)); nom(d, (xF + 6, 13), 'x', 0, 2.8)
    rotation(d, (-18, -12), 4.0, rad(-40), rad(80)); nom(d, (-18, -12), '+')
    sortie(d, 'optique/o6', 'O6_11_enon_img1')

    # O6.11 : deux taches dans le plan focal, devant la fente (µm)
    d, g = graphe(84, 1.35, 'x `(µm)`', None, x0=-68, larg=104.0, haut=38.0)
    fond_fente = [g.P(-50, 0), g.P(50, 0), g.P(50, 1.12), g.P(-50, 1.12)]
    fond(d, kc.poly(fond_fente, color='none', closed=True, fill=kc.FOND_SOLIDE))

    def tache(x0):
        def I(x):
            u = math.pi * (x - x0) / 5.5
            return 1.0 if abs(u) < 1e-9 else (math.sin(u) / u) ** 2
        return I

    d.courbe(g, tache(0), -40, 40, ROUGE, 1200)
    d.courbe(g, tache(55.5), 34, 78, VIOLET, 800)
    d.repere(g, x=-50, nom='−50'); d.repere(g, x=50, nom='50')
    d.texte(g.X(-32), g.Y(.9), '`fente`', 'middle')
    d.texte(g.X(3), g.Y(1.02), 'λ_0', 'start', COURBES[ROUGE])
    d.texte(g.X(59), g.Y(1.02), 'λ_0 + `0,28 nm`', 'start', COURBES[VIOLET])
    d.texte(g.X(-68) + 1.0, g.Y(1.35) + 2.2, '`intensité`', 'start')
    sortie(d, 'optique/o6', 'O6_11_cor_gr1')


# ------------------------------------------------------------ thermodynamique
def zone(d, pts, teinte):
    """Région colorée sans contour."""
    fond(d, kc.poly([pt(*p) for p in pts], color='none', closed=True, fill=teinte))


def parois(d, pts, epais=.7):
    for a, b in zip(pts, pts[1:]):
        composant(d, a, b, epais)


def ballon(d, gaz=True):
    """Enveloppe ouverte en bas, centre (0, 10), rayon 18, et sa nacelle."""
    bord = [plus((0, 10), a, 18) for a in range(-50, 231, 5)]
    contour = [(-5, -16)] + bord[::-1] + [(5, -16)]
    zone(d, contour, kc.FOND_SOLIDE)
    parois(d, contour)
    for x in (-4.0, 4.0):
        ligne(d, (x, -16.5), (x, -26))
    solide(d, (-6, -26), (6, -26), (6, -34), (-6, -34))


@lot
def thermo():
    # T2.19 : montgolfière
    d = Dessin()
    ballon(d)
    nom(d, (0, 17), "`air à` T'")
    nom(d, (0, 8), 'V_0')
    nom(d, (34, 20), '`air extérieur`', 0, 0, 'middle')
    nom(d, (34, 13), 'T, P')
    fx(d, (-32, -34), (-32, 26)); nom(d, (-32, 26), 'z', -2.8, 1.0)
    ligne(d, (-36, -34), (36, -34)); hachures(d, -36, -8, -34, -1); hachures(d, 8, 36, -34, -1)
    sortie(d, 'thermodynamique/t2', 'T2_19_enon_img1')

    d = Dessin()
    ballon(d)
    disque(d, (0, 10), .9)
    vect(d, (0, 10), (0, 40), kc.VIEUX_ROSE); nom_vecteur(d, (0, 36), 'Π', 3.4, 0, 'start', couleur=kc.VIEUX_ROSE)
    vect(d, (0, 10), (0, -11.9), kc.VIEUX_ROSE)      # poids : 0,73 Π
    nom(d, (2.0, -5), "m'", 0, 0, 'start', couleur=kc.VIEUX_ROSE); nom_vecteur(d, (7.0, -5), 'g', ancre='start', couleur=kc.VIEUX_ROSE)
    disque(d, (0, -30), .9)
    vect(d, (0, -30), (0, -38.2), kc.VIEUX_ROSE)     # poids : 0,27 Π
    nom(d, (2.0, -36), 'M_0', 0, 0, 'start', couleur=kc.VIEUX_ROSE); nom_vecteur(d, (8.0, -36), 'g', ancre='start', couleur=kc.VIEUX_ROSE)
    sortie(d, 'thermodynamique/t2', 'T2_19_cor_img1')

    # T2.19 : force ascensionnelle du ballon-sonde
    z0 = 8.31 * 290 / (.029 * 9.81) / 1000
    zp, H = z0 * math.log(4), z0 * math.log(1.0e5 / (250 * 8.31 / (.025 * 1200) * 290))

    def F(z):
        if z <= zp:
            return (.025 * 1.0e5 * 300 / (8.31 * 290) - 250) * 9.81
        return (.025 * 1.0e5 * math.exp(-z / z0) * 1200 / (8.31 * 290) - 250) * 9.81

    d, g = graphe(15.5, 760, 'z `(km)`', 'f `(N)`', larg=86.0, haut=42.0)
    d.courbe(g, F, 0, H, ROUGE, 700)
    d.rappel(g, (zp, 0), (zp, F(0)))
    point(d, g, zp, F(0)); point(d, g, H, 0)
    d.repere(g, x=zp, nom='11,7'); d.repere(g, x=H, nom='13,6'); d.repere(g, x=5, nom='5'); d.repere(g, y=F(0), nom='600')
    sortie(d, 'thermodynamique/t2', 'T2_19_cor_gr1')

    # T2.22 : manomètre différentiel
    def appareil(d, n1, ni, n2):
        zone(d, [(-36, 0), (-36, n1), (-8, n1), (-8, 0), (-20, 0), (-20, ni), (-24, ni), (-24, 0)], kc.FOND_REGION)
        zone(d, [(-24, ni), (-20, ni), (-20, -30), (20, -30), (20, 0), (8, 0), (8, n2), (36, n2), (36, 0), (24, 0), (24, -34), (-24, -34)], kc.FOND_ASTRE)
        parois(d, [(-36, 25), (-36, 0), (-24, 0), (-24, -34), (24, -34), (24, 0), (36, 0), (36, 25)])
        parois(d, [(-8, 25), (-8, 0), (-20, 0), (-20, -30), (20, -30), (20, 0), (8, 0), (8, 25)])
        ligne(d, (-36, n1), (-8, n1)); ligne(d, (8, n2), (36, n2)); ligne(d, (-24, ni), (-20, ni))
        nom(d, (-22, 6), '`(1)`'); nom(d, (22, 4), '`(2)`')

    d = Dessin()
    appareil(d, 18, -10, 13)
    tirets(d, (-46, -10), (-25, -10)); tirets(d, (-19, -10), (19, -10)); tirets(d, (25, -10), (46, -10))
    tirets(d, (-46, 18), (-37, 18)); tirets(d, (37, 13), (46, 13))
    cote(d, (-43, -10), (-43, 18), 'h_1', 'g')
    cote(d, (43, -10), (43, 13), 'h_2', 'd')
    nom(d, (-22, 22), 'P_0'); nom(d, (22, 22), 'P_0')
    cote(d, (-36, 29), (-8, 29), 'S_1', 'h'); cote(d, (8, 29), (36, 29), 'S_2', 'h')
    nom(d, (0, -39), '`tube de section` s')
    sortie(d, 'thermodynamique/t2', 'T2_22_enon_img1')

    d = Dessin()
    appareil(d, 13, -20, 18)
    tirets(d, (-46, 18), (-37, 18)); tirets(d, (-36, 18), (-8, 18))
    tirets(d, (-46, 13), (-37, 13))
    tirets(d, (8, 13), (36, 13)); tirets(d, (37, 13), (46, 13)); tirets(d, (37, 18), (46, 18))
    tirets(d, (-34, -10), (-25, -10)); tirets(d, (-24, -10), (-20, -10)); tirets(d, (-34, -20), (-25, -20))
    cote(d, (-43, 13), (-43, 18), '', 'g'); nom(d, (-49.5, 15.5), '`Δ`h_1')
    cote(d, (43, 13), (43, 18), '', 'd'); nom(d, (49.5, 15.5), '`Δ`h_2')
    cote(d, (-30, -20), (-30, -10), '', 'g'); nom(d, (-35, -15), '`Δ`h')
    nom(d, (-22, 22), 'P_0 + `Δ`P'); nom(d, (22, 22), 'P_0')
    sortie(d, 'thermodynamique/t2', 'T2_22_cor_img1')

    # T2.22 : sensibilité selon l'écart des masses volumiques (mm/Pa)
    sig = lambda r: (lambda x: 1000 / (9.8 * (x + r * (2 * 995 + x))))
    d, g = graphe(66, 8.6, 'ρ_2 − ρ_1 `(kg·m`^{-3}`)`', 'σ `(mm·Pa`^{-1}`)`', larg=80.0, haut=50.0)
    d.courbe(g, sig(1 / 50), 0, 62, VIOLET, 500)
    d.courbe(g, sig(1 / 150), 0, 62, ROUGE, 500)
    d.rappel(g, (15, 0), (15, sig(1 / 150)(15)))
    for r in (1 / 50, 1 / 150):
        point(d, g, 15, sig(r)(15))
    d.repere(g, x=15, nom='15'); d.repere(g, x=60, nom='60')
    d.repere(g, y=sig(1 / 150)(0), nom='7,7'); d.repere(g, y=sig(1 / 50)(0), nom='2,6')
    d.texte(g.X(9), g.Y(5.4), 'S_1 = S_2 = `150` s', 'start', COURBES[ROUGE])
    d.texte(g.X(34), g.Y(sig(1 / 50)(34)) + 4.6, 'S_1 = S_2 = `50` s', 'start', COURBES[VIOLET])
    sortie(d, 'thermodynamique/t2', 'T2_22_cor_gr1')

    # T8.14 : cheminée et panache
    d = Dessin()
    xs = [70 * (i / 90) ** 2 for i in range(91)]
    haut_ = [(x, 30 + 2.0 * math.sqrt(x)) for x in xs]
    bas_ = [(x, 30 - 2.0 * math.sqrt(x)) for x in xs]
    zone(d, haut_ + bas_[::-1], kc.FOND_REGION)
    for courbe_ in (haut_, bas_):
        for a, b in zip(courbe_, courbe_[1:]):
            ligne(d, a, b)
    solide(d, (-3, 0), (3, 0), (2, 30), (-2, 30))
    disque(d, (0, 30), .8)
    ligne(d, (-30, 0), (78, 0)); hachures(d, -30, 76, 0, -1)
    fx(d, (78, 0), (88, 0)); nom(d, (88, 0), 'x', 1.0, 2.8)
    tirets(d, (0, 31), (0, 48)); fx(d, (0, 48), (0, 56)); nom(d, (0, 56), 'z', 3.0, -.5)
    nom(d, (0, 0), 'O', 0, -5.2)
    cote(d, (-9, 0), (-9, 30), 'H', 'g')
    tirets(d, (-10, 30), (-3, 30))
    vect(d, (-30, 44), (-14, 44), kc.PRUNE); nom_vecteur(d, (-22, 46.5), 'U', couleur=kc.PRUNE)
    nom(d, (46, 30), '`panache`')
    sortie(d, 'thermodynamique/t8', 'T8_14_enon_img1')

    def cs(x):                                   # x en km, résultat en µg/m3
        x = max(x, .05) * 1000
        return 32.6e6 / (2 * math.pi * x * 18) * math.exp(-180 ** 2 * 3 / (36 * x))

    d, g = graphe(21.5, 46, 'x `(km)`', 'c_{s} `(µg·m`^{-3}`)`', larg=90.0, haut=48.0)
    d.courbe(g, cs, .05, 20.6, ROUGE, 1200)
    d.asymptote(g, (0, 37.6), (20.6, 37.6))
    d.rappel(g, (2.7, 0), (2.7, cs(2.7)))
    point(d, g, 2.7, cs(2.7))
    d.repere(g, x=2.7, nom='2,7'); d.repere(g, x=10, nom='10'); d.repere(g, x=20, nom='20')
    d.repere(g, y=10, nom='10'); d.repere(g, y=20, nom='20')
    d.texte(g.X(3.6), g.Y(40.4), '`39,3`', 'start')
    d.texte(g.X(20.6), g.Y(37.6) - 1.2, '`seuil : 37,6`', 'end')
    sortie(d, 'thermodynamique/t8', 'T8_14_cor_gr1')

    # T8.16 : modèle de Kelvin
    d = Dessin()
    zone(d, [(0, 0), (70, 0), (70, -34), (0, -34)], kc.FOND_REGION)
    composant(d, (0, 0), (70, 0), .7)
    fx(d, (8, 0), (8, -38)); nom(d, (8, -38), 'z', -3.0, 1.0)
    nom(d, (8, 0), '0', -3.0, 1.4)
    nom(d, (44, 4), '`surface à` T_{S}')
    nom(d, (44, -18), '`à` t = 0, T = T_0')
    sortie(d, 'thermodynamique/t8', 'T8_16_enon_img1')

    d, g = graphe(9.0, 1.18, 'z', '|j_{th}|', larg=80.0, haut=46.0)
    d.courbe(g, lambda u: math.exp(-u * u / 4), 0, 8.4, ROUGE, 500)
    d.courbe(g, lambda u: .5 * math.exp(-u * u / 16), 0, 8.4, VIOLET, 500)
    d.texte(g.X(1.15), g.Y(.86), 't_1', 'start', COURBES[ROUGE])
    d.texte(g.X(4.4), g.Y(.22), 't_2 = `4` t_1', 'start', COURBES[VIOLET])
    sortie(d, 'thermodynamique/t8', 'T8_16_cor_gr1')


if __name__ == '__main__':
    for n in sys.argv[1:] or LOTS:
        LOTS[n]()
        print('lot', n, 'fait')
