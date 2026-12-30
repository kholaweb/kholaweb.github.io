"""Figures du lot 30-3 (29 décembre 2026) : EM7.6 à EM7.9, EM8.8.

    py -X utf8 contenu/figures_19.py [lot ...]
"""
import io, os, sys

RACINE = os.path.dirname(os.path.abspath(__file__))
_src = io.open(os.path.join(RACINE, 'figures_17.py'), encoding='utf-8').read()
exec(_src[:_src.index('# =============================================================== T9.2')])


def cercle(d, o, r, couleur=None, largeur=.45, tirets=False):
    c = [pt(o[0] + r * math.cos(2 * math.pi * i / 90), o[1] + r * math.sin(2 * math.pi * i / 90)) for i in range(91)]
    d.brut(kc.poly(c, color=couleur or kc.PRUNE, width=largeur), *c)


def courant_z(d, p, sortant, r=1.5):
    """Symbole d'un courant perpendiculaire à la figure."""
    if sortant:
        cercle_noir(d, p[0], p[1], r)
        disque(d, p, .3)
    else:
        cercle_noir(d, p[0], p[1], r)
        k = r * .7
        segment(d, (p[0] - k, p[1] - k), (p[0] + k, p[1] + k))
        segment(d, (p[0] - k, p[1] + k), (p[0] + k, p[1] - k))


def trait(d, a, b, couleur=None, largeur=.45):
    segment(d, a, b, couleur=couleur or kc.PRUNE, largeur=largeur)


def pointe_sur(d, p, sens, couleur=None):
    """Tête de flèche posée en p, dans la direction sens (repère y vers le haut)."""
    q = pt(*p)
    d.brut(kc.head(q, (sens[0], -sens[1]), couleur or kc.PRUNE), q, q)


def courbe_libre(d, g, pts, couleur, n=1):
    for f, a, b in pts:
        d.courbe(g, f, a, b, couleur, 300)


# =============================================================== EM7.6
@lot
def em7_6():
    d = Dessin()
    fleche_noire(d, (-30, 0), (32, 0))
    nom(d, (32, 0), 'r', dx=1.8, ancre='start')
    fleche_noire(d, (0, -20), (0, 24))
    nom(d, (0, 24), 'z', dy=2.6)
    for y in (-14.5, -9.5, -4.5, 4.5, 9.5, 14.5):
        for k in range(3):
            x = 11 + 3.6 * k
            courant_z(d, (x, y), False)
            courant_z(d, (-x, y), True)
    for x in (9.2, 20.0):
        for s in (1, -1):
            segment(d, (s * x, -17.5), (s * x, 17.5), tirets=True)
    segment(d, (9.2, -17.5), (9.2, -23))
    segment(d, (20.0, -17.5), (20.0, -28))
    for x1, n_, y in ((9.2, 'R_1', -23), (20.0, 'R_2', -28)):
        d.brut(kc.arrow(pt(0, y), pt(x1, y), color=kc.ORANGE, width=.25), pt(0, y), pt(x1, y))
        nom(d, (x1 + 3.6, y), n_, couleur=kc.ORANGE)
    sortie(d, 'electromagnetisme/em7', 'EM7_6_enon_img1')

    d = Dessin()
    plein(d, [(-28, -7), (28, -7), (28, 7), (-28, 7)], '#EEEEEE')
    for y in (-7, 7):
        trait(d, (-28, y), (28, y), '#666666', .25)
    for x in (-22, -14, -6, 10, 18):
        courant_z(d, (x, 3.2), True)
        courant_z(d, (x, -3.2), True)
    fleche_noire(d, (-32, 0), (34, 0))
    nom(d, (34, 0), 'y', dx=1.8, ancre='start')
    fleche_noire(d, (2, -15), (2, 17))
    nom(d, (2, 17), 'z', dy=2.6)
    nom(d, (2, 7), 'e/2', dx=4.6, dy=2.4)
    nom(d, (2, -7), '−e/2', dx=5.6, dy=-2.6)
    sortie(d, 'electromagnetisme/em7', 'EM7_6_enon_img2')

    d, g = graphe(3.3, 1.2, 'r/R', 'B/B(R)', larg=74.0, haut=40.0)
    d.courbe(g, lambda x: x, 0, 1, ROUGE, 100)
    d.courbe(g, lambda x: 1 / x, 1, 3.1, ROUGE, 300)
    d.rappel(g, (1, 0), (1, 1))
    d.rappel(g, (0, 1), (1, 1))
    for x in (1, 2, 3):
        d.repere(g, x=x, nom=str(x))
    d.repere(g, y=1, nom='1')
    sortie(d, 'electromagnetisme/em7', 'EM7_6_cor_gr1')

    d, g = graphe(2.9, 1.3, 'r', 'B/B(0)', larg=74.0, haut=40.0)
    d.courbe(g, lambda x: 1.0, 0, 1, ROUGE, 10)
    d.courbe(g, lambda x: 2 - x, 1, 2, ROUGE, 10)
    d.courbe(g, lambda x: 0.0, 2, 2.7, ROUGE, 10)
    d.rappel(g, (1, 0), (1, 1))
    d.repere(g, x=1, nom='R_1')
    d.repere(g, x=2, nom='R_2')
    d.repere(g, y=1, nom='1')
    sortie(d, 'electromagnetisme/em7', 'EM7_6_cor_gr2')

    d, g = graphe(2.1, 1.5, 'z/e', '2B_y/μ_0je', y0=-1.5, x0=-2.0, larg=74.0, haut=46.0)
    d.courbe(g, lambda x: max(-1.0, min(1.0, -2 * x)), -1.9, 1.9, ROUGE, 760)
    d.rappel(g, (-.5, 0), (-.5, 1))
    d.rappel(g, (.5, 0), (.5, -1))
    d.repere(g, x=-.5, nom='−0,5')
    d.repere(g, x=.5, nom='0,5', cote='h')
    d.repere(g, y=1, nom='1')
    d.repere(g, y=-1, nom='−1')
    sortie(d, 'electromagnetisme/em7', 'EM7_6_cor_gr3')


