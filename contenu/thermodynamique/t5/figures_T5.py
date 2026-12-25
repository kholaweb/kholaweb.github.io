"""Schémas des exercices T5.1 à T5.18."""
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



def flux(d, p, q):
    """Transfert entre appareils : trait noir fléché."""
    m = (p[0] + .56 * (q[0] - p[0]), p[1] + .56 * (q[1] - p[1]))
    fx(d, p, m); ligne(d, m, q)


def courbe(d, p, q, fleche=True, sx=1.0):
    """Courbe P = k V^-n passant exactement par les deux points p et q."""
    (v0, p0), (v1, p1) = p, q
    n = math.log(p0 / p1) / math.log(v1 / v0)
    f = lambda v: p0 * (v0 / v) ** n
    pts = [(v0 + (v1 - v0) * k / 300, f(v0 + (v1 - v0) * k / 300)) for k in range(301)]
    trace(d, [pt(sx * v, y) for v, y in pts])
    if fleche:
        a, b = pts[150], pts[165]
        fleche_courbe(d, (sx * a[0], a[1]), (sx * b[0], b[1]))


def droit(d, p, q, sx=1.0):
    segment(d, (sx * p[0], p[1]), (sx * q[0], q[1]))


def axes_vp(d, xmax, ymax):
    fx(d, (0, 0), (xmax, 0)); fx(d, (0, 0), (0, ymax))
    nom(d, (xmax, 0), 'V', 2.2, -1.0); nom(d, (0, ymax), 'P', 0, 2.8)
    nom(d, (0, 0), 'O', -2.6, -2.8)


def cycle(n_, sommets, liens, xmax=76, ymax=60, extra=None, sx=1.0):
    """sommets : {nom: ((V, P), dx, dy)} ; liens : [(début, fin, 'c' ou 'd')]."""
    d = Dessin()
    axes_vp(d, xmax, ymax)
    for a, b, genre in liens:
        p, q = sommets[a][0], sommets[b][0]
        (courbe if genre == 'c' else droit)(d, p, q, sx=sx)
    for s, ((v, y), dx, dy) in sommets.items():
        point(d, (sx * v, y), s, dx, dy)
    if extra:
        extra(d)
    sauve(d, n_)


def reperes(vals_v=(), vals_p=(), sx=1.0):
    """Projections en pointillé sur les axes, avec leur nom."""
    def f(d):
        for v, y, s in vals_v:
            ligne(d, (sx * v, 0), (sx * v, y), True); nom(d, (sx * v, 0), s, 0, -3.4)
        for v, y, s in vals_p:
            ligne(d, (0, y), (sx * v, y), True); nom(d, (0, y), s, -4.4, -.8)
    return f


# ---------------------------------------------------------------- cycles Diesel
def diesel(n_, noms):
    A, B, C, D = noms
    cycle(n_, {A: ((60, 8), 3, -1), B: ((15, 55.7), -2.8, 1.6), C: ((27, 55.7), 2.8, 1.6), D: ((60, 18.2), 3, 1)},
          [(A, B, 'c'), (B, C, 'd'), (C, D, 'c'), (D, A, 'd')], ymax=64)


diesel('T5_2_cor_img1', 'ABCD')
diesel('T5_14_cor_img1', 'ABCD')
diesel('T5_15_cor_img1', '1234')

# ---------------------------------------------------------------- deux isochores, deux isentropiques
otto = {'A': ((60, 8), 3, -1.6), 'B': ((18, 36), -3, -1), 'C': ((18, 62), -3, 1), 'D': ((60, 14), 3, 1.6)}
liens = [('A', 'B', 'c'), ('B', 'C', 'd'), ('C', 'D', 'c'), ('D', 'A', 'd')]
cycle('T5_4_cor_img1', otto, liens, ymax=68)


def admission(d):
    reperes(vals_v=((18, 36, 'V_B'), (60, 8, 'V_A')), vals_p=((18, 8, 'P_A'),))(d)
    droit(d, (18, 8), (60, 8))


cycle('T5_5_cor_img1', otto, liens, ymax=68, extra=admission)

# ---------------------------------------------------------------- Stirling
sti = {'A': ((58, 8), 3, -1.6), 'B': ((16, 29), -3, -1), 'C': ((16, 54), -3, 1), 'D': ((58, 14.9), 3, 1.6)}
liens_s = [('A', 'B', 'c'), ('B', 'C', 'd'), ('C', 'D', 'c'), ('D', 'A', 'd')]
cycle('T5_6_enon_img1', sti, liens_s)
cycle('T5_12_cor_img1', sti, liens_s, extra=reperes(vals_v=((16, 29, 'V_1'), (58, 8, 'V_2'))))

# ---------------------------------------------------------------- Ericsson
cycle('T5_7_cor_img1', {'1': ((32, 10), -1, -3.6), '2': ((8, 40), -2.8, 1.4), '3': ((16, 40), 2.4, 2.4), '4': ((64, 10), 3, -1)},
      [('1', '2', 'c'), ('2', '3', 'd'), ('3', '4', 'c'), ('4', '1', 'd')], ymax=50)

