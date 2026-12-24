"""Contrôle des résultats des exercices EM4.1 à EM4.3 (ε0 = 1)."""
from math import pi, sin, cos, sqrt, log
ok = ko = 0


def v(nom, calcule, annonce, tol=1e-3):
    global ok, ko
    if abs(calcule - annonce) <= tol * max(abs(annonce), 1e-9):
        ok += 1
    else:
        ko += 1
        print('ÉCHEC', nom, calcule, annonce)


def integ(f, a, b, n=20000):
    h = (b - a) / n
    return h * sum(f(a + (i + .5) * h) for i in range(n))


d_ = lambda f, x, h=1e-4: (f(x + h) - f(x - h)) / (2 * h)
q, a = 1.3, 1.0
V = lambda r, t: q / (4 * pi) * (2 / r - 1 / sqrt(r * r + a * a + 2 * a * r * cos(t)) - 1 / sqrt(r * r + a * a - 2 * a * r * cos(t)))
r = 60.0
for t in (.3, 1.2, 2.5):
    v('1 V', V(r, t), -q * a * a * (3 * cos(t) ** 2 - 1) / (4 * pi * r ** 3))
    v('1 Er', -d_(lambda x: V(x, t), r, 1e-2), -3 * q * a * a * (3 * cos(t) ** 2 - 1) / (4 * pi * r ** 4))
    v('1 Et', -d_(lambda x: V(r, x), t) / r, -6 * q * a * a * cos(t) * sin(t) / (4 * pi * r ** 4))
lam, R, p, m = 1.4, .9, .5, 2.0
E = lambda z: lam * R / 2 * z / (R * R + z * z) ** 1.5
F = lambda z: p * d_(E, z)
ze = R / sqrt(2)
v('2 F', F(.3), p * lam * R / 2 * (R * R - 2 * .09) / (R * R + .09) ** 2.5)
v('2 ze', F(ze) + 1, 1, 1e-6)
v('2 omega2', -d_(F, ze) / m, 8 * p * lam / (9 * sqrt(3) * m * R ** 3))
l, r = 1.2, .7
v('3 segment', integ(lambda z: lam * r / (4 * pi * (r * r + z * z) ** 1.5), -l, l), lam / (2 * pi * r) * l / sqrt(r * r + l * l))
a, r, t = .001, 1.5, .8
V2 = lambda r, t: lam / (2 * pi) * log(sqrt(r * r + a * a + 2 * a * r * cos(t)) / sqrt(r * r + a * a - 2 * a * r * cos(t)))
K = lam * a / pi
v('3 V', V2(r, t), K * cos(t) / r)
v('3 Er', -d_(lambda x: V2(x, t), r), K * cos(t) / r ** 2)
v('3 Et', -d_(lambda x: V2(r, x), t) / r, K * sin(t) / r ** 2)
print('%d vérifications réussies, %d en échec' % (ok, ko))
