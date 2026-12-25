"""Schémas des exercices O5.1 à O5.7."""
import io, os

ICI = os.path.dirname(os.path.abspath(__file__))
# Les outils de tracé sont ceux des schémas du chapitre M9.
_source = io.open(os.path.join(ICI, '..', '..', 'mecanique', 'm9', 'figures_M9.py'), encoding='utf-8').read()
exec(_source.split('# M9.1 : ascenseur')[0])
F = os.path.join(ICI, 'figures')


def lentille(d, x, h, conv=True, nom_=None, centre=None):
    if conv:
        composant_fleche(d, (x, 0), (x, h)); composant_fleche(d, (x, 0), (x, -h))
    else:
        composant(d, (x, -h), (x, h))
        for s in (1, -1):
            composant(d, (x, s * h), (x - 1.6, s * (h + 1.8))); composant(d, (x, s * h), (x + 1.6, s * (h + 1.8)))
    if nom_:
        nom(d, (x, h), nom_, 0, 2.8 if conv else 3.6)
    if centre:
        nom(d, (x, 0), centre, -2.8, -2.8)


def axe(d, x0, x1):
    ligne(d, (x0, 0), (x1, 0))
    fx(d, (x1 - 6, 0), (x1, 0))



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
            rayon_trait(d, a, b)
    return pts


# ---------------------------------------------------------------- outils propres
def plaque(d, x, trous, h=20, nom_=None):
    """Plan opaque en x percé aux ordonnées « trous »."""
    bords = [-h] + [v for t in sorted(trous) for v in (t - .9, t + .9)] + [h]
    for y0, y1 in zip(bords[::2], bords[1::2]):
        composant(d, (x, y0), (x, y1))
    if nom_:
        nom(d, (x, h), nom_, 0, 3.0)


def ecran(d, x, h=20, nom_='(E)'):
    composant(d, (x, -h), (x, h)); nom(d, (x, h), nom_, -4.6, -1.0)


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


# ---------------------------------------------------------------- O5.1 : trous d'Young
d = Dessin()
S, S1, S2, M, O = (-42, 0), (0, 6), (0, -6), (62, 15), (62, 0)
ligne(d, (-48, 0), (O[0] + 4, 0), True); ligne(d, (0, -.4), (0, .4))
plaque(d, 0, [6, -6], 22, '(P)'); ecran(d, 62, 22)
for t in (S1, S2):
    rayon(d, S, t); rayon(d, t, M, .5)
for p, s, dx, dy in ((S, 'S', -2.6, 2.4), (S1, 'S_1', -2.6, 3.0), (S2, 'S_2', -2.6, -3.4), (M, 'M', 3.2, 0), (O, 'O', 2.6, -2.8)):
    disque(d, p, .8); nom(d, p, s, dx, dy)
fx(d, (62, 0), (62, 28)); nom(d, (62, 28), 'x', 2.6, 0)
cote(d, (-42, -27), (0, -27), 'd', 'b'); cote(d, (0, -27), (62, -27), 'D', 'b')
sauve(d, 'O5_1_cor_img1')


# ---------------------------------------------------------------- O5.2 et O5.3 : Young à l'infini
def montage(d, n1, n2, lentille1, lentille2, second=False, a=10.0):
    xS, xL, xP, xL2, xE = -34.0, -12.0, 8.0, 30.0, 70.0
    f2 = xE - xL2
    z = 13.0
    ligne(d, (xS - 4, 0), (xE + 4, 0), True)
    lentille(d, xL, 17, True, lentille1); lentille(d, xL2, 17, True, lentille2)
    plaque(d, xP, [a / 2, -a / 2], 20)
    ecran(d, xE, 20)
    pente = z / f2
    for t in (a / 2, -a / 2):
        rayon(d, (xS, 0), (xL, t)); rayon(d, (xL, t), (xP, t))
        y = t + pente * (xL2 - xP)
        rayon(d, (xP, t), (xL2, y)); rayon(d, (xL2, y), (xE, z), .5)
    rayon_trait(d, (xL2, 0), (xE, z), True)
    disque(d, (xS, 0), .8); nom(d, (xS, 0), 'S', -2.6, 2.4)
    nom(d, (xP, a / 2), n1, -2.8, 2.8); nom(d, (xP, -a / 2), n2, -2.8, -3.2)
    disque(d, (xE, z), .8); nom(d, (xE, z), 'M', 3.4, 0)
    fx(d, (xE, 0), (xE, 25)); nom(d, (xE, 25), 'z', 2.6, 0)
    cote(d, (xL2, -23), (xE, -23), "f'", 'b')
    # différence de marche : plan d'onde perpendiculaire aux rayons émergents
    u_ = (1 / math.hypot(1, pente), pente / math.hypot(1, pente))
    k = a * u_[1]
    H = (xP + k * u_[0], -a / 2 + k * u_[1])
    ligne(d, (xP, a / 2), H, True); disque(d, H, .8); nom(d, H, 'H', 1.6, -3.0)
    return xS, xL, xE


