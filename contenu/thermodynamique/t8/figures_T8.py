"""Schémas des exercices T8.1 à T8.12."""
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



# ---------------------------------------------------------------- T8.1
d = Dessin()
for s in (8, -8):
    guide(d, (-46, s), (40, s))
fx(d, (-48, 0), (46, 0)); nom(d, (46, 0), 'x', 1.6, -2.6)
boite(d, -4, 15, 4, 29); guide(d, (-4, 25), (4, 25)); guide(d, (0, 25), (0, 33)); guide(d, (-3, 33), (3, 33))
guide(d, (0, 15), (0, 0))
point(d, (0, 0), 'O', 2.4, -3.2); nom(d, (0, 0), 'S', 8.0, 21)
vect(d, (16, 4), (28, 4), kc.PRUNE); nom_vecteur(d, (28, 4), 'v', 2.6, -.8)
ligne(d, (-28, -8), (-28, 8), True); nom(d, (-28, -8), 'x', 0, -3.6)
sauve(d, 'T8_1_enon_img1')

# ---------------------------------------------------------------- T8.6
d = Dessin()
guide(d, (0, -16), (0, 16))
for y in range(-16, 15, 3):
    ligne(d, (-3.5, y), (0, y + 2.6))
for s in (5, -5):
    guide(d, (0, s), (60, s))
    ligne(d, (60, s), (68, s), True)
fx(d, (-6, 0), (76, 0)); nom(d, (76, 0), 'x', 1.6, -2.6); nom(d, (0, 0), 'O', 2.4, -2.8)
nom(d, (-4, 16), '`échangeur`', -8, 2.6); nom(d, (-3.5, 0), 'T_e', -5.5, -.8)
nom(d, (34, 13), '`fluide à` T_0', 0, 0); nom(d, (34, -11), '`rayon` a', 0, 0)
sauve(d, 'T8_6_enon_img1')

d = Dessin()
fx(d, (0, 0), (74, 0)); fx(d, (0, 0), (0, 44)); nom(d, (74, 0), 'x', 1.8, -2.6); nom(d, (0, 44), 'T', 0, 2.8)
nom(d, (0, 0), 'O', -2.6, -2.8)
f = lambda x: 10 + 28 * math.exp(-x / 14)
trace(d, [pt(68 * k / 300, f(68 * k / 300)) for k in range(301)])
ligne(d, (0, 10), (68, 10), True); nom(d, (0, 10), 'T_0', -4.6, -.8); nom(d, (0, 38), 'T_e', -4.6, -.8)
ligne(d, (14, 0), (14, f(14)), True); nom(d, (14, 0), 'δ', 0, -3.6)
ligne(d, (0, 38), (14, 10), True)
sauve(d, 'T8_6_cor_img1')

# ---------------------------------------------------------------- T8.8
d = Dessin()
noms = ['`échange`', '`verre`', '`air`', '`verre`', '`échange`']
x = -50.0
disque(d, (x, 0), .8); nom(d, (x, 0), 'T_i', -4.0, -.8)
for k, s in enumerate(noms):
    ligne(d, (x, 0), (x + 4, 0)); resistance(d, x + 4, -2.4, x + 16, 2.4); ligne(d, (x + 16, 0), (x + 20, 0))
    nom(d, (x + 10, 0), s, 0, 5.0)
    x += 20
disque(d, (x, 0), .8); nom(d, (x, 0), 'T_e', 4.2, -.8)
sauve(d, 'T8_8_cor_img1')

# ---------------------------------------------------------------- T8.9
d = Dessin()
fx(d, (0, 0), (74, 0)); fx(d, (0, 0), (0, 48)); nom(d, (74, 0), 'x', 1.8, -2.6); nom(d, (0, 48), 'T `(°C)`', 0, 2.8)
nom(d, (0, 0), 'O', -2.6, -2.8)
transformation(d, (0, 40), (60, 0))
ligne(d, (0, 20), (30, 20), True); ligne(d, (30, 20), (30, 0), True)
disque(d, (30, 20), .8)
nom(d, (0, 40), '100', -5.0, -.8); nom(d, (0, 20), '50', -4.2, -.8)
nom(d, (30, 0), 'l/2', 0, -3.6); nom(d, (60, 0), 'l', 0, -3.6)
sauve(d, 'T8_9_cor_img1')

# ---------------------------------------------------------------- T8.12
d = Dessin()
cercle(d, (0, 0), 12); cercle(d, (0, 0), 26)
disque(d, (0, 0), .8); nom(d, (0, 0), 'O', -2.6, -2.6)
fx(d, (0, 0), (12 * math.cos(math.radians(30)), 12 * math.sin(math.radians(30))))
nom(d, (6, 3), 'r_1', -1.0, 3.0)
fx(d, (0, 0), (26 * math.cos(math.radians(-40)), 26 * math.sin(math.radians(-40))))
nom(d, (14, -11.7), 'r_2', 3.4, 1.0)
nom(d, (-2.5, -7.2), '`milieu 1`', 0, 0); nom(d, (0, 31), '`milieu 2`', 0, 0)
sauve(d, 'T8_12_enon_img1')

planche(F, os.path.join(os.environ.get('TEMP', ICI), 'planche_T8.png'))
print('figures écrites')
