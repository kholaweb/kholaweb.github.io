"""Figures du lot 40-1 (30 décembre 2026) : ondes électromagnétiques, EM11.14 à EM11.19.

    py -X utf8 contenu/figures_23.py [lot ...]
"""
import io, os, sys

RACINE = os.path.dirname(os.path.abspath(__file__))
_src = io.open(os.path.join(RACINE, 'figures_19.py'), encoding='utf-8').read()
exec(_src[:_src.index('# =============================================================== EM7.6')])

CH = 'electromagnetisme/em11'


def fr(v):
    return ('%g' % v).replace('.', ',').replace('-', '−')


def point(d, g, x, y):
    d.brut(kc.point(g.P(x, y), 1.1), g.P(x, y), g.P(x, y))


def ligne(d, pts, couleur, largeur=.5, tirets=False):
    for a, b in zip(pts, pts[1:]):
        segment(d, a, b, couleur=couleur, largeur=largeur, tirets=tirets)


def teinte(d, x0, y0, x1, y1):
    d.corps.insert(0, kc.rect(x0, -y1, x1 - x0, y1 - y0, color='none', fill=kc.FOND_SOLIDE))


def fleche_c(d, a, b, couleur, largeur=.35):
    d.brut(kc.arrow(pt(*a), pt(*b), color=couleur, width=largeur), pt(*a), pt(*b))


def rayon_c(d, a, b, t=.55, couleur=None):
    couleur = couleur or kc.ACIER
    segment(d, a, b, couleur=couleur, largeur=.3)
    v = (b[0] - a[0], b[1] - a[1])
    n = math.hypot(*v)
    pointe_sur(d, (a[0] + t * v[0], a[1] + t * v[1]), (v[0] / n, v[1] / n), couleur)


def interface_verticale(d, milieu, champ, gauche=-62, droite=52, axe='x'):
    """Interface en x = 0 : vide à gauche, milieu à droite ; champ électrique vertical."""
    teinte(d, 0, -26, droite - 6, 26)
    segment(d, (0, -26), (0, 26), couleur='#000', largeur=.5)
    fleche_noire(d, (gauche, 0), (droite, 0))
    nom(d, (droite, 0), axe, dx=2.6)
    for x0, x1, y, n_ in ((-38, -20, 14, '`incidente`'), (-20, -38, -14, '`réfléchie`'), (16, 34, 14, '`transmise`')):
        fleche_noire(d, (x0, y), (x1, y))
        nom(d, ((x0 + x1) / 2, y), n_, dy=3.4)
    fleche_c(d, (-50, 6), (-50, 22), kc.ACIER)
    nom_vecteur(d, (-50, 22), 'E_{i}', dy=3.4, couleur=kc.ACIER)
    nom(d, (-16, 24), '`vide`')
    nom(d, (24, 24), milieu)
    nom(d, (0, 0), 'O', dx=-3.0, dy=-3.4)
    fleche_noire(d, (-58, -24), (-58, -8))
    nom(d, (-58, -8), champ, dy=3.2)


@lot
def em11_14():
    d = Dessin()
    interface_verticale(d, '`métal`', 'z')
    sortie(d, CH, 'EM11_14_enon_img1')

    d, g = graphe(4.6, 1.18, 'x/δ', 'ℰ(x)/ℰ(0)')
    d.courbe(g, lambda u: math.exp(-u), 0, 4.4, ROUGE, 300)
    d.repere(g, y=1, nom='1')
    for x, v in ((1, '0,37'), (3, '0,05')):
        d.rappel(g, (x, 0), (x, math.exp(-x)))
        d.rappel(g, (0, math.exp(-x)), (x, math.exp(-x)))
        d.repere(g, x=x, nom=str(x))
        d.repere(g, y=math.exp(-x), nom=v)
    sortie(d, CH, 'EM11_14_cor_gr1')


