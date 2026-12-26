"""Schémas des exercices OM1.1 à OM1.4 (cordes vibrantes).
Les courbes sont calculées à partir des expressions des corrigés ; les amplitudes sont exagérées."""
import math, os, sys
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, '..', '..', '..', 'scripts'))
import schemas             # noqa: E402,F401  (chemin de kholor_svg)
from couleurs import colorer  # noqa: E402

F = os.path.join(ICI, 'figures')
os.makedirs(F, exist_ok=True)
colorer(globals())
NOIR = '#000'
ACIER, PRUNE, ROSE, ORANGE = kc.ACIER, kc.PRUNE, kc.VIEUX_ROSE, kc.ORANGE
pi = math.pi


def pt(x, y):
    return (x, -y)


def courbe(d, pts, couleur=NOIR, largeur=.26, tirets=False):
    c = [pt(*q) for q in pts]
    d.brut(kc.poly(c, color=couleur, width=largeur, dots=tirets), *c)


def trait(d, a, b, couleur=NOIR, largeur=.2):
    d.brut(kc.line(pt(*a), pt(*b), color=couleur, width=largeur), pt(*a), pt(*b))


def rappel(d, a, b):
    d.fil(pt(*a), pt(*b), pointille=True)


def axe(d, a, b):
    d.fleche(pt(*a), pt(*b))


def cote(d, a, b, couleur=ORANGE):
    m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    vect(d, m, b, couleur)
    vect(d, m, a, couleur)


def suite(a, b, n=200):
    return [a + (b - a) * i / n for i in range(n + 1)]


def point(d, p, r=.6):
    disque(d, p, r)


def mot(d, x, y, texte, couleur=NOIR, ancre='middle'):
    nom(d, (x, y), '`' + texte + '`', ancre=ancre, couleur=couleur)


def mur(d, x0, y0, x1, y1):
    solide(d, (x0, y0), (x1, y0), (x1, y1), (x0, y1))


def entrant(d, o, r):
    d.brut(kc.circle(pt(*o), r, color=ACIER, width=.22), pt(o[0] - r, o[1] - r), pt(o[0] + r, o[1] + r))
    c = r * .707
    for s in (1, -1):
        trait(d, (o[0] - c, o[1] - s * c), (o[0] + c, o[1] + s * c), ACIER, .22)


# ══ OM1.1 : corde de Melde ══════════════════════════════════════════════
d = Dessin()
L = 66.0
rp = 3.0
cercle(d, (0, -rp), rp, plein=True)
point(d, (0, -rp), .45)
onde = lambda x: 2.6 * math.sin(3.83 * pi * x / L)
pts = [(x, onde(x)) for x in suite(0, L)]
courbe(d, pts, PRUNE, .4)
# brin vertical et masse
courbe(d, [(-rp * math.cos(a), -rp + rp * math.sin(a)) for a in suite(0, pi / 2, 30)], PRUNE, .4)
trait(d, (-rp, -rp), (-rp, -18), PRUNE, .4)
mur(d, -rp - 4, -25, -rp + 4, -18)
nom(d, (-rp, -21.5), 'm')
# vibreur
ye = onde(L)
mur(d, L, ye - 4.5, L + 11, ye + 4.5)
mot(d, L + 5.5, ye + 6.2, 'vibreur')
vect(d, (L + 5.5, ye), (L + 5.5, ye + 3.6), NOIR)
vect(d, (L + 5.5, ye), (L + 5.5, ye - 3.6), NOIR)
# axes
axe(d, (0, 0), (L + 19, 0))
nom(d, (L + 19, 0), 'x', 1.4, -.1, 'start')
axe(d, (0, 0), (0, 12))
nom(d, (0, 12), 'y', 2.0, -.6)
nom(d, (0, 0), 'O', -2.2, 1.6)
rappel(d, (L, 0), (L, -11))
nom(d, (L, -11), 'L', 0, -2.6)
nom_vecteur(d, (11.4, -11), 'g', couleur=ROSE)
vect(d, (9, -6), (9, -16), ROSE)
d.save('OM1_1_enon_img1', F)


