"""Schémas des exercices MS1.1 à MS1.4, MS2.1 à MS2.3 et MS3.1 à MS3.3."""
import io, os

ICI = os.path.dirname(os.path.abspath(__file__))
_source = io.open(os.path.join(ICI, '..', 'm9', 'figures_M9.py'), encoding='utf-8').read()
exec(_source.split('# M9.1 : ascenseur')[0])
F1, F2, F3 = (os.path.join(ICI, '..', ch, 'figures') for ch in ('ms1', 'ms2', 'ms3'))
atan, radians, atan2, acos = math.atan, math.radians, math.atan2, math.acos


def angle(d, o, r, a0, a1, s, ecart=2.4):
    """Angle fléché, de a0 à a1 (radians), avec son nom."""
    arc(d, o, r, a0, a1)
    m = (a0 + a1) / 2
    nom(d, add(o, u(m), r + ecart), s)


def fleche_nommee(d, p, q, s, dx=0.0, dy=0.0):
    fx(d, p, q)
    nom(d, q, s, dx, dy)


# ------------------------------------------------------------- MS1.1
RC, b = 30.0, 9.0
a = RC - b
th, ps, rh = radians(45), radians(125), radians(130)
O = (0.0, 0.0)


def vers(ang, l):
    """Angle compté à partir de la verticale descendante, sens trigonométrique."""
    return (l * sin(ang), -l * cos(ang))


d = Dessin()
cercle(d, O, RC)
A = vers(th, a)
P = vers(th, RC)
cercle(d, A, b)
ligne(d, O, P)
B = vers(ps, RC)
ligne(d, O, B)
E = add(A, vers(rh, b))
ligne(d, A, E)
ligne(d, O, (0, -RC - 8), True)
fx(d, (0, -RC - 4), (0, -RC - 10))
nom(d, (0, -RC - 10), 'x', 3.0, 1.0)
ligne(d, A, (A[0], A[1] - b - 5), True)
angle(d, O, 8, -PI / 2, -PI / 2 + th, 'θ', 2.6)
angle(d, O, 14, -PI / 2, -PI / 2 + ps, '', 2.8)
nom(d, add(O, u(radians(8)), 16.6), 'ψ')
angle(d, A, 4.6, -PI / 2, -PI / 2 + rh, 'ρ', 2.4)
for p, s, dx, dy in ((O, 'O', -3.0, 1.0), (A, 'A', -2.8, 1.4), (P, 'P', 2.6, -2.0)):
    disque(d, p, .7); nom(d, p, s, dx, dy)
nom(d, vers(radians(-130), RC), 'C', -3.0, 1.4)
nom(d, add(A, vers(radians(-60), b)), 'D', -3.0, -1.4)
d.save('MS1_1_enon_img1', F1)

# ------------------------------------------------------------- MS1.2 : coupe contenant la tige
L, r = 30.0, 11.0


def plateau_coupe(d):
    ligne(d, (-L - 10, 0), (L + 10, 0))
    x = -L - 10
    while x <= L + 8:
        ligne(d, (x, 0), (x + 2, 2.2))
        x += 3.2
    nom(d, (L + 10, 0), 'P', 3.0, 1.0)
    barre(d, (-L, -r), (L, -r))
    nom(d, (-L * .5, -r), 'T', 0, -3.4)
    for s, n in ((1, '1'), (-1, '2')):
        d.brut('<path d="M %.3f %.3f L %.3f %.3f" stroke="#000" stroke-width="1.6" fill="none"/>'
               % (s * L, -0.0, s * L, 2 * r), pt(s * L, 0), pt(s * L, -2 * r))
        nom(d, (s * L, -2 * r), 'D_' + n, 0, -3.2)
        disque(d, (s * L, 0), .8)
        nom(d, (s * L, 0), 'I_' + n, s * 3.0, 4.6)
    disque(d, (0, -r), .9)
    nom(d, (0, -r), 'O′', -3.4, -2.6)
    ligne(d, (0, -2 * r - 6), (0, 16), True)
    fx(d, (0, 16), (0, 20))
    nom(d, (0, 20), 'z', 2.6, -.6)