@lot
def em11_15():
    d = Dessin()
    fleche_noire(d, (0, 0), (54, 0))
    nom(d, (54, 0), 'x', dx=2.6)
    fleche_noire(d, (0, 0), (0, 46))
    nom(d, (0, 46), 'y', dx=-2.8)
    for a, b in (((0, 0), (30, 0)), ((30, 0), (30, 30)), ((30, 30), (0, 30)), ((0, 30), (0, 0))):
        segment(d, a, b, couleur=kc.PRUNE, largeur=.7)
    q = pt(15, 15)
    d.brut(kc.sortant(q, color=kc.PRUNE), pt(12.5, 12.5), pt(17.5, 17.5))
    nom_vecteur(d, (15, 15), 'u_{z}', dx=5.4)
    nom(d, (0, 0), 'O', dx=-3.0, dy=-3.4)
    nom(d, (30, 0), 'a', dy=-3.6)
    nom(d, (0, 30), 'a', dx=-3.0)
    fleche_c(d, (-14, 4), (-14, 22), kc.ACIER)
    nom_vecteur(d, (-14, 22), 'E', dy=3.4, couleur=kc.ACIER)
    fleche_noire(d, (38, 36), (52, 36))
    nom(d, (45, 36), '`propagation`', dy=3.4)
    sortie(d, CH, 'EM11_15_enon_img1')

    d, g = graphe(2.25, 1.2, 'a/λ', 'e_{.max}/(2NaE_0)', larg=104.0)
    d.courbe(g, lambda u: abs(math.sin(math.pi * u)), 0, 2.15, ROUGE, 500)
    d.repere(g, y=1, nom='1')
    d.rappel(g, (0, 1), (.5, 1))
    d.rappel(g, (1 / 3, 0), (1 / 3, math.sin(math.pi / 3)))
    d.repere(g, x=1 / 3, nom='0,33')
    point(d, g, 1 / 3, math.sin(math.pi / 3))
    for x in (1, 2):
        d.repere(g, x=x, nom=str(x))
    d.repere(g, x=.5, nom='0,5')
    d.repere(g, x=1.5, nom='1,5')
    sortie(d, CH, 'EM11_15_cor_gr1')


@lot
def em11_16():
    d = Dessin()
    teinte(d, -36, 0, 36, 26)
    segment(d, (-36, 0), (36, 0), couleur='#000', largeur=.5)
    fleche_noire(d, (36, 0), (46, 0))
    nom(d, (46, 0), 'x', dx=2.6)
    segment(d, (0, -24), (0, 24), tirets=True)
    fleche_noire(d, (0, 24), (0, 32))
    nom(d, (0, 32), 'z', dx=2.8)
    i = math.radians(40)
    n = math.sqrt(1 - (6.9 / 12) ** 2)
    rt = math.asin(math.sin(i) / n)
    A = (-30 * math.sin(i), -30 * math.cos(i))
    B = (30 * math.sin(i), -30 * math.cos(i))
    C = (30 * math.sin(rt), 30 * math.cos(rt))
    rayon_c(d, A, (0, 0))
    rayon_c(d, (0, 0), B)
    rayon_c(d, (0, 0), C, .65)
    d.brut(kc.angle(pt(0, 0), 11.0, -90, -90 - 40, lettre='i', dl=14.0), pt(-12, -15), pt(0, 0))
    d.brut(kc.angle(pt(0, 0), 11.0, 90, 90 - math.degrees(rt), lettre='i′', dl=14.5), pt(0, 0), pt(14, 16))
    nom(d, A, '`incidente`', dx=-9.0)
    nom(d, B, '`réfléchie`', dx=9.0)
    nom(d, C, '`transmise`', dx=9.0)
    nom(d, (-25, 18), '`ionosphère`')
    nom(d, (-27, -8), '`vide`')
    nom(d, (0, 0), 'O', dx=-3.0, dy=2.6)
    sortie(d, CH, 'EM11_16_enon_img1')

    def R(u):
        if u <= 1:
            return 1.0
        m = math.sqrt(1 - 1 / u ** 2)
        return ((1 - m) / (1 + m)) ** 2

    d, g = graphe(3.1, 1.2, 'ω/ω_{.p}', '')
    d.courbe(g, R, 0, 1, ROUGE, 100)
    d.courbe(g, R, 1, 3.0, ROUGE, 500)
    d.courbe(g, lambda u: 1 - R(u), 0, 1, VIOLET, 100)
    d.courbe(g, lambda u: 1 - R(u), 1, 3.0, VIOLET, 500)
    nommer(d, g, .45, 1.09, 'R', COURBES[ROUGE])
    nommer(d, g, 2.4, .80, 'T', COURBES[VIOLET])
    nommer(d, g, 2.4, .12, 'R', COURBES[ROUGE])
    nommer(d, g, .45, .08, 'T', COURBES[VIOLET])
    d.repere(g, y=1, nom='1')
    d.rappel(g, (1, 0), (1, 1))
    for x in (1, 2, 3):
        d.repere(g, x=x, nom=str(x))
    sortie(d, CH, 'EM11_16_cor_gr1')

    d = Dessin()
    h = 30.0
    teinte(d, -8, h, 136, h + 18)
    segment(d, (-8, h), (136, h), couleur='#000', largeur=.3)
    segment(d, (-8, 0), (136, 0), couleur='#000', largeur=.8)
    n = .818
    xl = h * math.tan(math.radians(54.9))
    # sous l'angle limite : l'onde traverse en s'écartant de la verticale
    a = math.radians(35)
    xa = h * math.tan(a)
    ra = math.asin(math.sin(a) / n)
    rayon_c(d, (0, 0), (xa, h), couleur=kc.ORANGE)
    rayon_c(d, (xa, h), (xa + 16 * math.tan(ra), h + 16), couleur=kc.ORANGE)
    # à l'angle limite et au-delà : retour au sol
    for ang in (54.9, 65.0):
        x = h * math.tan(math.radians(ang))
        rayon_c(d, (0, 0), (x, h))
        rayon_c(d, (x, h), (2 * x, 0))
    disque(d, (0, 0), .8)
    nom(d, (0, 0), '`émetteur`', dy=-3.8)
    segment(d, (0, 0), (0, 24), tirets=True)
    d.brut(kc.arc(pt(0, 0), 13.0, 90, 90 - 54.9, color=kc.ACIER, width=.25, fleche=True), pt(0, 0), pt(14, 14))
    nom(d, (16.5 * math.cos(math.radians(72)), 16.5 * math.sin(math.radians(72))), 'i_ℓ', couleur=kc.ACIER)
    fleche_noire(d, (-4, h / 2), (-4, h))
    fleche_noire(d, (-4, h / 2), (-4, 0))
    nom(d, (-4, h / 2), 'h', dx=-3.0)
    fleche_noire(d, (xl, -9), (0, -9))
    fleche_noire(d, (xl, -9), (2 * xl, -9))
    segment(d, (0, -6), (0, -11), largeur=.2)
    segment(d, (2 * xl, -1), (2 * xl, -11), largeur=.2)
    nom(d, (xl, -9), 'D_{.min}', dy=-3.6)
    nom(d, (100, h + 11), '`ionosphère`')
    sortie(d, CH, 'EM11_16_cor_fig1')


