"""Schémas des exercices O1.1 à O1.5."""
import io, os

ICI = os.path.dirname(os.path.abspath(__file__))
# Les outils de tracé sont ceux des schémas du chapitre M9.
_source = io.open(os.path.join(ICI, '..', '..', 'mecanique', 'm9', 'figures_M9.py'), encoding='utf-8').read()
exec(_source.split('# M9.1 : ascenseur')[0])
F = os.path.join(ICI, 'figures')
rad = math.radians


def rayon(d, p, q, t=.55):
    """Portion de rayon de p à q, avec la flèche de son sens de parcours."""
    m = (p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1]))
    fx(d, p, m)
    ligne(d, m, q)


def coupe(p, a, q, b):
    """Intersection de la droite (p, direction a en radians) avec le segment [q, b]."""
    ux, uy = u(a)
    vx, vy = b[0] - q[0], b[1] - q[1]
    det = vx * uy - ux * vy
    t = (vx * (q[1] - p[1]) - (q[0] - p[0]) * vy) / -det if det else 0
    t = ((q[0] - p[0]) * (-vy) + (q[1] - p[1]) * vx) / (ux * (-vy) + uy * vx)
    return (p[0] + t * ux, p[1] + t * uy)


def angle_(d, o, r, a0, a1, lettre, ecart=1.9):
    a0, a1 = min(a0, a1), max(a0, a1)
    arc(d, o, r, rad(a0), rad(a1), lettre, ecart)


def normale(d, p, a, l0=7.0, l1=7.0):
    ligne(d, add(p, u(rad(a)), -l0), add(p, u(rad(a)), l1), True)


def polygone(d, *pts):
    for p, q in zip(pts, pts[1:] + pts[:1]):
        ligne(d, p, q)


# ------------------------------------------------------------- O1.1 : prisme à 60°, réflexion totale
d = Dessin()
A, B, C = (0, 36), (0, 0), (36 * math.tan(rad(60)), 0)
polygone(d, A, B, C)
n = 1.6
r = 15.0
i = math.degrees(math.asin(n * sin(rad(r))))
I = (0, 14)
S = add(I, u(rad(i)), -20)
J = coupe(I, rad(r), A, C)
K = coupe(J, rad(-75), B, C)
R = add(K, u(rad(i - 90)), 17)
rayon(d, S, I); rayon(d, I, J); rayon(d, J, K, .3); rayon(d, K, R)
normale(d, I, 0, 11, 11); normale(d, J, 60, 9, 9); normale(d, K, 90, 11, 11)
angle_(d, I, 7.5, 180, 180 + i, 'i', 2.0)
angle_(d, I, 8.5, 0, r, 'r', 1.9)
angle_(d, J, 6.0, 195, 240, 'α', 2.0)
angle_(d, J, 6.0, 240, 285, 'α', 2.0)
angle_(d, K, 7.5, 90, 105, "r'", 2.4)
angle_(d, K, 7.5, 270, 270 + i, "i'", 2.4)
nom(d, A, 'A', -2.2, .6); nom(d, B, 'B', -2.2, -1.6); nom(d, C, 'C', 2.6, -1.0)
nom(d, S, 'S', -2.0, -.8); nom(d, I, 'I', -2.0, 2.2); nom(d, J, 'J', -.6, 3.0); nom(d, K, 'K', -2.4, -2.4); nom(d, R, 'R', 2.2, -.8)
d.save('O1_1_cor_img1', F)


