"""Figures des exercices EM5.1 à EM5.7.  py contenu/electromagnetisme/em5/figures_EM5.py"""
import math, os, sys
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, '..'))
from outils_em import (Dessin, planche, courbe, ellipse, vec, axe, marque, angle,   # noqa: E402
                       nom_vecteur, arrow, line, point, cos, sin, pi, sqrt, COURBES)

from outils_em import fond, arc_de, PRUNE, ROSE, ACIER   # noqa: E402

F = os.path.join(ICI, 'figures')
rad = math.radians


def fleche(d, pts, k, couleur=None):
    """Pointe de parcours posée sur la courbe, au point de rang k."""
    couleur = couleur or ACIER
    a, b = pts[k], pts[k + 1]
    u = (b[0] - a[0], b[1] - a[1]); n = math.hypot(*u)
    c = (a[0] + 2.6 * u[0] / n, a[1] + 2.6 * u[1] / n)
    d.brut(arrow(a, c, color=couleur, width=.3), a, c)


def sortant(d, p, nom='B', dx=4.4, dy=1.0):
    """Vecteur perpendiculaire à la figure, dirigé vers le lecteur."""
    ellipse(d, p, 1.7, 1.7, couleur=ACIER)
    d.brut(point(p, color=ACIER), p)
    nom_vecteur(d, p[0] + dx, p[1] + dy, nom)


# EM5.1 : électron élastiquement lié dans un champ magnétique
d = Dessin()
axe(d, (-4, 0), (36, 0), 'x', 1.6, 1.0); axe(d, (0, 4), (0, -28), 'z', 0, -1.2)
d.texte(-1.6, 3.6, 'O', 'end')
M_ = (24.0, -16.0)
n_ = 12
L_ = math.hypot(*M_)
u_, w_ = (M_[0] / L_, M_[1] / L_), (-M_[1] / L_, M_[0] / L_)
pts_ = [(0, 0), (3 * u_[0], 3 * u_[1])]
for k_ in range(n_):
    t_ = 3 + (L_ - 6) * (k_ + .5) / n_
    pts_.append((t_ * u_[0] + (1.5 if k_ % 2 else -1.5) * w_[0], t_ * u_[1] + (1.5 if k_ % 2 else -1.5) * w_[1]))
pts_ += [((L_ - 3) * u_[0], (L_ - 3) * u_[1]), M_]
courbe(d, pts_)
marque(d, (0, 0)); d.brut(point(M_, color=PRUNE), M_); d.texte(M_[0] + 2.4, M_[1] - 1.0, 'M', 'start')
ellipse(d, (-12, -20), 1.9, 1.9, couleur=ACIER)
courbe(d, [(-13.3, -21.3), (-10.7, -18.7)], ACIER); courbe(d, [(-13.3, -18.7), (-10.7, -21.3)], ACIER)
nom_vecteur(d, -7.4, -20, 'B')
d.save('EM5_1_enon_img1', F)

# mouvement issu du repos : u = e^{-jω_L t} (cos ω't + j ω_L/ω' sin ω't), ω_L/ω_o = 0,08
d = Dessin()
r_ = 24.0
axe(d, (-28, 0), (30, 0), 'x', 1.6, 1.0); axe(d, (0, 28), (0, -28), 'z', 0, -1.2)
al_ = .08
wp_ = sqrt(1 + al_**2)


def rosette(t):
    re = cos(al_ * t) * cos(wp_ * t) + al_ / wp_ * sin(al_ * t) * sin(wp_ * t)
    im = -sin(al_ * t) * cos(wp_ * t) + al_ / wp_ * cos(al_ * t) * sin(wp_ * t)
    return (r_ * re, -r_ * im)


pts_ = [rosette(k_ * (pi / 2 / al_) / 900) for k_ in range(901)]
courbe(d, pts_, ACIER)
fleche(d, pts_, 22); fleche(d, pts_, 62)
d.brut(point((r_, 0), color=PRUNE), (r_, 0)); d.texte(r_, 4.2, 'M_{.o}')
d.save('EM5_1_cor_img1', F)

# EM5.2 et EM5.4 : spirale logarithmique
def spirale(d, nom_champ=True, nom_centre='`M`_{Ω}'):
    s, wt = 90.0, 4.0
    C = (s / (1 + wt * wt), s * wt / (1 + wt * wt))          # M_Ω (y vers le bas)
    O = (0.0, 0.0)
    rx, ry = O[0] - C[0], O[1] - C[1]
    pts = []
    for k in range(481):
        th = 4 * pi * k / 480
        e = math.exp(-th / wt)
        pts.append((C[0] + e * (rx * cos(th) - ry * sin(th)), C[1] + e * (rx * sin(th) + ry * cos(th))))
    axe(d, (-10, 0), (34, 0), 'x', 0, 4)
    axe(d, (0, 36), (0, -12), 'y', 3, 1)
    courbe(d, pts, couleur=ACIER)
    fleche(d, pts, 40)
    vec(d, (0, 0), (17, 0), couleur=PRUNE); nom_vecteur(d, 14, -2.2, 'v'); d.texte(15.6, -1.6, '_0', 'middle', PRUNE)
    marque(d, O, 'O', -3, -1.6)
    marque(d, C, nom_centre, 6.4, 1)
    if nom_champ:
        sortant(d, (-14, -12))