@lot
def em11_17():
    d = Dessin()
    L = 44.0
    for x in (0, L):
        teinte(d, x - (2.4 if x == 0 else 0), -26, x + (0 if x == 0 else 2.4), 26)
        segment(d, (x, -26), (x, 26), couleur=kc.PRUNE, largeur=.8)
    fleche_noire(d, (-14, -30), (60, -30))
    nom(d, (60, -30), 'z', dx=2.6)
    for x, n_ in ((0, '−ℓ'), (L, '0')):
        segment(d, (x, -29), (x, -31), largeur=.2)
        nom(d, (x, -30), n_, dy=-3.6)
    y, dy = 18.0, 7.0
    pts = [(0, y)]
    for k_ in range(5):
        pts.append((L if k_ % 2 == 0 else 0, y - (k_ + 1) * dy))
    for a, b in zip(pts, pts[1:]):
        rayon_c(d, a, b, .5)
    rayon_c(d, (-13, 20.1), (0, y), .5)
    nom_vecteur(d, (-13, 20.1), 'E_{i}', dx=-3.6, couleur=kc.ACIER)
    nom(d, (22, 21), '`vide`')
    sortie(d, CH, 'EM11_17_enon_img1')

    def I(R):
        return lambda u: (1 - R) ** 2 / (1 + R * R - 2 * R * math.cos(math.pi * u))

    d, g = graphe(4.5, 1.2, 'φ/π', 'I/I_{.max}', larg=86.0)
    d.courbe(g, I(.20), 0, 4.3, VIOLET, 500)
    d.courbe(g, I(.96), 0, 4.3, ROUGE, 3000)
    nommer(d, g, 1.0, .25, 'R = 0,20', COURBES[VIOLET])
    nommer(d, g, 2.9, .92, 'R = 0,96', COURBES[ROUGE])
    d.repere(g, y=1, nom='1')
    for x in (1, 2, 3, 4):
        d.repere(g, x=x, nom=str(x))
    sortie(d, CH, 'EM11_17_cor_gr1')


@lot
def em11_18():
    d = Dessin()
    interface_verticale(d, '`plasma`', 'y', axe='z')
    sortie(d, CH, 'EM11_18_enon_img1')

    s = .70
    n2 = math.sqrt(1 / s ** 2 - 1)
    phi = 2 * math.atan(n2)

    def E(u):
        if u < 0:
            return 2 * abs(math.cos(math.pi * u + phi / 2))
        return 2 * s * math.exp(-n2 * math.pi * u)

    d, g = graphe(1.6, 2.5, 'k_0z/π', 'ℰ/E_0', x0=-2.6, larg=88.0)
    d.courbe(g, E, -2.5, 1.5, ROUGE, 1600)
    for y, n_ in ((2, '2'), (2 * s, '1,4')):
        segment(d, (g.P(0, y)[0] - .7, -g.P(0, y)[1]), (g.P(0, y)[0] + .7, -g.P(0, y)[1]), largeur=.25)
        nommer(d, g, .2, y + .02, n_, '#000')
    for x in (-2, -1, 1):
        d.repere(g, x=x, nom=fr(x))
    nommer(d, g, -1.9, 2.3, '`vide`', '#000')
    nommer(d, g, .8, 2.3, '`plasma`', '#000')
    sortie(d, CH, 'EM11_18_cor_gr1')


