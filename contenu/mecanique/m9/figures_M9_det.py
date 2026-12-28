"""Schémas ajoutés aux corrigés détaillés de M9."""
import math, os, sys
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, '..', '..', '..', 'scripts'))
from schemas import Dessin                    # noqa: E402
from couleurs import colorer                  # noqa: E402

F = os.path.join(ICI, 'figures')
PI, cos, sin, sqrt = math.pi, math.cos, math.sin, math.sqrt
colorer(globals())


def pt(x, y):
    return (x, -y)


def add(p, u, s):
    return (p[0] + u[0] * s, p[1] + u[1] * s)


def axe(d, a, b):
    d.fleche(pt(*a), pt(*b))


def trait(d, a, b, pointille=False):
    d.fil(pt(*a), pt(*b), pointille=pointille)


def vec(d, p, u, s, nom_=None, dx=0.0, dy=0.0, couleur=None):
    """Vecteur d'origine p, de direction u et de longueur s ; nom posé près de la pointe."""
    q = add(p, u, s)
    c = couleur or (nom_ and d.couleur_de(nom_)) or '#000'
    d.brut(kc.arrow(pt(*p), pt(*q), color=c, width=.25), pt(*p), pt(*q))
    if nom_:
        nom_vecteur(d, q, nom_, dx, dy, couleur=c)
    return q


# ── M9.1 : forces sur le pendule dans la cabine
d = Dessin()
th = .55
A, L = (0, 34), 26
er, et = (sin(th), -cos(th)), (cos(th), sin(th))
M = add(A, er, L)
trait(d, (-7, 34), (7, 34))
trait(d, A, add(A, (0, -1), 24), True)
trait(d, A, M)
arc(d, A, 8, -PI / 2, -PI / 2 + th, 'θ', 2.6)
vec(d, M, er, -11, 'T', 4.0, -.4)
q = vec(d, M, (0, -1), 9, 'P', -2.6, 1.0)
vec(d, q, (0, -1), 7, 'F_{ie}', 4.0, 1.0, couleur=kc.VIEUX_ROSE)
vec(d, M, er, 9, 'e_r', 2.6, -.6)
vec(d, M, et, 9, 'e_{θ}', 2.8, .6)
disque(d, M, 1.4); nom(d, M, 'M', -3.0, -1.6)
disque(d, A, .7); nom(d, A, 'A', -.4, 3.0)
vec(d, (-14, 12), (0, 1), 9, 'e_z', -2.8, -2.0)
vec(d, (-12.6, 12), (1, 0), 8, 'e_x', 1.6, 1.0)
d.brut(kc.ellipse(pt(-14, 12), 1.4, 1.4, color='#000', width=.25), pt(-15.4, 10.6), pt(-12.6, 13.4))
trait(d, (-14.9, 11.1), (-13.1, 12.9))
trait(d, (-14.9, 12.9), (-13.1, 11.1))
nom_vecteur(d, (-14, 12), 'e_y', -.6, -4.4)
d.save('M9_1_cor_img1', F)

# ── M9.2 : forces sur la masselotte (toutes verticales)
d = Dessin()
solide(d, (-12, -3), (12, -3), (12, 3), (-12, 3))
nom(d, (0, 0), 'm', 0, 0)
vec(d, (-8, 3), (0, 1), 13, 'T', -2.8, -1.0)
vec(d, (2, 3), (0, 1), 7, 'π', 2.6, -.6, couleur=kc.VIEUX_ROSE)
vec(d, (9, 3), (0, 1), 10, 'F_{ie}', 4.2, -1.0, couleur=kc.VIEUX_ROSE)
vec(d, (-6, -3), (0, -1), 12, 'P', -2.8, 1.0)
vec(d, (6, -3), (0, -1), 8, 'f', 2.6, 1.0, couleur=kc.VIEUX_ROSE)
vec(d, (-20, -8), (0, 1), 12, 'e_y', -3.0, -1.6)
d.save('M9_2_cor_img2', F)

# ── M9.3 : forces dans le référentiel de la tige (vue de dessus)
d = Dessin()
O = (0, 0)
guide(d, (0, 0), (40, 0))
disque(d, O, .8); nom(d, O, 'O', -2.2, -1.0)
nom(d, (40, 0), 'x', 1.6, 0)
M = (20, 0)
vec(d, M, (1, 0), 13, 'F_{ie}', 1.0, 3.4, couleur=kc.VIEUX_ROSE)
vec(d, M, (0, -1), 11, 'F_{ic}', 3.6, 0, couleur=kc.VIEUX_ROSE)
vec(d, M, (0, 1), 11, 'R_y', 3.0, 0, couleur=kc.VIEUX_ROSE)
disque(d, M, 1.4); nom(d, M, 'M', -2.4, 3.0)
vec(d, (2, 7), (1, 0), 7, 'i', 1.8, .4)
vec(d, (2, 7), (0, 1), 7, 'j', -2.0, 0)
d.save('M9_3_cor_img1', F)

