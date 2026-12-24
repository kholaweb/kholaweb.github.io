"""Contrôle des résultats des exercices EM2.1 à EM2.4 par intégration numérique."""
from math import pi, sin, cos, sqrt, log, asinh, radians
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


K = 1 / (4 * pi)
# EM2.1
s0, a, R = 1.5, .7, 1.3
V = lambda z: integ(lambda r: K * s0 * a * 2 * pi / sqrt(r * r + z * z), 0, R)
for z in (.4, 2.0):
    v('2.1 V', V(z), s0 * a / 2 * asinh(R / z))
    v('2.1 ln', V(z), s0 * a / 2 * log((R + sqrt(R * R + z * z)) / z))
    v('2.1 E', -(V(z + 1e-4) - V(z - 1e-4)) / 2e-4, s0 * a * R / (2 * z * sqrt(R * R + z * z)))
# EM2.2
sig = 2.0
W = lambda z: integ(lambda t: K * sig * 2 * pi * R * R * sin(t) / sqrt(R * R + z * z + 2 * R * z * cos(t)), 0, pi / 2)
for z in (.5, 2.5):
    s = sqrt(R * R + z * z)
    v('2.2 V', W(z), sig * R / (2 * z) * (R + z - s))
    v('2.2 E', -(W(z + 1e-4) - W(z - 1e-4)) / 2e-4, sig * R * R / (2 * z * z) * (1 - R / s))
v('2.2 V(O)', W(1e-6), sig * R / 2)
v('2.2 E(O)', -(W(1e-3) - W(-1e-3)) / 2e-3, sig / 4, 1e-3)
# EM2.3
al, R1, R2 = radians(26), .8, 2.1
U = integ(lambda l: K * (s0 * a / (l * sin(al))) * 2 * pi * l * sin(al) / l, R1 / sin(al), R2 / sin(al))
v('2.3', U, s0 * a / 2 * log(R2 / R1))
# EM2.4 : la tangente à r = λ sin²θ est parallèle au champ
for t in (.3, 1.1, 2.4, -2.0):
    r, dr = 3 * sin(t) ** 2, 6 * sin(t) * cos(t)
    Er, Et = 2 * cos(t) / r ** 3, sin(t) / r ** 3
    v('2.4', dr * Et, r * Er, 1e-9)
print('%d vérifications réussies, %d en échec' % (ok, ko))