@lot
def em11_19():
    d = Dessin()
    teinte(d, -30, 12, 30, 34)
    segment(d, (-30, 12), (30, 12), couleur='#000', largeur=.3)
    segment(d, (-30, -24), (30, -24), couleur='#000', largeur=.8)
    fleche_c(d, (-6, -23), (-6, 6), kc.ORANGE)
    nom_vecteur(d, (-6, -8), 'k', dx=-3.2)
    fleche_noire(d, (-24, -18), (-24, -4))
    nom(d, (-24, -4), 'z', dy=3.2)
    fleche_noire(d, (-24, -18), (-10, -18))
    nom(d, (-10, -18), 'x', dy=3.0)
    fleche_c(d, (-20, 22), (8, 22), kc.ACIER)
    nom_vecteur(d, (8, 22), 'B_0', dx=4.0, couleur=kc.ACIER)
    fleche_c(d, (10, -10), (24, -10), kc.ACIER)
    nom_vecteur(d, (24, -10), 'E_{.//}', dx=4.6, couleur=kc.ACIER)
    q = pt(14, -1)
    d.brut(kc.entrant(q, color=kc.ACIER), pt(11.5, -3.5), pt(16.5, 1.5))
    nom_vecteur(d, (14, -1), 'E_{.⊥}', dx=6.4, couleur=kc.ACIER)
    nom(d, (19, 30), '`ionosphère`')
    nom(d, (19, -28), '`sol`')
    sortie(d, CH, 'EM11_19_enon_img1')

    wp, wc = 1.0, .6
    a = wp ** 2 + wc ** 2

    def f(u):                                   # u = ω²/ωp²
        return ((u - 1) ** 2 - wc ** 2 * u) / (u - a)

    u1 = ((math.sqrt(wc ** 2 + 4) - wc) / 2) ** 2
    u2 = ((math.sqrt(wc ** 2 + 4) + wc) / 2) ** 2
    d, g = graphe(3.1, 2.4, 'ω^2/ω_{.p}^2', 'k^2c^2/ω_{.p}^2', y0=-2.2, larg=86.0, haut=56.0)
    u_haut = next(u for u in (i / 1000 for i in range(int(a * 1000) - 1, 0, -1)) if f(u) <= 2.35)
    u_bas = next(u for u in (i / 1000 for i in range(int(a * 1000) + 1, 3000)) if f(u) >= -2.15)
    d.courbe(g, f, 0, u_haut, ROUGE, 600)
    d.courbe(g, f, u_bas, 3.0, ROUGE, 600)
    segment_g = lambda p, q: d.rappel(g, p, q)
    d.courbe(g, lambda u: u - 1, 0, 3.0, VIOLET, 100)
    segment_g((a, -2.1), (a, 2.3))
    for u, n_ in ((u1, 'ω_1^2'), (u2, 'ω_2^2')):
        point(d, g, u, 0)
    nommer(d, g, u1 - .14, .34, 'ω_1^2', '#000')
    nommer(d, g, u2 + .14, -.34, 'ω_2^2', '#000')
    nommer(d, g, a + .05, 2.12, 'ω_{.p}^2+ω_{.c}^2', '#000')
    nommer(d, g, 2.85, 1.45, '`sans champ`', COURBES[VIOLET])
    sortie(d, CH, 'EM11_19_cor_gr1')


@lot
def em11_20():
    d = Dessin()
    ex, ey, ez = (1.0, -.25), (-.5, .5), (0.0, 1.0)

    def P(x, y, z):
        return (x * ex[0] + y * ey[0] + z * ez[0], x * ex[1] + y * ey[1] + z * ez[1])

    for v, n_ in (((34, 0, 0), 'x'), ((0, 34, 0), 'y'), ((0, 0, 34), 'z')):
        fleche_noire(d, (0, 0), P(*v))
        nom(d, P(*[c * 1.09 for c in v]), n_)
    n = P(2 / 3, 2 / 3, 1 / 3)
    E = P(1 / math.sqrt(2), -1 / math.sqrt(2), 0)
    B = P(*(c / math.sqrt(18) for c in (1, 1, -4)))
    for v, n_, L, c in ((n, 'n', 44, kc.ORANGE), (E, 'E', 30, kc.ACIER), (B, 'B', 30, kc.ACIER)):
        q = (L * v[0], L * v[1])
        fleche_c(d, (0, 0), q, c, .45)
        h = math.hypot(*q)
        nom_vecteur(d, (q[0] + 3.4 * q[0] / h, q[1] + 3.4 * q[1] / h), n_, couleur=c)
    nom(d, (0, 0), 'O', dx=-3.4, dy=-2.2)
    sortie(d, CH, 'EM11_20_cor_fig1')