# ── M9.3 : trajectoire r = r0 ch(theta) dans le référentiel galiléen
d = Dessin()
r0 = 10.0
axe(d, (-8, 0), (34, 0)); axe(d, (0, -5), (0, 32))
nom(d, (34, 0), 'x_1', 0, -3.4); nom(d, (0, 32), 'y_1', -3.0, 0)
disque(d, (0, 0), .7); nom(d, (0, 0), 'O', -2.4, -3.0)
pts = []
for i in range(161):
    t = 1.75 * i / 160
    r = r0 * math.cosh(t)
    pts.append((r * cos(t), r * sin(t)))
trajectoire(d, pts)
disque(d, (r0, 0), .7); nom(d, (r0, 0), 'r_o', 0, -3.4)
t = 1.15
M = (r0 * math.cosh(t) * cos(t), r0 * math.cosh(t) * sin(t))
trait(d, (0, 0), M, True)
arc(d, (0, 0), 6.5, 0, t, 'θ', 2.6)
disque(d, M, 1.4); nom(d, M, 'M', 3.0, .4)
d.save('M9_3_cor_img2', F)

# ── M9.4 : anneau lié par un ressort (vue de dessus)
d = Dessin()
trait(d, (0, 0), (46, 0))
disque(d, (0, 0), .8); nom(d, (0, 0), 'O', -2.2, -1.0)
nom(d, (46, 0), 'x', 1.6, 0)
M = (24, 0)
zig = [(2, 0)] + [(3 + 2 * i, 1.6 if i % 2 == 0 else -1.6) for i in range(9)] + [(M[0] - 2, 0)]
for a_, b_ in zip(zig, zig[1:]):
    trait(d, a_, b_)
trait(d, (0, 0), (2, 0))
nom(d, (6, 0), 'K', 0, 4.4)
vec(d, M, (-1, 0), 10, 'T', -1.0, -5.0, couleur=kc.VIEUX_ROSE)
vec(d, M, (1, 0), 12, 'F_{ie}', 1.0, 3.4, couleur=kc.VIEUX_ROSE)
vec(d, M, (0, -1), 11, 'F_{ic}', 3.6, 0, couleur=kc.VIEUX_ROSE)
vec(d, M, (0, 1), 11, 'R_y', 3.0, 0, couleur=kc.VIEUX_ROSE)
disque(d, M, 1.4); nom(d, M, 'M', 2.4, -3.4)
vec(d, (2, 8), (1, 0), 7, 'i', 1.8, .4)
vec(d, (2, 8), (0, 1), 7, 'j', -2.0, 0)
d.save('M9_4_cor_img1', F)

# ── M9.5 : tige inclinée en rotation autour de D
d = Dessin()
al = .72
u = (sin(al), cos(al))
M = add((0, 0), u, 24)
trait(d, (0, -4), (0, 34), True); nom(d, (0, 34), 'D', 0, 2.6)
guide(d, (0, 0), add((0, 0), u, 38)); nom(d, add((0, 0), u, 38), 'x', -1.0, 2.6)
disque(d, (0, 0), .8); nom(d, (0, 0), 'O', -2.4, -1.0)
H = (0, M[1])
trait(d, H, M, True); disque(d, H, .7); nom(d, H, 'H', -2.4, 0)
arc(d, (0, 0), 10, PI / 2, PI / 2 - al, 'α', 2.8)
vec(d, M, (0, -1), 9, 'P', 2.6, 1.0)
vec(d, M, (1, 0), 9 / math.tan(al), 'F_{ie}', 3.6, .4, couleur=kc.VIEUX_ROSE)
vec(d, M, (-cos(al), sin(al)), 9 / sin(al), 'R', -2.4, 1.4)
vec(d, add((0, 0), u, 29), u, 6, 'u', 3.0, -2.4)
disque(d, M, 1.4); nom(d, M, 'M', -1.0, 4.0)
d.save('M9_5_cor_img1', F)

# ── M9.6 : bille sur le plateau
d = Dessin()
solide(d, (-18, -3), (18, -3), (18, 0), (-18, 0))
M = (0, 2)
vec(d, M, (0, -1), 13, 'P', -2.8, 1.0)
vec(d, (-1.2, 2), (0, 1), 5, 'R', -2.6, -.6)
vec(d, (1.2, 2), (0, 1), 8, 'F_{ie}', 3.8, -.8, couleur=kc.VIEUX_ROSE)
disque(d, M, 1.6); nom(d, M, 'M', -3.8, 0)
vec(d, (-24, -2), (0, 1), 12, 'e_z', -2.8, -1.6)
d.save('M9_6_cor_img1', F)

