"""Schémas des exercices T3.1 à T3.17."""
import io, os

ICI = os.path.dirname(os.path.abspath(__file__))
# Les outils de tracé sont ceux des schémas du chapitre M9.
_source = io.open(os.path.join(ICI, '..', '..', 'mecanique', 'm9', 'figures_M9.py'), encoding='utf-8').read()
exec(_source.split('# M9.1 : ascenseur')[0])
F = os.path.join(ICI, 'figures')


def lentille(d, x, h, conv=True, nom_=None, centre=None):
    if conv:
        fx(d, (x, 0), (x, h)); fx(d, (x, 0), (x, -h))
    else:
        ligne(d, (x, -h), (x, h))
        for s in (1, -1):
            ligne(d, (x, s * h), (x - 1.6, s * (h + 1.8))); ligne(d, (x, s * h), (x + 1.6, s * (h + 1.8)))
    if nom_:
        nom(d, (x, h), nom_, 0, 2.8 if conv else 3.6)
    if centre:
        nom(d, (x, 0), centre, -2.8, -2.8)


def axe(d, x0, x1):
    ligne(d, (x0, 0), (x1, 0))
    fx(d, (x1 - 6, 0), (x1, 0))


def rayon(d, p, q, t=.55, pointille=False):
    if pointille:
        ligne(d, p, q, True)
    else:
        m = (p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1]))
        fx(d, p, m)
        ligne(d, m, q)


def chemin(p, pente, lentilles, x_fin):
    """Points successifs d'un rayon traversant des lentilles minces [(x, f'), …]."""
    pts = [p]
    x, y = p
    for xl, f in lentilles:
        y += pente * (xl - x); x = xl
        pts.append((x, y))
        pente -= y / f
    pts.append((x_fin, y + pente * (x_fin - x)))
    return pts


def trajet(d, p, pente, lentilles, x_fin, fleches=(0,)):
    pts = chemin(p, pente, lentilles, x_fin)
    for k, (a, b) in enumerate(zip(pts, pts[1:])):
        if k in fleches:
            rayon(d, a, b)
        else:
            ligne(d, a, b)
    return pts


# ---------------------------------------------------------------- outils propres
def plaque(d, x, trous, h=20, nom_=None):
    """Plan opaque en x percé aux ordonnées « trous »."""
    bords = [-h] + [v for t in sorted(trous) for v in (t - .9, t + .9)] + [h]
    for y0, y1 in zip(bords[::2], bords[1::2]):
        ligne(d, (x, y0), (x, y1))
    if nom_:
        nom(d, (x, h), nom_, 0, 3.0)


def ecran(d, x, h=20, nom_='(E)'):
    ligne(d, (x, -h), (x, h)); nom(d, (x, h), nom_, -4.6, -1.0)


def repere_graphe(d, ox, oy, sx, sy, x0, x1, y0, y1, nx, ny, xt=(), yt=()):
    fx(d, (ox + sx * x0, oy), (ox + sx * x1 + 4, oy)); fx(d, (ox, oy + sy * y0), (ox, oy + sy * y1 + 4))
    nom(d, (ox + sx * x1 + 4, oy), nx, 1.6, -1.0, 'start'); nom(d, (ox, oy + sy * y1 + 4), ny, 0, 2.6)
    for v, s in xt:
        ligne(d, (ox + sx * v, oy - .8), (ox + sx * v, oy + .8)); nom(d, (ox + sx * v, oy), s, 0, -3.4)
    for v, s in yt:
        ligne(d, (ox - .8, oy + sy * v), (ox + .8, oy + sy * v)); nom(d, (ox, oy + sy * v), s, -4.2, -.8)


def graphe(d, f, ox, oy, sx, sy, x0, x1, pointille=False):
    pts = [(ox + sx * t, oy + sy * f(t)) for t in [x0 + (x1 - x0) * k / 600 for k in range(601)]]
    if pointille:
        for k in range(0, 600, 8):
            ligne(d, pts[k], pts[k + 4])
    else:
        trace(d, [pt(*p) for p in pts])


def sauve(d, n):
    d.save(n, F)


def sinc(v):
    return 1.0 if abs(v) < 1e-12 else math.sin(v) / v