@lot
def em11_21():
    d = Dessin()

    def P(x, y, z):
        return (z - .6 * y, x - .4 * y)

    for x in (0, 26):
        c = [pt(*P(x, y, z)) for y, z in ((0, 0), (0, 70), (26, 70), (26, 0))]
        fond(d, kc.poly(c, color='none', fill=kc.FOND_SOLIDE, closed=True))
        d.brut(kc.poly(c, color=kc.PRUNE, width=.3, closed=True), *c)
    fleche_noire(d, (0, 0), P(0, 0, 86))
    nom(d, P(0, 0, 86), 'z', dx=2.8)
    fleche_noire(d, (0, 0), P(40, 0, 0))
    nom(d, P(40, 0, 0), 'x', dx=-2.8)
    fleche_noire(d, (0, 0), P(0, 40, 0))
    nom(d, P(0, 40, 0), 'y', dx=-2.8)
    nom(d, (0, 0), 'O', dx=3.0, dy=2.6)
    nom(d, P(26, 0, 0), 'a', dx=-3.0, dy=1.6)
    fleche_c(d, P(13, 0, 34), P(13, 18, 34), kc.ACIER, .45)
    nom_vecteur(d, P(13, 18, 34), 'E', dx=-3.0, couleur=kc.ACIER)
    fleche_c(d, P(9, 0, 46), P(9, 0, 64), kc.ORANGE, .45)
    nom_vecteur(d, P(9, 0, 55), 'k', dy=3.0, couleur=kc.ORANGE)
    sortie(d, CH, 'EM11_21_enon_img1')

    d, g = graphe(3.4, 3.6, 'ka/π', 'ωa/(πc)', haut=56.0)
    d.courbe(g, lambda u: math.sqrt(1 + u * u), 0, 3.2, ROUGE, 300)
    d.courbe(g, lambda u: math.sqrt(4 + u * u), 0, 2.75, VIOLET, 300)
    d.courbe(g, lambda u: u, 0, 3.2, '#000', 10) if False else d.rappel(g, (0, 0), (3.2, 3.2))
    for y in (1, 2):
        d.repere(g, y=y, nom=str(y))
    for x in (1, 2, 3):
        d.repere(g, x=x, nom=str(x))
    nommer(d, g, 3.24, 3.32, 'n = 1', COURBES[ROUGE])
    nommer(d, g, 1.5, 3.0, 'n = 2', COURBES[VIOLET])
    nommer(d, g, 2.1, 1.7, 'ω = kc', '#000')
    sortie(d, CH, 'EM11_21_cor_gr1')


def disques(d, y, rx=22.0, ry=4.6):
    q = pt(0, y)
    d.brut(kc.ellipse(q, rx, ry, color=kc.PRUNE, width=.5, fill=kc.FOND_SOLIDE), pt(-rx, y - ry), pt(rx, y + ry))