# ── M9.9 : point d'attache mobile
d = Dessin()
th = .55
Op, L = (0, 30), 26
er, et = (sin(th), -cos(th)), (cos(th), sin(th))
M = add(Op, er, L)
axe(d, (-16, 30), (22, 30)); nom(d, (22, 30), 'x', 0, 3.0)
trait(d, Op, add(Op, (0, -1), 24), True)
trait(d, Op, M)
arc(d, Op, 8, -PI / 2, -PI / 2 + th, 'θ', 2.6)
vec(d, M, er, -11, 'T', 4.0, -.4)
vec(d, M, (0, -1), 10, 'P', -2.6, 1.0)
vec(d, M, (1, 0), 11, 'F_{ie}', 3.4, -.6, couleur=kc.VIEUX_ROSE)
vec(d, M, et, 9, 'e_{θ}', 2.8, .6)
vec(d, M, er, 9, 'e_r', 2.6, -.6)
disque(d, M, 1.4); nom(d, M, 'M', -3.0, -1.0)
disque(d, Op, .7); nom(d, Op, "O'", -2.6, 3.0)
vec(d, (-16, 8), (1, 0), 8, 'e_x', 2.4, .6)
vec(d, (-16, 8), (0, -1), 8, 'e_z', -2.8, .4)
d.brut(kc.ellipse(pt(-16, 8), 1.4, 1.4, color='#000', width=.25), pt(-17.4, 6.6), pt(-14.6, 9.4))
disque(d, (-16, 8), .45)
nom_vecteur(d, (-16, 8), 'e_y', -3.6, 1.4)
d.save('M9_9_cor_img1', F)

# ── M9.7 : trajectoire relative du glaçon et forces d'inertie
d = Dessin()
r0 = 11.0
disque(d, (0, 0), .7); nom(d, (0, 0), 'O', -2.4, -2.0)
axe(d, (0, 0), (34, 0)); nom(d, (34, 0), "x'", 1.8, 0)


def G(tau):
    r = r0 * sqrt(1 + tau * tau); a = math.atan(tau) - tau
    return (r * cos(a), r * sin(a))


trajectoire(d, [G(3.0 * i / 200) for i in range(201)])
disque(d, G(0), .8); nom(d, G(0), 'G_o', 0, 3.6)
tau = 1.6
M = G(tau)
r = sqrt(M[0] ** 2 + M[1] ** 2)
er = (M[0] / r, M[1] / r)
h = 1e-5
v = ((G(tau + h)[0] - G(tau - h)[0]) / (2 * h), (G(tau + h)[1] - G(tau - h)[1]) / (2 * h))
nv = sqrt(v[0] ** 2 + v[1] ** 2); v = (v[0] / nv, v[1] / nv)
trait(d, (0, 0), M, True)
vec(d, M, er, 7, 'F_{ie}', 3.6, .4, couleur=kc.VIEUX_ROSE)
vec(d, M, (v[1], -v[0]), 7 * 2 * tau / sqrt(1 + tau * tau), 'F_{ic}', -3.6, .2, couleur=kc.VIEUX_ROSE)
arc(d, (0, 0), 6, 2.2, 3.7, 'ω', 2.6)
vec(d, M, v, 9, 'v_r', 2.8, -1.0, couleur=kc.PRUNE)
disque(d, M, 1.4); nom(d, M, 'G', 2.6, 2.4)
d.save('M9_7_cor_img2', F)


# ── M9.7 : angles u, ωt et θ (référentiel du sol)
d = Dessin()
r0, wt = 18.0, 1.25
u = math.atan(wt)
G0, G = (r0, 0), (r0, r0 * wt)
axe(d, (0, 0), (34, 0)); nom(d, (34, 0), 'x', 1.8, 0)
axe(d, (0, 0), (0, 30)); nom(d, (0, 30), 'y', 0, 2.8)
ex, ey = (cos(wt), sin(wt)), (-sin(wt), cos(wt))
vec(d, (0, 0), ex, 36, couleur=kc.PRUNE); nom(d, add((0, 0), ex, 36), "x'", 2.2, .4)
vec(d, (0, 0), ey, 24, couleur=kc.PRUNE); nom(d, add((0, 0), ey, 24), "y'", -2.4, .4)
trait(d, (0, 0), G)
trait(d, G0, G, True)
arc(d, (0, 0), 8, 0, u, 'u', 2.6)
arc(d, (0, 0), 13, 0, wt, 'ωt', 3.4)
arc(d, (0, 0), 20, wt, u, 'θ', 2.8)
disque(d, (0, 0), .8); nom(d, (0, 0), 'O', -2.4, -2.0)
disque(d, G0, .8); nom(d, G0, 'G_o', 0, -3.8)
disque(d, G, 1.4); nom(d, G, 'G', 2.8, 1.4)
d.save('M9_7_cor_img3', F)

# ── M9.7 : trajectoire sur le plateau, ω = 1 rad/s, ro = 1 m
d = Dessin()
k = 2.6
axe(d, (-11.5 * k, 0), (11.5 * k, 0)); nom(d, (11.5 * k, 0), "x'", 2.0, 0)
axe(d, (0, -11 * k), (0, 9 * k)); nom(d, (0, 9 * k), "y'", 0, 2.8)
for n in (-10, -5, 5, 10):
    trait(d, (n * k, -.7), (n * k, .7)); trait(d, (-.7, n * k), (.7, n * k))
    nom(d, (n * k, 0), ('−%d' % -n) if n < 0 else '%d' % n, 0, -3.4)
