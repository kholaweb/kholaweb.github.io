"""Contrôle des résultats des exercices T2.1 à T2.18."""
import math

ok = ko = 0


def verifie(nom, a, b, tol=1e-9):
    global ok, ko
    if abs(a - b) <= tol * max(abs(b), 1e-30):
        ok += 1
    else:
        ko += 1
        print('ÉCHEC', nom, a, b)


def quad(f, a, b, n=4000):
    h = (b - a) / n
    return sum(f(a + (k + .5) * h) for k in range(n)) * h


g = 9.81
# T2.1
P0, s, h, m, rho = 1e5, .1, .5, 20.0, 1000.0
y = h * m * g / (P0 * s + m * g); x = y + m / (rho * s)
P = P0 + m * g / s
verifie('T2.1 Mariotte', P * (h - y), P0 * h)
verifie('T2.1 hydrostatique', P0 + rho * g * (x - y), P)
# T2.4
G, R, M = 6.67e-11, 7e8, 2e30
r_ = 3 * M / (4 * math.pi * R ** 3)
verifie('T2.4', quad(lambda r: r_ * G * 4 * math.pi * r_ * r / 3, 0, R), 3 * G * M * M / (8 * math.pi * R ** 4), 1e-6)
# T2.5 : mu = sin(kr)/r
k = 2.0
mu = lambda r: math.sin(k * r) / r
r, e = .7, 1e-4
verifie('T2.5 équation', r * (mu(r + e) - 2 * mu(r) + mu(r - e)) / e ** 2 + 2 * (mu(r + e) - mu(r - e)) / (2 * e) + k * k * r * mu(r), 0 + 1e-30, 1) if False else None
val = r * (mu(r + e) - 2 * mu(r) + mu(r - e)) / e ** 2 + (mu(r + e) - mu(r - e)) / e + k * k * r * mu(r)
verifie('T2.5 équation', 1 + val, 1, 1e-5)
# T2.6
R, h, rho = .1, .25, 1000.0
F = -2 * math.pi * R * R * rho * g * quad(lambda t: (h - R * math.cos(t)) * math.cos(t) * math.sin(t), 0, math.pi / 2)
verifie('T2.6', F, -rho * g * math.pi * R * R * (h - 2 * R / 3), 1e-6)
# T2.8
F = -rho * g * R * quad(math.cos, math.pi / 2, 3 * math.pi / 2) * quad(lambda z: h - z, 0, h)
verifie('T2.8', F, rho * g * R * h * h, 1e-6)
# T2.9
R, rr = 1.0, .5
z2 = -math.sqrt(R * R - rr * rr)
for z1 in (.3, .9):
    Fz = -quad(lambda z: rho * g * (z1 - z) * 2 * math.pi * z, z2, z1)
    verifie('T2.9 force', -Fz, math.pi * rho * g / 3 * (z1 - z2) ** 2 * (z1 + 2 * z2), 1e-6)
Nm = lambda z1: math.pi * rho * g / 3 * (z1 - z2) ** 2 * (z1 + 2 * z2)
verifie('T2.9 minimum', min(range(0, 1001), key=lambda i: Nm(i / 1000)) / 1000, -z2, 2e-3)
verifie('T2.9 critique', -Nm(-z2) / (4 / 3 * math.pi * g), 3 * math.sqrt(3) / 8 * rho, 1e-9)
# T2.11
H = 8.315 * 300 / (.029 * 9.8)
verifie('T2.11 p', math.exp(-11000 / H), .29, 2e-2)
verifie('T2.11 P1', (228.5 / 300) ** (.029 * 9.8 / (8.315 * .0065)), .24, 1e-2)
# T2.12
verifie('T2.12 H', 8.3 * 283 / (.029 * 9.8), 8265, 1e-3)
# T2.13 : hydrostatique numérique
T0, kk, M_ = 290.0, 2.2e-5, .029
al = M_ * g / (8.315 * kk * T0)
P = lambda z: 1e5 * (1 - kk * z) ** al
z = 3000.0
verifie('T2.13', (P(z + 1) - P(z - 1)) / 2, -P(z) * M_ * g / (8.315 * T0 * (1 - kk * z)), 1e-6)
# T2.14
X, R = .7, .5
al = X * X * (3 * R - X) / (4 * R ** 3)
verifie('T2.14 calotte', quad(lambda t: math.pi * (R * R - (R - t) ** 2), 0, X), math.pi * X * X * (3 * R - X) / 3, 1e-6)
verifie('T2.14 demi', R * R * (2 * R) / (4 * R ** 3), .5)
# T2.16
mm = 1.0
rv = 8 * mm / 3
verifie('T2.16', 3 * mm - rv, mm / 3)
# T2.17
R, h, he = .05, .4, .1
w1 = 2 * math.sqrt(g * he) / R
w2 = math.sqrt(g * h) / R * math.sqrt(h / he)
r0 = math.sqrt(R * R - 2 * R * R * he / h)
verifie('T2.17 volume', quad(lambda r: w2 ** 2 * (r * r - r0 * r0) / (2 * g) * 2 * math.pi * r, r0, R), math.pi * R * R * he, 1e-6)
verifie('T2.17 bord', w2 ** 2 * (R * R - r0 * r0) / (2 * g), h)
verifie('T2.17 w1', w1, 39.6, 1e-3); verifie('T2.17 w2', w2, 79.2, 1e-3)
w = 10 * math.pi
z0 = he - w * w * R * R / (4 * g)
verifie('T2.17 centre', 1000 * g * z0, 364, 5e-3)
verifie('T2.17 bord', 1000 * g * z0 + 1000 * w * w * R * R / 2, 1598, 5e-3)

print(ok, 'vérifications réussies,', ko, 'en échec')
