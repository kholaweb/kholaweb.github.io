"""Figures des exercices EM1.1 à EM1.7.  py contenu/electromagnetisme/em1/figures_EM1.py"""
import math, os, sys
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, '..'))
from outils_em import (Dessin, planche, courbe, ellipse, vec, axe, marque, angle,   # noqa: E402
                       cos, sin, pi, sqrt, COURBES, line)

from outils_em import fond, arc_de, charge, PRUNE, ROSE   # noqa: E402

F = os.path.join(ICI, 'figures')
rad = math.radians


def polaire(r, a, c=(0, 0)):
    return (c[0] + r * cos(rad(a)), c[1] - r * sin(rad(a)))


# ------------------------------------------------------------------ EM1.1
def anneau(d):
    a, al = 22, 30
    ellipse(d, (0, 0), a, a, al, 360 - al, couleur=PRUNE, epais=.6)
    ellipse(d, (0, 0), a, a, -al, al, pointille=True)
    axe(d, (-28, 0), (36, 0), 'x', 0, 4)
    axe(d, (0, 28), (0, -28), 'y', 2.6, 1.5)
    marque(d, (0, 0), 'O', -2.6, 4)
    d.fil((0, 0), polaire(a, al)); d.fil((0, 0), polaire(a, -al))
    angle(d, (0, 0), 7, 0, al, 'α', 10.5); angle(d, (0, 0), 7, 0, -al, 'α', 10.5)
    d.texte(-19, 19, 'λ')
    return a


d = Dessin(); anneau(d); d.save('EM1_1_enon_img1', F)
d = Dessin(); a = anneau(d)
P = polaire(a, 130)
marque(d, P, 'P', -2.6, -1); d.fil((0, 0), P, pointille=True); angle(d, (0, 0), 5, 0, 130, 'θ', 8)
vec(d, (0, 0), polaire(13, -50), 'd`E`', 4.0, 3.0)
d.save('EM1_1_cor_img1', F)


# ------------------------------------------------------------------ EM1.2 et EM1.6
def demi_sphere(d, R=20):
    fond(d, arc_de((0, 0), R, R, 180, 360) + arc_de((0, 0), R, 4.5, 0, 180))
    ellipse(d, (0, 0), R, 4.5, 180, 360, couleur=PRUNE); ellipse(d, (0, 0), R, 4.5, 0, 180, pointille=True)
    ellipse(d, (0, 0), R, R, 180, 360, couleur=PRUNE)
    axe(d, (0, R + 8), (0, -36), 'z', 2.6, 2)
    marque(d, (0, 0), 'O', -3, -1.2)
    marque(d, (0, -24), 'M', -3, 1)
    d.texte(-R - 2, 11, 'σ')


for nom in ('EM1_2_enon_img1', 'EM1_6_enon_img1'):
    d = Dessin(); demi_sphere(d); d.save(nom, F)

for nom in ('EM1_2_cor_img1', 'EM1_6_cor_img1'):
    d = Dessin(); demi_sphere(d)
    P = polaire(20, -52)
    marque(d, P, 'P', 3, 2); d.fil((0, 0), P); d.fil(P, (0, -24), pointille=True)
    angle(d, (0, 0), 6, -90, -52, 'θ', 9)
    d.texte(3.2, 14.5, 'R'); d.texte(9.4, -5.5, 'r')
    u = (-P[0], -24 - P[1]); n = math.hypot(*u); u = (u[0] / n, u[1] / n)
    vec(d, (0, -24), (u[0] * 10, -24 + u[1] * 10), 'd`E`', -4.5, -.5)
    d.save(nom, F)

# ------------------------------------------------------------------ EM1.3
al = 26
t = math.tan(rad(al))


def cone(d, dS=False):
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
d.save('EM1_3_enon_img1', F)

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
vec(d, (0, 0), (-11, 11 * t), 'd`E`', -1.5, 4.2)
d.save('EM1_3_cor_img1', F)