for n in (-10, -5, 5):
    nom(d, (0, n * k), ('−%d' % -n) if n < 0 else '%d' % n, -3.0, 0)
trajectoire(d, [(k * (cos(t) + t * sin(t)), k * (t * cos(t) - sin(t))) for t in (10.5 * i / 600 for i in range(601))])
disque(d, (k, 0), .8); nom(d, (k, 0), 'G_o', 1.6, 2.8)
nom(d, (0, 0), 'O', -2.4, -2.6)
d.save('M9_7_cor_img4', F)


def ressort(d, a, b, n=8, l=1.3):
    dx, dy = b[0] - a[0], b[1] - a[1]
    L = sqrt(dx * dx + dy * dy)
    u, w = (dx / L, dy / L), (-dy / L, dx / L)
    p = [a, add(a, u, 1.5)]
    for i in range(n):
        q = add(a, u, 1.5 + (L - 3) * (i + .5) / n)
        p.append(add(q, w, l if i % 2 == 0 else -l))
    p += [add(b, u, -1.5), b]
    for x, y in zip(p, p[1:]):
        trait(d, x, y)


# ── M9.10 : les deux équilibres dans le référentiel de la tige (a = 16)
d = Dessin()
for y0, M, lab in ((0, (30, 0), '(a)'), (-24, (-12, -24), '(b)')):
    O, P = (0, y0), (16, y0)
    guide(d, O, P)
    ressort(d, P, M)
    disque(d, O, .8); nom(d, O, 'O', 0, 3.4); disque(d, P, .8); nom(d, P, 'P', 0, 3.4)
    s_ = 1 if M[0] > 0 else -1
    vec(d, M, (s_, 0), 9, 'F_{ie}', 1.0, 3.4, couleur=kc.VIEUX_ROSE)
    vec(d, (M[0], M[1] - 3.6), (-s_, 0), 9, 'F', -.6, -4.6, couleur=kc.PRUNE)
    disque(d, M, 1.4); nom(d, M, 'M', 0, -4.0)
    nom(d, (-28, y0), lab, 0, 0)
d.save('M9_10_cor_img1', F)

# ── M9.11 : forces sur l'anneau du cerceau tournant (vue de dessus)
d = Dessin()
Rc = 17.0
O, C = (0, 0), (Rc, 0)
cercle(d, C, Rc)
th = 1.15
M = add(C, (cos(th), sin(th)), Rc)
axe(d, (0, 0), (46, 0)); nom(d, (46, 0), 'x', 0, -3.4)
trait(d, C, M); trait(d, O, M, True)
disque(d, O, .8); nom(d, O, 'O', -2.4, -2.0); disque(d, C, .7); nom(d, C, 'C', 0, -3.4)
arc(d, C, 6, 0, th, 'θ', 2.6)
n_ = sqrt(M[0] ** 2 + M[1] ** 2)
vec(d, M, (M[0] / n_, M[1] / n_), 11, 'F_{ie}', 3.4, .4, couleur=kc.VIEUX_ROSE)
vec(d, M, (-cos(th), -sin(th)), 9, 'N_r', -3.2, .2, couleur=kc.VIEUX_ROSE)
vec(d, M, (cos(th), sin(th)), 8, 'F_{ic}', -3.6, .6, couleur=kc.VIEUX_ROSE)
vec(d, M, (-sin(th), cos(th)), 9, 'e_{θ}', -2.4, .8)
vec(d, (30, -9), (1, 0), 8, 'e_x', 2.4, .4)
disque(d, M, 1.4); nom(d, M, 'M', 3.0, -2.2)
d.save('M9_11_cor_img1', F)

# ── M9.12 : forces sur l'anneau du cerceau vertical
d = Dessin()
Rc = 18.0
cercle(d, (0, 0), Rc)
axe(d, (0, -23), (0, 26)); nom(d, (0, 26), "z'", -2.8, 0)
axe(d, (-23, 0), (30, 0)); nom(d, (30, 0), "y'", 1.6, 0)
ph = -.75
A = (Rc * cos(ph), Rc * sin(ph))
trait(d, (0, 0), A)
H = (0, A[1])
trait(d, H, A, True); disque(d, H, .7); nom(d, H, 'H', -2.6, 0)
disque(d, (0, 0), .45); d.brut(kc.ellipse(pt(0, 0), 1.3, 1.3, color='#000', width=.25), pt(-1.3, -1.3), pt(1.3, 1.3))
nom(d, (0, 0), 'O', -2.4, 3.0); nom(d, (0, 0), "x'", -3.0, -2.8)
arc(d, (0, 0), 6, 0, ph, 'Φ', 2.6)
vec(d, A, (0, -1), 10, 'P', -2.6, 1.0)
vec(d, A, (1, 0), 11, 'F_{ie}', 3.6, .4, couleur=kc.VIEUX_ROSE)
vec(d, A, (-cos(ph), -sin(ph)), 7, 'N', 3.4, -.4, couleur=kc.VIEUX_ROSE)
disque(d, A, 1.4); nom(d, A, 'A', 2.6, -2.8)
d.save('M9_12_cor_img1', F)

