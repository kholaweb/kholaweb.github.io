"""Vérifications de EM5.8 et EM5.9.  py contenu/electromagnetisme/em5/verif_EM5b.py"""
from math import sqrt, pi

ok_, ko = 0, 0


def v(nom, a, b, tol=1e-6):
    global ok_, ko
    if abs(a - b) <= tol * max(1.0, abs(b)) if b else abs(a) <= tol:
        ok_ += 1
    else:
        ko += 1
        print('ÉCHEC', nom, a, b)


def rel(nom, a, b, tol=1e-3):
    v(nom, a / b, 1.0, tol)


def prod(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def rk4(f, s, T, n=4000):
    h = T / n
    for _ in range(n):
        k1 = f(s)
        k2 = f([a + h / 2 * b for a, b in zip(s, k1)])
        k3 = f([a + h / 2 * b for a, b in zip(s, k2)])
        k4 = f([a + h * b for a, b in zip(s, k3)])
        s = [a + h / 6 * (b + 2 * c + 2 * d + g) for a, b, c, d, g in zip(s, k1, k2, k3, k4)]
    return s


# ------------------------------------------------------------------ EM5.8
# composantes (x, y, z) : u_z ^ u_x = u_y
v('8 base', prod((0, 0, 1), (1, 0, 0))[1], 1.0)
e, n, I, B, a, b = 1.6e-19, 8.4e28, 10.0, 1.0, 1.0e-4, 1.0e-2
q = -e
vz = I / (n * q * a * b)
v('8 vitesse négative', float(vz < 0), 1.0)
Fm = tuple(q * c for c in prod((0, 0, vz), (B, 0, 0)))
v('8 force magnétique vers la face 2', float(Fm[1] > 0), 1.0)
EH = tuple(-c for c in prod((0, 0, vz), (B, 0, 0)))
v('8 champ de Hall de 1 vers 2', float(EH[1] > 0), 1.0)
UH = EH[1] * b
rel('8 U_H', UH, I * B / (n * e * a), 1e-12)
rel('8 valeur', UH, 7.4e-6, 1e-2)
rel('8 semi-conducteur, même courant', I * B / (n / 1e6 * e * a), 7.4, 1e-2)
rel('8 semi-conducteur, 5 mA', 5e-3 * B / (n / 1e6 * e * a), 3.7e-3, 1e-2)

# ------------------------------------------------------------------ EM5.9
e, u, U, d, E1, B1, B2 = 1.60e-19, 1.67e-27, 1.00e4, 1.00, 5.30e4, 0.383, 0.200
q = 2 * e
m1, m2 = 200 * u, 202 * u
rel('9 E_o', U / d, 1.00e4)
v1, v2 = sqrt(2 * q * U / m1), sqrt(2 * q * U / m2)
rel('9 v1', v1, 1.384e5, 5e-4)
rel('9 v2', v2, 1.377e5, 5e-4)
rel('9 E1/B1', E1 / B1, 1.384e5, 5e-4)
rel('9 E1 pour 202', v2 * B1, 5.28e4, 1e-3)


def mouvement(m, E, B):
    """État (X, Y, VX, VY) ; X à droite, Y vers le haut, Z vers le lecteur."""
    def f(s):
        F = prod((s[2], s[3], 0), (0, 0, B))
        return [s[2], s[3], q / m * (E + F[0]), q / m * F[1]]
    return f


# filtre : la vitesse E1/B1 reste en ligne droite, une vitesse plus faible dévie à droite
s = rk4(mouvement(m1, E1, B1), [0, 0, 0, -E1 / B1], 2e-6)
v('9 filtre : ligne droite', s[0], 0.0, 1e-9)
s = rk4(mouvement(m2, E1, B1), [0, 0, 0, -v2], 2e-6)
v('9 filtre : 202 dévié à droite', float(s[0] > 0), 1.0)
# séparation : demi-tour en t = pi m / (q B2), retour sur P3 à la distance 2R
for nom, m, vit, R in (('200', m1, v1, 0.722), ('202', m2, v2, 0.726)):
    s = rk4(mouvement(m, 0.0, -B2), [0, 0, 0, -vit], pi * m / (q * B2))
    rel('9 rayon ' + nom, s[0] / 2, R, 1e-3)
    rel('9 rayon formule ' + nom, s[0] / 2, sqrt(2 * m * U / q) / B2, 1e-6)
    v('9 retour sur P3 ' + nom, s[1], 0.0, 1e-6)
    rel('9 vitesse conservée ' + nom, sqrt(s[2] ** 2 + s[3] ** 2), vit, 1e-9)
ecart = 2 / B2 * sqrt(2 * U / q) * (sqrt(m2) - sqrt(m1))
rel('9 O1O2', ecart, 7.2e-3, 1e-2)
Q1, Q2 = 1.20e-7, 3.5e-8
x1 = Q1 / (Q1 + Q2)
rel('9 x1', x1, 0.774, 1e-3)
rel('9 x2', 1 - x1, 0.226, 2e-3)
rel('9 masse moyenne', 200 * x1 + 202 * (1 - x1), 200.45, 1e-4)
print('%d contrôles, %d échec(s)' % (ok_ + ko, ko))
