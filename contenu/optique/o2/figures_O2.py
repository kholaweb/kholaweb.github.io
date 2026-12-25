"""Schémas des exercices O2.1 à O2.5."""
import io, os

ICI = os.path.dirname(os.path.abspath(__file__))
# Les outils de tracé sont ceux des schémas du chapitre M9.
_source = io.open(os.path.join(ICI, '..', '..', 'mecanique', 'm9', 'figures_M9.py'), encoding='utf-8').read()
exec(_source.split('# M9.1 : ascenseur')[0])
F = os.path.join(ICI, 'figures')
asin, atan, tan, radians = math.asin, math.atan, math.tan, math.radians



# ------------------------------------------------------------- O2.1 : miroirs à 90°
L = 33.0
A = (26.0, 10.0)
A1, A2, Ap = (10.0, 26.0), (-10.0, -26.0), (-26.0, -10.0)


def miroirs(d, prolonge=False, x1=44.0):
    for s in (1, -1):
        barre(d, (0, 0), (L, s * L))
        t = 4.0
        while t <= L:
            ligne(d, (t, s * t), (t - 2.4, s * t))
            t += 3.4
        if prolonge:
            ligne(d, (0, 0), (-21.0, -s * 21.0), True)
    ligne(d, (-30.0 if prolonge else -12.0, 0), (x1, 0), True)
    fx(d, (x1 - 3, 0), (x1 + 3, 0))
    nom(d, (x1 + 3, 0), 'x', 1.8, 0)
    nom(d, (-30.0 if prolonge else -12.0, 0), 'x′', -2.0, 0)
    nom(d, (L, L), 'M_1', 3.6, .6); nom(d, (L, -L), 'M_2', 3.6, -.6)
    disque(d, (0, 0), .7)
    nom(d, (0, 0), 'O', -2.6, -3.0)


d = Dessin()
miroirs(d)
disque(d, A, .8); nom(d, A, 'A', 2.4, 1.8)
d.save('O2_1_enon_img1', F)

d = Dessin()
miroirs(d, prolonge=True)
r = sqrt(A[0] ** 2 + A[1] ** 2)
arc_pts_n = 180
for k in range(arc_pts_n):
    if k % 3 != 2:
        a0, a1 = 2 * PI * k / arc_pts_n, 2 * PI * (k + .5) / arc_pts_n
        ligne(d, (r * cos(a0), r * sin(a0)), (r * cos(a1), r * sin(a1)))
for p, q in ((A, A1), (A, A2), (A1, Ap), (A2, Ap)):
    ligne(d, p, q, True)
for p, v, s, dx, dy in ((A, (0, 8), 'A', 2.8, -.6), (A1, (8, 0), 'A_1', -1.6, 3.0),
                        (A2, (-8, 0), 'A_2', 3.0, -2.2), (Ap, (0, -8), 'A′', -3.4, 1.0)):
    disque(d, p, .8); nom(d, p, s, dx, dy)
    vect(d, p, add(p, v))
nom(d, add(A, (0, 8)), 'B', 2.6, .8); nom(d, add(A1, (8, 0)), 'B_1', 2.0, 2.4)
nom(d, add(A2, (-8, 0)), 'B_2', -2.6, -1.8); nom(d, add(Ap, (0, -8)), 'B′', -2.8, -.4)
d.save('O2_1_cor_img1', F)

d = Dessin()
miroirs(d, prolonge=True)
I, J, K = (38 / 3, 38 / 3), (19.0, -19.0), (37.0, -22.6)
rayon(d, A, I, .5); rayon(d, I, J, .45); rayon(d, J, K, .7)
rayon_trait(d, I, A1, True); rayon_trait(d, J, Ap, True)
for p, s, dx, dy in ((A, 'A', 2.6, 1.6), (A1, 'A_1', -3.4, 1.0), (Ap, 'A′', -3.0, 1.6), (I, 'I', -3.2, 1.8), (J, 'J', -2.2, -2.8)):
    disque(d, p, .8); nom(d, p, s, dx, dy)
d.save('O2_1_cor_img2', F)

d = Dessin()
for s in (1, -1):
    barre(d, (0, 0), (L, s * L))
    t = 4.0
    while t <= L:
        ligne(d, (t, s * t), (t - 2.4, s * t)); t += 3.4
nom(d, (L, L), 'M_1', 3.6, .6); nom(d, (L, -L), 'M_2', 3.6, -.6)
disque(d, (0, 0), .7); nom(d, (0, 0), 'O', -2.6, 0)
P = (27.0, 6.0)
for s in (1, -1):
    ligne(d, add(P, (-9, -9 * s)), add(P, (9, 9 * s)), True)
