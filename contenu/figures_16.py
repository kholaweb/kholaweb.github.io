"""Figures du lot M1.12, M2.13, MF5.3, MF5.5, MF5.6.

    py -X utf8 contenu/figures_16.py [lot ...]
"""
import io, os, sys

RACINE = os.path.dirname(os.path.abspath(__file__))
_moi, __file__ = __file__, os.path.join(RACINE, 'mecanique', 'm9', 'figures_M9.py')
ICI = os.path.dirname(__file__)
_source = io.open(os.path.join(ICI, 'figures_M9.py'), encoding='utf-8').read()
exec(_source.split('# M9.1 : ascenseur')[0])
__file__ = _moi
colorer(globals(), vecteurs=('N', 'g'), vitesses=('v',), materiels=(), unitaires=())

# module d'aide commun aux lots récents : graphes, pointes, sortie
_f7 = io.open(os.path.join(RACINE, 'figures_7.py'), encoding='utf-8').read()
_aide = _f7[_f7.index('ROUGE, OCRE, ORANGE_C'):_f7.index('# =============================================================== E3.14')]
exec(_aide)


def cercle(d, x, y, r):
    q = pt(x, y)
    d.brut(kc.circle(q, r, color='#000', width=.25), (q[0] - r, q[1] - r), (q[0] + r, q[1] + r))


def parametre(d, g, xs, ys, couleur):
    d.brut(g.points(xs, ys, COURBES[couleur]), *[g.P(x, y) for x, y in zip(xs, ys)])


# =============================================================== M1.12 freinages
@lot
def m1_12():
    d, g = graphe(16.5, 22.0, 't (`s`)', 'v (`m·s`^{−1})', larg=80.0, haut=52.0)
    for f, coul, lab, x, y in ((lambda t: 20 * math.exp(-.1 * t), ROUGE, 'n = 1', 15.4, 3.2),
                               (lambda t: 20 / (1 + .1 * t), VIOLET, 'n = 2', 15.4, 8.2),
                               (lambda t: 20 * (1 + .3 * t) ** (-1 / 3), OCRE, 'n = 4', 15.4, 11.4)):
        d.courbe(g, f, 0, 15, coul, 500)
        nommer(d, g, x, y, lab, COURBES[coul])
    for x in (5, 10, 15):
        d.repere(g, x=x, nom=str(x))
    for y in (10, 20):
        d.repere(g, y=y, nom=str(y))
    sortie(d, 'mecanique/m1', 'M1_12_cor_gr1')

    d, g = graphe(17.0, 262.0, 't (`s`)', 'x (`m`)', larg=86.0, haut=60.0)
    for f, coul, lab, x, y in ((lambda t: 200 * (1 - math.exp(-.1 * t)), ROUGE, 'n = 1', 15.4, 150.0),
                               (lambda t: 200 * math.log(1 + .1 * t), VIOLET, 'n = 2', 15.4, 184.0),
                               (lambda t: ((1 + .3 * t) ** (2 / 3) - 1) / (2 * 1.25e-5 * 400), OCRE, 'n = 4', 15.4, 232.0)):
        d.courbe(g, f, 0, 15, coul, 500)
        nommer(d, g, x, y, lab, COURBES[coul])
    d.asymptote(g, (0, 200), (15, 200))
    d.rappel(g, (0, 150), (13.86, 150))
    for t in (9.84, 11.17, 13.86):
        d.rappel(g, (t, 0), (t, 150))
    for t in (5, 10, 15):
        d.repere(g, x=t, nom=str(t))
    for y in (150, 200):
        d.repere(g, y=y, nom=str(y))
    sortie(d, 'mecanique/m1', 'M1_12_cor_gr2')