# ------------------------------------------------------------- O1.2 et O1.3 : prisme quelconque
def prisme(nom_fig, avec_D):
    d = Dessin()
    H, Ap, n = 40.0, 60.0, 1.5
    A = (0, H)
    B, C = (-H * math.tan(rad(Ap / 2)), 0), (H * math.tan(rad(Ap / 2)), 0)
    polygone(d, A, B, C)
    i = 48.0
    r = math.degrees(math.asin(sin(rad(i)) / n))
    r2 = Ap - r
    i2 = math.degrees(math.asin(n * sin(rad(r2))))
    I = (B[0] * .45, H * .55)
    di, dj = i - 30, r - 30
    J = coupe(I, rad(dj), A, C)
    S = add(I, u(rad(di)), -19)
    R = add(J, u(rad(30 - i2)), 19)
    rayon(d, S, I); rayon(d, I, J); rayon(d, J, R)
    normale(d, I, -30, 11, 13); normale(d, J, 30, 13, 11)
    angle_(d, I, 7.0, 150, 180 + di, 'i', 2.0)
    angle_(d, I, 6.0, -30, dj, 'r', 1.7)
    angle_(d, J, 6.0, 180 + dj, 210, "r'", 2.2)
    angle_(d, J, 7.0, 30 - i2, 30, "i'", 2.3)
    angle_(d, A, 6.0, 240, 300, 'A', 2.6)
    nom(d, I, 'I', -.4, 3.2); nom(d, J, "I'", -3.2, 1.8); nom(d, S, 'S', -2.0, -.8); nom(d, R, 'R', 2.0, -.8)
    if avec_D:
        P = coupe(I, rad(di), J, add(J, u(rad(30 - i2)), 1))
        ligne(d, I, add(P, u(rad(di)), 24), True)
        ligne(d, P, J, True)
        angle_(d, P, 21.0, 30 - i2, di, 'D', 2.4)
    d.save(nom_fig, F)


prisme('O1_2_cor_img1', True)
prisme('O1_3_enon_img1', True)

# ------------------------------------------------------------- O1.4 : prisme rectangle isocèle
a = 38.0
B, C, A = (0, 0), (a * sqrt(2), 0), (a / sqrt(2), a / sqrt(2))
haut = a / sqrt(2)


def base(d, miroir=False):
    polygone(d, B, C, A)
    nom(d, A, 'A', 0, 2.4); nom(d, B, 'B', -2.4, -.8); nom(d, C, 'C', 2.6, -.8)
    if miroir:
        hachures(d, B[0], C[0], -.7)


def cas(d, h, miroir=False):
    I = (h, h)
    S = (I[0] - 16, h)
    rayon(d, S, I)
    normale(d, I, -45, 9, 8)
    J = coupe(I, rad(-15), B, C)
    if not (B[0] <= J[0] <= C[0]):
        J = coupe(I, rad(-15), A, C)
    return I, S, J


d = Dessin(); base(d)
h = 17.0
I, S, _ = cas(d, h)
angle_(d, I, 6.5, 135, 180, 'i_1', 2.6)
nom(d, I, 'I', 1.6, 2.6)
d.save('O1_4_enon_img1', F)

# premier cas : J sur BC
d = Dessin(); base(d)
I, S, J = cas(d, 6.5)
K = coupe(J, rad(15), A, C)
T = add(K, u(0), 13)
rayon(d, I, J); rayon(d, J, K); rayon(d, K, T)
normale(d, J, 90, 0, 11); normale(d, K, 45, 6, 9)
angle_(d, K, 6.0, 0, 45, 'i_3', 2.6)
angle_(d, I, 6.0, 135, 180, 'i_1', 2.6)
angle_(d, I, 7.0, -45, -15, 'r_1', 2.8)
angle_(d, J, 6.0, 90, 165, 'r_2', 2.8)
nom(d, I, 'I', 1.0, 2.8); nom(d, J, 'J', 0, -3.0); nom(d, K, 'K', .2, 3.0)
d.save('O1_4_cor_img1', F)

