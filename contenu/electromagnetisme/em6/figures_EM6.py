"""Figures des exercices EM6.1 à EM6.8.  py contenu/electromagnetisme/em6/figures_EM6.py"""
import math, os, sys
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, '..'))
from outils_em import (Dessin, planche, courbe, ellipse, vec, axe, marque, angle,   # noqa: E402
                       nom_vecteur, arrow, cos, sin, pi, sqrt, COURBES)

from outils_em import PRUNE, ROSE, ACIER, kc   # noqa: E402

F = os.path.join(ICI, 'figures')
rad = math.radians
ROUGE = COURBES[0]


def fil(d, pts, epais=.6):
    courbe(d, pts, epais=epais)


def sens(d, a, b):
    """Flèche du courant au milieu du tronçon ab."""
    m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    u = (b[0] - a[0], b[1] - a[1]); n = math.hypot(*u); u = (u[0] / n, u[1] / n)
    p, q = (m[0] - 1.5 * u[0], m[1] - 1.5 * u[1]), (m[0] + 1.5 * u[0], m[1] + 1.5 * u[1])
    d.brut(arrow(p, q, width=.4), p, q)


def arc(c, r, a0, a1, n=60):
    """Points d'un arc, angles en degrés comptés dans le sens trigonométrique à l'écran."""
    return [(c[0] + r * cos(rad(a0 + (a1 - a0) * k / n)), c[1] - r * sin(rad(a0 + (a1 - a0) * k / n)))
            for k in range(n + 1)]


def arc_oriente(d, c, r, a0, a1):
    pts = arc(c, r, a0, a1)
    fil(d, pts); sens(d, pts[29], pts[31])


def borne(d, p, sortant=True, couleur=None):
    """Courant ou champ perpendiculaire à la figure : point (vers le lecteur) ou croix."""
    d.brut(kc.ellipse(p, 1.5, 1.5, color='none', fill='#fff'), (p[0] - 1.5, p[1] - 1.5), (p[0] + 1.5, p[1] + 1.5))
    ellipse(d, p, 1.5, 1.5, couleur=couleur)
    if sortant:
        marque(d, p)
    else:
        for s in (1, -1):
            courbe(d, [(p[0] - 1.0, p[1] - s), (p[0] + 1.0, p[1] + s)], couleur)


# EM6.1 : un côté, puis la spire carrée
d = Dessin()
fil(d, [(0, 20), (0, -20)]); sens(d, (0, 20), (0, 6)); d.texte(-3, 15, 'I')
M, H, P = (36, 0), (0, 0), (0, -12)
marque(d, M, 'M', 3, 1.2); marque(d, H, 'H', -3, 1.2); marque(d, P, 'P', -3, 1.2)
d.fil(H, M, pointille=True); d.texte(15, 4, 'r'); d.fil(P, M)
d.fil((0, 20), M, pointille=True); d.fil((0, -20), M, pointille=True)
angle(d, M, 9, 180, 180 - math.degrees(math.atan(12 / 36)), 'α', 12.5)
borne(d, (36, -8), False, ACIER); nom_vecteur(d, 41, -8, 'B'); d.texte(43.2, -7.4, '_1', 'middle', ACIER)
d.save('EM6_1_cor_img1', F)


def proj(x, y, z):
    return (x + .55 * y, -(z + .42 * y))


d = Dessin()
s = 15.0
S = [proj(-s, -s, 0), proj(s, -s, 0), proj(s, s, 0), proj(-s, s, 0)]
fil(d, S + [S[0]]); sens(d, S[0], proj(0, -s, 0)); sens(d, S[1], S[2])
O, M, H = proj(0, 0, 0), proj(0, 0, 30), proj(0, -s, 0)
axe(d, O, (0, -42), 'z', 2.6, 1.5); d.fil((0, 12), O, pointille=True)
marque(d, O, 'O', 3, 1); marque(d, M, 'M', 3.4, .6); marque(d, H, 'H', -1, 4.4)
d.fil(O, H, pointille=True); d.fil(H, M)
d.texte((H[0] + M[0]) / 2 - 2.6, (H[1] + M[1]) / 2, 'r')
u = (M[0] - H[0], M[1] - H[1]); n = math.hypot(*u); u = (u[0] / n, u[1] / n)
w = (u[1], -u[0]) if -u[0] < 0 else (-u[1], u[0])          # perpendiculaire à HM, vers le haut
if w[1] > 0:
    w = (-w[0], -w[1])