# =============================================================== M2.13 sphère
@lot
def m2_13():
    R = 21.0
    for dedans, nom_ in ((True, 'M2_13_enon_img1'), (False, 'M2_13_enon_img2')):
        d = Dessin()
        cercle(d, 0, 0, R)
        ligne(d, (0, -R), (0, R), True)
        th = math.radians(52 if dedans else 40)
        a0 = -math.pi / 2 if dedans else math.pi / 2
        a1 = a0 + th
        M = (R * math.cos(a1), R * math.sin(a1))
        ligne(d, (0, 0), M, True)
        arc(d, (0, 0), 8.0, a0, a1, 'θ', 2.6)
        d.point(pt(0, 0), 'C', 'g' if not dedans else 'g', 1.8)
        nom(d, (0, -R), 'O' if dedans else 'A', 0.0, -3.4)
        nom(d, (0, R), 'A' if dedans else 'O', 0.0, 3.4)
        u = (math.cos(a1), math.sin(a1))
        if dedans:
            vect(d, M, (M[0] - 9.5 * u[0], M[1] - 9.5 * u[1]))
            nom_vecteur(d, (M[0] - 6.5 * u[0], M[1] - 6.5 * u[1]), 'N', dx=3.0, dy=2.2)
        else:
            vect(d, M, (M[0] + 11 * u[0], M[1] + 11 * u[1]))
            nom_vecteur(d, (M[0] + 11 * u[0], M[1] + 11 * u[1]), 'N', dx=-3.2)
        disque(d, M, 1.4)
        nom(d, M, 'M', 3.6 if dedans else -1.0, -1.6 if dedans else -4.0)
        vect(d, (R + 9, 8), (R + 9, -4))
        nom_vecteur(d, (R + 9, 2), 'g', dx=2.8)
        sortie(d, 'mecanique/m2', nom_)

    # trajectoire : la bille quitte la sphère puis suit une parabole
    d = Dessin()
    cercle(d, 0, 0, R)
    ligne(d, (0, -R), (0, R), True)
    th0 = math.acos(-2 / 3)
    M0 = (R * math.sin(th0), -R * math.cos(th0))
    trace(d, [(R * math.sin(th0 * k / 100), R * math.cos(th0 * k / 100)) for k in range(101)], ROUGE)
    x0, z0 = math.sin(th0), -math.cos(th0)
    v = math.sqrt(2 * 9.81 / 3)
    pts, t = [], 0.0
    while t < 2:
        x = x0 + math.cos(th0) * v * t
        z = z0 + math.sin(th0) * v * t - 9.81 * t * t / 2
        if t > .02 and x * x + z * z >= 1:
            break
        pts.append((R * x, -R * z))
        t += .002
    trace(d, pts, VIOLET)
    ligne(d, (0, 0), M0, True)
    arc(d, (0, 0), 7.0, -math.pi / 2, -math.pi / 2 + th0, 'θ_0', 3.0)
    disque(d, M0, 1.2)
    d.point(pt(0, 0), 'C', 'g', 1.8)
    nom(d, (0, -R), 'O', 0.0, -3.4)
    nom(d, (0, R), 'A', 0.0, 3.4)
    nom(d, M0, 'M_0', 4.6, 0.6)
    sortie(d, 'mecanique/m2', 'M2_13_cor_gr1')

    d, g = graphe(196, 5.6, 'θ (`degrés`)', 'N / mg', y0=-2.4, larg=86.0, haut=56.0)
    for f, coul, x0_, x1_ in ((lambda x: 2 + 3 * math.cos(math.radians(x)), ROUGE, 131.81, 180.0),
                              (lambda x: 3 * math.cos(math.radians(x)) - 2, VIOLET, 48.19, 90.0)):
        d.courbe(g, f, 0, x0_, coul, 500)
        pas = (x1_ - x0_) / 17
        for k in range(9):
            d.courbe(g, f, x0_ + 2 * k * pas, x0_ + (2 * k + 1) * pas, coul, 12)
    nommer(d, g, 60, 4.2, '`intérieur`', COURBES[ROUGE])
    nommer(d, g, 70, -1.5, '`extérieur`', COURBES[VIOLET])
    for x in (48, 132):
        d.repere(g, x=x, nom=str(x))
    d.repere(g, x=180, nom='180', cote='h')
    for y in (-2, 1, 5):
        d.repere(g, y=y, nom=('−' if y < 0 else '') + str(abs(y)))
    sortie(d, 'mecanique/m2', 'M2_13_cor_gr2')


# =============================================================== MF5.3 deux liquides
@lot
def mf5_3():
    d = Dessin()
    hachures(d, -4, 58, 16, 1)
    hachures(d, -4, 58, -16, -1)
    d.fleche(pt(0, -21), pt(0, 24))
    nom(d, (0, 24), 'z', 2.6, 0.0)
    d.fleche(pt(-6, 0), pt(66, 0))
    nom(d, (66, 0), 'x', 1.0, -3.2)
    nom(d, (27, 8), '`liquide` 1  (ρ_1, η_1)')
    nom(d, (27, -8), '`liquide` 2  (ρ_2, η_2)')
    nom(d, (-7, 16), 'b/2', -2.0)
    nom(d, (-7, -16), '−b/2', -2.0)
    nom(d, (-7, 8), 'P_e', -2.0)
    nom(d, (60, 8), 'P_s', 2.0)
    ligne(d, (52, -16), (52, 16), True)
    nom(d, (52, -16), 'x = l', 0.0, -5.2)
    nom(d, (0, -16), 'x = 0', 6.5, -5.2)
    sortie(d, 'mecanique/mf5', 'MF5_3_enon_img1')

    d, g = graphe(2.45, 1.22, '8η_1 v / (G b^2)', '2z / b', y0=-1.22, larg=100.0, haut=60.0)
    for e2, coul, lab, x, z in ((1.0, ROUGE, 'η_2 = η_1', 1.04, .28), (5.0, VIOLET, 'η_2 = 5 η_1', .33, -.50),
                                (.2, OCRE, 'η_2 = η_1 / 5', 1.95, -.72)):
        D = .5 * (e2 - 1) / (e2 + 1)
        B = 1 / (1 + e2)
        zs = [-1 + k / 100 for k in range(201)]
        vs = [2 * (B + D / (1.0 if z_ >= 0 else e2) * z_ - z_ * z_ / (2 * (1.0 if z_ >= 0 else e2))) for z_ in zs]
        parametre(d, g, vs, zs, coul)
        nommer(d, g, x, z, lab, COURBES[coul])
    d.asymptote(g, (0, 1), (2.45, 1))
    d.asymptote(g, (0, -1), (2.45, -1))
    for x in (1, 2):
        d.repere(g, x=x, nom=str(x))
    for y in (-1, 1):
        d.repere(g, y=y, nom=('−' if y < 0 else '') + '1')
    sortie(d, 'mecanique/mf5', 'MF5_3_cor_gr1')