# =============================================================== EM7.7
@lot
def em7_7():
    d = Dessin()
    rx, ry, H = 11.0, 3.2, 22.0

    def ellipse(y, a0, a1, tirets=False):
        c = [pt(rx * math.cos(a0 + (a1 - a0) * i / 60), y + ry * math.sin(a0 + (a1 - a0) * i / 60)) for i in range(61)]
        if tirets:
            for i in range(0, len(c) - 1, 5):
                q = c[i:i + 4]
                d.brut(kc.poly(q, color=kc.PRUNE, width=.45), *q)
        else:
            d.brut(kc.poly(c, color=kc.PRUNE, width=.45), *c)

    ellipse(H, 0, 2 * math.pi)
    ellipse(-H, math.pi, 2 * math.pi)
    ellipse(-H, 0, math.pi, True)
    for s in (1, -1):
        trait(d, (s * rx, -H), (s * rx, H))
    segment(d, (0, -H), (0, H), tirets=True)
    segment(d, (0, -H - 9), (0, -H - ry))
    fleche_noire(d, (0, H), (0, H + 14))
    nom(d, (0, H + 14), 'z', dy=2.6)
    # rotation : sens direct autour de Oz
    c = [pt(5.0 * math.cos(a), H + 8 + 1.8 * math.sin(a)) for a in [math.radians(t) for t in range(130, 411, 5)]]
    d.brut(kc.poly(c, color=kc.ORANGE, width=.35), *c)
    a = math.radians(410)
    v = (-5.0 * math.sin(a), -1.8 * math.cos(a))
    n = math.hypot(*v)
    d.brut(kc.head(c[-1], (v[0] / n, v[1] / n), kc.ORANGE), c[-1], c[-1])
    nom(d, (5.0, H + 8), 'ω_0', dx=3.6, couleur=kc.ORANGE)
    segment(d, (0, -6), (rx, -6))
    nom(d, (rx / 2, -6), 'a', dy=2.4)
    sortie(d, 'electromagnetisme/em7', 'EM7_7_enon_img1')

    d, g = graphe(1.8, 1.35, 'r/a', 'B/B(0)', larg=74.0, haut=40.0)
    d.courbe(g, lambda x: 1 - x * x, 0, 1, ROUGE, 200)
    d.courbe(g, lambda x: 0.0, 1, 1.7, ROUGE, 10)
    d.courbe(g, lambda x: 1.0, 0, 1, VIOLET, 10)
    d.rappel(g, (1, 0), (1, 1))
    nommer(d, g, .06, .52, '`volume`', COURBES[ROUGE])
    nommer(d, g, .4, 1.14, '`surface`', COURBES[VIOLET])
    d.repere(g, x=1, nom='1')
    d.repere(g, y=1, nom='1')
    sortie(d, 'electromagnetisme/em7', 'EM7_7_cor_gr1')