# ── M9.13 : vitesses et réaction (vue de dessus)
d = Dessin()
trait(d, (0, 0), (48, 0))
disque(d, (0, 0), .8); nom(d, (0, 0), 'O', -2.4, -1.0); nom(d, (48, 0), 'X', 1.8, 0)
disque(d, (13, 0), .7); nom(d, (13, 0), 'M_o', 0, -3.8)
M = (26, 0)
vr, ve = 11.0, 14.0
vec(d, M, (1, 0), vr, 'v_r', .6, -5.2, couleur=kc.PRUNE)
vec(d, M, (0, 1), ve, 'v_e', -3.0, 0, couleur=kc.PRUNE)
Q = add(add(M, (1, 0), vr), (0, 1), ve)
d.fil(pt(M[0], ve), pt(*Q), pointille=True); d.fil(pt(M[0] + vr, 0), pt(*Q), pointille=True)
vec(d, M, ((Q[0] - M[0]) / sqrt(vr * vr + ve * ve), ve / sqrt(vr * vr + ve * ve)), sqrt(vr * vr + ve * ve), 'v', 2.4, .6, couleur=kc.PRUNE)
vec(d, (M[0] - 2.4, 0), (0, 1), 8, 'R_h', -3.6, 0, couleur=kc.VIEUX_ROSE)
disque(d, M, 1.4); nom(d, M, 'M', -.6, -4.4)
d.save('M9_13_cor_img1', F)

# ── M9.14 : projeté H' et force d'inertie d'entraînement
d = Dessin()
Rg = 18.0
th = 1.0
A = (Rg * sin(th), -Rg * cos(th))
cercle(d, (0, 0), Rg)
axe(d, (0, -23), (0, 27)); nom(d, (0, 27), 'z', -2.4, 0)
trait(d, (0, 0), A)
H = (0, A[1])
trait(d, H, A, True); disque(d, H, .7); nom(d, H, "H'", -3.0, 0)
disque(d, (0, 0), .8); nom(d, (0, 0), 'O', -2.6, 1.6)
nom(d, (0, -Rg), 'B', -2.6, -2.2)
arc(d, (0, 0), 7, -PI / 2, -PI / 2 + th, 'θ', 2.8)
vec(d, A, (1, 0), 11, 'F_{ie}', 3.6, .4, couleur=kc.VIEUX_ROSE)
vec(d, A, (sin(th), -cos(th)), 9, 'e_r', 2.8, -1.0)
vec(d, A, (cos(th), sin(th)), 9, 'e_{θ}', 2.8, 1.0)
vec(d, (0, Rg + 1), (0, 1), 6, 'Ω', 2.8, -1.0, couleur=kc.PRUNE)
disque(d, A, 1.4); nom(d, A, 'A', -.4, -4.4)
d.save('M9_14_cor_img2', F)

# ── M9.15 : anneau avec frottement (vue de dessus)
d = Dessin()
guide(d, (0, 0), (46, 0))
disque(d, (0, 0), .8); nom(d, (0, 0), 'O', -2.4, -1.0); nom(d, (46, 0), 'x', 1.6, 0)
M = (23, 0)
vec(d, M, (1, 0), 12, 'F_{ie}', 1.0, 3.4, couleur=kc.VIEUX_ROSE)
vec(d, M, (-1, 0), 10, 'R_x', -1.0, 3.4, couleur=kc.VIEUX_ROSE)
vec(d, M, (0, 1), 11, 'R_y', 3.0, 0, couleur=kc.VIEUX_ROSE)
vec(d, M, (0, -1), 11, 'F_{ic}', 3.6, 0, couleur=kc.VIEUX_ROSE)
vec(d, (30, -6), (1, 0), 9, 'v_r', 2.8, 0, couleur=kc.PRUNE)
disque(d, M, 1.4); nom(d, M, 'M', -2.6, -3.6)
vec(d, (2, 7), (1, 0), 7, 'i', 1.8, .4)
vec(d, (2, 7), (0, 1), 7, 'j', -2.0, 0)
d.save('M9_15_cor_img1', F)

