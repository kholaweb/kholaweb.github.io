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

# M7.8 (réécrit) : vitesses, dérive en longitude, fraction du temps, relèvement du périgée
def _m7_8():
    import math, os, sys
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'scripts'))
    from math import cos, sin, sqrt, exp, pi, log, atan, atan2
    def proche(nom, a, b, tol=1e-6):
        vrai(nom, abs(a - b) <= tol * max(1, abs(b)), '%r / %r' % (a, b))
    def rk4(f, y, t1, n=4000):
        h, t = t1 / n, 0.0
        for _ in range(n):
            k1 = f(t, y)
            k2 = f(t + h / 2, [u + h / 2 * k for u, k in zip(y, k1)])
            k3 = f(t + h / 2, [u + h / 2 * k for u, k in zip(y, k2)])
            k4 = f(t + h, [u + h * k for u, k in zip(y, k3)])
            y = [u + h / 6 * (a + 2 * b + 2 * c + d) for u, a, b, c, d in zip(y, k1, k2, k3, k4)]
            t += h
        return y
    def vrai(nom, cond, detail=''):
        global ok, ko
        if cond:
            ok += 1
        else:
            ko += 1; print('ÉCHEC', nom, detail)
    GM, RT, T_ = 3.99e14, 6.4e6, 86164.0
    rP, rA = RT + 5.0e5, RT + 3.6e7
    a_, e_ = (rP + rA) / 2, (rA - rP) / (rA + rP)
    vP = sqrt(2 * GM * rA / (rP * (rP + rA))); vA = vP * rP / rA
    proche('M7.8 énergie', vP**2 / 2 - GM / rP, vA**2 / 2 - GM / rA)
    vrai('M7.8 vitesses', round(vP / 1e3, 2) == 9.97 and round(vA / 1e3, 2) == 1.62, (vP, vA))
    C, Om = rP * vP, 2 * pi / T_
    wP, wA = C / rP**2, C / rA**2
    vrai('M7.8 wP > Om > wA', wP > Om > wA, (wP, Om, wA))
    rs = sqrt(C / Om)
    vrai('M7.8 r*', round(rs / 1e6, 1) == 30.7, rs)
    vrai('M7.8 wA/Om', round(wA / Om, 2) == 0.52, wA / Om)
    Th = 2 * pi * sqrt(a_**3 / GM)
    vrai('M7.8 période', round(Th / 3600, 2) == 10.69, Th / 3600)
    # fraction au-delà de r = a : intégration numérique de dt = r^2 dθ / C
    p_ = a_ * (1 - e_**2)
    n, tot, loin = 200000, 0.0, 0.0
    for i in range(n):
        th = 2 * pi * (i + .5) / n
        r = p_ / (1 - e_ * cos(th))
        dt = r * r / C * 2 * pi / n
        tot += dt; loin += dt if r > a_ else 0
    proche('M7.8 période intégrée', tot, Th, 1e-6)
    proche('M7.8 fraction', loin / tot, 0.5 + e_ / pi, 1e-4)
    vrai('M7.8 e et fraction', round(e_, 3) == 0.720 and round(0.5 + e_ / pi, 3) == 0.729, (e_, 0.5 + e_ / pi))
    vrai('M7.8 durées', round((0.5 + e_ / pi) * Th / 3600, 1) == 7.8, (0.5 + e_ / pi) * Th / 3600)
    rP2 = RT + 2.0e6
    vA2 = sqrt(2 * GM * rP2 / (rA * (rA + rP2)))
    vP2 = vA2 * rA / rP2
    proche('M7.8 nouvel orbite : énergie', vP2**2 / 2 - GM / rP2, vA2**2 / 2 - GM / rA)
    vrai('M7.8 delta v', round(vA2 - vA) == 141, vA2 - vA)


_m7_8()


print('%d contrôles réussis, %d échec(s)' % (ok, ko))