d = Dessin(); spirale(d); d.save('EM5_2_cor_img1', F)
d = Dessin(); spirale(d, True, '`M`_{∞}'); d.save('EM5_4_cor_img1', F)

# EM5.3 : cycloïde
d = Dessin()
R = 9.0
pts = [(R * (t - sin(t)), -R * (1 - cos(t))) for t in (4 * pi * k / 300 for k in range(301))]
axe(d, (-6, 0), (4 * pi * R + 10, 0), 'x', 0, 4)
axe(d, (0, 4), (0, -30), 'y', 3, 1)
courbe(d, pts, couleur=ACIER)
fleche(d, pts, 45); fleche(d, pts, 195)
d.fil((0, -2 * R), (pi * R, -2 * R), pointille=True); d.fil((pi * R, -2 * R), (pi * R, 0), pointille=True)
d.texte(-4, -2 * R + 1, '2R')
d.texte(pi * R, 4.2, 'πR'); d.texte(2 * pi * R, 4.2, '2πR')
marque(d, (0, 0), 'O', -2.6, 4.2)
d.save('EM5_3_cor_img1', F)

# EM5.5 : les deux cercles
d = Dessin()
a = 13.0
axe(d, (-20, 0), (30, 0), 'x', 0, 4)
axe(d, (0, 2 * a + 4), (0, -2 * a - 6), 'y', 3, 1)
for sg, nom in ((1, 'proton'), (-1, 'électron')):
    pts = [(a * sin(t), sg * a * (1 - cos(t))) for t in (2 * pi * k / 120 for k in range(121))]
    courbe(d, pts, couleur=ACIER if sg > 0 else ROSE)
    fleche(d, pts, 30, ACIER if sg > 0 else ROSE)
    fleche(d, pts, 90, ACIER if sg > 0 else ROSE)
    marque(d, (0, sg * a), '`C`', -3, 1)
    d.texte(a + 9, sg * a + 1, '`%s`' % nom)
marque(d, (0, 0), 'O', -3, -1.6)
sortant(d, (-24, -20))
d.save('EM5_5_cor_img1', F)

# EM5.6 : déviation dans la région Ω
def region(d, L=34.0):
    d.fil((0, -30), (0, 12)); d.fil((L, -30), (L, 12))
    axe(d, (-20, 0), (L + 22, 0), 'z', 0, 4)
    axe(d, (0, 8), (0, -36), 'x', 3, 1)
    d.texte(L, 16, 'z = L')
    d.texte(L * .5, -26, 'Ω')


d = Dessin()
region(d)
rho, L = 44.0, 34.0
tL = math.asin(L / rho)
pts = [(rho * sin(t), -rho * (1 - cos(t))) for t in (tL * k / 60 for k in range(61))]
courbe(d, [(-18, 0), (0, 0)], couleur=ACIER); courbe(d, pts, couleur=ACIER)
fleche(d, pts, 34)
S = pts[-1]
fin = (S[0] + 16 * cos(tL), S[1] - 16 * sin(tL))
vec(d, S, fin, couleur=PRUNE)
d.fil(S, (S[0] + 17, S[1]), pointille=True)
angle(d, S, 9, 0, math.degrees(tL), 'Δθ', 14.5)
vec(d, (-18, 0), (-8, 0), couleur=PRUNE); nom_vecteur(d, -13, -2.2, 'v'); d.texte(-11.4, -1.6, '_0', 'middle', PRUNE)
marque(d, (0, 0), 'O', -3, 4)
ellipse(d, (10, -20), 1.7, 1.7, couleur=ACIER); d.brut(point((10, -20), color=ACIER), (10, -20)); nom_vecteur(d, 14.6, -19, 'B')
d.save('EM5_6_cor_img1', F)

# EM5.6 : l'hélice, en perspective
d = Dessin()
r, pas = 9.0, 17.0
pts = [(pas * t / (2 * pi) + 5.5 * sin(t), -r * (1 - cos(t)) - 3.8 * sin(t)) for t in (6 * pi * k / 360 for k in range(361))]
axe(d, (-8, 0), (3 * pas + 16, 0), 'y', 0, 4)
axe(d, (0, 4), (0, -28), 'x', 3, 1)
axe(d, (0, 0), (12, -8.3), 'z', 2.5, 0)
courbe(d, pts, couleur=ACIER)
fleche(d, pts, 30); fleche(d, pts, 270)
courbe(d, [(pas, 5), (2 * pas, 5)]); courbe(d, [(pas, 4), (pas, 6)]); courbe(d, [(2 * pas, 4), (2 * pas, 6)])
d.texte(1.5 * pas, 10, 'p')
marque(d, (0, 0), 'O', -3, 4)
vec(d, (20, -24), (34, -24)); nom_vecteur(d, 37.4, -23, 'B')
d.save('EM5_6_cor_img2', F)


# EM5.7 : cylindre chargé, vu dans le plan xOy
R = 22.0


