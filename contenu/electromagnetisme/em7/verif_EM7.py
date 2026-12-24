"""Contrôle des résultats des exercices EM7.1 à EM7.3 (µ0 = 4π)."""
from math import pi, sin, cos, log, sqrt
ok = ko = 0


def v(nom, calcule, annonce, tol=1e-4):
    global ok, ko
    if abs(calcule - annonce) <= tol * max(abs(annonce), 1):
        ok += 1
    else:
        ko += 1
        print('ÉCHEC', nom, calcule, annonce)


mu = 4 * pi


def nappe(M, t0, t1, R=1.0, K=1.0, n=20000):
    """Champ (Bx, By) d'une nappe de courant axial K sur l'arc [t0, t1]."""
    bx = by = 0.0
    for k in range(n):
        t = t0 + (k + .5) * (t1 - t0) / n
        dx, dy = M[0] - R * cos(t), M[1] - R * sin(t)
        c = mu / (2 * pi) * K * R * (t1 - t0) / n / (dx * dx + dy * dy)
        bx -= c * dy
        by += c * dx
    return bx, by


for x in (0.0, .4, -.8):
    bx, by = nappe((x, 0), 0, pi)
    v('1 intérieur By', by, 0.0); v('1 sens +x', float(bx > 0), 1.0)
for x in (1.6, -2.5):
    bx, by = nappe((x, 0), 0, pi)
    v('1 extérieur, moitié', by, mu * 2 * pi / (2 * pi * x) / 2)
    v('1 extérieur, Bx non nul', float(abs(bx) > 1e-2), 1.0)
R, a, n, I = 3.0, .3, 500, 2.0
m = 20000
flux = sum(mu * n * I / (2 * pi * (R - a / 2 + (k + .5) * a / m)) * a * a / m for k in range(m))
v('2 flux', flux, mu * n * I * a / (2 * pi) * log((2 * R + a) / (2 * R - a)))
Bmax, Bmin = 1 / (R - a / 2), 1 / (R + a / 2)
v('2 variation', 2 * (Bmax - Bmin) / (Bmax + Bmin), a / R)
k, a = 1.7, .8
K = k / (mu * a)
v('3 extérieur', nappe((2.0, 0), 0, 2 * pi, a, K)[1], k / 2.0)
v('3 intérieur', nappe((.3, .2), 0, 2 * pi, a, K)[0], 0.0)
v('3 courant total', 2 * pi * a * K, 2 * pi * k / mu)
print('%d vérifications réussies, %d en échec' % (ok, ko))
