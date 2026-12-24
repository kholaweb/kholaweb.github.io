"""Contrôle des résultats des exercices EM1.1 à EM1.7 par intégration numérique."""
from math import pi, sin, cos, sqrt, tan, radians
ok = ko = 0


def v(nom, calcule, annonce, tol=1e-4):
    global ok, ko
    if abs(calcule - annonce) <= tol * max(abs(annonce), 1e-9):
        ok += 1
    else:
        ko += 1
        print('ÉCHEC', nom, calcule, annonce)


def integ(f, a, b, n=20000):
    h = (b - a) / n
    return h * sum(f(a + (i + .5) * h) for i in range(n))


K = 1 / (4 * pi)                          # ε0 = 1
# EM1.1
a, al, lam = 1.7, .5, 2.0
v('1', integ(lambda t: -K * lam / a * cos(t), al, 2 * pi - al), lam * sin(al) / (2 * pi * a))
# EM1.2 et EM1.6 : charges en (R sin t, -R cos t), point en z
R, sig = 1.3, 2.0
for z in (.01, .7, 1.3, 5.0):
    E = integ(lambda t: K * sig * 2 * pi * R * R * sin(t) * (z + R * cos(t)) / (R * R + z * z + 2 * R * z * cos(t)) ** 1.5, 0, pi / 2)
    v('2 z=%g' % z, E, sig * R * R / (2 * z * z) * (1 - R / sqrt(R * R + z * z)), 1e-3)
v('2 centre', integ(lambda t: K * sig * 2 * pi * sin(t) * cos(t), 0, pi / 2), sig / 4)
# EM1.3
al, R1, R2, s0, a = radians(26), .8, 2.1, 1.5, 1.0
E = integ(lambda l: -K * (s0 * a / (l * sin(al))) * 2 * pi * l * sin(al) / l ** 2 * cos(al), R1 / sin(al), R2 / sin(al))
v('3', E, -s0 * a * sin(2 * al) / 4 * (1 / R1 - 1 / R2))
# EM1.4
R, z = 1.4, .6
v('4', integ(lambda r: K * sig * 2 * pi * r * z / (r * r + z * z) ** 1.5, 0, R), sig / 2 * (1 - z / sqrt(R * R + z * z)))
# EM1.5
a, x = 1.2, .9
v('5', integ(lambda y: K * lam * x / (x * x + y * y) ** 1.5, -a, a), lam / (2 * pi * x) * a / sqrt(a * a + x * x))
# EM1.7
q, a = 1.0, 1.0
champ = lambda x: K * q * ((x - a) / abs(x - a) ** 3 - (x + a) / abs(x + a) ** 3)
for x in (1.7, -1.7):
    v('7 ext %g' % x, champ(x), q * a * abs(x) / (pi * (x * x - a * a) ** 2), 1e-9)
for x in (0, .4, -.4):
    v('7 int %g' % x, champ(x), -q * (x * x + a * a) / (2 * pi * (x * x - a * a) ** 2), 1e-9)
print('%d vérifications réussies, %d en échec' % (ok, ko))