def element(nom_fichier, axe_v, force=False):
    """Élément de corde entre x et x + dx, avec les tensions (et la force de Laplace)."""
    d = Dessin()
    f = lambda x: -2.0 + 30 * math.sin(pi * (x + 4) / 130)
    df = lambda x: 30 * pi / 130 * math.cos(pi * (x + 4) / 130)
    xa, xb = 20.0, 40.0
    A, B = (xa, f(xa)), (xb, f(xb))
    courbe(d, [(x, f(x)) for x in suite(10, 50)], PRUNE, .3)
    courbe(d, [(x, f(x)) for x in suite(xa, xb)], PRUNE, .7)
    ua, ub = math.atan(df(xa)), math.atan(df(xb))
    qa = (A[0] - 14 * math.cos(ua), A[1] - 14 * math.sin(ua))
    qb = (B[0] + 14 * math.cos(ub), B[1] + 14 * math.sin(ub))
    vect(d, A, qa, ROSE)
    vect(d, B, qb, ROSE)
    point(d, A)
    point(d, B)
    nom(d, (qa[0] - 3.2, qa[1] - 4.4), '−', couleur=ROSE)
    nom_vecteur(d, (qa[0] - .8, qa[1] - 4.4), 'T', couleur=ROSE)
    nom(d, (qa[0] + .8, qa[1] - 4.4), '(x, t)', ancre='start', couleur=ROSE)
    nom_vecteur(d, (qb[0] - 4.6, qb[1] + 4.0), 'T', couleur=ROSE)
    nom(d, (qb[0] - 3.0, qb[1] + 4.0), '(x+`d`x, t)', ancre='start', couleur=ROSE)
    # le second angle est plus petit : arc de plus grand rayon, pour qu'il porte sa pointe
    for p, u, ray, t, pos in ((A, ua, 6.0, 'α(x, t)', (3.0, -3.4)), (B, ub, 9.0, 'α(x+`d`x, t)', (14.0, .9))):
        trait(d, p, (p[0] + ray + 4, p[1]), NOIR, .16)
        arc(d, p, ray, 0, u, '')
        nom(d, (p[0] + pos[0], p[1] + pos[1]), t, ancre='start', couleur=ORANGE)
    if force:
        m = ((xa + xb) / 2, f((xa + xb) / 2))
        vect(d, m, (m[0], m[1] + 11), ROSE)
        point(d, m, .45)
        nom(d, (m[0] - 4.2, m[1] + 9), '`d`', couleur=ROSE)
        nom_vecteur(d, (m[0] - 2.4, m[1] + 9), 'f', couleur=ROSE)
    axe(d, (0, -10), (68, -10))
    nom(d, (68, -10), 'x', 1.4, -.1, 'start')
    axe(d, (0, -10), (0, 30))
    nom(d, (0, 30), axe_v, 2.0, -.6)
    for x, t in ((xa, 'x'), (xb, 'x+`d`x')):
        rappel(d, (x, f(x)), (x, -10))
        nom(d, (x, -10), t, 0, -3.0)
    d.save(nom_fichier, F)


element('OM1_1_cor_img1', 'y')
element('OM1_3_cor_img1', 'z', force=True)
element('OM1_4_cor_img1', 'y')


def fuseaux(d, x0, y0, n, L=52.0, a=6.0, noms=True):
    for s, t in ((1, False), (-1, False)):
        courbe(d, [(x0 + x, y0 + s * a * math.sin(n * pi * x / L)) for x in suite(0, L)], PRUNE, .4)
    rappel(d, (x0, y0), (x0 + L, y0))
    for p in range(n + 1):
        x = x0 + p * L / n
        point(d, (x, y0))
        if noms:
            nom(d, (x, y0), '`N`', 0, -3.4)
    if noms:
        for p in range(n):
            x = x0 + (p + .5) * L / n
            nom(d, (x, y0 + a), '`V`', 0, 2.6)


d = Dessin()
for n, x0, rep in ((1, 0, '(a)'), (2, 66, '(b)')):
    fuseaux(d, x0, 0, n)
    nom(d, (x0 + 26, -13.5), '`' + rep + '  `n` = %d`' % n)
d.save('OM1_1_cor_img2', F)

# ══ OM1.2 : anneau absorbant ════════════════════════════════════════════
d = Dessin()
trait(d, (0, -16), (0, 18), PRUNE, .7)
for y in (-16, 18):
    trait(d, (-2.5, y), (2.5, y), PRUNE, .5)