d = Dessin()
plateau_coupe(d)
fx(d, (L * .55, -r), (L * .55 + 9, -r)); nom_vecteur(d, (L * .55 + 9, -r), 'u', dy=-3.2)
cote(d, (0, -2 * r - 10), (L, -2 * r - 10), 'ℓ', 'b')
cote(d, (-L - 7, -r), (-L - 7, 0), 'r', 'g')
d.save('MS1_2_enon_img1', F1)

d = Dessin()
plateau_coupe(d)
for s, n in ((1, '1'), (-1, '2')):
    ligne(d, (0, -r), (s * L, 0), True)
    q = (s * L * .62, -r + r * .62)
    vect(d, (0, -r), q)
    nom_vecteur(d, (s * L * .34, -r + r * .34), 'ω_' + n, dx=-s * 1.4, dy=3.6)
d.save('MS1_2_cor_img1', F1)

# ------------------------------------------------------------- MS1.3
a3, t3 = 26.0, radians(42)
A = (a3 * cos(t3), a3 * sin(t3))
B = (2 * a3 * cos(t3), 0)
d = Dessin()
axes(d, -6, B[0] + 10, -5, a3 + 4)
barre(d, (0, 0), A); barre(d, A, B)
for p, s, dx, dy in ((A, 'A', 0, 2.8), (B, 'B', 1.6, 2.8)):
    disque(d, p, .9); nom(d, p, s, dx, dy)
disque(d, (0, 0), .9)
angle(d, (0, 0), 8.0, 0, t3, 'θ', 2.4)
nom(d, (A[0] / 2, A[1] / 2), 'a', -2.4, 1.6)
nom(d, ((A[0] + B[0]) / 2, A[1] / 2), 'a', 2.4, 1.6)
d.save('MS1_3_enon_img1', F1)

# ------------------------------------------------------------- MS1.4
al, l, R = radians(27), 30.0, 9.0
O = (0.0, 0.0)
A = (-l * sin(al), -l * cos(al))
B = (l * sin(al), -l * cos(al))
P = (0.0, -2 * l * cos(al))
C = (0.0, P[1] + R / sin(al))
I = (-R * cos(al), C[1] - R * sin(al))
J = (R * cos(al), C[1] - R * sin(al))
d = Dessin()
hachures(d, -12, 12, 0, 1)
fx(d, (12, 0), (20, 0)); nom(d, (20, 0), 'x', 2.4, 0)
for p, q in ((O, A), (O, B), (A, P), (B, P)):
    barre(d, p, q)
cercle(d, C, R)
ligne(d, O, (0, P[1] - 5), True)
fx(d, (0, P[1] - 4), (0, P[1] - 9)); nom(d, (0, P[1] - 9), 'z', 2.8, .8)
angle(d, O, 10, -PI / 2, -PI / 2 + al, 'α', 2.6)
for p, s, dx, dy in ((O, 'O', -2.6, 3.4), (A, 'A', -3.0, 0), (B, 'B', 3.0, 0), (P, 'P', -3.0, -.6),
                     (C, 'C', -2.8, .4), (I, 'I', -3.0, -1.0), (J, 'J', 3.0, -1.0)):
    disque(d, p, .7); nom(d, p, s, dx, dy)
d.save('MS1_4_enon_img1', F1)

# ------------------------------------------------------------- MS2.1
R = 10.0
G = (0.0, 0.0)
d = Dessin()
hachures(d, -16, 16, 34, 1)
cercle(d, G, R)
ligne(d, (R + .5, 0), (R + .5, 34))
ressort(d, (-R - .5, 34), (-R - .5, 14), 9, 2.2)
ligne(d, (-R - .5, 14), (-R - .5, 0))
arc_pts(d, G, R + .5, PI, 2 * PI)
disque(d, G, .8); nom(d, G, 'G', 3.0, 1.0)
nom(d, (-R, 24), 'k', -4.6, 0)
fx(d, (R + 7, 2), (R + 7, -9)); nom(d, (R + 7, -9), 'x', 2.6, .8)
d.save('MS2_1_enon_img1', F2)

