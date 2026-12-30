"""Figures de M4.6, réécrit le 30 décembre 2026 : élastique, anneau et gouttière.

    py -X utf8 contenu/figures_28.py
"""
import math, os, sys

RACINE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(RACINE, '..', 'scripts'))
from schemas import Dessin                         # noqa: E402
from couleurs import colorer                       # noqa: E402
colorer(globals())

F = os.path.join(RACINE, 'mecanique', 'm4', 'figures')
PI, cos, sin = math.pi, math.cos, math.sin


def pt(x, y):
    return (x, -y)


def ligne(d, p, q, pointille=False):
    d.brut(kc.line(pt(*p), pt(*q), dashed=pointille, color='#000', width=.2), pt(*p), pt(*q))


def gouttiere(d, r):
    pts = [pt(r * cos(-k * PI / 120), r * sin(-k * PI / 120)) for k in range(61)]
    d.brut(kc.poly(pts, color=kc.PRUNE, width=.8), *pts)


def anneau(d, p):
    d.brut('<circle cx="%.3f" cy="%.3f" r="1.1" fill="#fff" stroke="#000" stroke-width="0.3"/>' % pt(*p),
           pt(p[0] - 1.2, p[1] - 1.2), pt(p[0] + 1.2, p[1] + 1.2))


def force(d, p, q, lettre, dx, dy):
    vect(d, p, q)
    nom_vecteur(d, (q[0] + dx, q[1] + dy), lettre)


# ---- énoncé : le montage
d = Dessin()
a, l0, th = 40.0, 20.0, .95
O, B, A, D = (0, 0), (a, 0), (a + l0, 0), (0, -a)
M = (a * cos(th), -a * sin(th))
gouttiere(d, a + 1.8)
ligne(d, O, B, True); ligne(d, O, (0, -a - 1.8), True); ligne(d, O, M, True)
ligne(d, A, B); ligne(d, B, M); ligne(d, (A[0], 4), (A[0], -4))
arc(d, O, 10, 0, -th, 'θ', 2.6)
anneau(d, B); disque(d, M, 1.3)
d.texte(-1.8, -1.0, 'O', 'end'); d.texte(a, -3.0, 'B'); d.texte(A[0] + 1.6, 1.2, 'A', 'start')
d.texte(-1.8, a + 3.0, 'D', 'end'); d.texte(M[0] - 2.4, -M[1] - 1.6, 'M', 'end')
d.texte(a / 2, -2.0, 'a')
cote_y = 8.0
vect(d, (B[0] + l0 / 2, cote_y), (B[0], cote_y), '#000'); vect(d, (B[0] + l0 / 2, cote_y), (A[0], cote_y), '#000')
d.texte(B[0] + l0 / 2, -cote_y - 1.6, 'l_o')
ligne(d, (B[0], cote_y - 1.6), (B[0], cote_y + 1.6)); ligne(d, (A[0], cote_y - 1.6), (A[0], cote_y + 1.6))
pesanteur(d, a + 14, -14, 12)
d.save('M4_6_enon_img1', F)

# ---- corrigé : le carré OBCD et la composition des forces
d = Dessin()
th = 1.15
C = (a, -a)
M = (a * cos(th), -a * sin(th))
gouttiere(d, a)        # au rayon a : C D passe par son extrémité
ligne(d, O, B, True); ligne(d, B, C, True); ligne(d, C, D, True); ligne(d, O, D, True)
ligne(d, O, M, True); ligne(d, M, C, True)
ligne(d, A, B); ligne(d, B, M); ligne(d, (A[0], 4), (A[0], -4))
arc(d, O, 10, 0, -th, 'θ', 2.6)
k_ = .5
T = (k_ * (B[0] - M[0]), k_ * (B[1] - M[1]))
P = (0.0, -k_ * a)
bT, bP = (M[0] + T[0], M[1] + T[1]), (M[0], M[1] + P[1])
bF = (M[0] + T[0] + P[0], M[1] + T[1] + P[1])
ligne(d, bT, bF, True); ligne(d, bP, bF, True)
u = (-cos(th), sin(th))
force(d, M, bT, 'T', -3.6, .6)
force(d, M, bP, 'P', -3.4, .4)
force(d, M, bF, 'F', 2.8, 2.2)
force(d, M, (M[0] + 13 * u[0], M[1] + 13 * u[1]), 'R', -3.2, -.4)
anneau(d, B); disque(d, M, 1.3); disque(d, C, .7); disque(d, D, .7)
d.texte(-1.8, -1.0, 'O', 'end'); d.texte(a, -3.0, 'B'); d.texte(A[0] + 1.6, 1.2, 'A', 'start')
d.texte(-1.8, a + 3.0, 'D', 'end'); d.texte(C[0] + 2.0, a + 3.0, 'C', 'start')
d.texte(M[0] - 3.0, -M[1] - .6, 'M', 'end')
d.save('M4_6_cor_img1', F)

# ---- énergie potentielle réduite
U = lambda t: (3 - 2 * cos(t) - 2 * sin(t)) / 2
d = Dessin()
g = d.graphe(0, 0, 40.0, 80.0)
d.axes(g, 1.78, 0, .62, 'θ', 'E_p/ka^2')
d.courbe(g, U, 0, PI / 2)
d.rappel(g, (0, .5), (PI / 2, .5)); d.rappel(g, (PI / 2, 0), (PI / 2, .5)); d.rappel(g, (PI / 4, 0), (PI / 4, U(PI / 4)))
d.rappel(g, (0, U(PI / 4)), (PI / 4, U(PI / 4)))
d.repere(g, x=PI / 4, nom='π/4'); d.repere(g, x=PI / 2, nom='π/2')
d.repere(g, y=.5, nom='0,5'); d.repere(g, y=U(PI / 4), nom='0,09')
d.texte(g.X(0) - 1.6, g.Y(0) + 3.6, 'O', 'end')
d.save('M4_6_cor_img2', F)

# ---- réaction rapportée au poids
R = lambda t: 3 * (cos(t) + sin(t) - 1)
d = Dessin()
g = d.graphe(0, 0, 40.0, 32.0)
d.axes(g, 1.78, 0, 1.55, 'θ', 'R/mg')
d.courbe(g, R, 0, PI / 2)
d.rappel(g, (0, R(PI / 4)), (PI / 4, R(PI / 4))); d.rappel(g, (PI / 4, 0), (PI / 4, R(PI / 4)))
d.repere(g, x=PI / 4, nom='π/4'); d.repere(g, x=PI / 2, nom='π/2')
d.repere(g, y=R(PI / 4), nom='1,24')
d.texte(g.X(0) - 1.6, g.Y(0) + 3.6, 'O', 'end')
d.save('M4_6_cor_img3', F)
print('figures écrites')
