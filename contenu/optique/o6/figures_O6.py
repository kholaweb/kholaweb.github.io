"""Schémas des exercices O6.1 à O6.4."""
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
        ligne(d, (ox - .8, oy + sy * v), (ox + .8, oy + sy * v)); nom(d, (ox, oy + sy * v), s, -4.2, 1.2)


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


# ---------------------------------------------------------------- O6.1 : deux fentes larges
d = Dessin()
repere_graphe(d, 0, 0, 30, 34, -2.15, 2.15, 0, 1.08, "x/i′", 'I/I_{.max}',
              xt=((-2, '−2'), (-1, '−1'), (1, '1'), (2, '2')), yt=((1, '1'),))
graphe(d, lambda t: (math.cos(4 * math.pi * t) * sinc(math.pi * t)) ** 2, 0, 0, 30, 34, -2, 2)
graphe(d, lambda t: sinc(math.pi * t) ** 2, 0, 0, 30, 34, -2, 2, True)
sauve(d, 'O6_1_cor_img1')

# ---------------------------------------------------------------- O6.2 : réseau, N = 6
def reseau(s, N=6):
    v = math.sin(math.pi * s)
    return 1.0 if abs(v) < 1e-9 else (math.sin(N * math.pi * s) / (N * v)) ** 2


d = Dessin()
repere_graphe(d, 0, 0, 30, 34, -2.15, 2.15, 0, 1.08, "`sin` θ / (λ/a)", 'I_p/I_o',
              xt=((-2, '−2'), (-1, '−1'), (1, '1'), (2, '2')), yt=((1, '1'),))
graphe(d, reseau, 0, 0, 30, 34, -2, 2)
sauve(d, 'O6_2_cor_img1')

# ---------------------------------------------------------------- O6.3 : filtre linéaire
d = Dessin()
fx(d, (-46, 0), (48, 0)); fx(d, (0, 0), (0, 34)); nom(d, (48, 0), 'x', 2.6, -1.0); nom(d, (0, 34), 't(x)', 0, 2.8)
for p, q in (((-28, 26), (0, 0)), ((0, 0), (28, 26)), ((-28, 0), (-28, 26)), ((28, 0), (28, 26))):
    ligne(d, p, q)
ligne(d, (-28, 26), (28, 26), True); nom(d, (0, 26), '1', 2.6, 2.4)
nom(d, (-28, 0), '−l/2', 0, -3.6); nom(d, (28, 0), 'l/2', 0, -3.6); nom(d, (0, 0), 'O', 0, -3.6)
sauve(d, 'O6_3_enon_img1')

d = Dessin()
sx, sy = 9, 34
repere_graphe(d, 0, 0, sx, sy, -9.9, 9.9, 0, 1.08, 'u', 'I/I_o',
              xt=((-6.2832, '−2π'), (-3.1416, '−π'), (3.1416, 'π'), (6.2832, '2π')), yt=((1, '1'),))
nom(d, (9 * 1.5, 34 * .25), '1/4', 0, 0)
graphe(d, lambda u: (sinc(u) - .5 * sinc(u / 2) ** 2) ** 2, 0, 0, sx, sy, -9.9, 9.9)
graphe(d, lambda u: sinc(u) ** 2, 0, 0, sx, sy, -9.9, 9.9, True)
sauve(d, 'O6_3_cor_img1')

# ---------------------------------------------------------------- O6.4 : fente apodisée
d = Dessin()
fx(d, (-30, 0), (44, 0)); nom(d, (44, 0), 'z', 2.6, 0)
fx(d, (0, -22), (0, 28)); nom(d, (0, 28), 'x', 2.6, 0)
for y0, y1 in ((-20, -12), (12, 20)):
    ligne(d, (-.7, y0), (-.7, y1)); ligne(d, (.7, y0), (.7, y1))
for y in (-8, 0, 8):
    rayon(d, (-28, y), (-2, y))
pente = math.tan(math.radians(20))
for y in (0, 7):
    rayon(d, (0, y), (34, y + 34 * pente))
disque(d, (0, 7), .8); nom(d, (0, 7), 'M', -2.6, 3.4); nom(d, (0, 0), 'O', -2.6, -2.8)
arc_pts(d, (0, 0), 15, 0, math.radians(20)); nom(d, (18.5, 2.8), 'θ')
cote(d, (-32, -12), (-32, 12), 'l', 'g')
sauve(d, 'O6_4_enon_img1')


def apod(u):
    w = 1 - 4 * u * u / math.pi ** 2
    return (math.pi / 4) ** 2 if abs(w) < 1e-7 else (math.cos(u) / w) ** 2


d = Dessin()
repere_graphe(d, 0, 0, 9, 34, -9.9, 9.9, 0, 1.08, 'u', 'I/I_{.max}',
              xt=((-4.7124, '−3π/2'), (-3.1416, '−π'), (3.1416, 'π'), (4.7124, '3π/2')), yt=((1, '1'),))
graphe(d, apod, 0, 0, 9, 34, -9.9, 9.9)
graphe(d, lambda u: sinc(u) ** 2, 0, 0, 9, 34, -9.9, 9.9, True)
sauve(d, 'O6_4_cor_img1')

planche(F, os.path.join(os.environ.get('TEMP', ICI), 'planche_O6.png'))
print('figures écrites')