ligne(d, P, (0, 0), True)
disque(d, P, .9); nom(d, P, 'A', 0, 3.4)
nom(d, add(P, (12.5, 0)), '0', 0, 0)
nom(d, add(P, (-9.5, .6)), '2', 0, 0)
nom(d, add(P, (0, 11.5)), '1 (M_1)', 0, 0)
nom(d, add(P, (0, -11.5)), '1 (M_2)', 0, 0)
d.save('O2_1_cor_img3', F)


# ------------------------------------------------------------- O2.2 : lame à faces parallèles
def lame(d, xa, e, haut, bas=-4.0):
    verre(d, (xa, bas), (xa + e, bas), (xa + e, haut), (xa, haut))
    for x in (xa, xa + e):
        composant(d, (x, bas), (x, haut))
    composant(d, (xa, haut), (xa + e, haut))


def trajet(i, xa, e, xfin):
    r = asin(sin(i) / 1.5)
    a = (xa, xa * tan(i))
    b = (xa + e, a[1] + e * tan(r))
    c = (xfin, b[1] + (xfin - xa - e) * tan(i))
    return a, b, c, r


d = Dessin()
XA, E = 46.0, 20.0
i = radians(24)
a, b, c, r = trajet(i, XA, E, 90.0)
lame(d, XA, E, 38.0)
fx(d, (-4, 0), (98, 0)); nom(d, (98, 0), 'x', 2.0, 0)
fx(d, (0, -4), (0, 40)); nom(d, (0, 40), 'y', 0, 2.6)
rayon(d, (0, 0), a); rayon(d, a, b, .6); rayon(d, b, c)
ligne(d, a, (XA + 16, a[1]), True); ligne(d, (XA - 9, a[1]), a, True)
ligne(d, b, (b[0] + 15, b[1]), True)
arc(d, (0, 0), 14, 0, i, 'i', 2.4)
arc(d, a, 12, 0, r, 'r', 2.2)
arc(d, b, 9, 0, i, 'i', 2.2)
for p, s, dx, dy in ((a, 'A', -2.0, 2.8), (b, 'B', 2.0, -2.8), (c, 'C', 2.6, 1.0), ((XA, 0), 'A′', -2.6, 2.6), ((0, 0), 'O', -2.6, -2.6)):
    disque(d, p, .7); nom(d, p, s, dx, dy)
cote(d, (0, -8), (XA, -8), 'd', 'b'); cote(d, (XA, -8), (XA + E, -8), 'e', 'b')
nom(d, (23, 34), '1', 0, 0); nom(d, (XA + E / 2, 34), 'n', 0, 0); nom(d, (XA + E + 14, 10), '1', 0, 0)
d.save('O2_2_enon_img1', F)

d = Dessin()
XA, E = 34.0, 24.0
i1, i2 = radians(30), radians(44)
lame(d, XA, E, 46.0)
fx(d, (-4, 0), (82, 0)); nom(d, (82, 0), 'x', 2.0, 0)
fx(d, (0, -4), (0, 48)); nom(d, (0, 48), 'y', 0, 2.6)
droites = []
for i in (i1, i2):
    a, b, c, r = trajet(i, XA, E, 72.0)
    rayon(d, (0, 0), a); rayon(d, a, b, .6); rayon(d, b, c)
    droites.append((tan(i), b[1] - b[0] * tan(i), b))
(m1_, p1, b1), (m2_, p2, b2) = droites
xo = (p1 - p2) / (m2_ - m1_)
o = (xo, m1_ * xo + p1)
for m_, p_, b_ in droites:
    rayon_trait(d, o, b_, True)
disque(d, o, .9); nom(d, o, 'O′', -2.6, 1.6)
disque(d, (0, 0), .8); nom(d, (0, 0), 'O', -2.6, -2.6)
a, b, c, _ = trajet(i1, XA, E, 72.0); nom(d, c, 'i', 2.8, 0)
a, b, c, _ = trajet(i2, XA, E, 72.0); nom(d, c, 'i + di', 6.0, 0)
d.save('O2_2_cor_img1', F)


# ------------------------------------------------------------- O2.3 : demi-boule
def demi_boule(d, R):
    verre(d, *[(R * cos(PI * (k / 60 - .5)), R * sin(PI * (k / 60 - .5))) for k in range(61)])
    arc_pts(d, (0, 0), R, -PI / 2, PI / 2, 'guide')
    composant(d, (0, -R), (0, R))


