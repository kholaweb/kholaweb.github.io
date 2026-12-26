"""Figures des exercices EM5.8 et EM5.9.  py contenu/electromagnetisme/em5/figures_EM5b.py"""
import math, os, sys
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, '..'))
from outils_em import (Dessin, courbe, ellipse, vec, marque, charge, fond, nom_vecteur,   # noqa: E402
                       arrow, line, point, cos, sin, pi, ACIER, PRUNE, ROSE)

F = os.path.join(ICI, 'figures')


def cote(d, a, b, nom, dx, dy):
    """Cote à deux pointes entre a et b."""
    m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    d.brut(arrow(m, a, width=.18), a, m)
    d.brut(arrow(m, b, width=.18), m, b)
    d.texte(m[0] + dx, m[1] + dy, nom)


def indexe(d, x, y, lettre, indice, couleur):
    """Vecteur fléché suivi de son indice."""
    nom_vecteur(d, x, y, lettre, couleur=couleur)
    d.texte(x + 1.7, y + .7, indice, 'start', couleur)


# ------------------------------------------------------------------ EM5.8 : ruban
L, b, a = 62.0, 30.0, 7.0


def P(z, y, x):
    """Projection oblique : u_z vers la droite, u_y vers l'avant, u_x vers le haut."""
    return (z - .45 * y, .7 * y - x)


def ruban(d):
    h, k = b / 2, -b / 2
    fond(d, [P(0, k, a), P(L, k, a), P(L, k, 0), P(L, h, 0), P(0, h, 0), P(0, h, a)])
    traits = [(P(0, k, a), P(L, k, a)), (P(0, h, a), P(L, h, a)), (P(0, k, a), P(0, h, a)),
              (P(L, k, a), P(L, h, a)), (P(0, h, 0), P(L, h, 0)), (P(0, h, 0), P(0, h, a)),
              (P(L, h, 0), P(L, h, a)), (P(L, k, 0), P(L, k, a)), (P(L, k, 0), P(L, h, 0))]
    for p, q in traits:
        courbe(d, [p, q], couleur=PRUNE)
    for p, q in [(P(0, k, 0), P(L, k, 0)), (P(0, k, 0), P(0, k, a)), (P(0, k, 0), P(0, h, 0))]:
        courbe(d, [p, q], couleur=PRUNE, pointille=True)


def decor(d):
    """Courant, champs appliqués, repère et cotes."""
    d.brut(arrow((6, -30), (19, -30), width=.3), (6, -30), (19, -30))
    d.texte(3, -28.8, 'I', 'middle')
    vec(d, (30, -24), (43, -24), couleur=ACIER)
    indexe(d, 34.5, -25.8, 'E', '_{.o}', ACIER)
    vec(d, (58, -20), (58, -33), couleur=ACIER)
    nom_vecteur(d, 62, -26, 'B')
    o = (80, -12)
    for bout, nom, dx, dy in (((80, -24), 'x', 4.0, 2.0), ((92, -12), 'z', 1.0, 5.0),
                              ((73.5, -1.9), 'y', 4.2, 1.0)):
        d.brut(arrow(o, bout, width=.25), o, bout)
        nom_vecteur(d, bout[0] + dx - 1, bout[1] + dy, 'u', couleur='#000000')
        d.texte(bout[0] + dx + .4, bout[1] + dy + .7, '_' + nom, 'start')
    h = b / 2
    cote(d, (P(0, h, 0)[0] - 3.5, P(0, h, a)[1]), (P(0, h, 0)[0] - 3.5, P(0, h, 0)[1]), 'a', -2.6, 1)
    cote(d, (P(L, -h, 0)[0] + 3.5, P(L, -h, 0)[1]), (P(L, h, 0)[0] + 3.5, P(L, h, 0)[1]), 'b', 3.2, 2)
    cote(d, (P(0, h, 0)[0], P(0, h, 0)[1] + 5), (P(L, h, 0)[0], P(L, h, 0)[1] + 5), 'l', 0, 4.6)


d = Dessin()
ruban(d); decor(d)
d.texte(52, -20.6, '`face 1`')
d.texte(25, P(0, b / 2, a / 2)[1] + 1.2, '`face 2`')
d.save('EM5_8_enon_img1', F)

d = Dessin()
ruban(d); decor(d)
for z in range(6, 60, 7):
    p = P(z, -12, a)
    d.texte(p[0], p[1] + 1.1, '`+`', 'middle')
    q = P(z, b / 2, a / 2)
    d.texte(q[0], q[1] + 1.1, '`−`', 'middle')