# ------------------------------------------------------------- MS2.2
R, t = 14.0, radians(38)
I = (0.0, 0.0)
C = (R * sin(t), R * cos(t))
d = Dessin()
ligne(d, (-30, 0), I); ligne(d, I, (0, -18))
x = -30.0
while x <= -2:
    ligne(d, (x, 0), (x + 1.8, -2.0))
    x += 3.0
cercle(d, C, R)
ligne(d, I, (0, R + 10), True)
ligne(d, I, C, True)
angle(d, I, 8.5, PI / 2, PI / 2 - t, 'θ', 2.6)
er = (sin(t), cos(t))
et = (cos(t), -sin(t))
vect(d, I, add(I, er, 7.0)); nom_vecteur(d, add(I, er, 7.0), 'N', dx=2.6, dy=-1.2)
vect(d, I, add(I, et, -7.0)); nom_vecteur(d, add(I, et, -7.0), 'T', dx=-2.6, dy=1.0)
disque(d, I, .8); nom(d, I, 'I', 2.0, -3.4)
disque(d, C, .8); nom(d, C, 'C', 3.0, .6)
d.save('MS2_2_enon_img1', F2)

# T et mu N en fonction de theta
ex, ey = 1.0, 18.0            # mm par degré, mm par unité de force
d = Dessin()
fx(d, (0, 0), (70, 0)); fx(d, (0, 0), (0, 41))
nom(d, (70, 0), 'θ', 3.0, 0)
for deg in (20, 40, 60):
    ligne(d, (deg * ex, 0), (deg * ex, -1.0))
    nom(d, (deg * ex, 0), '%d°' % deg, 0, -4.0)
for f in (1, 2):
    ligne(d, (0, f * ey), (-1.0, f * ey))
    nom(d, (0, f * ey), str(f), -3.0, 0)
courbe(d, lambda s: (s * ex, sin(radians(s)) * ey), 0, 65, couleur=0)
tn = math.degrees(acos(4 / 7))
courbe(d, lambda s: (s * ex, 2 / 3 * (7 * cos(radians(s)) - 4) * ey), 0, tn, couleur=1)
tg = math.degrees(atan(14 / 3) - math.asin(8 / sqrt(205)))
ligne(d, (tg * ex, 0), (tg * ex, sin(radians(tg)) * ey), True)
disque(d, (tg * ex, sin(radians(tg)) * ey), .8)
nom(d, (tg * ex, 0), '43,9°', -6.0, 3.0)
nom(d, (65, sin(radians(65)) * ey), 'T', 3.0, 0)
nom(d, (16, 2 / 3 * (7 * cos(radians(16)) - 4) * ey), 'μN', 4.0, 2.4)
d.save('MS2_2_cor_img1', F2)

# ------------------------------------------------------------- MS2.3
al, R = radians(24), 11.0
e, n = u(al), (-sin(al), cos(al))
O = (0.0, 0.0)
I = add(O, e, 32)
C = add(I, n, R)
d = Dessin()
ligne(d, O, add(O, e, 58))
ligne(d, O, (40, 0))
fx(d, add(O, e, 56), add(O, e, 66)); nom(d, add(O, e, 66), 'x', 1.6, -2.4)
fx(d, O, add(O, n, 24)); nom(d, add(O, n, 24), 'y', -2.6, 0)
angle(d, O, 13, 0, al, 'α', 3.0)
cercle(d, C, R)
ligne(d, C, I, True)
a_i = atan2(-n[1], -n[0])
rayon_t = add(C, u(a_i + radians(-70)), R)
ligne(d, C, rayon_t)
angle(d, C, 5.0, a_i, a_i - radians(70), 'θ', 2.6)
for p, s, dx, dy in ((O, 'O', -2.8, -1.4), (C, 'C', .6, 3.2), (I, 'I', 1.8, -3.4)):
    disque(d, p, .8); nom(d, p, s, dx, dy)
p0 = add(add(O, e, 46), n, -4.5)
vect(d, p0, add(p0, e, 10), kc.PRUNE); nom_vecteur(d, add(p0, e, 10), 'v_0', dx=1.0, dy=-3.6)
pesanteur(d, -12, 20)
d.save('MS2_3_enon_img1', F2)