# =============================================================== MF5.5 film incliné
@lot
def mf5_5():
    d = Dessin()
    al = math.radians(28)
    u = (math.cos(al), math.sin(al))
    n = (-math.sin(al), math.cos(al))

    def P(s, h=0.0):
        return (s * u[0] + h * n[0], s * u[1] + h * n[1])

    barre(d, P(0), P(56))
    ligne(d, P(0, 8), P(56, 8))
    ligne(d, (0, 0), (30, 0), True)
    arc(d, (0, 0), 15.0, 0, al, 'α', 2.8)
    d.fleche(pt(*P(0)), pt(*P(-11)))
    nom(d, P(-11), 'x', -2.4, 0.0)
    d.fleche(pt(*P(46)), pt(*P(46, 20)))
    nom(d, P(46, 20), 'y', 2.8, 0.0)
    d.fleche(pt(*P(40, 4)), pt(*P(40, 8)))
    d.fleche(pt(*P(40, 4)), pt(*P(40, 0)))
    nom(d, P(40, 4), 'e', -3.2, .6)
    vect(d, P(30, 4), P(17, 4), kc.PRUNE)
    nom_vecteur(d, P(23.5, 4), 'v', dy=3.4)
    nom(d, P(30, 15), 'P_0')
    vect(d, (2, 34), (2, 22))
    nom_vecteur(d, (2, 28), 'g', dx=2.8)
    sortie(d, 'mecanique/mf5', 'MF5_5_enon_img1')

    d, g = graphe(1.25, 1.22, 'v / v_{.max}', 'y / e', larg=72.0, haut=46.0)
    ys = [k / 200 for k in range(201)]
    parametre(d, g, [y * (2 - y) for y in ys], ys, ROUGE)
    d.asymptote(g, (0, 1), (1.12, 1))
    d.asymptote(g, (2 / 3, 0), (2 / 3, 1))
    nommer(d, g, .69, .16, 'v_{.moy}', '#000')
    for x in (1,):
        d.repere(g, x=x, nom=str(x))
    d.repere(g, y=1, nom='1')
    sortie(d, 'mecanique/mf5', 'MF5_5_cor_gr1')


# =============================================================== MF5.6 sang
@lot
def mf5_6():
    d = Dessin()
    ligne(d, (-6, 17), (66, 17))
    ligne(d, (-6, -17), (66, -17))
    rect(d, 14, -8, 46, 8)
    d.fleche(pt(-10, 0), pt(74, 0))
    nom(d, (74, 0), 'z', 1.0, -3.2)
    for y in (-4.5, 4.5):
        vect(d, (4, y), (14, y))
        vect(d, (56, y), (46, y))
    nom(d, (4, 4.5), 'P_e', -3.4, 0.0)
    nom(d, (56, 4.5), 'P_s', 3.4, 0.0)
    for x in (33, 21):
        vect(d, (x + 9, 10.6), (x, 10.6))
    nom_vecteur(d, (37, 12.6), 'F', dy=.6)
    d.fleche(pt(24, 0), pt(24, 8))
    d.fleche(pt(24, 8), pt(24, 0))
    nom(d, (24, 4), 'r', 2.8, 0.0)
    d.fleche(pt(63, 0), pt(63, 17))
    d.fleche(pt(63, 17), pt(63, 0))
    nom(d, (63, 10), 'R', 2.8, 0.0)
    ligne(d, (14, -8), (14, -23), True)
    ligne(d, (46, -8), (46, -23), True)
    d.fleche(pt(30, -21.5), pt(14, -21.5))
    d.fleche(pt(30, -21.5), pt(46, -21.5))
    nom(d, (30, -21.5), 'l', 0.0, 2.6)
    sortie(d, 'mecanique/mf5', 'MF5_6_cor_img0')

    d, g = graphe(108, 1.18, 'a (`µm`)', 'η / C', larg=80.0, haut=48.0)
    d.courbe(g, lambda a: (a / (a + 9.0)) ** 2, 0, 100, ROUGE, 800)
    d.asymptote(g, (0, 1), (100, 1))
    d.rappel(g, (10, 0), (10, (10 / 19) ** 2))
    d.rappel(g, (0, (10 / 19) ** 2), (10, (10 / 19) ** 2))
    d.repere(g, y=1, nom='1')
    d.repere(g, y=(10 / 19) ** 2, nom='0,28')
    for x in (10, 50, 100):
        d.repere(g, x=x, nom=str(x))
    sortie(d, 'mecanique/mf5', 'MF5_6_cor_gr1')


for nom_lot in (sys.argv[1:] or LOTS):
    LOTS[nom_lot]()
    print('lot', nom_lot, 'fait')