d = Dessin()
montage(d, 'T_1', 'T_2', 'L', "L′")
nom(d, (30, 0), "O′", -2.8, -2.8); disque(d, (70, 0), .8); nom(d, (70, 0), "F′", 3.0, -2.8)
sauve(d, 'O5_2_cor_img1')

d = Dessin()
repere_graphe(d, 0, 0, 9, 3.4, -6.6, 6.6, 0, 9, 'φ', 'E/E_0',
              xt=((-6.283, '−2π'), (-3.1416, '−π'), (3.1416, 'π'), (6.283, '2π')), yt=((1, '1'), (9, '9')))
graphe(d, lambda t: (1 + 2 * math.cos(t)) ** 2, 0, 0, 9, 3.4, -6.6, 6.6)
sauve(d, 'O5_2_cor_img2')

d = Dessin()
xS, xL, xE = montage(d, 'F_1', 'F_2', 'L', "L′")
nom(d, (30, 0), "O′", -2.8, -2.8); disque(d, (xE, 0), .9); nom(d, (xE, 0), "F′", 3.0, -2.8)
fx(d, (-2, 0), (-2, 5)); fx(d, (-2, 0), (-2, -5)); nom(d, (-4.6, 2.4), 'a')
sauve(d, 'O5_3_cor_img1')

d = Dessin()
ligne(d, (-38, 0), (20, 0), True)
lentille(d, -12, 17, True, 'L')
plaque(d, 8, [5, -5], 20)
Sp = (-34, 8)
ligne(d, (-34, -.4), (-34, 12), True)
pente = -8 / 22
for t in (5, -5):
    y_l = t - pente * 20
    rayon(d, Sp, (-12, y_l)); rayon(d, (-12, y_l), (8, t))
disque(d, (-34, 0), .8); nom(d, (-34, 0), 'S', -2.6, -2.8)
disque(d, Sp, .8); nom(d, Sp, "S′", -3.0, 1.6)
cote(d, (-38, 0), (-38, 8), 'Z', 'g')
nom(d, (8, 5), 'F_1', 3.4, 1.4); nom(d, (8, -5), 'F_2', 3.4, -1.4)
cote(d, (-34, -23), (-12, -23), 'f', 'b')
sauve(d, 'O5_3_cor_img2')

# ---------------------------------------------------------------- O5.4 : fente source large
d = Dessin()
ligne(d, (2, 0), (58, 0), True)
plaque(d, 0, [9, -9], 20, '(P)'); ecran(d, 54, 20)
for p in ((-40, 7), (-40, -7)):
    rayon_trait(d, p, (0, 0), True)
verre(d, (-41.2, -7), (-41.2, 7), (-38.8, 7), (-38.8, -7))
composant(d, (-40, -7), (-40, 7))
rect_ = [(-41.2, -7), (-41.2, 7), (-38.8, 7), (-38.8, -7), (-41.2, -7)]
for p, q in zip(rect_, rect_[1:]):
    composant(d, p, q)
rayon(d, (-38.8, 0), (0, 9)); rayon(d, (-38.8, 0), (0, -9))
rayon(d, (0, 9), (54, 13), .5); rayon(d, (0, -9), (54, 13), .5)
nom(d, (-40, 7), 'S', 0, 4.0); cote(d, (-46, -7), (-46, 7), 'ΔS', 'g')
arc(d, (0, 0), 12, PI - math.atan(.175), PI + math.atan(.175), pointe=False)
nom(d, (-16, -1.0), 'θ', 0, 0, couleur=kc.ORANGE)
nom(d, (0, 9), 'S_1', 3.4, 2.2); nom(d, (0, -9), 'S_2', 3.4, -2.6)
disque(d, (54, 13), .8); nom(d, (54, 13), 'M', 3.4, 0)
cote(d, (-40, -25), (0, -25), 'd', 'b'); cote(d, (0, -25), (54, -25), 'D', 'b')
sauve(d, 'O5_4_cor_img1')

