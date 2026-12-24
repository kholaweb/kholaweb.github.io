"""Schémas des exercices T2.1 à T2.18."""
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


def eau(d, x0, x1, y):
    ligne(d, (x0, y), (x1, y))
    for k in range(int((x1 - x0) // 4)):
        ligne(d, (x0 + 1 + 4 * k, y - 1.6), (x0 + 3 + 4 * k, y - 1.6))


def disque_plein(d, c, r):
    n = int(r / .35)
    cercle(d, c, r)
    for k in range(-n + 1, n):
        x = k * r / n
        y = math.sqrt(max(r * r - x * x, 0))
        ligne(d, (c[0] + x, c[1] - y), (c[0] + x, c[1] + y))


# T2.1 : cloche
d = Dessin()
boite_ = [((-14, -14), (-14, 14)), ((-14, 14), (14, 14)), ((14, 14), (14, -14))]
for p, q in boite_:
    ligne(d, p, q)
eau(d, -36, -14, 0); eau(d, 14, 36, 0); eau(d, -14, 14, -8)
ligne(d, (-36, -22), (36, -22))
nom(d, (-27, 9), 'P_0', 0, 0); nom(d, (0, 4), 'P', 0, 0); nom(d, (27, -12), 'ρ', 0, 0)
cote(d, (-22, -14), (-22, 0), 'x', 'g'); cote(d, (-7, -14), (-7, -8), 'y', 'g'); cote(d, (9, -14), (9, 14), 'h', 'd')
sauve(d, 'T2_1_enon_img1')

# T2.6 : bol retourné
d = Dessin()
ligne(d, (-30, 0), (30, 0)); hachures(d, -30, 30, 0)
arc_pts(d, (0, 0), 18, 0, PI)
eau(d, -30, 30, 27)
ligne(d, (-30, 0), (-30, 30)); ligne(d, (30, 0), (30, 30))
fx(d, (0, 0), (0, 36)); nom(d, (0, 36), 'z', 2.6, 0)
ang = math.radians(40)
M = (18 * math.sin(ang), 18 * math.cos(ang))
ligne(d, (0, 0), M); arc_pts(d, (0, 0), 8, PI / 2 - ang, PI / 2); nom(d, (3.4, 10.6), 'θ'); nom(d, (M[0] / 2, M[1] / 2), 'R', 3.0, -1.0)
nom(d, (-8, 6), 'P_0', 0, 0); nom(d, (-20, 33), 'P_0', 0, 0); nom(d, (0, 0), 'O', -2.6, -3.6)
cote(d, (-36, 0), (-36, 27), 'h', 'g')
sauve(d, 'T2_6_enon_img1')

# T2.7 : barrage triangulaire
d = Dessin()
ligne(d, (-36, 0), (32, 0)); hachures(d, -36, 32, 0)
A, B, S = (-14, 0), (14, 0), (0, 26)
ligne(d, A, S); ligne(d, S, B)
eau(d, 8, 32, 26) if False else None
ligne(d, (0, 26), (32, 26))
for k in range(6):
    ligne(d, (14 + 3 * k, 24.4), (16 + 3 * k, 24.4))
ligne(d, (0, 26), (0, 0), True)
arc_pts(d, S, 10, 3 * PI / 2 - math.atan(14 / 26), 3 * PI / 2 + math.atan(14 / 26)); nom(d, (0, 13.0), '2α', 3.6, 0)
fx(d, (0, 26), (0, 34)); nom(d, (0, 34), 'z', 2.6, 0); nom(d, (0, 0), 'O', 2.6, -3.6)
fx(d, (17.8, 9.3), (9.5, 4.85)) if False else None
fx(d, (16, 14), (8.7, 10.1)); nom(d, (16, 14), 'u', 2.4, 1.0); fx(d, (17.2, 17.4), (20.4, 17.4))
fx(d, (-16, 14), (-8.7, 10.1)); nom(d, (-16, 14), "u′", -3.0, 1.0); fx(d, (-20.8, 17.4), (-17.2, 17.4))
nom(d, (25, 9), '`eau`', 0, 0); nom(d, (-28, 9), '`air`', 0, 0)
cote(d, (36, 0), (36, 26), 'h', 'd')
sauve(d, 'T2_7_enon_img1')

# T2.8 : barrage hémicylindrique, vue de dessus
d = Dessin()
for r in (20, 21.2):
    arc_pts(d, (0, 0), r, PI / 2, 3 * PI / 2)
fx(d, (-30, 0), (30, 0)) if False else None
fx(d, (0, 0), (30, 0)); nom(d, (30, 0), 'x', 2.6, 0); fx(d, (0, -26), (0, 28)); nom(d, (0, 28), 'y', 2.6, 0)
th = math.radians(205)
M = (20 * math.cos(th), 20 * math.sin(th))
ligne(d, (0, 0), M); disque(d, M, .8); nom(d, M, 'M', 4.2, -2.2)
fx(d, (21.2 * math.cos(th), 21.2 * math.sin(th)), (31 * math.cos(th), 31 * math.sin(th)))
nom(d, (31 * math.cos(th), 31 * math.sin(th)), 'u_r', -3.0, -.8); fx(d, (31 * math.cos(th) - 4.8, 31 * math.sin(th) + 2.0), (31 * math.cos(th) - 1.2, 31 * math.sin(th) + 2.0))
arc_pts(d, (0, 0), 7, 0, th); nom(d, (-5, 8), 'θ')
nom(d, (-28, 14), '`eau`', 0, 0); nom(d, (12, -10), '`air`', 0, 0); nom(d, (-14, 22), '`barrage`', -4.0, 0)
sauve(d, 'T2_8_enon_img1')

# T2.9 : flotteur sphérique obturant un tuyau
d = Dessin()
R, r = 18.0, 9.0
z2, z1 = -math.sqrt(R * R - r * r), 8.0
cercle(d, (0, 0), R)
for s in (1, -1):
    ligne(d, (s * r, z2), (s * 34, z2)); ligne(d, (s * r, z2), (s * r, -36)); ligne(d, (s * 34, z2), (s * 34, 16))
    xe = math.sqrt(R * R - z1 * z1)
    eau(d, min(s * xe, s * 34), max(s * xe, s * 34), z1)
    ligne(d, (s * xe, z1), (0, z1), True) if s == 1 else ligne(d, (s * xe, z1), (0, z1), True)
ligne(d, (-r, z2), (r, z2), True)
fx(d, (0, 0), (0, 28)); nom(d, (0, 28), 'z', 2.6, 0); disque(d, (0, 0), .8); nom(d, (0, 0), 'O', -2.8, -1.0)
M = (R * math.sin(math.radians(45)), R * math.cos(math.radians(45)))
ligne(d, (0, 0), M); nom(d, M, 'M', 2.6, 2.0); nom(d, (M[0] / 2, M[1] / 2), 'R', 2.6, -1.0)
cote(d, (0, z2 - 6), (r, z2 - 6), 'r', 'b')
nom(d, (34, z1), 'z_1', 3.6, 0); nom(d, (34, z2), 'z_2', 3.6, 0)
nom(d, (-24, 22), 'P_0', 0, 0); nom(d, (-3, -30), 'P_0', 0, 0); nom(d, (25, -4), 'ρ', 0, 0); nom(d, (16, -34), '`tuyau T`', 0, 0)
sauve(d, 'T2_9_enon_img1')

# T2.14 : sphère flottante
d = Dessin()
cercle(d, (0, 0), 18)
x0 = math.sqrt(18 ** 2 - 4 ** 2)
eau(d, -34, -x0, 4); eau(d, x0, 34, 4); ligne(d, (-x0, 4), (x0, 4), True)
disque(d, (0, 0), .8); nom(d, (0, 0), 'O', -2.8, -1.0)
ligne(d, (0, -18), (26, -18), True)
cote(d, (24, -18), (24, 4), 'X', 'd')
sauve(d, 'T2_14_cor_img1')

# T2.15 : cube flottant
d = Dessin()
ligne(d, (-30, -20), (-30, 18)); ligne(d, (30, -20), (30, 18)); ligne(d, (-30, -20), (30, -20))
boite(d, -12, -10, 12, 14)
eau(d, -30, -12, 4); eau(d, 12, 30, 4); ligne(d, (-12, 4), (12, 4), True)
cote(d, (18, -10), (18, 4), 'h', 'd'); cote(d, (-12, 18), (12, 18), 'a', 'h')
fx(d, (40, 12), (40, -4)); nom(d, (40, -4), 'g', 0, -3.6)
sauve(d, 'T2_15_enon_img1')

# T2.16 : deux boules
d = Dessin()
eau(d, -24, -7, 0); eau(d, 7, 24, 0)
disque_plein(d, (0, 0), 7)
ligne(d, (0, -7), (0, -17))
disque_plein(d, (0, -24), 7)
sauve(d, 'T2_16_enon_img1')

# T2.17 : surface libre
d = Dessin()
for x in (-20, 20):
    ligne(d, (x, 0), (x, 44))
ligne(d, (-20, 0), (20, 0))
ligne(d, (0, -5), (0, 50), True)
pts = [pt(x, 8 + 14 * (x / 20) ** 2) for x in [-20 + k for k in range(41)]]
trace(d, pts)
ligne(d, (-20, 15), (20, 15), True)
cote(d, (-26, 0), (-26, 44), 'h', 'g'); cote(d, (28, 0), (28, 15), 'h_e', 'd'); cote(d, (6, 0), (6, 8.6), 'z_0', 'd')
cote(d, (0, -9), (20, -9), 'R', 'b'); nom(d, (0, 50), 'ω', 3.0, 0)
sauve(d, 'T2_17_cor_img1')

# T2.18 : densimètre
d = Dessin()
ligne(d, (-24, -30), (-24, 12)); ligne(d, (24, -30), (24, 12)); ligne(d, (-24, -30), (24, -30))
for x in (-3, 3):
    ligne(d, (x, -12), (x, 16))
ligne(d, (-3, 16), (3, 16))
cercle(d, (0, -18), 6.8); disque(d, (0, -19), 2.0)
eau(d, -24, -3, 0); eau(d, 3, 24, 0)
cote(d, (10, 0), (10, 16), 'x', 'd'); nom(d, (-3, 12), 'S', -3.0, -1.0); nom(d, (7, -19), '`lest`', 6.0, 0)
sauve(d, 'T2_18_enon_img1')

planche(F, os.path.join(os.environ.get('TEMP', ICI), 'planche_T2.png'))
print('figures écrites')