@lot
def em9_9():
    d = Dessin()
    disques(d, -12)
    for x in (-12, 0, 12):
        fleche_c(d, (x, -10), (x, 6), kc.ACIER, .35)
    disques(d, 12)
    nom_vecteur(d, (12, -2), 'E', dx=3.4, couleur=kc.ACIER)
    ligne(d, [(0, 16.6), (0, 24), (46, 24), (46, 6)], '#000', .3)
    ligne(d, [(46, -6), (46, -24), (0, -24), (0, -16.6)], '#000', .3)
    for a_, b_ in (((43.5, -6), (48.5, -6)), ((48.5, -6), (48.5, 6)), ((48.5, 6), (43.5, 6)), ((43.5, 6), (43.5, -6))):
        segment(d, a_, b_, largeur=.3)
    nom(d, (46, 0), 'R', dx=6.0)
    pointe_sur(d, (22, -24), (-1, 0), '#000')
    nom(d, (22, -24), 'i', dy=-3.6)
    fleche_noire(d, (-18, 9), (-18, -9))
    nom(d, (-18, 0), 'U', dx=-3.2)
    fleche_noire(d, (-34, -26), (-34, 28))
    nom(d, (-34, 28), 'z', dx=-2.8)
    segment(d, (0, 12), (22, 12), largeur=.2, tirets=True)
    nom(d, (13, 12), 'a', dy=2.4)
    nom(d, (-26, 12), '−Q')
    nom(d, (-26, -12), '+Q')
    sortie(d, 'electromagnetisme/em9', 'EM9_9_enon_img1')

    d = Dessin()
    disques(d, -18, 30, 7)
    disques(d, 18, 30, 7)
    fleche_c(d, (-20, -8), (-20, 8), kc.ACIER, .4)
    nom_vecteur(d, (-20, 8), 'E', dx=-3.4, couleur=kc.ACIER)
    c = [pt(12 * math.cos(2 * math.pi * i / 90), 3.6 * math.sin(2 * math.pi * i / 90)) for i in range(91)]
    d.brut(kc.poly(c, color=kc.ACIER, width=.35), *c)
    pointe_sur(d, (12 * math.cos(4.36), 3.6 * math.sin(4.36)), (-.996, .109), kc.ACIER)
    nom_vecteur(d, (-8, -6.4), 'B', couleur=kc.ACIER)
    for s_ in (1, -1):
        fleche_c(d, (24 * s_, 0), (40 * s_, 0), kc.ORANGE, .45)
    nom_vecteur(d, (40, 0), 'Π', dx=3.4, couleur=kc.ORANGE)
    segment(d, (0, -10), (0, 10), tirets=True)
    pointe_sur(d, (0, 11), (0, 1), '#000')
    nom(d, (0, 8), 'z', dx=2.6)
    sortie(d, 'electromagnetisme/em9', 'EM9_9_cor_fig1')


@lot
def em3_15():
    d = Dessin()
    c = [pt(5 * math.cos(2 * math.pi * i / 90), 20 * math.sin(2 * math.pi * i / 90)) for i in range(91)]
    d.brut(kc.poly(c, color=kc.PRUNE, width=.8), *c)
    fleche_noire(d, (-22, 0), (64, 0))
    nom(d, (64, 0), 'z', dx=2.8)
    segment(d, (0, 0), (-3.2, 15.35), largeur=.2)
    nom(d, (-1.6, 9), 'R', dx=3.2)
    nom(d, (0, 0), 'O', dy=-3.4)
    disque(d, (0, 0), .7)
    disque(d, (40, 9), .7)
    nom(d, (40, 9), 'M', dy=3.4)
    segment(d, (40, 9), (40, 0), tirets=True)
    nom(d, (40, 4.5), 'r', dx=2.8)
    nom(d, (40, 0), 'z', dy=-3.4)
    nom(d, (-6, -16), 'λ', dx=-3.0)
    sortie(d, 'electromagnetisme/em3', 'EM3_15_enon_img1')

    def E(u):
        return u / (1 + u * u) ** 1.5

    m = 2 / (3 * math.sqrt(3))
    d, g = graphe(3.6, .55, 'z/R', '2ε_0RE/λ', y0=-.55, x0=-3.6, larg=88.0, haut=48.0)
    d.courbe(g, E, -3.4, 3.4, ROUGE, 600)
    a = 1 / math.sqrt(2)
    for s_, nx, ny in ((1, '0,71', '0,38'), (-1, '−0,71', '−0,38')):
        d.rappel(g, (s_ * a, 0), (s_ * a, s_ * m))
        d.rappel(g, (0, s_ * m), (s_ * a, s_ * m))
        nommer(d, g, s_ * a - (0 if s_ > 0 else .55), -s_ * .075, nx, '#000')
        nommer(d, g, -.72 if s_ > 0 else .16, s_ * m, ny, '#000')
    sortie(d, 'electromagnetisme/em3', 'EM3_15_cor_gr1')