def sortie(h, R, n=1.5):
    i = asin(h / R); r = asin(min(1.0, n * sin(i)))
    I = (R * cos(i), h)
    xa = I[0] + h / tan(r - i)
    return I, xa, i, r


R = 30.0
d = Dessin()
demi_boule(d, R)
fx(d, (-30, 0), (100, 0)); nom(d, (100, 0), 'x', 2.0, 0)
h = 17.0
I, xa, i, r = sortie(h, R)
for y in (h, 8.0, -8.0, -17.0):
    rayon_tete(d, (-24, y), (-10, y)); rayon_trait(d, (-10, y), (0, y))
rayon_trait(d, (0, h), I)
rayon(d, I, (xa, 0), .5)
rayon_trait(d, (xa, 0), add((xa, 0), (9 * cos(r - i), -9 * sin(r - i))))
ligne(d, (0, 0), (1.55 * I[0], 1.55 * I[1]), True)
ligne(d, I, (I[0] + 22, h), True)
arc(d, I, 9, PI + i, PI, 'i', 2.4)
arc(d, I, 10, i, -(r - i))
nom(d, I, 'r', 12.4 * cos(.33), 12.4 * sin(.33))
arc(d, (0, 0), 9, 0, i, 'i', 2.4)
cote(d, (-28, 0), (-28, h), 'd', 'g')
for p, s, dx, dy in (((0, 0), 'C', -2.6, -3.0), ((R, 0), 'S', 2.4, -3.0), (I, 'I', .6, 3.4), ((xa, 0), 'A′', 1.0, 3.2), ((90, 0), 'F′', 0, -3.4)):
    disque(d, p, .7); nom(d, p, s, dx, dy)
ligne(d, (0, 0), (R * cos(-.9), R * sin(-.9)), True)
nom(d, (R * cos(-.9) / 2, R * sin(-.9) / 2), 'R', 2.6, 0)
nom(d, (7, -20), 'n', 0, 0); nom(d, (R + 6, -20), '1', 0, 0)
d.save('O2_3_enon_img1', F)

d = Dessin()
demi_boule(d, R)
fx(d, (-18, 0), (106, 0)); nom(d, (106, 0), 'x', 2.0, 0)
XF, XM = 90.0, 30.0 * 1.5 / sqrt(1.25)
YMAX = 32.0
for h in (5.0, 10.0, 15.0, 20.0):
    I, xa, i, r = sortie(h, R)
    for s in (1, -1):
        rayon_tete(d, (-18, s * h), (-6, s * h)); rayon_trait(d, (-6, s * h), (0, s * h))
        rayon_trait(d, (0, s * h), (I[0], s * h))
        xfin = min(100.0, xa + YMAX / tan(r - i))
        rayon(d, (I[0], s * I[1]), (xfin, -s * (xfin - xa) * tan(r - i)), .3)
for x, s, dx in ((XM, 'M', -3.0), ((XM + XF) / 2, 'P', 0), (XF, 'F′', 3.0)):
    ligne(d, (x, -36), (x, 36), True)
    nom(d, (x, 36), s, 0, 3.0)
    disque(d, (x, 0), .7)
nom(d, (0, 0), 'C', -2.6, -3.0)
d.save('O2_3_cor_img1', F)

# ------------------------------------------------------------- O2.4 : points de grandissement 1
def inter(p, q, r, s):
    """Intersection des droites (pq) et (rs)."""
    a, b = q[0] - p[0], q[1] - p[1]
    c, e_ = s[0] - r[0], s[1] - r[1]
    t = ((r[0] - p[0]) * e_ - (r[1] - p[1]) * c) / (a * e_ - b * c)
    return (p[0] + t * a, p[1] + t * b)


d = Dessin()
H_, Hp_, ff, h_ = 9.0, -9.0, 34.0, 16.0
F_, Fp_ = (H_ - ff, 0.0), (Hp_ + ff, 0.0)
profil = [(-14.0 + 32.0 * cos(a), 32.0 * sin(a)) for a in (asin(21 / 32) * (k / 30 - 1) for k in range(61))]
verre(d, *(profil + [(-x, -y) for x, y in profil]))
for s in (1, -1):
    arc_pts(d, (s * -14.0, 0.0), 32.0, (0 if s > 0 else PI) - asin(21 / 32), (0 if s > 0 else PI) + asin(21 / 32), 'guide')