# ---------------------------------------------------------------- outils propres
def boite(d, x0, y0, x1, y1):
    for p, q in (((x0, y0), (x1, y0)), ((x1, y0), (x1, y1)), ((x1, y1), (x0, y1)), ((x0, y1), (x0, y0))):
        guide(d, p, q)


def noir(d, x0, y0, x1, y1):
    """Piston ou cale : solide."""
    rect(d, x0, y0, x1, y1)


def resistance(d, x0, y0, x1, y1):
    for p, q in (((x0, y0), (x1, y0)), ((x1, y0), (x1, y1)), ((x1, y1), (x0, y1)), ((x0, y1), (x0, y0))):
        ligne(d, p, q)


def point(d, p, s, dx, dy):
    disque(d, p, .8); nom(d, p, s, dx, dy)


def chemin_(d, f, ox, oy, sx, sy, x0, x1, fleche=None):
    """Arc de courbe de x0 à x1, avec une flèche dans le sens de parcours."""
    graphe(d, f, ox, oy, sx, sy, min(x0, x1), max(x0, x1))
    if fleche is not None:
        pas = (x1 - x0) * .04
        fleche_courbe(d, (ox + sx * fleche, oy + sy * f(fleche)), (ox + sx * (fleche + pas), oy + sy * f(fleche + pas)))


def segment(d, p, q):
    m = (p[0] + .56 * (q[0] - p[0]), p[1] + .56 * (q[1] - p[1]))
    fleche_courbe(d, p, m); transformation(d, m, q)


# ---------------------------------------------------------------- T3.1
d = Dessin()
boite(d, -36, -16, 36, 16); boite(d, -34, -14, 34, 14)
noir(d, 3, -14, 5, 14)
resistance(d, -26, -6, -22, 6)
for s in (1, -1):
    ligne(d, (-24, 6 * s), (-24, 10 * s)); ligne(d, (-44, 10 * s), (-24, 10 * s))
nom(d, (-9, -1), 'A', 0, 0); nom(d, (20, -1), 'B', 0, 0)
sauve(d, 'T3_1_enon_img1')

# ---------------------------------------------------------------- T3.3
d = Dessin()
ox, oy, sx, sy = -30, -20, 2.6, 40
P = lambda v, p: (ox + sx * v, oy + sy * p)
repere_graphe(d, ox, oy, sx, sy, 0, 22, 0, 1.1, 'V `(L)`', 'P `(bar)`', xt=[(10, '10'), (20, '20')], yt=[(1, '1,0'), (.5, '0,5')])
chemin_(d, lambda v: (10 / v) ** (5 / 3), ox, oy, sx, sy, 10, 20, 14)
segment(d, P(20, .315), P(20, .5))
chemin_(d, lambda v: 10 / v, ox, oy, sx, sy, 20, 10, 15)
ligne(d, P(20, 0), P(20, .315), True); ligne(d, P(10, 0), P(10, 1), True)
ligne(d, P(0, 1), P(10, 1), True); ligne(d, P(0, .5), P(20, .5), True)
point(d, P(10, 1), 'A', 2.6, 1.6); point(d, P(20, .315), 'B', 3.0, -1.0); point(d, P(20, .5), 'C', 3.0, 1.0)
sauve(d, 'T3_3_cor_img1')

# ---------------------------------------------------------------- T3.4
d = Dessin()
ox, oy = -28, -20
fx(d, (ox, oy), (ox + 62, oy)); fx(d, (ox, oy), (ox, oy + 46))
nom(d, (ox + 62, oy), 'V', 2.6, -1.0); nom(d, (ox, oy + 46), 'P', 0, 2.6)
A, B, C, D = (ox + 16, oy + 10), (ox + 16, oy + 36), (ox + 48, oy + 36), (ox + 48, oy + 10)
for p, q in ((A, B), (B, C), (C, D), (D, A)):
    segment(d, p, q)
ligne(d, A, C, True)
ligne(d, (ox, A[1]), A, True); ligne(d, (ox, B[1]), B, True); ligne(d, (A[0], oy), A, True); ligne(d, (D[0], oy), D, True)
nom(d, (ox, A[1]), 'P_1', -4.0, -.8); nom(d, (ox, B[1]), 'P_2', -4.0, -.8)
nom(d, (A[0], oy), 'V_1', 0, -4.0); nom(d, (D[0], oy), 'V_2', 0, -4.0)
point(d, A, 'A', -3.0, -3.0); point(d, B, 'B', -2.6, 2.0); point(d, C, 'C', 2.6, 2.0); point(d, D, 'D', 3.0, -3.0)
sauve(d, 'T3_4_enon_img1')