# ── M9.16 : masselotte sur tige inclinée avec ressort
d = Dessin()
al = .72
u = (sin(al), cos(al))
M = add((0, 0), u, 27)
trait(d, (0, -4), (0, 34), True); nom(d, (0, 34), 'z', -2.4, 0)
guide(d, (0, 0), add((0, 0), u, 42))
ressort(d, (0, 0), M, n=10)
disque(d, (0, 0), .8); nom(d, (0, 0), 'O', -2.4, -1.0)
H = (0, M[1])
trait(d, H, M, True); disque(d, H, .7); nom(d, H, 'H', -2.4, 0)
arc(d, (0, 0), 10, PI / 2, PI / 2 - al, 'θ_o', 3.2)
vec(d, M, (0, -1), 13, 'P', 2.6, 1.0)
vec(d, M, (1, 0), 12, 'F_{ie}', 3.6, .4, couleur=kc.VIEUX_ROSE)
vec(d, M, (-cos(al), sin(al)), 11, 'R', -2.4, 1.4)
vec(d, M, (-u[0], -u[1]), 10, 'T', 3.2, -1.6, couleur=kc.VIEUX_ROSE)
vec(d, add((0, 0), u, 33), u, 7, 'u_r', 3.4, -2.4)
disque(d, M, 1.4); nom(d, M, 'A', -1.0, 4.0)
# force de Coriolis sortante, vecteur u_y' entrant
Q = add(M, (1, 0), 7); Q = (Q[0], Q[1] - 7)
d.brut(kc.ellipse(pt(*Q), 1.4, 1.4, color=kc.VIEUX_ROSE, width=.25), pt(Q[0] - 1.6, Q[1] - 1.6), pt(Q[0] + 1.6, Q[1] + 1.6))
disque(d, Q, .45); nom_vecteur(d, Q, 'F_{ic}', 3.6, -.6, couleur=kc.VIEUX_ROSE)
W = (30, 8)
d.brut(kc.ellipse(pt(*W), 1.4, 1.4, color='#000', width=.25), pt(W[0] - 1.6, W[1] - 1.6), pt(W[0] + 1.6, W[1] + 1.6))
trait(d, (W[0] - .9, W[1] - .9), (W[0] + .9, W[1] + .9)); trait(d, (W[0] - .9, W[1] + .9), (W[0] + .9, W[1] - .9))
nom_vecteur(d, W, "u_{y'}", 3.8, -.6, couleur='#000')
d.save('M9_16_cor_img1', F)

# ── M9.17 : droite D dans le plan vertical passant par A
d = Dessin()
ph = .85
u = (cos(ph), sin(ph))
A = (0, 0)
P = add(A, u, 22)
axe(d, (0, 0), (38, 0)); nom(d, (38, 0), 'x', 1.6, 0)
trait(d, (0, 0), (0, 30), True); nom(d, (0, 30), 'z', -2.4, 0)
guide(d, A, add(A, u, 34)); nom(d, add(A, u, 34), '`(D)`', 2.4, 1.6)
disque(d, A, .8); nom(d, A, 'A', -.4, -3.6)
H = (0, P[1])
trait(d, H, P, True); disque(d, H, .7); nom(d, H, 'H', -2.6, 0)
arc(d, A, 8, 0, ph, 'φ', 2.6)
vec(d, P, (0, -1), 11, 'P', 2.6, 1.0)
vec(d, P, (1, 0), 11, 'F_{ie}', 3.6, .4, couleur=kc.VIEUX_ROSE)
vec(d, P, (-sin(ph), cos(ph)), 10, 'R', -2.4, 1.4)
vec(d, add(A, u, 27), u, 6, 'u', 2.8, -1.8)
disque(d, P, 1.4); nom(d, P, 'P', -.8, 4.0)
d.save('M9_17_cor_img1', F)

# ── M9.18 : pendule dans le wagon
d = Dessin()
th = .55
O, L = (0, 30), 26
er, et = (sin(th), -cos(th)), (cos(th), sin(th))
M = add(O, er, L)
trait(d, (-12, 30), (22, 30))
trait(d, O, add(O, (0, -1), 24), True)
trait(d, O, M)
arc(d, O, 9, -PI / 2, -PI / 2 + th, 'θ', 2.6)
disque(d, O, .7); nom(d, O, 'O', 0, 3.4)
vec(d, M, (0, -1), 11, 'P', 2.6, 1.0)
vec(d, M, (-1, 0), 11, 'F_{ie}', -3.4, 1.4, couleur=kc.VIEUX_ROSE)
vec(d, M, er, -11, 'T', 3.4, .4, couleur=kc.VIEUX_ROSE)
vec(d, M, et, -8, 'f', -1.0, -3.2, couleur=kc.VIEUX_ROSE)
vec(d, M, er, 9, 'e_r', 3.0, -.6)
vec(d, M, et, 9, 'e_{θ}', 3.0, .8)
disque(d, M, 1.4); nom(d, M, 'M', 3.0, -2.2)
W = (-13, 14)
d.brut(kc.ellipse(pt(*W), 1.4, 1.4, color='#000', width=.25), pt(W[0] - 1.6, W[1] - 1.6), pt(W[0] + 1.6, W[1] + 1.6))
disque(d, W, .45); nom_vecteur(d, W, 'e_y', -3.6, -.6, couleur='#000')
vec(d, (6, 36), (1, 0), 10, 'a', 2.4, 0, couleur=kc.VIEUX_ROSE)
d.save('M9_18_cor_img1', F)