# ------------------------------------------------------------- MS3.1
l, t = 34.0, radians(45)
B, C, A = (-l * cos(t), 0), (l * cos(t), 0), (0, l * sin(t))
C1 = (C[0] / 2, A[1] / 2)
d = Dessin()
fx(d, (B[0] - 8, 0), (C[0] + 12, 0)); nom(d, (C[0] + 12, 0), 'x', 2.4, 0)
fx(d, (0, 0), (0, A[1] + 12)); nom(d, (0, A[1] + 12), 'y', 2.6, -.6)
barre(d, B, A); barre(d, A, C)
ligne(d, (0, 0), C1, True)
angle(d, (0, 0), 8.0, 0, t, 'θ', 2.6)
for p, s, dx, dy in ((A, 'A', 3.0, 1.0), (B, 'B', 0, -3.6), (C, 'C', 0, -3.6), (C1, 'C_1', 4.0, 1.0), ((0, 0), 'O', 0, -3.6)):
    disque(d, p, .8); nom(d, p, s, dx, dy)
cote(d, (-5, 0), (-5, A[1]), 'h', 'g')
d.save('MS3_1_enon_img1', F3)

# ------------------------------------------------------------- MS3.2
R, t = 14.0, radians(55)
K = (26.0, R)
I = (26.0, 0.0)
A = (K[0] + R * sin(t), K[1] - R * cos(t))
d = Dessin()
fx(d, (0, 0), (52, 0)); nom(d, (52, 0), 'x', 2.4, 0)
fx(d, (0, 0), (0, 36)); nom(d, (0, 36), 'y', 2.6, -.6)
cercle(d, K, R)
ligne(d, (0, R), K, True)
ligne(d, K, I); ligne(d, K, A)
angle(d, K, 6.5, -PI / 2, -PI / 2 + t, 'θ', 2.6)
disque(d, A, 1.4)
for p, s, dx, dy in ((K, 'K', 1.0, 3.2), (A, 'A', 3.4, 0), (I, 'I', 0, -3.6)):
    disque(d, p, .8); nom(d, p, s, dx, dy)
nom(d, (0, R), 'R', -3.0, 0)
nom(d, (0, 0), 'O', -2.6, -2.6)
d.save('MS3_2_enon_img1', F3)

# ------------------------------------------------------------- MS3.3
R, r, rv, t = 50.0, 9.0, 19.0, radians(30)
O = (0.0, 0.0)
C = vers(t, R - r)
I = vers(t, R)
d = Dessin()
arc_pts(d, O, R, -PI / 2 - radians(48), -PI / 2 + radians(52))
fx(d, O, (0, -R - 9)); nom(d, (0, -R - 9), 'x', 2.8, .8)
fx(d, O, (30, 0)); nom(d, (30, 0), 'y', 2.4, 0)
ligne(d, O, I, True)
cercle(d, C, rv); cercle(d, C, r)
angle(d, O, 12, -PI / 2, -PI / 2 + t, 'θ', 2.8)
rayon_phi = add(C, u(radians(-35)), r)
ligne(d, C, (C[0] + r, C[1]), True); ligne(d, C, rayon_phi)
angle(d, C, 3.6, 0, radians(-35), '', 5.0)
nom(d, (C[0] + r + 4.0, C[1] - 4.0), 'Φ')
for p, s, dx, dy in ((O, 'O', -2.8, 1.0), (C, 'C', -1.6, -3.4)):
    disque(d, p, .8); nom(d, p, s, dx, dy)
cote(d, (-5, 0), (-5, -R), 'R', 'g')
ligne(d, C, add(C, u(radians(150)), r))
nom(d, add(C, u(radians(150)), r + 3.0), 'r', 0, .6)
d.save('MS3_3_enon_img1', F3)

for ch, F in (('MS1', F1), ('MS2', F2), ('MS3', F3)):
    planche(F, os.path.join(os.environ.get('TEMP', ICI), 'planche_%s.png' % ch))
print('figures écrites')