d = Dessin()
repere_graphe(d, 0, 0, 24, 30, 0, 3.5, 0, 1.05, 'aΔS/λd', 'C',
              xt=((1, '1'), (2, '2'), (3, '3')), yt=((1, '1'),))
graphe(d, lambda t: abs(sinc(math.pi * t)), 0, 0, 24, 30, 0, 3.2)
sauve(d, 'O5_4_cor_img2')

# ---------------------------------------------------------------- O5.5 : profils spectraux
def creneau(d, x0, x1, h=18):
    ligne(d, (x0, 0), (x0, h)); ligne(d, (x0, h), (x1, h)); ligne(d, (x1, h), (x1, 0))


d = Dessin()
fx(d, (0, 0), (66, 0)); fx(d, (0, 0), (0, 30)); nom(d, (66, 0), 'ν', 2.6, -1.0); nom(d, (0, 30), 'I', 0, 2.6)
creneau(d, 24, 44); ligne(d, (34, 0), (34, 18), True); nom(d, (34, 0), 'ν_0', 0, -3.4)
cote(d, (24, 23), (44, 23), 'Δν', 'h')
sauve(d, 'O5_5_enon_img1')

d = Dessin()
fx(d, (0, 0), (74, 0)); fx(d, (0, 0), (0, 30)); nom(d, (74, 0), 'λ', 2.6, -1.0); nom(d, (0, 30), 'I', 0, 2.6)
for x0, s in ((18, 'λ_1'), (48, 'λ_2')):
    creneau(d, x0, x0 + 8); nom(d, (x0 + 4, 0), s, 0, -3.4)
    cote(d, (x0, 21), (x0 + 8, 21), 'δλ', 'h')
cote(d, (22, 8), (52, 8), 'Δλ', 'h')
sauve(d, 'O5_5_enon_img2')

d = Dessin()
repere_graphe(d, 0, 0, 7.4, 20, 0, 12.4, -1.05, 1.05, 'p', "V′",
              xt=(), yt=((1, '1'), (-1, '−1')))
env = lambda t: sinc(math.pi * t / 10)
graphe(d, lambda t: env(t) * math.cos(math.pi * t), 0, 0, 7.4, 20, 0, 12.4)
graphe(d, env, 0, 0, 7.4, 20, 0, 12.4, True)
graphe(d, lambda t: -env(t), 0, 0, 7.4, 20, 0, 12.4, True)
ligne(d, (74, -.8), (74, .8)); nom(d, (74, 0), 'λ_0/δλ', 0, 5.0)
nom(d, (7.4 * 1, -20), 'p = λ_0/Δλ', 2.0, -3.6); ligne(d, (7.4, 0), (7.4, -20), True)
ligne(d, (3.7, -.8), (3.7, .8)); nom(d, (3.7, 0), 'p_1', 2.2, 2.6)
sauve(d, 'O5_5_cor_img1')


# ---------------------------------------------------------------- O5.6 : Michelson
def miroir(d, p, q, dos=1):
    composant(d, p, q, .6)
    n = 14
    for k in range(n + 1):
        x, y = p[0] + (q[0] - p[0]) * k / n, p[1] + (q[1] - p[1]) * k / n
        if abs(p[0] - q[0]) < 1e-9:
            ligne(d, (x, y), (x + 1.8 * dos, y + 1.8))
        else:
            ligne(d, (x, y), (x + 1.8, y + 1.8 * dos))


d = Dessin()
I = (0, 0)
disque(d, (-40, 0), 2.2); nom(d, (-40, 0), 'S', 0, -5.6)
rayon(d, (-37, 0), I, .5); rayon(d, I, (30, 0), .5)
miroir(d, (30, -9), (30, 9), 1); nom(d, (30, -9), 'M_1', 2.0, -3.4); nom(d, (30, 0), 'O_1', -3.0, 3.0)
rayon(d, I, (0, 28), .6); miroir(d, (-9, 28), (9, 28), 1); nom(d, (9, 28), 'M_2', 6.0, 0); nom(d, (0, 28), 'O_2', -4.0, -3.2)
composant(d, (-9, -9), (9, 9)); nom(d, (9, 9), 'Σ', 2.0, 2.0)
composant(d, (-8, -3), (3, 8)); nom(d, (3, 8), 'C', -1.6, 2.6)
nom(d, I, 'I', 3.0, -3.0)
rayon_trait(d, I, (0, -40))
lentille(d, 0, 0, True) if False else None
composant_fleche(d, (0, -20), (10, -20)); composant_fleche(d, (0, -20), (-10, -20)); nom(d, (10, -20), "L′", 4.0, 0)
composant(d, (-18, -40), (22, -40)); nom(d, (-18, -40), '(E)', -5.0, -.8)
disque(d, (13, -40), .8); nom(d, (13, -40), 'M', 0, -3.6); nom(d, (0, -40), 'O', 0, -3.6)
cote(d, (0, -46), (13, -46), 'x', 'b')
sauve(d, 'O5_6_enon_img1')

