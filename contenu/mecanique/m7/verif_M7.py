# -*- coding: utf-8 -*-
"""Contrôles numériques des corrigés M7.1 à M7.8."""
from math import pi, sqrt, cos, acos, exp

ok = ko = 0


def v(nom, a, b, tol=2e-3):
    global ok, ko
    if abs(a - b) <= tol * max(abs(b), 1e-12):
        ok += 1
    else:
        ko += 1
        print('ÉCHEC', nom, a, b)


# M7.1
RT, hA, hP = 6400.0, 350.0, 200.0
rA, rP = RT + hA, RT + hP
a, c = (rA + rP) / 2, (rA - rP) / 2
e, b, p = c / a, sqrt(a * a - c * c), 2 * rA * rP / (rA + rP)
v('a', a, 6675); v('c', c, 75); v('e', e, 0.011236); v('b', b, 6674.58, 1e-5); v('p', p, 6674.16, 1e-5)
v('p=a(1-e2)', a * (1 - e * e), p, 1e-9)

# M7.2
GM = 6.67e-11 * 6.02e24
m, r0, v1 = 2000.0, 6580e3, 14e3
v0 = sqrt(GM / r0)
v('v0', v0, 7812)
v('E0', -GM * m / (2 * r0), -6.10e10)
E1 = 0.5 * m * v1 ** 2 - GM * m / r0
v('E1', E1, 7.40e10)
L = m * r0 * v1
v('L', L, 1.842e14)
p = L ** 2 / (GM * m ** 2)
v('p', p, 21134e3); v('e', p / r0 - 1, 2.21)

# M7.3 : d racine de d2 + 2 mu d - b2 = 0
GMv = 3.0; b = 5.0
d = -GMv + sqrt(GMv ** 2 + b * b)
v1_ = b / d
v('énergie', 0.5 * v1_ ** 2 - GMv / d, 0.5)
R = 2.0
blim = R * sqrt(1 + 2 * GMv / R)
v('b limite', -GMv + sqrt(GMv ** 2 + blim ** 2), R)

# M7.4
g, R, h, dh = 9.8, 6400e3, 500e3, -1.0
V = sqrt(g * R ** 2 / (R + h))
v('v', V, 7627)
dv = -V * dh / (2 * (R + h))
v('dv', dv, 5.53e-4)
v('dv num', sqrt(g * R ** 2 / (R + h + dh)) - V, dv, 1e-3)

# M7.5
GM = 6.67e-11 * 6e24
r, D = 7000e3, 1000.0
V = sqrt(GM / r); T = 2 * pi * r / V
v('V', V, 7561); v('T', T, 5817)
v('dv', -D / (3 * T), -0.0573)
# période de l'orbite modifiée en apogée
def periode(rr, vit):
    a = 1 / (2 / rr - vit ** 2 / GM)
    return 2 * pi * sqrt(a ** 3 / GM), a


T1, a1 = periode(r, V - D / (3 * T))
v('période B', T - T1, D / V, 2e-3)
v('écart en P (2)', r - (2 * a1 - r), 212.2)
x = D / (6 * pi)
T2, a2 = periode(r - x, V)
v('x', x, 53.05); v('période objet', T - T2, D / V, 2e-3)
v('écart en P (3)', r - (2 * a2 - (r - x)), 159.2)

# M7.6 : durée de chute et spirale
GM, RT, h, lam = 4e14, 6400e3, 300e3, 1e-7
vi, vf = sqrt(GM / (RT + h)), sqrt(GM / RT)
tau = (1 / lam) * (1 / vi - 1 / vf)
v('tau', tau, (sqrt((RT + h) / GM) - sqrt(RT / GM)) / lam, 1e-9)
V = vi; t = 0.0; dt = tau / 200000
while t < tau - dt / 2:
    k1 = lam * V * V
    k2 = lam * (V + k1 * dt / 2) ** 2
    V += k2 * dt; t += dt
v('vitesse finale', V, vf, 1e-4)
r0, Dh = RT + h, -100.0
al = -Dh / (2 * pi * r0)
v('r après un tour', r0 * exp(-2 * pi * al), r0 + Dh, 1e-9)
N = 20000
D = sum(r0 * exp(-al * (k + .5) * 2 * pi / N) * sqrt(1 + al ** 2) * 2 * pi / N for k in range(N))
v('D', D, 2 * pi * r0 * (1 - pi * al), 1e-7)

# M7.7
G, M, R0 = 6.67e-11, 2.0e30, 150e9
V0 = sqrt(G * M / R0)
v('E comète', 0.5 * (2 * V0) ** 2 - G * M / (R0 / 2), 0.0) if False else v('E comète', 0.5 * (2 * V0) ** 2 / (G * M / (R0 / 2)), 1.0)
a = 76 ** (2 / 3)
e = 1 - 0.6 / a
v('a Halley', a, 17.94); v('e', e, 0.9666, 1e-4); v('p', 0.6 * (1 + e), 1.180, 1e-3)

# M7.8
R, h, H, T = 6400.0, 500.0, 36000.0, 86164.0
rP, rA = R + h, R + H
e = (rA - rP) / (rA + rP); p = 2 * rA * rP / (rA + rP); a = (rA + rP) / 2
v('e', e, 0.7201, 1e-4); v('p', p, 11868, 1e-4); v('a', a, 24650)
Th = T * (a / rA) ** 1.5
v('Th', Th / 3600, 10.61)
th2, th1 = acos((1 - p / 28000) / e), acos((1 - p / 8400) / e)
v('theta1', th1 * 180 / pi, 125.0, 2e-3); v('theta2', th2 * 180 / pi, 36.9, 2e-3)
N = 20000
A = sum(0.5 * (p / (1 - e * cos(th2 + (k + .5) * (th1 - th2) / N))) ** 2 * (th1 - th2) / N for k in range(N))
Ae = pi * p ** 2 / (1 - e * e) ** 1.5
print('A = %.4g km2 ; Ae = %.4g km2 ; 2A/Ae = %.4f ; t0 = %.3f h' % (A, Ae, 2 * A / Ae, 2 * A / Ae * Th / 3600))
v('A', A, 2.0e8, 3e-2)
v('rho', 400e6 / Ae, 0.302, 3e-3)

print('%d contrôles réussis, %d échec(s)' % (ok, ko))