# ------------------------------------------------------------------ EM1.4
def disque(d):
    fond(d, arc_de((0, 0), 9, 28))
    ellipse(d, (0, 0), 9, 28, couleur=PRUNE)
    axe(d, (-13, 0), (56, 0), 'z', 0, 4)
    marque(d, (0, 0), 'O', -2.3, 4); marque(d, (36, 0), 'M', 0, 4.4)
    d.fil((0, 0), (0, -28)); d.texte(-2.8, -21.5, 'R'); d.texte(-11, -26, 'σ')


d = Dessin(); disque(d); d.save('EM1_4_enon_img1', F)
d = Dessin(); disque(d)
ellipse(d, (0, 0), 5.0, 15.5, couleur=ROSE); ellipse(d, (0, 0), 5.9, 18.3, couleur=ROSE)
d.fil((0, 0), (5 * cos(rad(52)), 15.5 * sin(rad(52)))); d.texte(3.6, 5.6, 'ρ')
P = (5.45 * cos(rad(52)), -16.9 * sin(rad(52)))
marque(d, P, 'P', 2.6, -2.0); d.fil(P, (36, 0), pointille=True)
u = (36 - P[0], -P[1]); n = math.hypot(*u); u = (u[0] / n, u[1] / n)
vec(d, (36, 0), (36 + u[0] * 14, u[1] * 14), 'd`E`', 3.4, 3.0)
angle(d, (36, 0), 8, 0, -21, 'θ', 11)
d.save('EM1_4_cor_img1', F)

# ------------------------------------------------------------------ EM1.5
def segment(d):
    d.brut(line((0, -20), (0, 20), color=PRUNE, width=.8), (0, -20), (0, 20))
    marque(d, (0, -20), 'B', -3, 1); marque(d, (0, 20), 'A', -3, 1); marque(d, (0, 0), 'O', -3, -.8)
    axe(d, (0, 0), (48, 0), 'x', 0, 4)
    axe(d, (0, -20), (0, -28), 'y', 2.6, 1.5)
    marque(d, (30, 0), 'M', 0, 4.4)
    d.texte(-3.2, 11, 'λ')


d = Dessin(); segment(d); d.save('EM1_5_enon_img1', F)
d = Dessin(); segment(d)
P = (0, -13)
marque(d, P, 'P', -3, 1); d.fil(P, (30, 0), pointille=True)
u = (30, 13); n = math.hypot(*u); u = (u[0] / n, u[1] / n)
vec(d, (30, 0), (30 + u[0] * 13, u[1] * 13), 'd`E`', 3.6, 2.4)
angle(d, (30, 0), 9, 180, 180 - 23.4, 'θ', 12)
d.save('EM1_5_cor_img1', F)

# ------------------------------------------------------------------ EM1.7
d = Dessin()
axe(d, (-28, 0), (34, 0), 'x', 0, 4)
charge(d, (-14, 0), '`A` (-q)', 0, 4.6); charge(d, (14, 0), '`B` (+q)', 0, 4.6); marque(d, (0, 0), 'O', 0, 4.6)
marque(d, (27, 0), 'M', 0, -2.4)
d.save('EM1_7_enon_img1', F)

d = Dessin()
g = d.graphe(0, 0, 13, 4.2)
d.axes(g, 4.0, -9, 8.5, 'x', 'E_x', x0=-4)
ext = lambda x: 4 * abs(x) / (x * x - 1) ** 2            # en q/(4 π ε0 a²), x en a
for x0, x1 in ((-4, -1.45), (1.45, 4)):
    d.courbe(g, ext, x0, x1)
d.courbe(g, lambda x: -2 * (x * x + 1) / (x * x - 1) ** 2, -.66, .66)
for x in (-1, 1):
    d.fil(g.P(x, -9), g.P(x, 8.5), pointille=True)
d.nommer(g, 1, 0, 'a', 1.2, 4); d.nommer(g, -1, 0, '-a', -1.2, 4, 'end')
d.nommer(g, 0, -2, '-E_0', -5.5, .2, 'end')
d.save('EM1_7_cor_img1', F)
if __name__ == '__main__':
    planche(F, os.path.join(os.environ['TEMP'], 'planche_EM.png'))
