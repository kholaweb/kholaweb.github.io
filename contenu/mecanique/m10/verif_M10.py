# -*- coding: utf-8 -*-
"""Contrôles numériques des corrigés M10.1 à M10.5."""
from math import sin, cos, pi, sqrt, radians

ok = ko = 0


def v(nom, a, b, tol=1e-3):
    global ok, ko
    if abs(a - b) <= tol * abs(b) + 1e-12:
        ok += 1
    else:
        ko += 1
        print('ÉCHEC', nom, a, b)


def rk4(f, y, t1, n=20000):
    h = t1 / n
    for _ in range(n):
        k1 = f(y)
        k2 = f([a + h / 2 * b for a, b in zip(y, k1)])
        k3 = f([a + h / 2 * b for a, b in zip(y, k2)])
        k4 = f([a + h * b for a, b in zip(y, k3)])
        y = [a + h / 6 * (b + 2 * c + 2 * e + g) for a, b, c, e, g in zip(y, k1, k2, k3, k4)]
    return y


W, g = 2 * pi / 86164, 9.8
v('rotation', W, 7.292e-5)


def terre(lam):
    def f(s):
        x, y, z, vx, vy, vz = s
        return [vx, vy, vz, 2 * W * (vy * sin(lam) - vz * cos(lam)), -2 * W * vx * sin(lam), -g + 2 * W * vx * cos(lam)]
    return f


# M10.1
lam = radians(43)
s = rk4(terre(lam), [0, 0, 0, 0, 1000.0, 0], .1)
v('10.1 x', s[0], W * sin(lam) * 100 ** 2 / 1000, 2e-3)
v('10.1 x valeur', s[0], 4.97e-4, 2e-3)
v('10.1 z', s[2], -.049, 2e-3)
# M10.2
v('10.2 vmax', .01 * g / (2 * W), 672, 2e-3)
h, lam = 100.0, radians(45)
T = sqrt(2 * h / g)
s = rk4(terre(lam), [0, 0, h, 0, 0, 0], T)
v('10.2 x', s[0], W * g * cos(lam) * T ** 3 / 3, 2e-3)
# M10.3 : champ de marée au premier ordre
K, M, d, r = 1.0, 5.0, 100.0, .1
v('10.3 marée', K * M / d ** 2 - K * M / (d + r) ** 2, 2 * K * M * r / d ** 3, 3e-3)
# M10.4
m, V, lam = 5e4, 300 / 3.6, radians(45)
v('10.4 FH', 2 * m * W * V * sin(lam), 430, 2e-3)
v('10.4 FV', m * g - 2 * m * W * V * cos(lam), 489570, 1e-4)
# M10.5
w, Wp, xm, t = .5, .02, 1.0, 17.0
f = lambda s: [s[2], s[3], -w * w * s[0] + 2 * Wp * s[3], -w * w * s[1] - 2 * Wp * s[2]]
s = rk4(f, [xm, 0, 0, 0], t)
wa = sqrt(w * w + Wp * Wp)
z = complex(cos(Wp * t), -sin(Wp * t)) * complex(cos(wa * t), Wp / wa * sin(wa * t)) * xm
v('10.5 x', s[0], z.real, 1e-4)
v('10.5 y', s[1], z.imag, 1e-4)
v('10.5 pulsation', sqrt(g / 67), .3825, 1e-3)
v('10.5 Paris', 86164 / sin(radians(43 + 35 / 60)) / 3600, 34.72, 1e-3)

print('%d contrôles réussis, %d échec(s)' % (ok, ko))