@lot
def em10_14():
    d = Dessin()
    segment(d, (-10, 0), (90, 0), couleur=kc.PRUNE, largeur=1.0)
    fleche_noire(d, (90, 0), (104, 0))
    nom(d, (104, 0), 'x', dx=2.8)
    pointe_sur(d, (10, 0), (1, 0), '#000')
    nom(d, (10, 0), 'i_1', dy=-4.0)
    for a, b in (((24, 24), (74, 24)), ((74, 24), (74, 42)), ((74, 42), (24, 42)), ((24, 42), (24, 24))):
        segment(d, a, b, couleur=kc.PRUNE, largeur=.6)
    nom(d, (49, 42), 'ℓ', dy=3.4)
    nom(d, (74, 33), 'b', dx=3.4)
    pointe_sur(d, (61, 42), (-1, 0), '#000')
    nom(d, (61, 42), 'i', dy=3.4)
    fleche_noire(d, (16, 12), (16, 24))
    fleche_noire(d, (16, 12), (16, 0))
    segment(d, (14, 24), (22, 24), largeur=.2, tirets=True)
    nom(d, (16, 12), 'd', dx=-3.4)
    nom(d, (49, 33), '`bobine`')
    sortie(d, 'electromagnetisme/em10', 'EM10_14_enon_img1')

    E, R, X = 2.804, 20.0, 94.25

    def P(Rc, x):
        return 1000 * Rc * E * E / ((R + Rc) ** 2 + x * x)

    d, g = graphe(215.0, 115.0, 'R_{.c} (Ω)', 'P (`mW`)', larg=84.0, haut=48.0)
    d.courbe(g, lambda r: P(r, 0), 0, 205, ROUGE, 600)
    d.courbe(g, lambda r: P(r, X), 0, 205, VIOLET, 600)
    for x in (20, 96, 200):
        d.repere(g, x=x, nom=str(x))
    for y in (34, 98):
        d.repere(g, y=y, nom=str(y))
    d.rappel(g, (20, 0), (20, P(20, 0)))
    d.rappel(g, (0, P(20, 0)), (20, P(20, 0)))
    d.rappel(g, (96, 0), (96, P(96, X)))
    d.rappel(g, (0, P(96, X)), (96, P(96, X)))
    nommer(d, g, 62, 84, '`avec condensateur`', COURBES[ROUGE])
    nommer(d, g, 130, 22, '`sans`', COURBES[VIOLET])
    sortie(d, 'electromagnetisme/em10', 'EM10_14_cor_gr1')


@lot
def em10_15():
    d = Dessin()
    fleche_noire(d, (0, 0), (44, 0))
    nom(d, (44, 0), 'x', dx=2.8)
    q = pt(0, 0)
    q = pt(-10, -9)
    d.brut(kc.sortant(q, color='#000'), pt(-12.5, -11.5), pt(-7.5, -6.5))
    nom(d, (-10, -9), 'z', dx=-4.4)
    nom(d, (0, 0), 'O', dx=-3.0, dy=-2.6)
    a, t = math.radians(70), math.radians(28)
    fleche_c(d, (0, 0), (32 * math.cos(a), 32 * math.sin(a)), kc.ACIER, .45)
    nom_vecteur(d, (35 * math.cos(a), 35 * math.sin(a)), 'B', couleur=kc.ACIER)
    fleche_c(d, (0, 0), (30 * math.cos(t), 30 * math.sin(t)), kc.ORANGE, .45)
    nom_vecteur(d, (33.5 * math.cos(t), 33.5 * math.sin(t)), 'n', couleur=kc.ORANGE)
    u = (-math.sin(t), math.cos(t))
    for s_ in (1, -1):
        segment(d, (4 * s_ * u[0], 4 * s_ * u[1]), (16 * s_ * u[0], 16 * s_ * u[1]), couleur=kc.PRUNE, largeur=1.0)
    nom(d, (16 * u[0], 16 * u[1]), '`bobine`', dx=-4.0, dy=3.0)
    d.brut(kc.arc(pt(0, 0), 13.0, 0, 28, color=kc.ORANGE, width=.25, fleche=True), pt(0, 0), pt(14, 8))
    d.brut(kc.arc(pt(0, 0), 21.0, 0, 70, color=kc.ACIER, width=.25, fleche=True), pt(0, 0), pt(22, 21))
    nom(d, (16.0 * math.cos(math.radians(13)), 16.0 * math.sin(math.radians(13))), 'θ', couleur=kc.ORANGE)
    nom(d, (24.5 * math.cos(math.radians(50)), 24.5 * math.sin(math.radians(50))), 'ωt', couleur=kc.ACIER)
    sortie(d, 'electromagnetisme/em10', 'EM10_15_enon_img1')

    Phi, R, L, K = 1.75e-2, 2.0, 5e-4, 2.042e-2

    def th(n, l):
        w = n * 1000 * math.pi / 30
        return math.degrees(Phi ** 2 * R * w / (K * (R * R + (l * w) ** 2)))

    d, g = graphe(7.0, 320.0, '`vitesse` (10^3 `tr/min`)', 'θ_{.e} (°)', larg=80.0, haut=46.0)
    d.courbe(g, lambda n: th(n, L), 0, 6.6, ROUGE, 300)
    d.courbe(g, lambda n: th(n, 0), 0, 6.6, VIOLET, 100)
    for x in (2, 4, 6):
        d.repere(g, x=x, nom=str(x))
    for y in (90, 180, 270):
        d.repere(g, y=y, nom=str(y))
    d.rappel(g, (6, 0), (6, th(6, L)))
    nommer(d, g, 2.1, 250, '`sans inductance`', COURBES[VIOLET])
    nommer(d, g, 4.6, 165, '`exact`', COURBES[ROUGE])
    sortie(d, 'electromagnetisme/em10', 'EM10_15_cor_gr1')

    z, w0 = .4375, 116.7
    wd = w0 * math.sqrt(1 - z * z)

    def rep(ms):
        t = ms / 1000
        return 1 - math.exp(-z * w0 * t) * (math.cos(wd * t) + z / math.sqrt(1 - z * z) * math.sin(wd * t))

    d, g = graphe(108.0, 1.45, 't (`ms`)', 'θ/θ_{.e}', larg=80.0, haut=44.0)
    d.courbe(g, rep, 0, 100, ROUGE, 600)
    d.rappel(g, (0, 1), (104, 1))
    d.repere(g, y=1, nom='1')
    d.repere(g, y=1.22, nom='1,22')
    tp = 1000 * math.pi / wd
    d.rappel(g, (0, 1.217), (tp, 1.217))
    for x in (20, 40, 60, 80, 100):
        d.repere(g, x=x, nom=str(x))
    sortie(d, 'electromagnetisme/em10', 'EM10_15_cor_gr2')


