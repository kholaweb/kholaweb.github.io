"""Figures des exercices EM4.1 à EM4.3.  py contenu/electromagnetisme/em4/figures_EM4.py"""
import math, os, sys
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, '..'))
from outils_em import (Dessin, planche, courbe, ellipse, vec, axe, marque, angle,   # noqa: E402
                       nom_vecteur, cos, sin, pi, COURBES)

from outils_em import fond, arc_de, charge, PRUNE, ROSE, ACIER   # noqa: E402

F = os.path.join(ICI, 'figures')
rad = math.radians


# EM4.1 : quadripôle
def quadripole(d, distances=False):
    axe(d, (-30, 0), (34, 0), 'z', 0, 4)
    charge(d, (-18, 0), 'A (-q)', 0, 5); charge(d, (0, 0), 'O (2q)', 0, 5); charge(d, (18, 0), 'B (-q)', 0, 5)
    M = (38 * cos(rad(58)), -38 * sin(rad(58)))
    marque(d, M, 'M', 3, 0)
    d.fil((0, 0), M); d.texte(M[0] * .55 - 2.6, M[1] * .55, 'r')
    angle(d, (0, 0), 7, 0, 58, 'θ', 10.5)
    if distances:
        d.fil((-18, 0), M, pointille=True); d.fil((18, 0), M, pointille=True)
        d.texte(-2, -18.5, 'r_A'); d.texte(22.6, -14, 'r_B')


d = Dessin(); quadripole(d); d.save('EM4_1_enon_img1', F)
d = Dessin(); quadripole(d, True); d.save('EM4_1_cor_img1', F)

# EM4.2 : anneau et dipôle
d = Dessin()
ellipse(d, (0, 0), 6, 19, couleur=PRUNE, epais=.6)
axe(d, (-12, 0), (52, 0), 'z', 0, 4)
marque(d, (0, 0), 'O', -2.8, 4)
d.fil((0, 0), (0, -19)); d.texte(-2.8, -9, 'R'); d.texte(-7, -19, 'λ')
vec(d, (25, 0), (35, 0), couleur=ROSE); nom_vecteur(d, 30, -2.4, 'p')
d.save('EM4_2_enon_img1', F)

d = Dessin()
g = d.graphe(0, 0, 10, 40)
U = lambda x: -x / (1 + x * x) ** 1.5
d.axes(g, 4.3, -.5, .55, 'z', 'E_{p}', x0=-4)
d.courbe(g, U, -4, 4)
ze = 2 ** -.5
d.rappel(g, (ze, 0), (ze, U(ze))); d.rappel(g, (-ze, 0), (-ze, U(-ze)))
d.repere(g, x=ze, nom='z_e', cote='h'); d.repere(g, x=-ze, nom='-z_e')
d.save('EM4_2_cor_img1', F)

# EM4.2, corrigé : champ d'un élément d'anneau en un point de l'axe
d = Dessin()
ellipse(d, (0, 0), 6, 19, couleur=PRUNE, epais=.6)
axe(d, (-12, 0), (60, 0), 'z', 0, 4)
marque(d, (0, 0), 'O', -2.8, 4)
M = (36, 0)
d.fil((0, 0), (0, -19)); d.texte(-2.8, -9, 'R')
charge(d, (0, -19)); d.texte(0, -21.6, '`d`l')
d.fil((0, -19), M, pointille=True)
th = math.degrees(math.atan2(19, 36))
u = (cos(rad(th)), sin(rad(th)))
B = (M[0] + 15 * u[0], M[1] + 15 * u[1])
vec(d, M, B, 'd`E`', 3.4, 2.4)
d.fil((B[0], B[1]), (B[0], 0), pointille=True)
d.texte(B[0], -2.4, '`d`E_z', 'middle', ACIER)
angle(d, M, 9, 180, 180 - th, 'θ', 12.5)
marque(d, M, 'M', 0, 4.4)
d.save('EM4_2_cor_img2', F)

# EM4.2, corrigé : petit cylindre de Gauss autour de l'axe
d = Dessin()
ellipse(d, (0, 0), 5, 16, couleur=PRUNE, epais=.6)
axe(d, (-10, 0), (66, 0), 'z', 0, 4)
marque(d, (0, 0), 'O', -2.8, 4)
ellipse(d, (26, 0), 2, 6); ellipse(d, (44, 0), 2, 6)
d.fil((26, -6), (44, -6)); d.fil((26, 6), (44, 6))
d.fil((35, 0), (35, -6)); d.texte(37, -1.8, 'ρ')
vec(d, (12.5, -3), (23.5, -3), couleur=ACIER); d.texte(16, -5.4, 'E_z(z)', 'middle', ACIER)
vec(d, (46.8, -3), (57.8, -3), couleur=ACIER); d.texte(56, -5.4, 'E_z(z + `d`z)', 'middle', ACIER)
vec(d, (35, 6), (35, 14), couleur=ACIER); d.texte(31.6, 13.4, 'E_ρ', 'middle', ACIER)
d.texte(26, 10.6, 'z'); d.texte(45, 10.6, 'z + `d`z')
d.save('EM4_2_cor_img3', F)