# second cas : J sur AC
d = Dessin(); base(d)
I, S, J = cas(d, 18.0)
K = coupe(J, rad(-75), B, C)
sortie = -90 + math.degrees(math.asin(sqrt(2) * sin(rad(15))))
T = add(K, u(rad(sortie)), 13)
rayon(d, I, J); rayon(d, J, K); rayon(d, K, T)
normale(d, J, 45, 10, 8); normale(d, K, -90, 11, 6)
angle_(d, K, 8.0, -90, sortie, 'i_3', 2.8)
angle_(d, I, 6.0, 135, 180, 'i_1', 2.6)
angle_(d, I, 9.0, -45, -15, 'r_1', 2.6)
angle_(d, J, 6.5, 165, 225, 'r_2', 2.8)
nom(d, I, 'I', 1.0, 2.8); nom(d, J, 'J', 3.0, -.4); nom(d, K, 'K', -2.6, 2.0)
d.save('O1_4_cor_img2', F)

# second cas avec miroir
d = Dessin(); base(d, True)
I, S, J = cas(d, 18.0)
K = coupe(J, rad(-75), B, C)
L = coupe(K, rad(75), A, C)
T = add(L, (0, 1), 17)
rayon(d, I, J); rayon(d, J, K); rayon(d, K, L, .7); rayon(d, L, T)
normale(d, L, 45, 4, 9)
nom(d, I, 'I', 1.0, 2.8); nom(d, J, 'J', -.4, 3.0); nom(d, K, 'K', -3.0, 1.4); nom(d, L, 'L', 3.0, .6)
d.save('O1_4_cor_img3', F)

# ------------------------------------------------------------- O1.5 : arc-en-ciel
d = Dessin()
Ro, n = 22.0, 1.333
O = (0, 0)
i = 52.0
r = math.degrees(math.asin(sin(rad(i)) / n))
cercle(d, O, Ro)
A = add(O, u(rad(180 - i)), Ro)
d1 = -(i - r)
B = add(A, u(rad(d1)), 2 * Ro * cos(rad(r)))
d2 = d1 - (180 - 2 * r)
C = add(B, u(rad(d2)), 2 * Ro * cos(rad(r)))
d3 = d2 - (i - r)
x_ = (A[0] - 24, A[1])
y_ = add(C, u(rad(d3)), 22)
rayon(d, x_, A); rayon(d, A, B); rayon(d, B, C); rayon(d, C, y_)
ligne(d, (-Ro - 22, 0), (Ro + 12, 0), True)
fx(d, (Ro + 8, 0), (Ro + 16, 0))
normale(d, A, 180 - i, 0, 13)
ligne(d, O, A, True); ligne(d, O, B, True)
angle_(d, A, 8.0, 180 - i, 180, 'i', 2.0)
angle_(d, A, 8.0, -i, d1, 'r', 2.0)
ligne(d, C, (C[0] - 22, C[1]), True)
angle_(d, C, 12.0, 180, d3 + 360, 'α', 2.6)
disque(d, O, .7)
nom(d, O, 'O', .4, -3.0); nom(d, A, 'A', 1.2, 3.0); nom(d, B, 'B', 2.6, .4); nom(d, C, 'C', .8, -3.2)
nom(d, x_, "x'", -1.0, 2.4); nom(d, y_, 'y', -2.2, -1.0); nom(d, (-Ro - 22, 0), "X'", -2.4, 0); nom(d, (Ro + 16, 0), 'X', 2.4, 0)
d.save('O1_5_enon_img1', F)

# courbe alpha(i)
d = Dessin()
n = 1.333


def alpha(i):
    return 4 * math.degrees(math.asin(sin(rad(i)) / n)) - 2 * i


g = d.graphe(0, 0, .85, .9)
d.axes(g, 98, 0, 49, 'i (°)', 'α (°)')
d.courbe(g, alpha, 0, 90)
im = math.degrees(math.acos(sqrt((n * n - 1) / 3)))
am = alpha(im)
d.rappel(g, (0, am), (im, am)); d.rappel(g, (im, 0), (im, am))
d.repere(g, y=am, nom='42,1')
d.repere(g, y=20, nom='20')
d.repere(g, x=im, nom='59,4')
d.repere(g, x=30, nom='30')
d.repere(g, x=90, nom='90')
d.save('O1_5_cor_img1', F)

planche(F, os.path.join(os.environ.get('TEMP', ICI), 'planche_O1.png'))
print('figures écrites')