@lot
def em3_15_bis():
    d = Dessin()
    fleche_noire(d, (-20, 0), (62, 0))
    nom(d, (62, 0), 'z', dy=-3.4)
    # petit cylindre d'axe Oz
    for x in (-8, 8):
        d.brut(kc.ellipse(pt(x, 0), 3.0, 10.0, color=kc.PRUNE, width=.3), pt(x - 3, -10), pt(x + 3, 10))
    for y in (10, -10):
        segment(d, (-8, y), (8, y), couleur=kc.PRUNE, largeur=.3)
    fleche_noire(d, (-12, 0.0), (-12, 10))
    nom(d, (-12, 6), 'r', dx=-3.0)
    nom(d, (-8, -10), 'z', dy=-3.6)
    nom(d, (10, -10), 'z + `d`z', dy=-3.6, dx=2.0)
    # rectangle du plan méridien
    coins = ((28, 10), (48, 10), (48, 22), (28, 22))
    for a, b in zip(coins, coins[1:] + coins[:1]):
        segment(d, a, b, couleur=kc.ACIER, largeur=.45)
        u = (b[0] - a[0], b[1] - a[1])
        n_ = math.hypot(*u)
        pointe_sur(d, ((a[0] + b[0]) / 2 + u[0] / n_, (a[1] + b[1]) / 2 + u[1] / n_), (u[0] / n_, u[1] / n_), kc.ACIER)
    for p, t, dx, dy in (((28, 10), 'M', -3.0, -2.0), ((48, 10), 'N', 3.0, -2.0),
                         ((48, 22), 'P', 3.0, 2.0), ((28, 22), 'Q', -3.0, 2.0)):
        nom(d, p, t, dx=dx, dy=dy)
    nom(d, (38, 10), '`d`z', dy=-3.8)
    nom(d, (48, 16), '`d`r', dx=4.4)
    sortie(d, 'electromagnetisme/em3', 'EM3_15_cor_fig1')


@lot
def em11_21_bis():
    d = Dessin()

    def P(x, y, z):
        return (z - .6 * y, x - .4 * y)

    def arete(a, b, tirets=False):
        segment(d, P(*a), P(*b), couleur=kc.PRUNE, largeur=.3, tirets=tirets)

    face = [pt(*P(x, y, 50)) for x, y in ((0, 0), (26, 0), (26, 22), (0, 22))]
    fond(d, kc.poly(face, color='none', fill=kc.FOND_SOLIDE, closed=True))
    for x in (0, 26):
        for y in (0, 22):
            arete((x, y, 14), (x, y, 50))
    for z in (14, 50):
        arete((0, 0, z), (26, 0, z))
        arete((0, 22, z), (26, 22, z))
        arete((0, 0, z), (0, 22, z))
        arete((26, 0, z), (26, 22, z))
    fleche_c(d, P(13, 11, 50), P(13, 11, 68), kc.ORANGE, .5)
    nom_vecteur(d, P(13, 11, 68), 'Π', dx=3.6, couleur=kc.ORANGE)
    nom(d, P(13, 0, 14), 'a', dx=2.8)
    nom(d, P(26, 11, 14), 'b', dy=3.4, dx=-1.0)
    nom(d, P(0, 0, 32), 'v_{.e} `d`t', dy=-4.0)
    fleche_noire(d, (-6, -14), (12, -14))
    nom(d, (12, -14), 'z', dx=2.8)
    sortie(d, CH, 'EM11_21_cor_fig1')


for nom_lot in (sys.argv[1:] or LOTS):
    LOTS[nom_lot]()
    print('lot', nom_lot, 'fait')