# EM4.3 : segment
d = Dessin()
d.brut('', (-10, -30), (40, 26))
axe(d, (0, 24), (0, -30), 'z', 2.6, 1.5)
courbe(d, [(0, -22), (0, 22)], PRUNE, epais=.8)
marque(d, (0, -22), 'B', -3, 1); marque(d, (0, 22), 'A', -3, 1); marque(d, (0, 0), 'O', -3, 1)
marque(d, (34, 0), 'M', 3, 1)
d.fil((0, 0), (34, 0), pointille=True); d.texte(18, -2, 'r')
d.texte(-3.2, -12, 'λ')
d.save('EM4_3_enon_img1', F)

d = Dessin()
d.brut('', (-10, -30), (40, 26))
axe(d, (0, 24), (0, -30), 'z', 2.6, 1.5)
courbe(d, [(0, -22), (0, 22)], PRUNE, epais=.8)
marque(d, (0, -22), 'B', -3, 1); marque(d, (0, 22), 'A', -3, 1); marque(d, (0, 0), 'O', -3, 1)
marque(d, (34, 0), 'M', 0, 4.4)
d.fil((0, 0), (34, 0), pointille=True); d.texte(18, 4.4, 'r')
marque(d, (0, -14), 'P', -3, 1); d.fil((0, -14), (34, 0))
angle(d, (34, 0), 9, 180, 158, 'α', 12.5)
vec(d, (34, 0), (34 + 12 * cos(rad(-22.4)), -12 * sin(rad(-22.4))), 'd`E`', 3.4, 2.6)
d.save('EM4_3_cor_img1', F)

d = Dessin()
courbe(d, [(0, -28), (0, 26)], PRUNE, epais=.8)
courbe(d, [(0, 27.6), (0, 29.2)], PRUNE, epais=.8); courbe(d, [(0, 30.6), (0, 32.2)], PRUNE, epais=.8)
courbe(d, [(0, -29.6), (0, -31.2)], PRUNE, epais=.8); courbe(d, [(0, -32.6), (0, -34.2)], PRUNE, epais=.8)
axe(d, (0, -34.2), (0, -39), 'z', 2.6, 1.5)
ellipse(d, (0, -16), 15, 4, couleur=ROSE)
ellipse(d, (0, 16), 15, 4, couleur=ROSE)
courbe(d, [(-15, -16), (-15, 16)], couleur=ROSE); courbe(d, [(15, -16), (15, 16)], couleur=ROSE)
d.fil((0, -16), (15, -16)); d.texte(8, -13.2, 'r')
d.texte(-18, 1, 'h'); d.texte(-3, -24, 'λ')
vec(d, (15, 0), (28, 0)); nom_vecteur(d, 30.5, 1.0, 'E')
d.save('EM4_3_cor_img2', F)


# EM4.3 : les deux fils, vus dans le plan xOy
def fils(d, M=True):
    axe(d, (-30, 0), (34, 0), 'x', 0, 4)
    axe(d, (0, 8), (0, -30), 'y', 2.6, 1.5)
    charge(d, (-12, 0), 'A_2 (-λ)', -2, 5); charge(d, (12, 0), 'A_1 (+λ)', 3, 5); marque(d, (0, 0), 'O', -2.4, 4.4)
    P = (30 * cos(rad(52)), -30 * sin(rad(52)))
    marque(d, P, 'M', 3, 0)
    d.fil((0, 0), P); d.fil((-12, 0), P, pointille=True); d.fil((12, 0), P, pointille=True)
    d.texte(P[0] * .45 - 2.4, P[1] * .45, 'r'); d.texte(18.4, -10, 'r_1'); d.texte(-4.5, -13.5, 'r_2')
    angle(d, (0, 0), 5.5, 0, 52, 'θ', 8)


d = Dessin(); fils(d); d.save('EM4_3_cor_img3', F)
if __name__ == '__main__':
    planche(F, os.path.join(os.environ['TEMP'], 'planche_EM.png'))