def cylindre(d):
    fond(d, arc_de((0, 0), R, R))
    ellipse(d, (0, 0), R, R, couleur=PRUNE)
    axe(d, (-R - 8, 0), (R + 14, 0), 'x', 0, 4)
    axe(d, (0, R + 6), (0, -R - 10), 'y', 3, 1)
    marque(d, (0, 0), 'O', -3, 4)
    marque(d, (R, 0), 'A', 2.8, 4)


d = Dessin()
cylindre(d)
al = 40
P = (R - 14 * cos(rad(al)), -14 * sin(rad(al)))
vec(d, (R, 0), P, couleur=PRUNE); nom_vecteur(d, P[0] - 2.6, P[1] - .4, 'v'); d.texte(P[0] - 1.0, P[1] + .2, '_0', 'middle', PRUNE)
angle(d, (R, 0), 7, 180, 180 - al, 'α', 10)
d.texte(-13, -12, 'ρ')
d.save('EM5_7_enon_img1', F)

d = Dessin()
cylindre(d)
al = rad(60)
for beta, coul, nx, ny in ((.35, COURBES[0], -13, -3.5), (1.0, COURBES[1], -10, -15), (3.0, COURBES[2], 9, -21)):
    ts = math.atan2(2 * beta * cos(al), beta * beta - 1)
    pts = [(R * (cos(t) - beta * cos(al) * sin(t)), -R * beta * sin(al) * sin(t))
           for t in (ts * k / 90 for k in range(91))]
    courbe(d, pts, couleur=coul)
    fleche(d, pts, 40, coul)
    marque(d, pts[-1])
d.texte(-12, -2.6, '1'); d.texte(-8.5, -13.5, '2'); d.texte(10.6, -14.5, '3')
d.save('EM5_7_cor_img1', F)

# EM5.7 : vitesse élevée, la trajectoire est la corde AA∞
d = Dessin()
cylindre(d)
al = 35
Ainf = (R * cos(rad(180 - 2 * al)), -R * sin(rad(180 - 2 * al)))
corde = [(R + (Ainf[0] - R) * k / 40, Ainf[1] * k / 40) for k in range(41)]
courbe(d, corde, couleur=ACIER)
fleche(d, corde, 24)
d.fil((0, 0), Ainf)
marque(d, Ainf, 'A_∞', -3.2, -1.8)
angle(d, (R, 0), 7, 180, 180 - al, 'α', 10)
angle(d, (0, 0), 6, 0, 180 - 2 * al, '`Δ`θ', 10.5)
d.save('EM5_7_cor_img2', F)

# EM5.7 : vitesse initiale tangente, trois valeurs de β = v0 / (Rω)
d = Dessin()
cylindre(d)
for beta, coul, a1, k_fl, tirets in ((.6, COURBES[0], 360, 40, False), (1.0, COURBES[1], 360, 40, False),
                                     (1.3, COURBES[2], 180, 30, True)):
    pts = [(R * cos(rad(a1 * k / 180)), -beta * R * sin(rad(a1 * k / 180))) for k in range(181)]
    if tirets:
        for k in range(0, 180, 6):
            courbe(d, pts[k:k + 4], couleur=coul)
    else:
        courbe(d, pts, couleur=coul)
    if not tirets:
        fleche(d, pts, k_fl, coul)
vec(d, (R, 0), (R, -11), couleur=PRUNE); nom_vecteur(d, R + 3.2, -8, 'v'); d.texte(R + 4.8, -7.4, '_0', 'middle', PRUNE)
d.texte(-9, -7, 'β = `0,6`', 'middle', COURBES[0])
d.texte(-21.5, -19, 'β = `1`', 'middle', COURBES[1])
d.texte(16.5, -27, 'β = `1,3`', 'middle', COURBES[2])
d.save('EM5_7_cor_img3', F)


# EM5.7 : angle de sortie en fonction de β, pour α = 60°
def sortie(beta, al=rad(60)):
    ts = math.atan2(2 * beta * cos(al), beta * beta - 1)
    return math.degrees(math.atan2(beta * sin(al) * sin(ts), cos(ts) - beta * cos(al) * sin(ts)))


d = Dessin()
g = d.graphe(0, 0, 10, .26)
d.axes(g, 8.8, 0, 205, 'β', '`Δ`θ')
d.courbe(g, sortie, 0.001, 8.3)
d.brut(line(g.P(0, 60), g.P(8.3, 60), color=COURBES[0], dots=True), g.P(0, 60), g.P(8.3, 60))
d.texte(g.X(8.3), g.Y(60) + 3.6, 'π - 2α', 'end', COURBES[0])
d.rappel(g, (1, 0), (1, 120)); d.rappel(g, (0, 120), (1, 120))
for v in (1, 2, 4, 6, 8):
    d.repere(g, x=v, nom=str(v))
for v, t in ((60, '`60°`'), (120, '`120°`'), (180, '`180°`')):
    d.repere(g, y=v, nom=t)
d.save('EM5_7_cor_img4', F)
if __name__ == '__main__':
    planche(F, os.path.join(os.environ['TEMP'], 'planche_EM.png'))