# =============================================================== EM7.8
@lot
def em7_8():
    d = Dessin()
    O = (0.0, 0.0)
    R1, R2, R3 = 7.0, 17.0, 22.0
    gris = '#DDDDDD'

    def disque_plein(r, teinte):
        plein(d, [(r * math.cos(2 * math.pi * i / 90), r * math.sin(2 * math.pi * i / 90)) for i in range(91)], teinte)

    disque_plein(R3, gris)
    disque_plein(R2, '#FFFFFF')
    disque_plein(R1, gris)
    for r in (R1, R2, R3):
        cercle(d, O, r)
    courant_z(d, (-3.0, -2.0), True)
    nom(d, (0.6, -3.6), 'I', dx=1.2)
    for a in (200, 270, 340):
        t = math.radians(a)
        courant_z(d, (19.5 * math.cos(t), 19.5 * math.sin(t)), False)
    for a, r, n_ in ((105, R1, 'R_1'), (55, R2, 'R_2'), (20, R3, 'R_3')):
        t = math.radians(a)
        p = (r * math.cos(t), r * math.sin(t))
        fleche_noire(d, O, p)
        nom(d, (p[0] * 1.0 + 3.4 * math.cos(t) * (r == R3), p[1] + 3.4 * math.sin(t) * (r == R3)), n_,
            dx=(-3.0 if a == 105 else 0 if r == R3 else 1.0), dy=(-2.6 if a == 105 else 0 if r == R3 else -3.4))
    disque(d, O, .5)
    sortie(d, 'electromagnetisme/em7', 'EM7_8_enon_img1')

    d, g = graphe(3.8, 1.2, 'r/R_1', 'B/B(R_1)', larg=78.0, haut=42.0)

    def B(x):
        if x <= 1:
            return x
        if x <= 2.5:
            return 1 / x
        if x <= 3:
            return (9 - x * x) / (9 - 6.25) / x
        return 0.0

    d.courbe(g, B, 0, 3.6, ROUGE, 900)
    for x in (1, 2.5):
        d.rappel(g, (x, 0), (x, B(x)))
    d.rappel(g, (0, 1), (1, 1))
    d.repere(g, x=1, nom='1')
    d.repere(g, x=2.5, nom='2,5')
    d.repere(g, x=3, nom='3')
    d.repere(g, y=1, nom='1')
    sortie(d, 'electromagnetisme/em7', 'EM7_8_cor_gr1')


