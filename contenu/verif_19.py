"""Vérification du lot 30-3 : EM7.6, EM7.7, EM7.8, EM7.9, EM8.8 (calculs directs)."""
import math
import numpy as np

mu0 = 4e-7 * math.pi
echec = []


def ok(cond, nom):
    if not cond:
        echec.append(nom)


def spire(R, I, r, z, n=4000):
    """Biot et Savart : composantes (Br, Bz) d'une spire en (r, 0, z)."""
    t = (np.arange(n) + .5) * 2 * math.pi / n
    P = np.stack([R * np.cos(t), R * np.sin(t), 0 * t], 1)
    dl = np.stack([-R * np.sin(t), R * np.cos(t), 0 * t], 1) * (2 * math.pi / n)
    D = np.array([r, 0.0, z]) - P
    B = mu0 * I / (4 * math.pi) * np.sum(np.cross(dl, D) / np.linalg.norm(D, axis=1)[:, None] ** 3, 0)
    return B[0], B[2]


# EM7.9
R, I = 1.0, 1.0
B0 = mu0 * I / (2 * R)
ok(abs(spire(R, I, 0, 0.7)[1] / B0 - (1 + .49) ** -1.5) < 1e-6, 'EM7.9 axe')
r, z = .03, .6
Br, Bz = spire(R, I, r, z)
ok(abs(Br / (1.5 * B0 * r * z * (1 + z * z) ** -2.5) - 1) < 2e-3, 'EM7.9 Br')
B2 = -3 * B0 * (1 - 4 * z * z) * (1 + z * z) ** -3.5
ok(abs(Bz - (B0 * (1 + z * z) ** -1.5 - r * r / 4 * B2)) / B0 < 1e-5, 'EM7.9 Bz')
rr = 0.2 / math.sqrt(3)
print('EM7.9 : r = %.4f ; ecart exact = %.4f' % (rr, spire(R, I, rr, 0)[1] / B0 - 1))


# EM7.6 : plaque et solenoide par superposition
def plaque(z, e=1.0, j=1.0, n=20000):
    zs = -e / 2 + (np.arange(n) + .5) * e / n
    return -np.sum(mu0 * j * (e / n) / 2 * np.sign(z - zs))


ok(abs(plaque(.2) + mu0 * .2) < 1e-10, 'EM7.6 plaque int')
ok(abs(plaque(3) + mu0 * .5) < 1e-12, 'EM7.6 plaque ext')


def sol(r, R1=1.0, R2=2.0, nmI=1.0, n=20000):
    s = R1 + (np.arange(n) + .5) * (R2 - R1) / n
    return np.sum(mu0 * nmI * (R2 - R1) / n * (s > r))


for r, v in ((.3, 1.0), (1.25, .75), (2.5, 0.0)):
    ok(abs(sol(r) - mu0 * v) < 1e-9, 'EM7.6 sol %s' % r)
# EM7.7 : couches, volume puis surface
ok(abs(sol(0.0, 0, 1, 1) - mu0) < 1e-9, 'EM7.7 couches')
# B(r) volume = mu0 rho w (a^2 - r^2)/2 ; surface = mu0 (rho a/2) w a
# EM7.8 : continuite
R1, R2, R3 = 1.0, 2.5, 3.0
f = [lambda r: r / R1 ** 2, lambda r: 1 / r, lambda r: (R3 ** 2 - r ** 2) / (R3 ** 2 - R2 ** 2) / r, lambda r: 0]
ok(abs(f[0](R1) - f[1](R1)) + abs(f[1](R2) - f[2](R2)) + abs(f[2](R3) - f[3](R3)) < 1e-12, 'EM7.8')
ok(abs(mu0 * 1 / (2 * math.pi * .1) - 2e-6) < 1e-12, 'EM7.8 AN')
# EM8.8 : cadre et ordres de grandeur
x, a, c = 5.0, .2, .3
F = mu0 * c / (2 * math.pi) * (1 / (x + a / 2) - 1 / (x - a / 2))
ok(abs(F + mu0 * a * c / (2 * math.pi * (x * x - a * a / 4))) < 1e-18, 'EM8.8 cadre')
e, hb, me = 1.602e-19, 1.055e-34, 9.11e-31
m = e * hb / me
M = m / 2.5e-10 ** 3
print('EM8.8 : m = %.2e ; M = %.2e ; mu0 M^2 = %.2e' % (m, M, mu0 * M * M))
print('echec =', len(echec), echec)
