"""Schémas des exercices T6.1 à T6.7."""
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



def spline(pts, n=60):
    """Courbe lisse (Catmull-Rom) passant par les points."""
    q = [pts[0]] + pts + [pts[-1]]
    out = []
    for p0, p1, p2, p3 in zip(q, q[1:], q[2:], q[3:]):
        for k in range(n):
            t = k / n
            out.append(tuple(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - e) * t * t + (3 * b - a - 3 * c + e) * t ** 3)
                             for a, b, c, e in zip(p0, p1, p2, p3)))
    return out + [pts[-1]]


def flux(d, p, q):
    """Transfert entre appareils : trait noir fléché."""
    m = (p[0] + .56 * (q[0] - p[0]), p[1] + .56 * (q[1] - p[1]))
    fx(d, p, m); ligne(d, m, q)


def axes_(d, xmax, ymax, nx, ny, o='O'):
    fx(d, (0, 0), (xmax, 0)); fx(d, (0, 0), (0, ymax))
    nom(d, (xmax, 0), nx, 2.2, -1.0); nom(d, (0, ymax), ny, 0, 2.8)
    if o:
        nom(d, (0, 0), o, -2.6, -2.8)


def courbe_(d, pts, couleur=0):
    trace(d, [pt(*p) for p in pts], couleur)


# ---------------------------------------------------------------- T6.3
d = Dessin()
axes_(d, 100, 62, 'v', 'p')
courbe_(d, spline([(4, 5), (6, 20), (8, 34), (10, 46), (15, 52), (24, 46), (36, 32), (58, 19), (96, 11)]), 1)
segment(d, (24, 46), (24, 12))
for y, s in ((46, 'p_I'), (12, 'p_F')):
    ligne(d, (0, y), (24, y), True); nom(d, (0, y), s, -4.4, -.8)
ligne(d, (24, 12), (24, 0), True); nom(d, (24, 0), 'v_I = v_F', 0, -3.6)
point(d, (24, 46), 'I', 2.6, 2.2); point(d, (24, 12), 'F', 3.0, 1.6)
nom(d, (58, 19), '`saturation`', 9, 3)
sauve(d, 'T6_3_cor_img1')

# ---------------------------------------------------------------- T6.5
S = lambda s: s * 10.0
T = lambda t: (t - 320) * .19
d = Dessin()
axes_(d, 88, 72, 's', 'T', o=None)
courbe_(d, spline([(S(s), T(t)) for s, t in ((.7, 335), (1.30, 373), (2.45, 485), (3.3, 590), (4.41, 647), (5.4, 590), (6.35, 485), (7.36, 373), (7.9, 335))]), 1)
A, B, C, D = (S(2.45), T(485)), (S(6.35), T(485)), (S(6.35), T(373)), (S(2.45), T(373))
for p, q in ((A, B), (B, C), (C, D), (D, A)):
    segment(d, p, q)
for p, s, dx, dy in ((A, 'A', -2.8, 1.8), (B, 'B', 2.8, 1.8), (C, 'C', -2.6, -3.2), (D, 'D', 2.6, -3.2)):
    point(d, p, s, dx, dy)
for t, s in ((485, '485 `K`'), (373, '373 `K`')):
    ligne(d, (0, T(t)), (S(2.45), T(t)), True); nom(d, (0, T(t)), s, -6.5, -.8)
sauve(d, 'T6_5_cor_img1')

# ---------------------------------------------------------------- T6.6
d = Dessin()
axes_(d, 102, 66, 'v', 'p')
courbe_(d, spline([(7, 4), (9.7, 16), (13, 32), (19, 43), (30, 50), (43, 43), (54, 32), (70, 16), (84, 6)]), 1)
for (vi, vj, y, haut, nom_t) in ((13, 54, 32, 58, 'T_A'), (9.7, 70, 16, 44, 'T_B')):
    courbe_(d, spline([(vi - 1.8, haut), (vi - .6, y + 10), (vi, y)]))
    courbe_(d, [(vi, y), (vj, y)])
    courbe_(d, [(v, y * vj / v) for v in [vj + (96 - vj) * k / 200 for k in range(201)]])
    nom(d, (96, y * vj / 96), nom_t, 3.4, -.8)
for p, s, dx, dy in (((13, 32), 'A', -2.8, 1.4), ((24.2, 16), 'B', 0, 2.8), ((9.7, 16), 'I', -2.4, 1.4), ((70, 16), 'J', 2.4, 1.8)):
    point(d, p, s, dx, dy)
sauve(d, 'T6_6_cor_img1')

# ---------------------------------------------------------------- T6.7
d = Dessin()
rect(d, -44, 14, -30, 26); rect(d, -12, -26, 4, 28); rect(d, 24, 14, 40, 26); rect(d, 24, -24, 40, -12)
nom(d, (-37, 19), '`Cp`', 0, 0); nom(d, (-4, 0), '`Et`', 0, 0); nom(d, (32, 19), '`Dt`', 0, 0); nom(d, (32, -19), '`Sp`', 0, 0)
flux(d, (-60, 20), (-44, 20)); nom(d, (-54, 20), 'E_1', 0, 3.0)
flux(d, (-30, 20), (-12, 20)); nom(d, (-21, 20), 'E_2', 0, 3.0)
flux(d, (4, 20), (24, 20)); nom(d, (14, 20), 'E_3', 0, 3.0)
flux(d, (32, 14), (32, -12)); nom(d, (32, 1), 'E_4', 4.6, -.8)
flux(d, (24, -18), (4, -18)); nom(d, (14, -18), 'E_6', 0, 3.0)
flux(d, (-12, -18), (-32, -18)); nom(d, (-22, -18), 'E_1', 0, 3.0)
flux(d, (32, -24), (32, -38)); nom(d, (32, -31), 'E_5', 4.6, -.8)
nom(d, (32, -42), '`diazote liquide`', 0, 0)
sauve(d, 'T6_7_enon_img1')

planche(F, os.path.join(os.environ.get('TEMP', ICI), 'planche_T6.png'))
print('figures écrites')