B = (M[0] + 12 * w[0], M[1] + 12 * w[1])
vec(d, M, B); nom_vecteur(d, B[0] - 3.6, B[1] + 1.0, 'B'); d.texte(B[0] - 1.4, B[1] + 1.6, '_1', 'middle', ACIER)
a0 = math.degrees(math.atan2(-w[1], w[0]))
angle(d, M, 6, 90, a0, 'β', 8.8)
d.texte(proj(s + 4, 0, 0)[0], proj(s + 4, 0, 0)[1] + 1, 'a')
d.texte(proj(-7.5, -s, 0)[0], proj(-7.5, -s, 0)[1] + 4.6, 'I')
d.save('EM6_1_cor_img2', F)


# EM6.2 : spire vue de face
def spire_plan(d):
    axe(d, (-22, 0), (62, 0), 'x', 0, 4)
    axe(d, (0, 20), (0, -24), 'y', 3, 1)
    fil(d, arc((0, 0), 15, 0, 360, 120))
    a, b = arc((0, 0), 15, 130, 140, 1); sens(d, a, b); d.texte(-13.5, -12.5, 'I')
    borne(d, (0, 0)); d.texte(-4, 4.6, 'O'); d.texte(-3.5, -2.5, 'z')
    P = arc((0, 0), 15, 60, 60, 1)[0]
    marque(d, P, 'P', 1.8, -1.8)
    d.fil((0, 0), P); d.texte(1.8, -7.5, 'a')
    angle(d, (0, 0), 5, 0, 60, 'φ', 8)
    marque(d, (46, 0), 'M', 0, 4.4)
    d.fil(P, (46, 0))


d = Dessin(); spire_plan(d); d.save('EM6_2_enon_img1', F)

# EM6.3 : sphère bobinée en coupe
d = Dessin()
R = 24.0
fil_ = arc((0, 0), R, 0, 360, 120); courbe(d, fil_)
axe(d, (0, R + 6), (0, -R - 10), 'z', 2.8, 1.5)
spires = [math.degrees(math.acos(1 - (2 * k + 1) / 8)) for k in range(8)]     # équidistantes selon Oz
t = spires[1]
Pt = (R * sin(rad(t)), -R * cos(rad(t)))
marque(d, (0, 0), 'O', -3, 1.2)
d.fil((0, 0), Pt); d.fil((0, Pt[1]), Pt, pointille=True)
d.texte(Pt[0] / 2, Pt[1] - 1.6, 'r'); d.texte(Pt[0] / 2 + 1.6, Pt[1] / 2 + 3.4, 'a')
angle(d, (0, 0), 6, 90, 90 - t, 'θ', 9)
for u in spires:
    for cote, sortant in ((-1, True), (1, False)):
        borne(d, (cote * R * sin(rad(u)), -R * cos(rad(u))), sortant)
d.texte(-R - 5, -12, 'I'); d.texte(R + 5, -12, 'I')
d.save('EM6_3_cor_img1', F)


# EM6.3, question 1 : spire vue en coupe et champ d'un élément en un point de l'axe
d = Dessin()
R, z = 18.0, 24.0
axe(d, (0, 8), (0, -40), 'z', 2.8, 1.5)
d.fil((-R + 1.6, 0), (R - 1.6, 0), pointille=True)
d.texte(-R - 4.4, 1.1, 'I'); d.texte(R + 4.4, 1.1, 'I')
marque(d, (0, 0), 'O', -3, 4)
d.texte(R / 2, -1.8, 'R')
M = (0, -z)
d.fil(M, (R, 0), pointille=True); d.texte(R / 2 + 2.6, -z / 2, 'd')
borne(d, (-R, 0), True); borne(d, (R, 0), False)
h = math.hypot(R, z)
B = (M[0] + 14 * z / h, M[1] - 14 * R / h)
vec(d, M, B, 'd`E`' if False else None, couleur=ACIER)
nom_vecteur(d, B[0] + 4.0, B[1] + 1.0, 'B', '`d`')
angle(d, M, 8, -90, -math.degrees(math.atan2(z, R)), 'α', 11)
marque(d, M, 'M', -3.2, 1.2)
d.save('EM6_3_cor_img2', F)


# EM6.4 : fil replié en V (branches à l'angle α de l'axe Ox)
al, L = 42, 34.0
bout_h = (L * cos(rad(al)), -L * sin(rad(al)))
bout_b = (L * cos(rad(al)), L * sin(rad(al)))


def coude(d):
    fil(d, [bout_b, (0, 0), bout_h])
    sens(d, bout_b, (0, 0)); sens(d, (0, 0), bout_h)
    d.texte(bout_h[0] - 6.4, bout_h[1] + 3.0, 'I')
    axe(d, (-30, 0), (40, 0), 'x', 0, -2.0)
    angle(d, (0, 0), 9, 0, al, 'α', 12.0); angle(d, (0, 0), 9, 0, -al, 'α', 12.0)
    marque(d, (0, 0), 'O', -1.4, -2.6)


