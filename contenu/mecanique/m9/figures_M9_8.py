"""Schémas du corrigé de M9.8 : forces dans le tube, vitesses à la sortie."""
import math, os, sys
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, '..', '..', '..', 'scripts'))
from schemas import Dessin                    # noqa: E402
from couleurs import colorer                  # noqa: E402

F = os.path.join(ICI, 'figures')
PI, cos, sin, sqrt = math.pi, math.cos, math.sin, math.sqrt
colorer(globals())

A = .35                                       # inclinaison du tube
er, n = (cos(A), sin(A)), (-sin(A), cos(A))
O = (0, 0)


def pt(x, y):
    return (x, -y)


def fx(d, a, b):
    d.fleche(pt(*a), pt(*b))


def add(p, u, s):
    return (p[0] + u[0] * s, p[1] + u[1] * s)


def tube(d):
    coins = [pt(*add(add(O, er, s), n, h)) for s, h in ((-20, 1.8), (26, 1.8), (26, -1.8), (-20, -1.8))]
    fond(d, kc.poly(coins, color='none', closed=True, fill=kc.FOND_SOLIDE))
    for e in (1.8, -1.8):
        guide(d, add(add(O, er, -20), n, e), add(add(O, er, 26), n, e))
    fx(d, (-23, 0), (36, 0)); nom(d, (36, 0), 'x', 0, -3.6)
    disque(d, O, .45); d.brut(kc.ellipse(pt(*O), 1.3, 1.3, color='#000', width=.25), pt(-1.3, -1.3), pt(1.3, 1.3))
    nom(d, O, 'O', -.6, -4.4, 'end'); nom(d, O, 'z', -1.6, 3.2, 'end')
    arc(d, O, 18, 0, A, 'θ', 2.8)


def vers(d, p, u, s, couleur='#000'):
    q = add(p, u, s)
    d.brut(kc.arrow(pt(*p), pt(*q), color=couleur, width=.25), pt(*p), pt(*q))
    return q


# figure 1 : forces dans le référentiel du tube (vue de dessus) et base mobile
d = Dessin()
tube(d)
M = add(O, er, 13)
q = vers(d, M, er, 17, kc.VIEUX_ROSE); nom_vecteur(d, q, 'F_{ie}', 3.0, -.4, couleur=kc.VIEUX_ROSE)
q = vers(d, M, n, -12, kc.VIEUX_ROSE); nom_vecteur(d, q, 'F_{ic}', 3.2, -.6, 'start', couleur=kc.VIEUX_ROSE)
q = vers(d, M, n, 12, kc.VIEUX_ROSE); nom(d, q, 'N_{θ}', -5.4, 2.6, 'end'); nom_vecteur(d, q, 'u_{θ}', -1.0, 2.6, 'end', couleur=kc.VIEUX_ROSE)
disque(d, M, 1.4); nom(d, M, 'M', -3.2, 2.8)
B = add(O, n, 9)
q = vers(d, B, er, 7); nom_vecteur(d, q, 'u_r', 2.4, .8, couleur='#000')
q = vers(d, B, n, 7); nom_vecteur(d, q, 'u_{θ}', -2.4, 1.0, couleur='#000')
d.save('M9_8_cor_img1', F)

# figure 2 : composition des vitesses à la sortie, tracée pour d = a/2
d = Dessin()
tube(d)
S = add(O, er, 26)
L = 18.0                                      # longueur représentant a ω
vr, ve = sqrt(1 - .25) * L, L
P, Q = add(S, er, vr), add(S, n, ve)
R = add(P, n, ve)
d.fil(pt(*P), pt(*R), pointille=True); d.fil(pt(*Q), pt(*R), pointille=True)
vers(d, S, er, vr, kc.PRUNE); nom_vecteur(d, P, 'v_r', 2.6, -2.0, couleur=kc.PRUNE)
vers(d, S, n, ve, kc.PRUNE); nom_vecteur(d, Q, 'v_e', -1.6, 1.6, 'end', couleur=kc.PRUNE)
q = vers(d, S, ((R[0] - S[0]), (R[1] - S[1])), 1.0, kc.PRUNE); nom_vecteur(d, q, 'v', 2.4, 1.4, couleur=kc.PRUNE)
disque(d, S, 1.4); nom(d, S, 'M', 1.6, -4.4)
d.save('M9_8_cor_img2', F)
