"""Figures des exercices EM3.1 à EM3.10.  py contenu/electromagnetisme/em3/figures_EM3.py"""
import math, os, sys
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, '..'))
from outils_em import (Dessin, planche, courbe, ellipse, vec, axe, marque, angle,   # noqa: E402
                       nom_vecteur, cos, sin, pi, COURBES, line, ACIER)

from outils_em import fond, arc_de, charge, PRUNE, ROSE   # noqa: E402

F = os.path.join(ICI, 'figures')
rad = math.radians


def droite(d, a, b, **k):
    courbe(d, [a, b], **k)


# EM3.1 : densité radiale de charge
d = Dessin()
g = d.graphe(0, 0, 9, 55)
d.axes(g, 6.4, -.47, .13, 'r', 'z(r)')
d.courbe(g, lambda x: -x * math.exp(-x), 0, 6)
d.rappel(g, (1, 0), (1, -math.exp(-1))); d.rappel(g, (1, -math.exp(-1)), (0, -math.exp(-1)))
d.repere(g, x=1, nom='a', cote='h')
d.repere(g, y=-math.exp(-1), nom='-q/(`e`a)')
d.save('EM3_1_cor_img1', F)


# EM3.2 : cylindre
def cylindre(d):
    R, H = 14, 46
    fond(d, arc_de((0, -H / 2), R, 3.5, 0, 180) + arc_de((0, H / 2), R, 3.5, 180, 360))
    ellipse(d, (0, -H / 2), R, 3.5, couleur=PRUNE)
    ellipse(d, (0, H / 2), R, 3.5, 180, 360, couleur=PRUNE); ellipse(d, (0, H / 2), R, 3.5, 0, 180, pointille=True)
    droite(d, (-R, -H / 2), (-R, H / 2), couleur=PRUNE); droite(d, (R, -H / 2), (R, H / 2), couleur=PRUNE)
    axe(d, (0, H / 2 + 7), (0, -H / 2 - 12), 'z', 2.6, 2)
    d.texte(R + 3, -H / 2 + 7, 'ρ')


d = Dessin(); cylindre(d)
d.fil((0, -23), (14, -23)); d.texte(7, -20.2, 'R')
d.save('EM3_2_enon_img1', F)
d = Dessin(); cylindre(d)
r, h = 8, 11
ellipse(d, (0, -h), r, 2.2, couleur=ROSE); ellipse(d, (0, h), r, 2.2, couleur=ROSE)
droite(d, (-r, -h), (-r, h), couleur=ROSE); droite(d, (r, -h), (r, h), couleur=ROSE)
d.fil((0, -h), (r, -h)); d.texte(4.2, -h + 4.4, 'r')
d.texte(-10.6, 1.2, 'h')
vec(d, (r, 4), (r + 12, 4))
nom_vecteur(d, r + 14.5, 2.8, 'E')
d.save('EM3_2_cor_img1', F)

d = Dessin()
g = d.graphe(0, 0, 13, 26)
d.axes(g, 4.3, -.08, 1.25, 'r', 'E')
d.courbe(g, lambda x: x, 0, 1); d.courbe(g, lambda x: 1 / x, 1, 4)
d.rappel(g, (1, 0), (1, 1)); d.rappel(g, (1, 1), (0, 1))
d.repere(g, x=1, nom='R'); d.repere(g, y=1, nom='ρR/(2ε_0)')
d.save('EM3_2_cor_img2', F)


# EM3.3 et EM3.10 : couche plane
def couche(d):
    fond(d, [(-14, -20), (14, -20), (14, 18), (-14, 18)])
    for x in (-14, 14):
        droite(d, (x, -20), (x, 18), couleur=PRUNE, epais=.45)
    axe(d, (-34, 0), (34, 0), 'x', 0, 4)
    axe(d, (0, 18), (0, -24), 'y', 2.6, 1.5)
    marque(d, (0, 0), 'O', -2.6, 4.2)
    d.texte(-17.5, 4.4, '-a'); d.texte(16.8, 4.4, 'a')
    d.texte(7, -13, 'ρ')


d = Dessin(); couche(d)
charge(d, (-14, 0), '(q, m)', -7, -1.4)
vec(d, (-14, 0), (-4, 0), couleur=PRUNE)
nom_vecteur(d, -8.6, -2.0, 'v'); d.texte(-7.2, -1.4, '_0', 'middle', PRUNE)
d.save('EM3_3_enon_img1', F)
d = Dessin(); couche(d); d.save('EM3_10_enon_img1', F)