# =============================================================== EM7.9
@lot
def em7_9():
    d = Dessin()
    rx, ry = 6.0, 18.0
    O = (0.0, 0.0)
    M = (30.0, 9.0)
    droite = [pt(rx * math.cos(math.pi * (i / 45 - .5)), ry * math.sin(math.pi * (i / 45 - .5))) for i in range(46)]
    gauche = [pt(-rx * math.cos(math.pi * (i / 45 - .5)), ry * math.sin(math.pi * (i / 45 - .5))) for i in range(46)]
    d.brut(kc.poly(droite, color=kc.PRUNE, width=.55), *droite)     # moitié arrière, derrière l'axe
    fleche_noire(d, (-16, 0), (46, 0))
    d.brut(kc.poly(gauche, color=kc.PRUNE, width=.55), *gauche)
    nom(d, (46, 0), 'z', dx=1.8, ancre='start')
    pointe_sur(d, (-5.66, 5.0), (-.1, -1))
    nom(d, (-rx, 7.0), 'I', dx=-3.0)
    segment(d, O, (0, ry))
    nom(d, (0, ry / 2 + 2), 'R', dx=2.4, ancre='start')
    segment(d, (M[0], 0), M, tirets=True)
    nom(d, (M[0], M[1] / 2), 'r', dx=2.2, ancre='start')
    disque(d, O, .5)
    nom(d, O, 'O', dx=2.0, dy=-3.0)
    disque(d, M, .5)
    nom(d, M, 'M', dy=3.2)
    nom(d, (M[0], 0), 'z', dy=-3.2)
    sortie(d, 'electromagnetisme/em7', 'EM7_9_enon_img1')

    d, g = graphe(3.4, 1.25, 'z/R', 'B/B_0', x0=-3.2, larg=80.0, haut=40.0)
    d.courbe(g, lambda x: (1 + x * x) ** -1.5, -3.0, 3.0, ROUGE, 600)
    for x, n_ in ((-2, '−2'), (-1, '−1'), (1, '1'), (2, '2')):
        d.repere(g, x=x, nom=n_)
    d.rappel(g, (-.7, 1), (0, 1))
    nommer(d, g, -1.05, .97, '1', '#000000')
    sortie(d, 'electromagnetisme/em7', 'EM7_9_cor_gr1')

    def exact(x, n=600):
        s = 0.0
        for i in range(n):
            t = (i + .5) * 2 * math.pi / n
            s += (1 - x * math.cos(t)) / (1 - 2 * x * math.cos(t) + x * x) ** 1.5
        return s / n

    d, g = graphe(.68, .45, 'r/R', 'B_z/B_0 − 1', larg=74.0, haut=42.0)
    d.courbe(g, lambda x: exact(x) - 1, 0, .5, ROUGE, 120)
    d.courbe(g, lambda x: .75 * x * x, 0, .6, VIOLET, 200)
    nommer(d, g, .33, .17, '`exact`', COURBES[ROUGE])
    nommer(d, g, .53, .17, '`ordre 2`', COURBES[VIOLET])
    for x, n_ in ((.2, '0,2'), (.4, '0,4'), (.6, '0,6')):
        d.repere(g, x=x, nom=n_)
    for y, n_ in ((.2, '0,2'), (.4, '0,4')):
        d.repere(g, y=y, nom=n_)
    sortie(d, 'electromagnetisme/em7', 'EM7_9_cor_gr2')