# ---------------------------------------------------------------- T3.5
d = Dessin()
for x0, xp, l1, t1 in ((-50, -30, 'l', 'P_1, T_1'), (6, 34, 'l + X', 'P_2, T_2')):
    boite(d, x0, -12, x0 + 46, 12)
    noir(d, xp - 1, -12, xp + 1, 12)
    ressort(d, (xp + 1, 0), (x0 + 46, 0), 9, 2.2)
    nom(d, ((x0 + xp) / 2, 3), t1, 0, 0)
    cote(d, (x0, -16), (xp, -16), l1, 'b')
nom(d, (-18, 7), '`vide`', 0, 0)
cote(d, (-29, -16), (-4, -16), 'l_0', 'b')
noir(d, -34, -12, -31, -9)
nom(d, (-27, 16), '`état initial`', 0, 0); nom(d, (29, 16), '`état final`', 0, 0)
sauve(d, 'T3_5_enon_img1')

# ---------------------------------------------------------------- T3.7
d = Dessin()
ox, oy, sx, sy = -30, -20, 2.6, 14
repere_graphe(d, ox, oy, sx, sy, 0, 22, 0, 2.9, 'V', 'P', xt=[(8, 'V_2'), (20, 'V_1')], yt=[(1, 'P_1'), (2.5, 'P_2')])
f = lambda v: 20 / v
chemin_(d, f, ox, oy, sx, sy, 20, 8, 13)
graphe(d, f, ox, oy, sx, sy, 7, 8); graphe(d, f, ox, oy, sx, sy, 20, 22)
for v in (8, 20):
    ligne(d, (ox + sx * v, oy), (ox + sx * v, oy + sy * f(v)), True)
    ligne(d, (ox, oy + sy * f(v)), (ox + sx * v, oy + sy * f(v)), True)
point(d, (ox + sx * 20, oy + sy), '1', 1.4, 3.0); point(d, (ox + sx * 8, oy + sy * 2.5), '2', 3.0, 1.0)
sauve(d, 'T3_7_cor_img1')

d = Dessin()
ox, oy, sx, sy = -32, -22, 11, 9
repere_graphe(d, ox, oy, sx, sy, 0, 6, 0, 5.2, 'x', 'y', xt=[(1, '1'), (2, '2'), (4, '4'), (6, '6')], yt=[(1, '1'), (3, '3'), (5, '5')])
graphe(d, math.log, ox, oy, sx, sy, 1, 6)
graphe(d, lambda x: x - 1, ox, oy, sx, sy, 1, 6)
graphe(d, lambda x: x / 2, ox, oy, sx, sy, 2, 6)
ligne(d, (ox + 2 * sx, oy), (ox + 2 * sx, oy + sy), True)
nom(d, (ox + 6 * sx, oy + sy * math.log(6)), 'y_1', 3.6, -1.0)
nom(d, (ox + 6 * sx, oy + sy * 3), 'y_3', 3.6, -1.0)
nom(d, (ox + 6 * sx, oy + sy * 5), 'y_2', 3.6, -1.0)
sauve(d, 'T3_7_cor_img2')

# ---------------------------------------------------------------- T3.8
d = Dessin()
ox, oy, sx, sy = -30, -20, 1.9, 9
P = lambda v, p: (ox + sx * v, oy + sy * p)
repere_graphe(d, ox, oy, sx, sy, 0, 32, 0, 4.6, 'V `(L)`', 'P `(bar)`', xt=[(14, '14'), (28, '28')], yt=[(2, '2'), (4, '4')])
segment(d, P(14, 2), P(28, 2))
chemin_(d, lambda v: 56 / v, ox, oy, sx, sy, 28, 14, 20)
segment(d, P(14, 4), P(14, 2))
for v, p in ((14, 2), (28, 2)):
    ligne(d, P(v, 0), P(v, p), True)
ligne(d, P(0, 2), P(14, 2), True); ligne(d, P(0, 4), P(14, 4), True)
point(d, P(14, 2), 'A_0', 3.6, -3.2); point(d, P(28, 2), 'A_1', 3.6, 1.6); point(d, P(14, 4), 'A_2', 3.6, 1.6)
sauve(d, 'T3_8_cor_img1')