# EM3.4 : plan percé
d = Dessin()
fond(d, [(-34, 10), (22, 10), (34, -10), (-22, -10)])
fond(d, arc_de((0, 0), 12, 5), '#fff')
courbe(d, [(-34, 10), (22, 10), (34, -10), (-22, -10), (-34, 10)], PRUNE)
ellipse(d, (0, 0), 12, 5, couleur=PRUNE)
axe(d, (0, 14), (0, -34), 'z', 2.6, 2)
marque(d, (0, 0), 'O', -2.8, -1); marque(d, (0, -24), 'M', -3, 1)
d.fil((0, 0), (12, 0)); d.texte(6, 4.0, 'R'); d.texte(-24, 4, 'σ')
d.save('EM3_4_enon_img1', F)


# EM3.5 : cavité
def cavite(d):
    O2 = (11 * cos(rad(35)), -11 * sin(rad(35)))
    fond(d, arc_de((0, 0), 26, 26)); fond(d, arc_de(O2, 10, 10), '#fff')
    ellipse(d, (0, 0), 26, 26, couleur=PRUNE, epais=.4)
    ellipse(d, O2, 10, 10, couleur=PRUNE, epais=.4)
    marque(d, (0, 0), 'O_1', 1.6, 4.4); marque(d, O2, 'O_2', 3.4, 2.8)
    d.fil((0, 0), O2)
    d.texte(-16, -6, 'ρ')
    return O2


d = Dessin(); O2 = cavite(d)
d.fil((0, 0), (26 * cos(rad(215)), -26 * sin(rad(215)))); d.texte(-8.5, 10.5, 'R')
d.fil(O2, (O2[0] + 10 * cos(rad(65)), O2[1] - 10 * sin(rad(65)))); d.texte(O2[0] + 4.2, O2[1] - 3.4, 'a')
d.texte(2.6, -5.4, 'd')
d.save('EM3_5_enon_img1', F)
d = Dessin(); O2 = cavite(d)
M = (O2[0] - 3.5, O2[1] - 2.0)
marque(d, M, 'M', -2.6, -1.2)
d.fil((0, 0), M, pointille=True); d.fil(O2, M, pointille=True)
u = (O2[0] / 11, O2[1] / 11)
vec(d, M, (M[0] + 6 * u[0], M[1] + 6 * u[1]))
nom_vecteur(d, M[0] + 6 * u[0] - .2, M[1] + 6 * u[1] + 4.6, 'E')
d.save('EM3_5_cor_img1', F)


# EM3.6 : demi-sphère, point du plan diamétral
def diametral(d, complet=False):
    R = 20
    fond(d, arc_de((0, 0), R, R, 180, 360) + arc_de((0, 0), R, 4.5, 0, 180))
    ellipse(d, (0, 0), R, 4.5, 180, 360, couleur=PRUNE); ellipse(d, (0, 0), R, 4.5, 0, 180, pointille=True)
    ellipse(d, (0, 0), R, R, 180, 360, couleur=PRUNE, epais=.45)
    if complet:
        ellipse(d, (0, 0), R, R, 0, 180, pointille=True)
    axe(d, (0, R + 6), (0, -R - 10), 'z', 2.6, 2)
    marque(d, (0, 0), 'O', -2.8, -1.2); marque(d, (10, 1.5), 'M', 1.6, -1.6)
    d.fil((0, 0), (10, 1.5))
    d.texte(-R - 2.4, 11, 'σ')


d = Dessin(); diametral(d); d.save('EM3_6_enon_img1', F)
d = Dessin(); diametral(d, True)
d.texte(-22.4, -10, 'σ')
vec(d, (10, 1.5), (10, -9))
nom_vecteur(d, 13.6, -7, 'E'); d.texte(15.6, -6.4, '_1', 'middle', ACIER)
vec(d, (10, 1.5), (10, 12))
nom_vecteur(d, 13.6, 11, 'E'); d.texte(15.6, 11.6, '_2', 'middle', ACIER)
d.save('EM3_6_cor_img1', F)