d = Dessin()
for m, x in zip((1, 2, 3), (8.2, 11.5, 14.1)):
    orbite(d, (0, 0), x * 2)                # anneaux d'interférence
disque(d, (0, 0), 1.0); nom(d, (0, 0), 'O', -2.8, -2.8)
for x, ang, s in ((8.2, 90, '`8,2 mm`'), (11.5, 30, '`11,5 mm`'), (14.1, -40, '`14,1 mm`')):
    p = (2 * x * math.cos(math.radians(ang)), 2 * x * math.sin(math.radians(ang)))
    fx(d, (0, 0), p)
    if ang < 90:
        q = (36 * math.cos(math.radians(ang)), 36 * math.sin(math.radians(ang)))
        ligne(d, p, q, True); nom(d, q, s, 6.0, 0)
    else:
        nom(d, p, s, 0, 2.8)
sauve(d, 'O5_6_cor_img1')

# ---------------------------------------------------------------- O5.7 : miroirs quasi orthogonaux
d = Dessin()
A, S = (0, 0), (20, 0)
ligne(d, (-30, 0), (71, 0), True)
for s, n_ in ((1, 'M_1'), (-1, 'M_2')):
    q = (16 * math.cos(math.radians(44)), s * 16 * math.sin(math.radians(44)))
    composant(d, A, q, .6)
    for k in range(1, 9):
        x, y = q[0] * k / 8, q[1] * k / 8
        ligne(d, (x, y), (x - 2.2, y))
    nom(d, q, n_, 3.6, s * 1.0 - .8)
S1, S2 = (-20, -4), (-20, 4)
for P in (S1, S2):
    m = -P[1] / 20
    rayon_trait(d, P, A, True)
    rayon(d, A, (70, 70 * m), .6)
ecran(d, 70, 22, '')
for p, s, dx, dy in ((A, 'A', -1.0, -4.0), (S, 'S', 0, 2.0), (S1, 'S_1', -3.4, -2.6), (S2, 'S_2', -3.4, 1.0), ((70, 0), 'O', -3.0, -3.0)):
    disque(d, p, .8); nom(d, p, s, dx, dy)
cote(d, (74, -14), (74, 14), 'l', 'd')
cote(d, (-20, -24), (0, -24), 'd', 'b'); cote(d, (0, -24), (70, -24), 'D', 'b')
sauve(d, 'O5_7_cor_img1')

d = Dessin()
S1, S2 = (-48, -5), (-48, 5)
xC, xE, f = 0.0, 40.0, 10.0
v = 48 * f / (48 - f)
ligne(d, (-54, 0), (xE + 4, 0), True)
lentille(d, xC, 20, True)
ecran(d, xE, 24, '(E)')
I1, I2 = (v, 5 * v / 48), (v, -5 * v / 48)
A = (-30, 0)
for P, Pi in ((S1, I1), (S2, I2)):
    h = P[1] + (A[1] - P[1]) / (A[0] - P[0]) * (xC - P[0])
    y = h + (Pi[1] - h) / (Pi[0] - xC) * (xE - xC)
    rayon_trait(d, P, A, True); rayon_trait(d, A, (xC, h)); rayon(d, (xC, h), Pi, .5); rayon(d, Pi, (xE, y), .6)
for p, s, dx, dy in ((S1, 'S_1', -3.4, -2.6), (S2, 'S_2', -3.4, 1.0), (I1, "S′_1", -1.0, 3.0), (I2, "S′_2", -1.0, -4.2), (A, 'A', 0, -3.6), ((xC, 0), 'C', -3.0, -3.0), ((xE, 0), 'O', 3.0, -2.8)):
    disque(d, p, .9); nom(d, p, s, dx, dy)
cote(d, (xC, -27), (xE, -27), 'X', 'b')
sauve(d, 'O5_7_cor_img2')

planche(F, os.path.join(os.environ.get('TEMP', ICI), 'planche_O5.png'))
print('figures écrites')