# ---------------------------------------------------------------- T3.9
d = Dessin()
guide(d, (-16, -20), (-16, 24)); guide(d, (16, -20), (16, 24)); guide(d, (-16, -20), (16, -20))
noir(d, -16, 4, 16, 7)
vect(d, (0, 24), (0, 7.4)); nom_vecteur(d, (0, 24), 'F', 4.0, -4.0)
nom(d, (-30, 14), 'P_0, T_0', 0, 0); nom(d, (0, -9), 'P, T', 0, 0)
cote(d, (-21, -20), (-21, 4), 'h', 'g')
sauve(d, 'T3_9_enon_img1')

# ---------------------------------------------------------------- T3.10
d = Dessin()
ox, oy, sx, sy = -32, -22, 16, 14
repere_graphe(d, ox, oy, sx, sy, 0, 4, 0, 3.2, 'x', 'y', xt=[(1, '1'), (2, '2'), (3, '3'), (4, '4')], yt=[(1, '1'), (2, '2'), (3, '3')])
graphe(d, math.log, ox, oy, sx, sy, 1, 4)
graphe(d, lambda x: x - 1, ox, oy, sx, sy, 1, 4)
nom(d, (ox + 4 * sx, oy + sy * math.log(4)), 'y', 3.6, -1.0)
nom(d, (ox + 4 * sx, oy + sy * 3), "y′", 3.6, -1.0)
sauve(d, 'T3_10_cor_img1')

# ---------------------------------------------------------------- T3.12
d = Dessin()
ox, oy, sx, sy = -30, -20, 19, 19
P = lambda v, p: (ox + sx * v, oy + sy * p)
repere_graphe(d, ox, oy, sx, sy, 0, 3.2, 0, 2.25, 'V', 'p', xt=[(1, 'V_0'), (2.83, 'V_2')], yt=[(1, 'P_0'), (2, 'P_1')])
segment(d, P(1, 1), P(1, 2))
chemin_(d, lambda v: 2 * v ** (-5 / 3), ox, oy, sx, sy, 1, 2.83, 1.6)
chemin_(d, lambda v: 1 / v, ox, oy, sx, sy, 2.83, 1, 1.9)
ligne(d, P(1, 0), P(1, 1), True); ligne(d, P(2.83, 0), P(2.83, 1 / 2.83), True)
ligne(d, P(0, 1), P(1, 1), True); ligne(d, P(0, 2), P(1, 2), True)
point(d, P(1, 1), '0', -2.4, -3.2); point(d, P(1, 2), '1', 2.6, 1.4); point(d, P(2.83, 1 / 2.83), '2', 2.4, 1.8)
nom(d, P(1, 1.5), '(a)', -4.2, 0); nom(d, P(1.6, 1.2), '(b)', 3.0, 1.0); nom(d, P(1.9, .53), '(c)', -2.0, -4.0)
sauve(d, 'T3_12_cor_img1')

# ---------------------------------------------------------------- T3.13
d = Dessin()
guide(d, (-38, 14), (14, 14)); guide(d, (-38, -14), (14, -14)); guide(d, (14, -14), (14, 14))
noir(d, -18, -14, -16, 14); ligne(d, (-34, 0), (-18, 0))
resistance(d, -2, -7, 2, 7)
ligne(d, (0, 7), (0, 10)); ligne(d, (0, -7), (0, -10))
ligne(d, (0, 10), (20, 10)); ligne(d, (27, 10), (32, 10)); ligne(d, (0, -10), (32, -10))
ligne(d, (20, 10), (26, 14)); disque(d, (20, 10), .6); disque(d, (27, 10), .6)
cercle(d, (32, 0), 4); ligne(d, (32, 10), (32, 4)); ligne(d, (32, -4), (32, -10))
fx(d, (39, -5), (39, 5)); nom(d, (39, 0), 'E', 3.0, -1.0)
nom(d, (-28, 8), '`atmosphère`', 0, 0); nom(d, (-8, 4), '`gaz`', 0, 0); nom(d, (0, 0), 'R', 5.0, -1.0); nom(d, (23, 14), 'K', 0, 3.0)
sauve(d, 'T3_13_enon_img1')

