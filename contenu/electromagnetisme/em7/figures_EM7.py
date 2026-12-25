"""Figures des exercices EM7.1 à EM7.3.  py contenu/electromagnetisme/em7/figures_EM7.py"""
import math, os, sys
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, '..'))
from outils_em import (Dessin, planche, courbe, ellipse, vec, axe, marque, angle,   # noqa: E402
                       nom_vecteur, arrow, cos, sin, pi, sqrt, COURBES)

from outils_em import fond, arc_de, PRUNE, ROSE, ACIER   # noqa: E402

F = os.path.join(ICI, 'figures')
rad = math.radians
ROUGE = COURBES[0]


def borne(d, p, sortant=True):
    ellipse(d, p, 1.5, 1.5)
    if sortant:
        marque(d, p)
    else:
        for s in (1, -1):
            courbe(d, [(p[0] - 1.0, p[1] - s), (p[0] + 1.0, p[1] + s)])


def indice(d, x, y, n):
    nom_vecteur(d, x, y, 'B'); d.texte(x + 2.3, y + .6, '_%s' % n, 'middle', ACIER)


# EM7.1 : la demi-couche en perspective
d = Dessin()
r, ry, h = 15.0, 6.0, 36.0
fond(d, arc_de((0, 0), r, ry, 0, 180) + arc_de((0, h), r, ry, 180, 0))
ellipse(d, (0, 0), r, ry, 0, 180, couleur=PRUNE, epais=.6)
ellipse(d, (0, h), r, ry, 0, 180, couleur=PRUNE, epais=.6)
courbe(d, [(-r, 0), (-r, h)], PRUNE, epais=.6); courbe(d, [(r, 0), (r, h)], PRUNE, epais=.6)
d.fil((-r, 0), (r, 0), pointille=True)
marque(d, (4, 0), 'M', 0, 4.4)
for x, y in ((-9, 24), (0, 22), (9, 24)):
    d.brut(arrow((x, y), (x, y - 10), width=.4), (x, y), (x, y - 10))
d.texte(-6, 19, 'I')
d.save('EM7_1_enon_img1', F)

# EM7.1 : coupe, couche complétée
d = Dessin()
R = 22.0
ellipse(d, (0, 0), R, R, 0, 180, couleur=PRUNE, epais=.6)
ellipse(d, (0, 0), R, R, 180, 360, pointille=True)
for t in (30, 60, 90, 120, 150):
    borne(d, (R * cos(rad(t)) * 1.13, -R * sin(rad(t)) * 1.13))
    borne(d, (R * cos(rad(t)) * 1.13, R * sin(rad(t)) * 1.13))
axe(d, (-R - 10, 0), (R + 14, 0), 'x', 0, 4)
axe(d, (0, R + 8), (0, -R - 11), 'y', 3, 1)
marque(d, (0, 0), 'O', -3.4, 4.6)
d.texte(R * cos(rad(30)) * 1.13 + 4, -R * sin(rad(30)) * 1.13 + 1, 'I')
M = (10.0, 0.0)
marque(d, M, 'M', 0, -2.6)
vec(d, M, (M[0] + 9, 0)); indice(d, M[0] + 6, -3.4, 1)
vec(d, M, (M[0] - 9, 0)); indice(d, M[0] - 7.4, 6.6, 2)
d.save('EM7_1_cor_img1', F)

# EM7.2 : le tore en perspective
d = Dessin()
Ro, Ri, k, a = 34.0, 20.0, .34, 14.0
for rayon in (Ro, Ri):
    ellipse(d, (0, -a / 2), rayon, rayon * k, couleur=PRUNE)
ellipse(d, (0, a / 2), Ro, Ro * k, 180, 360, couleur=PRUNE); ellipse(d, (0, a / 2), Ro, Ro * k, 0, 180, pointille=True)
ellipse(d, (0, a / 2), Ri, Ri * k, 0, 180, pointille=True)
courbe(d, [(-Ro, -a / 2), (-Ro, a / 2)], PRUNE); courbe(d, [(Ro, -a / 2), (Ro, a / 2)], PRUNE)
sec = [(Ri, -a / 2), (Ro, -a / 2), (Ro, a / 2), (Ri, a / 2), (Ri, -a / 2)]
courbe(d, sec, epais=.6)
for dx, dy in ((-1.6, -1.1), (-3.2, -2.2)):
    courbe(d, [(p[0] + dx, p[1] + dy) for p in sec])
axe(d, (0, 0), (Ro + 14, 0), 'x', 0, 4)
axe(d, (0, a), (0, -30), 'y', 3, 1)
marque(d, (0, 0), 'O', -3, 1)
marque(d, ((Ro + Ri) / 2 + 2, 0), 'M', 0, -2.4)
d.brut(arrow((Ro, 3.5), (Ro, -3.5), width=.6), (Ro, 3.5), (Ro, -3.5))
d.texte(Ro + 4, -5, 'I')
d.save('EM7_2_enon_img1', F)

# EM7.2 : coupe méridienne
d = Dessin()
R, a = 26.0, 14.0
for s in (1, -1):
    carre = [(s * (R - a / 2), -a / 2), (s * (R + a / 2), -a / 2), (s * (R + a / 2), a / 2),
             (s * (R - a / 2), a / 2), (s * (R - a / 2), -a / 2)]
    fond(d, carre)
    courbe(d, carre, PRUNE, epais=.6)
axe(d, (-R - a, 0), (R + a + 6, 0), 'x', 0, 4)
axe(d, (0, a + 6), (0, -a - 8), 'y', 3, 1)
marque(d, (0, 0), 'O', -3, 4.6)
marque(d, (R + 1, -3), 'M', 3, 1)
courbe(d, [(0, a / 2 + 5), (R, a / 2 + 5)])
for x in (0, R):
    courbe(d, [(x, a / 2 + 4), (x, a / 2 + 6)])
d.fil((R, -a / 2), (R, a / 2 + 4), pointille=True)
d.texte(R / 2, a / 2 + 10, 'R')
d.texte(-R, -a / 2 - 3, 'a'); d.texte(-R - a / 2 - 3, 1.2 - 3.6, 'a')
d.save('EM7_2_cor_img1', F)

# EM7.3 : la nappe cylindrique
d = Dessin()
r, ry, h = 13.0, 4.5, 40.0
fond(d, arc_de((0, 0), r, ry, 0, 180) + arc_de((0, h), r, ry, 180, 360))
ellipse(d, (0, 0), r, ry, couleur=PRUNE, epais=.6)
ellipse(d, (0, h), r, ry, 180, 360, couleur=PRUNE, epais=.6); ellipse(d, (0, h), r, ry, 0, 180, pointille=True)
courbe(d, [(-r, 0), (-r, h)], PRUNE, epais=.6); courbe(d, [(r, 0), (r, h)], PRUNE, epais=.6)
axe(d, (0, h + 8), (0, -16), 'z', 2.6, 1.5)
for x in (-8, 8):
    vec(d, (x, 30), (x, 16), couleur=ROSE)
d.texte(-4.6, 24, 'j_s', 'middle', ROSE)
d.fil((0, 0), (r, 0)); d.texte(6, -.8, 'a')
d.save('EM7_3_cor_img1', F)
if __name__ == '__main__':
    planche(F, os.path.join(os.environ['TEMP'], 'planche_EM.png'))