# ── M9.19 : niveau d'énergie mécanique et équilibre relatif
d = Dessin()
kx, ky = 44.0, 120.0
e = -.08
u1, u2 = -.4 - sqrt(.16 + e), -.4 + sqrt(.16 + e)
axe(d, (-kx - 6, 0), (10, 0)); axe(d, (0, -23), (0, 30)); nom(d, (10, 0), 'u', 2.2, 0); nom(d, (0, 30), 'f(u)', 6.0, 0)
pts = [(-1 + k / 200, (-1 + k / 200) * (-1 + k / 200 + .8)) for k in range(201)]
d.brut('<path d="M %s" fill="none" stroke="#000" stroke-width="0.3"/>'
       % ' L '.join('%.3f %.3f' % pt(kx * u, ky * f) for u, f in pts), *[pt(kx * u, ky * f) for u, f in pts])
trait(d, (-kx, ky * e), (6, ky * e)); nom(d, (6, ky * e), 'e', 2.4, 0)
for u, n in ((u1, 'u_1'), (u2, 'u_2')):
    trait(d, (kx * u, ky * e), (kx * u, 0), True); disque(d, (kx * u, ky * e), .7); nom(d, (kx * u, 0), n, 0, 2.8)
u = -.27
vec(d, (kx * u, ky * u * (u + .8)), (0, 1), ky * (e - u * (u + .8)))
nom(d, (kx * u, ky * (e + u * (u + .8)) / 2), 'E_c', -3.4, 0)
nom(d, (-kx, 0), '−1', 0, -3.6); trait(d, (-kx, -.6), (-kx, .6)); nom(d, (0, 0), 'O', 2.2, -3.0)
d.save('M9_19_cor_img2', F)

d = Dessin()
Rg = 26.0
th = math.acos(.4)
A = (Rg * sin(th), -Rg * cos(th))
H = (0, A[1])
pts = [(Rg * cos(PI + PI * k / 120), Rg * sin(PI + PI * k / 120)) for k in range(121)]
d.brut('<path class="s" d="M %s"/>' % ' L '.join('%.3f %.3f' % pt(*p) for p in pts), *[pt(*p) for p in pts])
axe(d, (0, -30), (0, 16)); nom(d, (0, 16), 'z_o', -3.0, 0)
trait(d, (0, 0), A, True); trait(d, H, A, True)
disque(d, (0, 0), .8); nom(d, (0, 0), 'O', -2.6, 1.6)
disque(d, H, .7); nom(d, H, 'H', -2.6, 0)
arc(d, (0, 0), 8, -PI / 2, -PI / 2 + th, 'θ', 2.8)
vec(d, A, (0, -1), 7, 'mg', 3.6, .4, couleur=kc.VIEUX_ROSE)
vec(d, A, (1, 0), 7 * math.tan(th), 'F_{ie}', 2.0, 3.0, couleur=kc.VIEUX_ROSE)
vec(d, A, (-sin(th), cos(th)), 7 / cos(th), 'R', 3.0, 1.0, couleur=kc.VIEUX_ROSE)
vec(d, (0, 4), (0, 1), 8, 'Ω', 3.0, -1.0, couleur=kc.PRUNE)
disque(d, A, 1.4); nom(d, A, 'A', 2.6, 2.8)
d.save('M9_19_cor_img3', F)

# ── M9.20 : forces sur le pendule à point de suspension oscillant
d = Dessin()
th = .65
Op, L = (0, 30), 24
er, et = (sin(th), -cos(th)), (cos(th), sin(th))
M = add(Op, er, L)
axe(d, (0, 40), (0, -8)); nom(d, (0, -8), 'x', -2.4, 0)
disque(d, (0, 37), .6); nom(d, (0, 37), 'O', -2.6, 0)
disque(d, Op, .7); nom(d, Op, "O'", -3.0, 0)
trait(d, Op, M)
arc(d, Op, 8, -PI / 2, -PI / 2 + th, 'θ', 2.6)
vec(d, M, er, -10, 'T', 4.0, -.4, couleur=kc.VIEUX_ROSE)
vec(d, M, (0, -1), 8, 'P', -2.6, .4)
vec(d, (M[0] + 3, M[1]), (0, -1), 12, 'F_{ie}', 3.8, .6, couleur=kc.VIEUX_ROSE)
vec(d, M, et, 9, 'u_θ', 3.0, .6)
disque(d, M, 1.4); nom(d, M, 'A', -3.0, -1.0)
vec(d, (-12, 20), (0, -1), 8, 'u_x', -3.0, 0)
nom(d, (7.4, 22.0), 'l', 0, 0)
vec(d, (5, 37), (0, -1), 7, couleur=kc.ORANGE); trait(d, (1, 37), (6, 37), True); trait(d, (1, 30), (6, 30), True)
nom(d, (16, 33.5), 'D_m `cos` ω_e t', 0, 0)
d.save('M9_20_cor_img1', F)