Y = 6.0
onde = lambda x: Y * math.cos(2 * pi * x / 34)
courbe(d, [(x, onde(x)) for x in suite(1.6, 70)], PRUNE, .4)
cercle(d, (0, onde(0)), 1.8)
axe(d, (0, 0), (80, 0))
nom(d, (80, 0), 'x', 1.4, -.1, 'start')
nom(d, (0, 0), 'O', -2.4, -2.6)
axe(d, (0, 18), (0, 24))
nom(d, (0, 24), 'y', 2.0, -.6)
cote(d, (-6, 0), (-6, Y))
rappel(d, (0, Y), (-6, Y))
rappel(d, (0, 0), (-6, 0))
nom(d, (-6, Y / 2), 'Y(t)', -1.2, 0, 'end', ORANGE)
vect(d, (68, 13), (52, 13), PRUNE)
mot(d, 60, 16.0, 'onde incidente')
vect(d, (22, 13), (38, 13), PRUNE)
mot(d, 30, 16.0, 'onde réfléchie')
mot(d, 4, 21.0, 'anneau freiné', ancre='start')
rappel(d, (3.8, 19.4), (1.2, Y + 1.8))
rappel(d, (70, onde(70)), (70, -11))
nom(d, (70, -11), 'L', 0, -2.6)
d.save('OM1_2_enon_img1', F)

# ══ OM1.3 : corde conductrice ═══════════════════════════════════════════
d = Dessin()
L = 70.0
mur(d, -4, -7, 0, 7)
mur(d, L, -7, L + 4, 7)
z = lambda x: 6.0 * math.sin(pi * x / L)
courbe(d, [(x, z(x)) for x in suite(0, L)], PRUNE, .5)
for i in range(1, 8):
    x = i * L / 8
    entrant(d, (x, -9), .5 + 1.6 * math.sin(pi * x / L))
nom_vecteur(d, (2.6, -9), 'B', couleur=ACIER)
axe(d, (0, 0), (L + 13, 0))
nom(d, (L + 13, 0), 'x', 1.4, -.1, 'start')
axe(d, (0, 0), (0, 16))
nom(d, (0, 16), 'z', 2.0, -.6)
nom(d, (0, 0), 'O', -2.0, 2.0)
rappel(d, (L, -7), (L, -13))
nom(d, (L, -13), 'L', 0, -2.6)
x1 = 17.0
vect(d, (x1, z(x1) + 3.4), (x1 + 9, z(x1 + 9) + 3.4), NOIR)
nom(d, (x1 + 4, z(x1 + 4) + 3.4), 'i', 0, 3.0)
d.save('OM1_3_enon_img1', F)

# ══ OM1.4 : instruments à cordes ════════════════════════════════════════
d = Dessin()
L = 70.0
y = lambda x: 7.0 * math.sin(pi * x / L) + 3.0 * math.sin(2 * pi * x / L)
dy = lambda x: 7.0 * pi / L * math.cos(pi * x / L) + 6.0 * pi / L * math.cos(2 * pi * x / L)
courbe(d, [(x, y(x)) for x in suite(0, L)], PRUNE, .5)
for x, t, dx in ((0, 'A', -2.6), (L, 'B', 2.6)):
    point(d, (x, 0), .8)
    nom(d, (x, 0), t, dx, -3.0)
axe(d, (0, 0), (L + 12, 0))
nom(d, (L + 12, 0), 'x', 1.4, -.1, 'start')
axe(d, (0, 0), (0, 20))
nom(d, (0, 20), 'y', 2.0, -.6)
xm = 10.0
M = (xm, y(xm))
u = math.atan(dy(xm))
trait(d, (M[0] - 4 * math.cos(u), M[1] - 4 * math.sin(u)), (M[0] + 17 * math.cos(u), M[1] + 17 * math.sin(u)), NOIR, .18)
trait(d, M, (M[0] + 16, M[1]), NOIR, .16)
arc(d, M, 10.0, 0, u, '')
nom(d, (M[0] + 12.4 * math.cos(u / 2), M[1] + 12.4 * math.sin(u / 2)), 'α', .8, -.2, couleur=ORANGE)
point(d, M)
nom(d, M, 'M', -1.6, 3.0)
cote(d, (xm, 0), (xm, M[1] - .7))
nom(d, (xm, M[1] / 2), 'y', -1.4, 0, 'end', ORANGE)
nom(d, (xm, 0), 'x', 0, -3.0)
d.save('OM1_4_enon_img1', F)

d = Dessin()
for n, y0, rep in ((1, 0, '(a)'), (2, -22, '(b)'), (3, -44, '(c)')):
    fuseaux(d, 0, y0, n, noms=False)
    nom(d, (63, y0), '`' + rep + '  `n` = %d`' % n, ancre='start')
nom(d, (0, 0), 'A', -3.0, 0)
nom(d, (52, 0), 'B', 2.6, 0)
d.save('OM1_4_cor_img2', F)

print('figures OM1 écrites')