d.texte(52, -20.6, '`face 1`')
d.texte(24, P(0, b / 2, 0)[1] + 3.6, '`face 2`')
M = P(24, 0, a)
charge(d, M)
vec(d, M, (M[0] - 12, M[1]), couleur=PRUNE); nom_vecteur(d, M[0] - 11, M[1] + 4.6, 'v')
uy = (-.54, .84)                      # direction de u_y sur la figure
vec(d, M, (M[0] + 8.5 * uy[0], M[1] + 8.5 * uy[1]), couleur=ROSE)
indexe(d, M[0] + 1.0, M[1] + 7.6, 'F', '_{.m}', ROSE)
vec(d, M, (M[0] - 8.5 * uy[0], M[1] - 8.5 * uy[1]), couleur=ROSE)
indexe(d, M[0] + 9.0, M[1] - 3.6, 'F', '_{.H}', ROSE)
q = P(46, -8, a)
vec(d, q, (q[0] + 10 * uy[0], q[1] + 10 * uy[1]), couleur=ACIER)
indexe(d, q[0] + 2.6, q[1] + 6.0, 'E', '_{.H}', ACIER)
d.save('EM5_8_cor_img1', F)


# ------------------------------------------------------------------ EM5.9 : spectromètre
def plaque(d, y, x0, x1, fentes):
    """Plaque horizontale percée de fentes aux abscisses données."""
    x = x0
    for f in fentes:
        d.brut(line((x, y), (f - 1.1, y), width=.5), (x, y), (f - 1.1, y))
        x = f + 1.1
    d.brut(line((x, y), (x1, y), width=.5), (x, y), (x1, y))


def symbole_champ(d, c, sortant_):
    ellipse(d, c, 2.0, 2.0, couleur=ACIER)
    if sortant_:
        d.brut(point(c, color=ACIER), c)
    else:
        for s in (1, -1):
            courbe(d, [(c[0] - 1.4, c[1] - 1.4 * s), (c[0] + 1.4, c[1] + 1.4 * s)], couleur=ACIER)


def appareil(d):
    plaque(d, 0, -22, 22, [0])
    plaque(d, 24, -22, 22, [0])
    plaque(d, 48, -22, 90, [0, 50, 72])
    for p, q in (((-22, 48), (-22, 92)), ((90, 48), (90, 92)), ((-22, 92), (90, 92))):
        d.brut(line(p, q, width=.5), p, q)
    for x, n in ((50, '1'), (72, '2')):
        for p, q in (((x - 6, 48), (x - 6, 39)), ((x - 6, 39), (x + 6, 39)), ((x + 6, 39), (x + 6, 48))):
            d.brut(line(p, q, width=.5), p, q)
        d.texte(x, 36.6, 'C_' + n)
        d.texte(x + 4.2, 53.6, 'O_' + n)
    for y, n in ((0, '1'), (24, '2'), (48, '3')):
        d.texte(-17, y - 2.0 if n != '3' else y - 2.0, 'P_' + n)
    d.texte(-5.5, -2.0, 'F_1'); d.texte(-5.5, 22.0, 'F_2'); d.texte(-5.5, 46.0, 'F_3')
    for y, nom in ((13, 'accélération'), (37, 'filtrage'), (72, 'séparation')):
        d.texte(-25, y, '`%s`' % nom, 'end')
    cote(d, (18.5, .6), (18.5, 23.4), 'd', -2.8, 1.2)
    d.texte(64, 8, '`schéma non à l’échelle`')


d = Dessin()
appareil(d)
symbole_champ(d, (-17, 32), True)
nom_vecteur(d, -11.5, 33.4, 'B'); d.texte(-9.8, 34.1, '_1', 'start', ACIER)
vec(d, (5, 36), (17, 36), couleur=ACIER); indexe(d, 10, 33.4, 'E', '_1', ACIER)
symbole_champ(d, (-17, 70), False)
nom_vecteur(d, -11.5, 71.4, 'B'); d.texte(-9.8, 72.1, '_2', 'start', ACIER)
d.save('EM5_9_enon_img1', F)

d = Dessin()
appareil(d)
# trajectoires : droite de F1 à F3, puis deux demi-cercles
courbe(d, [(0, 0), (0, 48)], couleur=PRUNE)
for R in (25.0, 36.0):
    courbe(d, [(R - R * cos(pi * i / 90), 48 + R * sin(pi * i / 90)) for i in range(91)],
           couleur=PRUNE)
vec(d, (0, 4), (0, 16), couleur=ACIER); indexe(d, 4.5, 11, 'E', '_{.o}', ACIER)
M = (0, 36)
charge(d, M)
vec(d, M, (11, 36), couleur=ROSE); indexe(d, 9, 33.4, 'F', '_{.e}', ROSE)
vec(d, M, (-11, 36), couleur=ROSE); indexe(d, -10, 33.4, 'F', '_{.m}', ROSE)
c = (36, 48)
N = (c[0] - 36 * cos(pi / 4), c[1] + 36 * sin(pi / 4))
charge(d, N)
vec(d, N, (N[0] + 8.5, N[1] - 8.5), couleur=ROSE); indexe(d, N[0] + 6.5, N[1] - 9.5, 'F', '_{.m}', ROSE)
symbole_champ(d, (-17, 70), False)
nom_vecteur(d, -11.5, 71.4, 'B'); d.texte(-9.8, 72.1, '_2', 'start', ACIER)
d.texte(25, 69.8, '`200`', 'middle', PRUNE)
d.texte(36, 88.2, '`202`', 'middle', PRUNE)
d.save('EM5_9_cor_img1', F)