# EM3.7 : champ pour k = 20/9
d = Dessin()
g = d.graphe(0, 0, 18, 190)
d.axes(g, 2.8, -.135, .15, 'r', 'E_r')
d.courbe(g, lambda x: x / 3 - 20 / 45 * x ** 3, 0, 1)
d.courbe(g, lambda x: -1 / (9 * x * x), 1, 2.6)
d.rappel(g, (.5, 0), (.5, 1 / 9)); d.rappel(g, (.5, 1 / 9), (0, 1 / 9)); d.rappel(g, (1, 0), (1, -1 / 9))
d.repere(g, x=.5, nom='R/2'); d.repere(g, x=1, nom='R', cote='h')
d.repere(g, y=1 / 9, nom='ρ_0R/(9ε_0)')
d.save('EM3_7_cor_img1', F)


# EM3.8 : cerceau
def cerceau(d, M=True):
    ellipse(d, (0, 0), 6, 19, couleur=PRUNE, epais=.6)
    axe(d, (-12, 0), (56, 0), 'z', 0, 4)
    marque(d, (0, 0), 'O', -2.8, 4)
    d.fil((0, 0), (0, -19)); d.texte(-2.8, -9, 'R'); d.texte(-7, -19, 'λ')
    if M:
        marque(d, (32, 0), 'M', 0, 4.4)


d = Dessin(); cerceau(d); d.save('EM3_8_enon_img1', F)
d = Dessin(); cerceau(d, False)
x1, x2, r = 24, 40, 5.5
ellipse(d, (x1, 0), 2.0, r, couleur=ROSE); ellipse(d, (x2, 0), 2.0, r, couleur=ROSE)
droite(d, (x1, -r), (x2, -r), couleur=ROSE); droite(d, (x1, r), (x2, r), couleur=ROSE)
d.texte(x1 - 1, -r - 2.2, 'z'); d.texte(x2 + 3, -r - 2.2, 'z+`d`z')
d.fil((32, 0), (32, -r)); d.texte(34, -1.8, 'r')
d.save('EM3_8_cor_img1', F)

# EM3.9 : sphère creuse
d = Dessin()
fond(d, arc_de((0, 0), 24, 24)); fond(d, arc_de((0, 0), 14, 14), '#fff')
ellipse(d, (0, 0), 24, 24, couleur=PRUNE, epais=.5); ellipse(d, (0, 0), 14, 14, couleur=PRUNE, epais=.5)
marque(d, (0, 0), 'O', -2.6, -1)
a1, a2 = rad(250), rad(310)
d.fil((0, 0), (14 * cos(a1), -14 * sin(a1))); d.texte(-6.4, 8, 'αR')
d.fil((0, 0), (24 * cos(a2), -24 * sin(a2))); d.texte(12.6, 13.6, 'R')
M = (36 * cos(rad(28)), -36 * sin(rad(28)))
vec(d, (0, 0), M, couleur=ROSE); marque(d, M, 'M', 3, 0); d.texte(M[0] * .86 + 1.6, M[1] * .86 + 3.4, 'r')
d.texte(-30, 1, '`(I)`'); d.texte(-19, 1, '`(II)`'); d.texte(-8, -2, '`(III)`'); d.texte(-9, -16.5, 'ρ')
d.save('EM3_9_enon_img1', F)

# EM3.10 : champ et potentiel
d = Dessin()
g = d.graphe(0, 0, 9, 11)
d.axes(g, 3.4, -1.35, 1.5, 'x', 'E_x', x0=-3.2)
courbe(d, [g.P(-3, -1), g.P(-1, -1), g.P(1, 1), g.P(3, 1)], couleur=COURBES[0])
d.rappel(g, (1, 0), (1, 1)); d.rappel(g, (-1, 0), (-1, -1))
d.repere(g, x=1, nom='a'); d.repere(g, x=-1, nom='-a', cote='h')
d.texte(g.P(0, 1)[0] - 1.6, g.P(0, 1)[1] + 1, 'ρa/ε_0', 'end')
d.fil(g.P(-.06, 1), g.P(.06, 1))
g = d.graphe(0, 44, 9, 7)
d.axes(g, 3.4, -2.8, .9, 'x', 'V', x0=-3.2)
d.courbe(g, lambda x: -x * x / 2, -1, 1)
d.courbe(g, lambda x: .5 - abs(x), -3, -1); d.courbe(g, lambda x: .5 - abs(x), 1, 3)
d.rappel(g, (1, 0), (1, -.5)); d.rappel(g, (-1, 0), (-1, -.5))
d.repere(g, x=1, nom='a', cote='h'); d.repere(g, x=-1, nom='-a', cote='h')
d.save('EM3_10_cor_img1', F)
if __name__ == '__main__':
    planche(F, os.path.join(os.environ['TEMP'], 'planche_EM.png'))
