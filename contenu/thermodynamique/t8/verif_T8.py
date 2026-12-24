"""Contrôle des résultats des exercices T8.1 à T8.12."""
from math import pi, sqrt, exp, log, cos
ok = ko = 0


def v(nom_, calcule, annonce, tol=.006):
    global ok, ko
    if abs(calcule - annonce) <= tol * max(abs(annonce), 1e-12):
        ok += 1
    else:
        ko += 1
        print('ÉCHEC', nom_, calcule, annonce)


def d2(f, x, h=1e-4):
    return (f(x + h) - 2 * f(x) + f(x - h)) / h ** 2


def d1(f, x, h=1e-5):
    return (f(x + h) - f(x - h)) / (2 * h)


# T8.1
D, V = 2.0, 3.0
c = lambda x: exp(V * x / D)
v('1 edp', D * d2(c, -1) - V * d1(c, -1) + 1, 1, 1e-4)
# T8.2
k, T = 1.38e-23, 293
eta = k * T / (6 * pi * 3e-9 * 6.9e-11)
v('2 eta', eta, 1.0e-3, .04); v('2 aO2', k * T / (6 * pi * eta * 1.8e-9), .115e-9, .002)
# T8.3
L = pi * sqrt(22 / 3.5e4)
v('3 L', L, 7.9e-2, .003)
# T8.4
w = 2 * pi / (365.25 * 86400); D = 1e-7; dl = sqrt(2 * D / w)
v('4 w', w, 2.0e-7, .01); v('4 d', dl, 1.0, .005); v('4 v', sqrt(2 * D * w), 2.0e-7, .005)
v('4 cm/j', sqrt(2 * D * w) * 86400 * 100, 1.7, .02)
x, t, h = .7, 1.3e7, 1e-3
th = lambda x, t: exp(-x / dl) * cos(w * t - x / dl)
v('4 edp', (th(x, t + 100) - th(x, t - 100)) / 200, D * (th(x + h, t) - 2 * th(x, t) + th(x - h, t)) / h ** 2, 1e-4)
assert abs(pi * dl - 3.14) < .05
# T8.5
v('5 P', 4 * 38 * 200 / 1e-4, 3.0e8, .02)
# T8.6
lam, a, hh = 400, 3e-3, 20
dl = sqrt(lam * a / (2 * hh))
v('6 q0', pi * a * a * lam / dl, pi * sqrt(2 * hh * lam * a ** 3), 1e-9)
assert exp(-5) < .01
# T8.7
R = 6.4e6
v('7 centre', R / (2 * 32), 1.0e5, .001)
v('7 pente', d1(lambda r: (R * R - r * r) / (2 * 32 * R), R, 1.0), -1 / 32, 1e-6)
# T8.8
S = .5
v('8 P', 1.16 * S * 15 / .002, 4.4e3, .02)
R1 = 2 / (9.3 * S) + .002 / (1.16 * S)
v('8 R1', R1, .43, .01); v('8 P1', 15 / R1, 35, .02)
R2 = 2 / (9.3 * S) + .006 / (1.16 * S) + .035 / (.023 * S)
v('8 R2', R2, 3.5, .006); v('8 P2', 15 / R2, 4.3, .006)
assert 4350 / (15 / R1) > 100 and 7.5 < R2 / R1 < 8.5
# T8.11
N = 1.013e5 / (1.38e-23 * 293); sig = pi * (.4e-9) ** 2
l = 1 / (sqrt(2) * N * sig); vit = sqrt(8 * 8.31 * 293 / (pi * .0838))
v('11 N', N, 2.5e25); v('11 l', l, 56e-9, .01); v('11 v', vit, 272, .003); v('11 D', vit * l / 3, 5.1e-6, .01)
v('11 ratio', sqrt(293 / 323), .95, .005)
# T8.12
r1, r2 = 1.0, 3.0
T = lambda r: 5 + 2 * log(r / r1) / log(r2 / r1)
v('12 flux', d1(T, 1.5) * 1.5, d1(T, 2.5) * 2.5, 1e-6)
print('%d vérifications réussies, %d en échec' % (ok, ko))