bord = -14.0 + sqrt(32.0 ** 2 - 21.0 ** 2)
for y in (21.0, -21.0):
    composant(d, (-bord, y), (bord, y))
fx(d, (-46, 0), (52, 0)); nom(d, (52, 0), 'x', 2.0, 0); nom(d, (-46, 0), 'x′', -2.2, 0)
A_, Ap_ = (H_, h_), (Hp_, h_)
face = lambda y: -14.0 + sqrt(32.0 ** 2 - y ** 2)      # abscisse de la face droite
# rayon parallèle à l'axe (double flèche) et son émergent passant par F'
rayon_tete(d, (-46, h_), (-34, h_)); rayon_tete(d, (-34, h_), (-28, h_)); rayon_trait(d, (-28, h_), (-face(h_), h_))
rayon_trait(d, (-face(h_), h_), Ap_, True)
sortie_ = inter(Ap_, Fp_, (face(9), 0), (face(9), 1))
rayon_trait(d, Ap_, (face(5), Ap_[1] * (Fp_[0] - face(5)) / (Fp_[0] - Ap_[0])), True)
m0 = (face(5), Ap_[1] * (Fp_[0] - face(5)) / (Fp_[0] - Ap_[0]))
pente = -h_ / (Fp_[0] - Hp_)
p1_, p2_, p3_ = (32.0, pente * 7.0), (36.0, pente * 11.0), (44.0, pente * 19.0)
rayon_trait(d, m0, Fp_); rayon_tete(d, Fp_, p1_); rayon_tete(d, p1_, p2_); rayon_trait(d, p2_, p3_)
# rayon passant par F et son émergent parallèle à l'axe
k = h_ / (H_ - F_[0])
e0 = (-face(10), k * (-face(10) - F_[0]))
rayon_trait(d, (-44, k * (-44 - F_[0])), F_); rayon_tete(d, F_, (-21, k * (-21 - F_[0]))); rayon_trait(d, (-21, k * (-21 - F_[0])), e0)
rayon_trait(d, e0, A_, True)
rayon_trait(d, Ap_, (face(h_), h_), True); rayon_tete(d, (face(h_), h_), (36, h_)); rayon_trait(d, (36, h_), (52, h_))
for q in (A_, Ap_):
    ligne(d, q, (q[0], 0), True)
for q, nm, dx, dy in ((A_, 'A', 0, 3.2), (Ap_, 'A′', 0, 3.2), ((H_, 0), 'H', 0, -3.4), ((Hp_, 0), 'H′', 0, -3.4),
                      (F_, 'F', -1.0, 3.2), (Fp_, 'F′', 1.6, 3.2)):
    disque(d, q, .6); nom(d, q, nm, dx, dy)
d.save('O2_4_enon_img1', F)

d = Dessin()
H_, Hp_, ff, dl = 6.0, -6.0, 40.0, 9.0
F_, Fp_ = (H_ - ff, 0.0), (Hp_ + ff, 0.0)
P_, Q_ = ((F_[0] + H_) / 2, 0.0), ((F_[0] + H_) / 2, dl)
Pp_, Qp_ = (Hp_ - ff, 0.0), (Hp_ - ff, 2 * dl)
I_, Ip_, J_, Jp_ = (H_, dl), (Hp_, dl), (H_, 2 * dl), (Hp_, 2 * dl)
fx(d, (-52, 0), (52, 0)); nom(d, (52, 0), 'x', 2.0, 0)
for x in (H_, Hp_):
    ligne(d, (x, -8), (x, 26), True)
rayon_tete(d, Q_, ((Q_[0] + Hp_) / 2, dl)); rayon_trait(d, ((Q_[0] + Hp_) / 2, dl), I_)
rayon_trait(d, Ip_, Fp_); rayon_tete(d, Fp_, (42, -dl * 8 / 40)); rayon_trait(d, (42, -dl * 8 / 40), (48, -dl * 14 / 40))
rayon_trait(d, Ip_, Qp_, True)
rayon_tete(d, F_, (-24, 4.5)); rayon_trait(d, (-24, 4.5), J_)
rayon_tete(d, Jp_, (30, 2 * dl)); rayon_trait(d, (30, 2 * dl), (48, 2 * dl)); rayon_trait(d, Jp_, Qp_, True)
vect(d, P_, Q_)
virtuel(d, Pp_, Qp_)
for q, nm, dx, dy in ((P_, 'P', 0, -3.4), (Q_, 'Q', 2.4, -2.6), (Pp_, 'P′', 0, -3.4), (Qp_, 'Q′', 0, 3.2),
                      (F_, 'F', -.6, -3.4), (Fp_, 'F′', -1.4, -3.4), ((H_, 0), 'H', 2.4, -3.4), ((Hp_, 0), 'H′', -2.6, -3.4),
                      (I_, 'I', 2.4, 2.4), (Ip_, 'I′', -2.0, -2.8), (J_, 'J', 2.2, 2.8), (Jp_, 'J′', -2.2, 2.8)):
    disque(d, q, .6); nom(d, q, nm, dx, dy)