d = Dessin(); coude(d)
marque(d, (-20, 0), 'P', 0, -2.6); marque(d, (20, 0), "P'", 0, -2.6)
d.fil((-20, 8), (0, 8), pointille=True); d.fil((-20, 1), (-20, 9), pointille=True); d.fil((0, 2), (0, 9), pointille=True)
d.texte(-10, 12, 'd')
d.save('EM6_4_enon_img1', F)

d = Dessin()
P, O = (-28, 0), (0, 0)
u = (cos(rad(al)), -sin(rad(al)))
t = (P[0] - O[0]) * u[0] + (P[1] - O[1]) * u[1]
H = (t * u[0], t * u[1])
fil(d, [O, bout_h]); sens(d, O, bout_h); d.texte(bout_h[0] - 6.4, bout_h[1] + 3.0, 'I')
d.fil(O, (H[0] - 9 * u[0], H[1] - 9 * u[1]), pointille=True)
axe(d, (-36, 0), (36, 0), 'x', 0, -2.0)
d.fil(P, H); d.texte((P[0] + H[0]) / 2 - 3.6, (P[1] + H[1]) / 2 + 2.0, 'h')
n = math.hypot(P[0] - H[0], P[1] - H[1])
e1 = ((P[0] - H[0]) / n * 2.2, (P[1] - H[1]) / n * 2.2); e2 = (u[0] * 2.2, u[1] * 2.2)
d.fil((H[0] + e1[0], H[1] + e1[1]), (H[0] + e1[0] + e2[0], H[1] + e1[1] + e2[1]), (H[0] + e2[0], H[1] + e2[1]))
a0 = math.degrees(math.atan2(-(H[1] - P[1]), H[0] - P[0]))
angle(d, P, 10, a0, 0, 'β_1', 14.0)
angle(d, O, 7, 0, al, 'α', 10.0)
marque(d, P, 'P', -2.8, 3.6); marque(d, O, 'O', 1.0, 4.0); marque(d, H, 'H', -3.0, 1.0)
d.save('EM6_4_cor_img1', F)

# EM6.5 : deux fils et un cercle
d = Dessin()
fil(d, [(-36, 0), (-16, 0)]); sens(d, (-36, 0), (-16, 0))
fil(d, [(16, 0), (36, 0)]); sens(d, (16, 0), (36, 0))
arc_oriente(d, (0, 0), 16, 180, 0)
arc_oriente(d, (0, 0), 16, 180, 360)
marque(d, (0, 0), 'O', 0, 4.6)
d.fil((0, 0), arc((0, 0), 16, 40, 40, 1)[0], pointille=True); d.texte(4, -7, 'R')
d.texte(-27, -3, 'I'); d.texte(27, -3, 'I'); d.texte(0, -19, 'I/2'); d.texte(0, 23, 'I/2')
d.texte(-30, 7, '`fil 1`'); d.texte(30, 7, '`fil 2`')
d.save('EM6_5_enon_img1', F)

# EM6.6 : deux demi-spires
d = Dessin()
r = 13.0
fil(d, [(-2 * r, 0), (-r, 0)]); sens(d, (-2 * r, 0), (-r, 0))
fil(d, [(r, 0), (2 * r, 0)]); sens(d, (r, 0), (2 * r, 0))
arc_oriente(d, (0, 0), r, 180, 0)
arc_oriente(d, (0, 0), 2 * r, 0, -180)
marque(d, (0, 0), 'O', -3, 1)
a = arc((0, 0), r, 45, 45, 1)[0]; b = arc((0, 0), 2 * r, -50, -50, 1)[0]
d.fil((0, 0), a, pointille=True); d.fil((0, 0), b, pointille=True)
d.texte(2.4, -6, 'R'); d.texte(5, 11, '2R')
d.texte(0, -r - 3, 'I')
d.save('EM6_6_enon_img1', F)

# EM6.7 : les deux circuits
l = 15.0


def circuit1(d, lettres=False):
    pts = [(-2 * l, 0), (-l, 0), (-l, -l), (l, -l), (l, 0), (2 * l, 0)]
    fil(d, pts)
    for i in (0, 2, 4):
        sens(d, pts[i], pts[i + 1])
    marque(d, (0, 0), 'O', 0, 4.6)
    d.texte(-1.5 * l, 4.6, 'l'); d.texte(1.5 * l, 4.6, 'l'); d.texte(-l - 2.6, -l / 2, 'l'); d.texte(l + 2.6, -l / 2, 'l')
    d.texte(0, -l - 2.6, '2l'); d.texte(-1.5 * l, -2.6, 'I')
    if lettres:
        for p, n, dx, dy in ((pts[0], 'A', -3, 1), (pts[1], 'C', 1.8, 4.6), (pts[2], 'D', -2.6, -1.4),
                             (pts[3], 'F', 2.6, -1.4), (pts[4], 'G', -1.8, 4.6), (pts[5], 'H', 3, 1)):
            marque(d, p, n, dx, dy)


