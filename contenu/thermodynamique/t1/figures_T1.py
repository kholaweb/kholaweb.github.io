"""Schémas des exercices T1.1 à T1.11."""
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
        ligne(d, p, q)


def noir(d, x0, y0, x1, y1):
    """Zone pleine (mercure, piston) rendue par des hachures serrées."""
    boite(d, x0, y0, x1, y1)
    n = int((x1 - x0) / .5)
    for k in range(1, n):
        ligne(d, (x0 + k * (x1 - x0) / n, y0), (x0 + k * (x1 - x0) / n, y1))


# ---------------------------------------------------------------- T1.1 : effusion
d = Dessin()
for y0, y1 in ((-20, -4), (4, 20)):
    ligne(d, (0, y0), (0, y1))
ligne(d, (-40, -20), (40, -20)); ligne(d, (-40, 20), (40, 20)); ligne(d, (-40, -20), (-40, 20)); ligne(d, (40, -20), (40, 20))
ligne(d, (-18, -4), (0, -4), True); ligne(d, (-18, 4), (0, 4), True); ligne(d, (-18, -4), (-18, 4), True)
cote(d, (-18, -9), (0, -9), 'u dt', 'b')
nom(d, (-24, 12), '(1)'); nom(d, (20, 12), '(2)'); nom(d, (0, 4), 'S', 3.4, -1.0)
fx(d, (3, -2), (13, -2)); nom(d, (13, -2), 'u_x', 3.4, -.6); fx(d, (14.4, .4), (18, .4))
sauve(d, 'T1_1_cor_img1')

# ---------------------------------------------------------------- T1.6 : pluie sur une vitre
d = Dessin()
ligne(d, (0, -22), (0, 24))
for k in range(-22, 24, 4):
    ligne(d, (0, k), (2.4, k + 2.4))
a = math.radians(45)
v = (26 * math.sin(a), -26 * math.cos(a))
A, B = (0, -8), (0, 8)
for p in (A, B):
    ligne(d, (p[0] - v[0], p[1] - v[1]), p, True)
ligne(d, (-v[0], A[1] - v[1]), (-v[0], B[1] - v[1]), True)
rayon(d, (-v[0], -v[1]), (0, 0), .5)
ligne(d, (-v[0], -v[1]), (-v[0], -v[1] + 12), True)
arc_pts(d, (-v[0], -v[1]), 7, -PI / 2 + a, -PI / 2) if False else None
ligne(d, (0, 0), (-14, 0), True); nom(d, (-14, 0), '`normale`', -6.0, -1.0)
ligne(d, (-v[0], -v[1]), (-v[0], -v[1] - 12), True)
arc_pts(d, (-v[0], -v[1]), 7, -PI / 2, -PI / 2 + a); nom(d, (-v[0] + 3.6, -v[1] - 9.6), 'α')
nom(d, (-v[0] / 2, -v[1] / 2), 'v dt', -3.0, -4.2)
nom(d, (0, 8), 'S', 4.6, -9.0)
sauve(d, 'T1_6_cor_img1')

# ---------------------------------------------------------------- T1.9 : thermomètres différentiels
d = Dessin()
for x0, s in ((-46, 'T'), (22, 'T′')):
    ligne(d, (x0, 0), (x0, 24)); ligne(d, (x0, 24), (x0 + 24, 24)); ligne(d, (x0 + 24, 24), (x0 + 24, 0))
    nom(d, (x0 + 12, 17), 'T_0 → %s' % s, 0, 0); nom(d, (x0 + 12, 11), 'P_0', 0, 0); nom(d, (x0 + 12, 5), 'V_0', 0, 0)
ligne(d, (-46, 0), (-30, 0)); ligne(d, (-30, 0), (-30, -3)); ligne(d, (-30, -3), (30, -3)); ligne(d, (30, -3), (30, 0)); ligne(d, (30, 0), (46, 0))
ligne(d, (-22, 0), (-26, 0)); ligne(d, (-30, 0), (-22, 0)) if False else None
ligne(d, (-22, 0), (-28, 0)) if False else None
ligne(d, (-28, 0), (28, 0))
noir(d, 2, -3, 14, 0)
ligne(d, (0, -7), (0, 4), True); ligne(d, (8, -7), (8, 4), True); ligne(d, (4, -3), (4, -3))
cote(d, (0, 6), (8, 6), 'x', 'h')
sauve(d, 'T1_9_enon_img1')

d = Dessin()
for x0, s in ((-36, 'T'), (12, 'T′')):
    ligne(d, (x0, 14), (x0, 38)); ligne(d, (x0, 38), (x0 + 24, 38)); ligne(d, (x0 + 24, 38), (x0 + 24, 14))
    ligne(d, (x0, 14), (x0 + 10, 14)); ligne(d, (x0 + 14, 14), (x0 + 24, 14))
    nom(d, (x0 + 12, 31), 'T_0 → %s' % s, 0, 0); nom(d, (x0 + 12, 25), 'P_0', 0, 0); nom(d, (x0 + 12, 19), 'V_0', 0, 0)
for x in (-26, -22, 22, 26):
    ligne(d, (x, 14), (x, 0))
for r in (22, 26):
    arc_pts(d, (0, 0), r, PI, 2 * PI)
# mercure : dénivellation 2x entre les deux branches
for k in range(9):
    r = 22.4 + k * .4
    arc_pts(d, (0, 0), r, PI + math.asin(4.5 / r), 2 * PI)
    ligne(d, (r, 0), (r, 4.5))
ligne(d, (22, 4.5), (26, 4.5)); ligne(d, (-26, -4.5), (-22, -4.5))
ligne(d, (-30, 0), (30, 0), True); ligne(d, (26, 4.5), (33, 4.5), True); ligne(d, (-22, -4.5), (33, -4.5), True)
cote(d, (32, -4.5), (32, 4.5), '2x', 'd')
sauve(d, 'T1_9_enon_img2')

# ---------------------------------------------------------------- T1.10 : cylindre vertical
d = Dessin()
boite(d, -12, -24, 12, 24)
noir(d, -12, 4.2, 12, 5.8)
ligne(d, (-16, 0), (16, 0), True)
nom(d, (0, 15), 'P′_2', 0, 0); nom(d, (0, -12), 'P′_1', 0, 0)
cote(d, (-17, -24), (-17, 0), 'h', 'g'); cote(d, (-17, 0), (-17, 24), 'h', 'g')
cote(d, (17, 0), (17, 5), 'd', 'd')
sauve(d, 'T1_10_cor_img1')

# ---------------------------------------------------------------- T1.11 : piston horizontal
d = Dessin()
boite(d, -30, -12, 30, 12)
ligne(d, (0, -12), (0, 12), True)
noir(d, 6, -12, 9, 12)
nom(d, (-18, 0), 'P_g', 0, 0); nom(d, (20, 0), 'P_d', 0, 0)
fx(d, (0, 16), (7.5, 16)); nom(d, (7.5, 16), 'x', 2.6, 0)
cote(d, (-30, -17), (0, -17), 'l_0', 'b')
sauve(d, 'T1_11_enon_img1')

planche(F, os.path.join(os.environ.get('TEMP', ICI), 'planche_T1.png'))
print('figures écrites')