d.save('O2_4_cor_img1', F)


# ------------------------------------------------------------- O2.5 : périscope
HM = 34.0


def miroir45(d, centre, dos, demi=12.0):
    a, b = (centre[0] - demi, centre[1] - demi), (centre[0] + demi, centre[1] + demi)
    barre(d, a, b)
    t = 2.0
    while t <= 2 * demi:
        q = (a[0] + t, a[1] + t)
        ligne(d, q, (q[0] + 2.6 * dos, q[1]))
        t += 3.2


def oeil(d, x, y):
    for s in (1, -1):
        ligne(d, (x - 6, y), (x, y + 3.6 * s))
    arc_pts(d, (x - 6, y), 5.6, -.56, .56)
    disque(d, (x - 1.3, y), .9)


def base(d, x1=80.0):
    miroir45(d, (0, 0), 1); miroir45(d, (0, HM), -1)
    fx(d, (-20, 0), (x1, 0)); nom(d, (x1, 0), 'x', 2.0, 0)
    fx(d, (0, -18), (0, 56)); nom(d, (0, 56), 'y', 0, 2.8); nom(d, (0, -18), 'y′', 0, -3.2)
    oeil(d, -22, 0)
    nom(d, (12, HM + 12), 'M_1', 4.2, 1.0); nom(d, (-12, -12), 'M_2', -4.0, -1.0)
    nom(d, (0, 0), 'O', 3.0, -6.0); nom(d, (0, HM), 'O_1', -5.0, 3.5)


A5, B5 = (34.0, 22.0), (42.0, 34.0)
d = Dessin()
base(d, 56.0)
ligne(d, (-14, HM), (20, HM), True)
arc(d, (0, HM), 8, 0, PI / 4, '45°', 4.6)
arc(d, (0, 0), 8, PI, 5 * PI / 4, '45°', 4.6)
cote(d, (-17, 0), (-17, HM), 'h', 'g')
vect(d, A5, B5)
ligne(d, (0, A5[1]), A5, True); ligne(d, (A5[0], 0), A5, True)
nom(d, (0, A5[1]), 'y', -2.6, 0); nom(d, (A5[0], 0), 'x', 0, -3.4)
disque(d, A5, .8); nom(d, A5, 'A', 2.6, -1.4); nom(d, B5, 'B', 2.4, 1.8)
d.save('O2_5_enon_img1', F)

d = Dessin()
base(d, 84.0)
A1_, B1_ = (A5[1] - HM, A5[0] + HM), (B5[1] - HM, B5[0] + HM)
Ap_, Bp_ = (A5[0] + HM, A5[1] - HM), (B5[0] + HM, B5[1] - HM)
E = (-24.0, 0.0)
L_ = inter(E, Ap_, (0, 0), (1, 1))
K_ = inter(A1_, L_, (0, HM), (1, HM + 1))
rayon(d, A5, K_, .5); rayon(d, K_, L_, .5); rayon(d, L_, E, .6)
rayon_trait(d, K_, A1_, True); rayon_trait(d, L_, Ap_, True)
for p_, q_ in ((A5, B5), (A1_, B1_), (Ap_, Bp_)):
    vect(d, p_, q_)
for q_, nm, dx, dy in ((A5, 'A', 2.6, -1.4), (B5, 'B', 2.4, 1.8), (A1_, 'A_1', -3.6, -.6), (B1_, 'B_1', 3.4, 1.4),
                       (Ap_, 'A′', 1.0, -3.6), (Bp_, 'B′', 2.6, 2.2), (K_, 'K', 3.0, -3.0), (L_, 'L', 1.6, -3.4)):
    nom(d, q_, nm, dx, dy)
for q_ in (A5, A1_, Ap_, K_, L_):
    disque(d, q_, .6)
d.save('O2_5_cor_img1', F)

planche(F, os.path.join(os.environ.get('TEMP', ICI), 'planche_O2.png'))
print('figures écrites', os.path.join(os.environ.get('TEMP', ICI), 'planche_O2.png'))