# =============================================================== EM8.8
@lot
def em8_8():
    d = Dessin()
    fleche_noire(d, (-8, 0), (50, 0))
    nom(d, (50, 0), 'x', dx=1.8, ancre='start')
    fleche_noire(d, (0, -26), (0, 26))
    nom(d, (0, 26), 'z', dy=2.6)
    trait(d, (0, -24), (0, 23), largeur=.6)
    pointe_sur(d, (0, 14), (0, 1))
    nom(d, (0, 14), 'I', dx=-3.2)
    xa, xb, h = 20.0, 36.0, 15.0
    for p, q in (((xa, -h), (xa, h)), ((xa, h), (xb, h)), ((xb, h), (xb, -h)), ((xb, -h), (xa, -h))):
        trait(d, p, q)
    pointe_sur(d, (xa, 7), (0, 1))
    pointe_sur(d, (30, h), (1, 0))
    pointe_sur(d, (xb, -7), (0, -1))
    pointe_sur(d, (26, -h), (-1, 0))
    nom(d, (xb, -7), 'I', dx=3.2)
    C = ((xa + xb) / 2, 0)
    disque(d, C, .6)
    nom(d, C, 'C', dy=-3.2)
    nom(d, (0, 0), 'O', dx=-2.8, dy=-2.8)
    y = 20.0
    d.brut(kc.arrow(pt((xa + xb) / 2, y), pt(xb, y), color=kc.ORANGE, width=.25), pt(xa, y), pt(xb, y))
    d.brut(kc.arrow(pt((xa + xb) / 2, y), pt(xa, y), color=kc.ORANGE, width=.25), pt(xa, y), pt(xb, y))
    nom(d, ((xa + xb) / 2, y), 'a', dy=2.6, couleur=kc.ORANGE)
    x = 42.0
    d.brut(kc.arrow(pt(x, 2), pt(x, h), color=kc.ORANGE, width=.25), pt(x, -h), pt(x, h))
    d.brut(kc.arrow(pt(x, -2), pt(x, -h), color=kc.ORANGE, width=.25), pt(x, -h), pt(x, h))
    nom(d, (x, 7), 'c', dx=2.4, couleur=kc.ORANGE)
    sortie(d, 'electromagnetisme/em8', 'EM8_8_enon_img1')

    d = Dessin()
    fleche_noire(d, (-24, 0), (26, 0))
    nom(d, (26, 0), 'x', dx=1.8, ancre='start')
    fleche_noire(d, (0, -22), (0, 24))
    nom(d, (0, 24), 'y', dy=2.6)
    a, b = 10.0, 15.0
    for p, q in (((a, -b), (a, b)), ((a, b), (-a, b)), ((-a, b), (-a, -b)), ((-a, -b), (a, -b))):
        trait(d, p, q)
    pointe_sur(d, (a, 8), (0, 1))
    pointe_sur(d, (-4, b), (-1, 0))
    pointe_sur(d, (-a, -8), (0, -1))
    nom(d, (a, 8), 'I', dx=3.2)
    nom(d, (0, 0), 'O', dx=-2.8, dy=-2.8)
    disque(d, (0, 0), .6)
    vect(d, (15, -11), (25, -11), kc.ACIER)
    nom_vecteur(d, (20, -11), 'B', dy=-4.4, couleur=kc.ACIER)
    y = 19.5
    d.brut(kc.arrow(pt(2, y), pt(a, y), color=kc.ORANGE, width=.25), pt(-a, y), pt(a, y))
    d.brut(kc.arrow(pt(-2, y), pt(-a, y), color=kc.ORANGE, width=.25), pt(-a, y), pt(a, y))
    nom(d, (-5, y), 'a', dy=2.6, couleur=kc.ORANGE)
    x = -15.0
    d.brut(kc.arrow(pt(x, 2), pt(x, b), color=kc.ORANGE, width=.25), pt(x, -b), pt(x, b))
    d.brut(kc.arrow(pt(x, -2), pt(x, -b), color=kc.ORANGE, width=.25), pt(x, -b), pt(x, b))
    nom(d, (x, 7), 'b', dx=-2.6, couleur=kc.ORANGE)
    sortie(d, 'electromagnetisme/em8', 'EM8_8_enon_img2')

    d = Dessin()                                  # vue suivant Oy : bobine tournée de phi
    fleche_noire(d, (-22, 0), (26, 0))
    nom(d, (26, 0), 'x', dx=1.8, ancre='start')
    fleche_noire(d, (0, -16), (0, 26))
    nom(d, (0, 26), 'z', dy=2.6)
    f = math.radians(35)
    u = (math.cos(f), -math.sin(f))               # trace du plan de la bobine
    n = (math.sin(f), math.cos(f))
    trait(d, (-12 * u[0], -12 * u[1]), (12 * u[0], 12 * u[1]), largeur=.9)
    vect(d, (0, 0), (20 * n[0], 20 * n[1]))
    nom_vecteur(d, (20 * n[0], 20 * n[1]), 'ℳ', dx=3.4, couleur=kc.VIEUX_ROSE)
    arc(d, (0, 0), 9.0, math.pi / 2, math.pi / 2 - f, 'φ', ecart=2.6)
    vect(d, (12, -11), (24, -11), kc.ACIER)
    nom_vecteur(d, (18, -11), 'B', dy=-4.4, couleur=kc.ACIER)
    cercle_noir(d, -18, 18, 2.0)
    k = 1.4
    segment(d, (-18 - k, 18 - k), (-18 + k, 18 + k))
    segment(d, (-18 - k, 18 + k), (-18 + k, 18 - k))
    nom(d, (-18, 18), 'y', dx=3.8)
    disque(d, (0, 0), .6)
    nom(d, (0, 0), 'O', dx=-2.8, dy=-2.8)
    sortie(d, 'electromagnetisme/em8', 'EM8_8_cor_fig1')


for nom_lot in (sys.argv[1:] or LOTS):
    LOTS[nom_lot]()
    print('lot', nom_lot, 'fait')
