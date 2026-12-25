"""Figures des exercices EM2.1 à EM2.4.  py contenu/electromagnetisme/em2/figures_EM2.py"""
import math, os, sys
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, '..'))
from outils_em import (Dessin, planche, courbe, ellipse, vec, axe, marque, angle,   # noqa: E402
                       cos, sin, pi, COURBES)

from outils_em import fond, arc_de, PRUNE, ROSE, ACIER   # noqa: E402

F = os.path.join(ICI, 'figures')
rad = math.radians


# EM2.1
def disque(d):
    fond(d, arc_de((0, 0), 6, 20))
    ellipse(d, (0, 0), 6, 20, couleur=PRUNE)
    axe(d, (-10, 0), (46, 0), 'z', 0, 4)
    marque(d, (0, 0), 'O', -2.8, 4); marque(d, (32, 0), 'M', 0, 4.4)
    d.fil((0, 0), (0, -20)); d.texte(-3, -11, 'R'); d.texte(-8, -19, 'σ')


d = Dessin(); disque(d); d.save('EM2_1_enon_img1', F)
d = Dessin(); disque(d)
P = (2.6, -10.4)
marque(d, P, 'P', 3.6, -1.6); d.fil(P, (32, 0), pointille=True); d.fil((0, 0), P); d.texte(3.4, -3.6, 'r')
d.save('EM2_1_cor_img1', F)


# EM2.2
def demi_sphere(d, R=20):
    fond(d, arc_de((0, 0), R, R, 180, 360) + arc_de((0, 0), R, 4.5, 0, 180))
    ellipse(d, (0, 0), R, 4.5, 180, 360, couleur=PRUNE); ellipse(d, (0, 0), R, 4.5, 0, 180, pointille=True)
    ellipse(d, (0, 0), R, R, 180, 360, couleur=PRUNE)
    axe(d, (0, R + 8), (0, -36), 'z', 2.6, 2)
    marque(d, (0, 0), 'O', -3, -1.2); marque(d, (0, -24), 'M', -3, 1)
    d.texte(-R - 2, 11, 'σ')


d = Dessin(); demi_sphere(d); d.save('EM2_2_enon_img1', F)
d = Dessin(); demi_sphere(d)
P = (20 * cos(rad(-52)), -20 * sin(rad(-52)))
marque(d, P, 'P', 3, 2); d.fil((0, 0), P); d.fil(P, (0, -24), pointille=True)
angle(d, (0, 0), 6, -90, -52, 'θ', 9); d.texte(3.2, 14.5, 'R')
d.save('EM2_2_cor_img1', F)

# EM2.3
al = 26
t = math.tan(rad(al))


def cone(d):
    x1, x2 = 22, 46
    for x in (x1, x2):
        ellipse(d, (x, 0), 3.2, x * t, couleur=PRUNE)
    courbe(d, [(x1, -x1 * t), (x2, -x2 * t)], PRUNE); courbe(d, [(x1, x1 * t), (x2, x2 * t)], PRUNE)
    courbe(d, [(0, 0), (x1, -x1 * t)], pointille=True); courbe(d, [(0, 0), (x1, x1 * t)], pointille=True)
    axe(d, (-6, 0), (60, 0), 'x', 0, 4)
    marque(d, (0, 0), 'O', -1.5, 4.4)
    angle(d, (0, 0), 9, 0, al, 'α', 12.4)


d = Dessin(); cone(d)
d.fil((22, 0), (22, -22 * t)); d.texte(19, -3, 'R_1')
d.fil((46, 0), (46, -46 * t)); d.texte(50.5, -10, 'R_2')
d.save('EM2_3_enon_img1', F)

d = Dessin(); cone(d)
x = 35
P = (x, -x * t)
courbe(d, [(x - 3, -(x - 3) * t), (x + 3, -(x + 3) * t)], epais=1.0, couleur=ROSE)
marque(d, P, 'P', 0, -2.6); d.fil((x, 0), P); d.texte(x + 2.2, -6, 'r')
d.texte(x + 6, -(x + 6) * t - 2, '`d`S')
nx, ny = -sin(rad(al)), -cos(rad(al))              # normale à la génératrice, vers le haut
A, B = (4.2 * nx, 4.2 * ny), (P[0] + 4.2 * nx, P[1] + 4.2 * ny)
courbe(d, [A, B])
for Q in (A, B):
    courbe(d, [(Q[0] - nx, Q[1] - ny), (Q[0] + nx, Q[1] + ny)])
d.texte((A[0] + B[0]) / 2 + 2.6 * nx, (A[1] + B[1]) / 2 + 2.6 * ny, 'l')
d.save('EM2_3_cor_img1', F)

# EM2.4 : lignes de champ r = λ sin²θ, θ compté depuis l'axe horizontal
d = Dessin()
axe(d, (-22, 0), (26, 0), 'x', 0, 4)
marque(d, (0, 0), 'O', -2.5, 4.2)
for lam in (12, 22, 34):
    for s in (1, -1):
        pts = []
        for k in range(121):
            th = pi * k / 120
            r = lam * sin(th) ** 2 * 1.0
            pts.append((r * cos(th), -s * r * sin(th)))
        courbe(d, pts, couleur=ACIER, epais=.3)
        vec(d, (1.2, -s * lam), (-1.2, -s * lam), couleur=ACIER)

d.save('EM2_4_cor_img1', F)
if __name__ == '__main__':
    planche(F, os.path.join(os.environ['TEMP'], 'planche_EM.png'))