# ---------------------------------------------------------------- T3.14
d = Dessin()
demi = lambda r: [(r * math.cos(PI + PI * k / 60), -16 + r * math.sin(PI + PI * k / 60)) for k in range(61)]
liquide(d, (-16, -6), *demi(16), (16, 6), (8, 6), *demi(8)[::-1], (-8, -6))
for r in (8, 16):
    arc_pts(d, (0, -16), r, PI, 2 * PI, 'guide')
    guide(d, (-r, -16), (-r, 22)); guide(d, (r, -16), (r, 22))
guide(d, (-16, 22), (-8, 22)); guide(d, (8, 22), (16, 22))
ligne(d, (-22, 0), (-3, 0), True); ligne(d, (9, 0), (22, 0), True)
cote(d, (0, -6), (0, 6), '2x', 'd')
ligne(d, (-8, -6), (2, -6), True); ligne(d, (-2, 6), (8, 6), True)
nom(d, (31, 0), '`niveau initial`', 6.0, -1.0); nom(d, (-24, 14), '`(g)`', 0, 0); nom(d, (24, 14), '`(d)`', 0, 0); nom(d, (0, -38), '`Hg`', 0, 0)
cote(d, (-21, -6), (-21, 22), 'l_g', 'g') if False else None
sauve(d, 'T3_14_enon_img1')

# ---------------------------------------------------------------- T3.15
d = Dessin()
ox, oy, sx, sy = -32, -18, 14, 30
repere_graphe(d, ox, oy, sx, sy, 0, 4.6, 0, 1.25, 't', 'θ', yt=[(.25, 'θ_{.a}'), (1, 'θ_∞')])
graphe(d, lambda t: .25 + .75 * (1 - math.exp(-t)), ox, oy, sx, sy, 0, 4.5)
ligne(d, (ox, oy + sy), (ox + sx * 4.6, oy + sy), True)
sauve(d, 'T3_15_cor_img1')

# ---------------------------------------------------------------- T3.16
d = Dessin()
ox, oy, sx, sy = -30, -20, 52, 10
P = lambda v, p: (ox + sx * v, oy + sy * p)
repere_graphe(d, ox, oy, sx, sy, 0, 1.15, 0, 4.5, 'V', 'p', xt=[(1, 'V_0')], yt=[(1, 'p_0'), (2, 'p_1'), (4, 'p_3')])
V1 = 2 ** (-1 / 1.4); V3 = .5 * 2 ** (-1 / 1.4)
chemin_(d, lambda v: v ** -1.4, ox, oy, sx, sy, 1, V1, .82)
segment(d, P(V1, 2), P(.5, 2))
chemin_(d, lambda v: 2 * (v / .5) ** -1.4, ox, oy, sx, sy, .5, V3, .40)
pts = [P(t, 1 / t) for t in [.28 + .72 * k / 120 for k in range(121)]]
for k in range(0, 120, 4):
    ligne(d, pts[k], pts[k + 2])
ligne(d, P(1, 0), P(1, 1), True); ligne(d, P(0, 1), P(1, 1), True); ligne(d, P(0, 2), P(.5, 2), True); ligne(d, P(0, 4), P(V3, 4), True)
point(d, P(1, 1), 'O', 1.0, 3.0); point(d, P(V1, 2), '1', 2.4, 1.4); point(d, P(.5, 2), '2', -2.0, -3.6); point(d, P(V3, 4), '3', 2.6, 1.4)
sauve(d, 'T3_16_cor_img1')

# ---------------------------------------------------------------- T3.17
d = Dessin()
guide(d, (0, -14), (30, -14)); guide(d, (30, -14), (30, 14)); guide(d, (30, 14), (0, 14))
guide(d, (0, 14), (0, 3)); guide(d, (0, -3), (0, -14))
for p, q in (((-28, -10), (0, -10)), ((0, 10), (-28, 10)), ((-28, 10), (-28, -10))):
    ligne(d, p, q, True)
ligne(d, (0, 3), (3, -1)); nom(d, (9, -5), '`vanne`', 0, 0)
fx(d, (-18, 0), (-5, 0))
nom(d, (-16, 4), "V′", 0, 0); nom(d, (15, 0), 'V_0', 0, 0); nom(d, (-20, 20), 'P_0, T_0', 0, 0)
sauve(d, 'T3_17_cor_img1')

planche(F, os.path.join(os.environ.get('TEMP', ICI), 'planche_T3.png'))
print('figures écrites')