d = Dessin(); circuit1(d); d.save('EM6_7_enon_img1', F)
d = Dessin(); circuit1(d, True); d.fil((0, 0), (-l, -l), pointille=True); d.fil((0, 0), (l, -l), pointille=True)
borne(d, (-2, -8), False, ACIER); nom_vecteur(d, 2.8, -7, 'B'); d.save('EM6_7_cor_img1', F)
d = Dessin()
r = 4 * l / pi
fil(d, [(-r - l, 0), (-r, 0)]); sens(d, (-r - l, 0), (-r, 0))
fil(d, [(r, 0), (r + l, 0)]); sens(d, (r, 0), (r + l, 0))
arc_oriente(d, (0, 0), r, 180, 0)
marque(d, (0, 0), 'O', 0, 4.6)
d.texte(-r - l / 2, 4.6, 'l'); d.texte(r + l / 2, 4.6, 'l'); d.texte(-r - l / 2, -2.6, "I'")
d.texte(0, -r - 2.6, '4l')
d.save('EM6_7_enon_img2', F)


# EM6.8 : spire carrée, solénoïde en coupe, contour d'Ampère
def proj2(x, y, z):
    return (x + .55 * y, -(z + .42 * y))


d = Dessin()
s = 15.0
A, B_, C, D = proj2(s, -s, 0), proj2(s, s, 0), proj2(-s, s, 0), proj2(-s, -s, 0)
fil(d, [A, B_, C, D, A]); sens(d, A, B_); sens(d, D, A)
O, M = proj2(0, 0, 0), proj2(0, 0, 30)
axe(d, O, (0, -40), 'z', 2.6, 1.5); d.fil((0, 12), O, pointille=True)
for p, n, dx, dy in ((A, 'A', 1.5, 4.4), (B_, 'B', 3, 0), (C, 'C', -3, -1), (D, 'D', -2, 4.4)):
    marque(d, p, n, dx, dy)
marque(d, O, 'O', -3, 0); marque(d, M, 'M', -3, 0)
d.fil(O, A, pointille=True); d.fil(M, A)
a1 = math.degrees(math.atan2(-(A[1] - M[1]), A[0] - M[0]))
angle(d, M, 9, -90, a1, 'θ', 12.6)
d.texte(proj2(s + 4, 0, 0)[0], proj2(s + 4, 0, 0)[1] + 1, '2a')
d.texte(proj2(4, -s, 0)[0], proj2(4, -s, 0)[1] + 4.4, 'I')
d.save('EM6_8_enon_img1', F)

d = Dessin()
h, z1, z2, zm = 18.0, 0.0, 70.0, 45.0
courbe(d, [(z1, -h), (z2, -h), (z2, h), (z1, h), (z1, -h)])
for z in range(4, 70, 8):
    borne(d, (z, -h - 2.4)); borne(d, (z, h + 2.4), False)
axe(d, (-8, 0), (z2 + 16, 0), 'z', 0, 4)
marque(d, (zm, 0), 'M', 0, 4.6)
d.fil((zm, 0), (z1, -h)); d.fil((zm, 0), (z2, -h))
t1 = math.degrees(math.atan2(h, z1 - zm)); t2 = math.degrees(math.atan2(h, z2 - zm))
angle(d, (zm, 0), 13, 0, t2, 'θ_2', 16.4)
angle(d, (zm, 0), 6, 0, t1, 'θ_1', 8.6)
d.texte(z1, h + 9.5, 'z_1'); d.texte(z2, h + 9.5, 'z_2')
d.texte(-6, -h / 2, 'a√2')
d.save('EM6_8_cor_img1', F)

d = Dessin()
courbe(d, [(0, -12), (70, -12)]); courbe(d, [(0, 12), (70, 12)])
for z in range(5, 70, 10):
    borne(d, (z, -14.4)); borne(d, (z, 14.4), False)
axe(d, (-6, 0), (82, 0), 'z', 0, 4)
rect = [(20, -5), (50, -5), (50, -24), (20, -24)]
courbe(d, rect + [rect[0]], couleur=ROSE)
for a, b in ((rect[0], rect[1]), (rect[2], rect[3])):
    m = (a[0] + b[0]) / 2; u = 1 if b[0] > a[0] else -1
    d.brut(arrow((m - 1.5 * u, a[1]), (m + 1.5 * u, a[1]), color=ROSE, width=.3), (m, a[1]))
d.texte(35, -27, 'L')
d.save('EM6_8_cor_img2', F)
if __name__ == '__main__':
    planche(F, os.path.join(os.environ['TEMP'], 'planche_EM.png'))