# ── M9.21 : forces sur le point du cercle tournant
d = Dessin()
Rc = 17.0
C = (Rc, 0)
cercle(d, C, Rc)
th = .95
M = add(C, (sin(th), -cos(th)), Rc)
axe(d, (0, -22), (0, 26)); nom(d, (0, 26), 'z', -2.4, 0)
trait(d, C, M); trait(d, C, add(C, (0, -1), Rc), True)
H = (0, M[1])
trait(d, H, M, True); disque(d, H, .7); nom(d, H, 'H', -2.6, 0)
disque(d, C, .7); nom(d, C, 'C', 0, 3.2)
disque(d, (0, 0), .7); nom(d, (0, 0), 'O', -2.6, 0)
arc(d, C, 5.5, -PI / 2, -PI / 2 + th, 'θ', 2.4)
vec(d, M, (0, -1), 10, 'P', -2.6, 1.0)
vec(d, M, (1, 0), 11, 'F_{ie}', 3.6, -.4, couleur=kc.VIEUX_ROSE)
vec(d, M, (-sin(th), cos(th)), 9, 'R', .6, 3.2, couleur=kc.VIEUX_ROSE)
vec(d, M, (cos(th), sin(th)), 9, 'u_θ', 3.0, .4)
vec(d, M, (sin(th), -cos(th)), 9, 'u_r', 3.0, -.6)
nom(d, (.5 * Rc, 0), 'a', 0, 2.2); trait(d, (0, 0), C, True)
disque(d, M, 1.4); nom(d, M, 'M', -3.0, -2.8)
d.save('M9_21_cor_img2', F)

# ── M9.22 : pendule à point d'attache accéléré
d = Dessin()
th = .55
O, L = (0, 30), 24
er, et = (sin(th), -cos(th)), (cos(th), sin(th))
M = add(O, er, L)
axe(d, (-12, 30), (26, 30)); nom(d, (26, 30), 'x', 1.6, 0)
trait(d, O, add(O, (0, -1), 22), True)
trait(d, O, M)
arc(d, O, 9, -PI / 2, -PI / 2 + th, 'θ', 2.6)
disque(d, O, .7); nom(d, O, "O'", -.4, 3.6)
vec(d, M, (0, -1), 11, 'mg', 3.8, 1.0, couleur=kc.VIEUX_ROSE)
vec(d, M, (-1, 0), 11, 'F_{ie}', -3.4, 1.4, couleur=kc.VIEUX_ROSE)
vec(d, M, er, -11, 'T', 3.4, .4, couleur=kc.VIEUX_ROSE)
vec(d, M, er, 9, 'e_r', 3.0, -.6)
vec(d, M, et, 9, 'e_{θ}', 3.0, .8)
disque(d, M, 1.4); nom(d, M, 'P', 1.2, 3.8)
vec(d, (10, 36), (1, 0), 10, 'a', 2.4, 0, couleur=kc.VIEUX_ROSE)
vec(d, (-12, 15), (1, 0), 8, 'e_x', 1.8, .6); vec(d, (-12, 15), (0, 1), 8, 'e_y', -2.8, -1.0)
d.save('M9_22_cor_img1', F)

# ── M9.26 : sphère sur le plan incliné
d = Dessin()
al = .42
u = (cos(al), -sin(al))
n_ = (sin(al), cos(al))
A = (0, 24)
B = add(A, u, 46)
trait(d, A, B)
trait(d, (B[0] - 30, B[1]), B)
arc(d, B, 10, PI, PI - al, 'α', 2.8)
I = add(A, u, 17)
Rs = 7.0
G = add(I, n_, Rs)
cercle(d, G, Rs)
trait(d, G, I, True)
vec(d, G, (0, -1), 15, 'P', 2.6, 1.0)
vec(d, I, n_, 17, 'N', 2.8, .4, couleur=kc.VIEUX_ROSE)
vec(d, I, (-u[0], -u[1]), 11, 'T', -1.0, 3.2, couleur=kc.VIEUX_ROSE)
disque(d, I, .7); nom(d, I, 'I', -1.6, -3.2)
disque(d, G, .9); nom(d, G, 'G', -3.0, .6)
vec(d, (36, 36), u, 9, 'u_x', 2.8, -1.4)
vec(d, (36, 36), (-n_[0], -n_[1]), 9, 'u_y', -3.2, -.6)
d.brut(kc.ellipse(pt(36, 36), 1.4, 1.4, color='#000', width=.25), pt(34.6, 34.6), pt(37.4, 37.4))
trait(d, (35.1, 35.1), (36.9, 36.9)); trait(d, (35.1, 36.9), (36.9, 35.1))
nom_vecteur(d, (36, 36), 'u_z', -4.2, 1.4, couleur='#000')
d.save('M9_26_cor_img1', F)