# ---------------------------------------------------------------- Joule
cycle('T5_9_cor_img1', {'A': ((35, 8), -1, -3.6), 'B': ((9.7, 48), -2.8, 1.4), 'C': ((19.4, 48), 2.6, 1.8), 'D': ((70, 8), 2.4, -3)},
      [('A', 'B', 'c'), ('B', 'C', 'd'), ('C', 'D', 'c'), ('D', 'A', 'd')], ymax=56)

# ---------------------------------------------------------------- T5.10
cycle('T5_10_cor_img1', {'A': ((30, 48), 2.6, 1.8), 'B': ((66, 12), 3, -1), 'C': ((14, 48), -2.6, 1.8)},
      [('A', 'B', 'c'), ('B', 'C', 'c'), ('C', 'A', 'd')], ymax=58)


# ---------------------------------------------------------------- T5.17
def isothermes(d):
    for k, s, xm in ((800, 'T_C', 74), (660, 'T_F', 74)):
        f = lambda v, k=k: k / v
        trace(d, [pt(1.15 * (14 + (xm - 14) * i / 300), f(14 + (xm - 14) * i / 300)) for i in range(301)], 1)
        nom(d, (1.15 * xm, f(xm)), s, 3.0, -.8 if s == 'T_C' else -2.4)
    reperes(vals_p=((20, 40, 'P_C'), (53.8, 10, 'P_F')), sx=1.15)(d)


cycle('T5_17_enon_img1', {'C': ((20, 40), -.6, 3.2), 'G': ((24.6, 40), 2.6, 2.4), 'D': ((53.8, 10), -2.4, -3.0), 'F': ((66, 10), 1.0, -3.2)},
      [('F', 'G', 'c'), ('G', 'C', 'd'), ('C', 'D', 'c'), ('D', 'F', 'd')], xmax=92, ymax=58, extra=isothermes, sx=1.15)

# ---------------------------------------------------------------- T5.8
d = Dessin()
rect(d, -44, -8, -22, 8); rect(d, -9, -9, 9, 9); rect(d, 22, -8, 44, 8)
nom(d, (-33, 2), '`pièce`', 0, 0); nom(d, (-33, -3), 'T', 0, 0)
nom(d, (0, -1), '`machine`', 0, 0)
nom(d, (33, 2), '`air extérieur`', 0, 0); nom(d, (33, -3), 'T_{.ex}', 0, 0)
fx(d, (-22, 0), (-9, 0)); nom(d, (-15.5, 0), 'Q_f', 0, 2.6)
fx(d, (9, 0), (22, 0)); nom(d, (15.5, 0), '|Q_c|', 0, 2.6)
fx(d, (0, 21), (0, 9)); nom(d, (0, 15), 'W', 3.6, -.8)
sauve(d, 'T5_8_cor_img1')

# ---------------------------------------------------------------- T5.13
d = Dessin()
fx(d, (-36, 0), (38, 0)); fx(d, (0, -38), (0, 38))
nom(d, (38, 0), 'Q_2', 1.0, -3.2); nom(d, (0, 38), 'Q_1', 0, 2.8)
a = 2.75
transformation(d, (-12.5, 12.5 * a), (12.5, -12.5 * a))
u = (math.cos(math.radians(40)), math.sin(math.radians(40)))
for k in range(-19, 20):
    x = k * .64
    ligne(d, (x, -a * x), (x + 2.6 * u[0], -a * x + 2.6 * u[1]))
ligne(d, (-29, 29), (29, -29), True)
nom(d, (12.5, -12.5 * a), '`réversible`', 9.5, -.8); nom(d, (29, -29), 'W = 0', 6.5, -.8)
nom(d, (-15, 24), '`I`', 0, 0); nom(d, (-27, 11), '`II`', 0, 0)
nom(d, (-20, -20), '`III`', 0, 0); nom(d, (5.6, -30), '`IV`', 0, 0)
sauve(d, 'T5_13_cor_img1')

# ---------------------------------------------------------------- T5.18
d = Dessin()
rect(d, -9, -6, 9, 6); rect(d, -42, -6, -24, 6); rect(d, 24, -6, 42, 6); rect(d, -10, -32, 10, -20)
nom(d, (0, -1), '`ET`', 0, 0); nom(d, (-33, -1), '`Cp`', 0, 0); nom(d, (33, -1), '`T`', 0, 0); nom(d, (0, -27), '`L`', 0, 0)
nom(d, (0, 20), '`atmosphère`', 0, 2.4)
flux(d, (0, 20), (0, 6)); nom(d, (0, 13), 'E_1', 4.4, -.8)
flux(d, (0, -6), (0, -20)); nom(d, (0, -13), 'E_2', 4.4, -.8)
ligne(d, (-10, -26), (-33, -26)); flux(d, (-33, -26), (-33, -6)); nom(d, (-33, -16), 'E_3', -4.6, -.8)
flux(d, (-24, 0), (-9, 0)); nom(d, (-16.5, 0), 'E_4', 0, 3.0)
flux(d, (9, 0), (24, 0)); nom(d, (16.5, 0), 'E_5', 0, 3.0)
flux(d, (33, -6), (33, -20)); nom(d, (33, -13), 'E_6', 4.4, -.8)
nom(d, (33, -23), '`atmosphère`', 0, -.6)
sauve(d, 'T5_18_enon_img1')

planche(F, os.path.join(os.environ.get('TEMP', ICI), 'planche_T5.png'))
print('figures écrites')
