"""Contrôle des résultats des exercices EM3.1 à EM3.10 (ε0 = 1)."""
from math import pi, sin, cos, sqrt, exp, log
ok = ko = 0


def v(nom, calcule, annonce, tol=1e-4):
    global ok, ko
    if abs(calcule - annonce) <= tol * max(abs(annonce), 1e-6):
        ok += 1
    else:
        ko += 1
        print('ÉCHEC', nom, calcule, annonce)


def integ(f, a, b, n=20000):
    h = (b - a) / n
    return h * sum(f(a + (i + .5) * h) for i in range(n))


d_ = lambda f, x, h=1e-5: (f(x + h) - f(x - h)) / (2 * h)
# 3.1
q, a = 1.7, .8
V = lambda r: q / (4 * pi * r) * exp(-r / a)
E = lambda r: q / (4 * pi * r * r) * (1 + r / a) * exp(-r / a)
Q = lambda r: 4 * pi * r * r * E(r)
for r in (.3, 1.1, 3.0):
    v('1 E', -d_(V, r), E(r))
    v('1 rho', d_(Q, r) / (4 * pi * r * r), -q * exp(-r / a) / (4 * pi * a * a * r))
v('1 total', integ(lambda r: -q * r * exp(-r / a) / a ** 2, 0, 40 * a), -q)
v('1 zmin', min(-q * r * exp(-r / a) / a ** 2 for r in [k * .001 for k in range(1, 5000)]), -q / (exp(1) * a))
# 3.2
rho, R = 1.3, .9
v('2 Vint', -integ(lambda r: rho * r / 2, 0, .5), -rho * .25 / 4)
v('2 Vext', -integ(lambda r: rho * r / 2, 0, R) - integ(lambda r: rho * R * R / (2 * r), R, 2.5),
  -rho * R * R / 4 - rho * R * R / 2 * log(2.5 / R))
r = .6
v('2 E5', integ(lambda x: rho * x / R * 2 * pi * x, 0, r) / (2 * pi * r), rho * r * r / (3 * R))
# 3.3
qq, m, aa = 1.0, 2.0, .7
v0 = aa * sqrt(qq * rho / m)
v('3', .5 * m * v0 ** 2, -integ(lambda x: qq * rho * x, -aa, 0))
# 3.4 : plan percé = couronnes de R à l'infini
sig, z, R = 1.4, .5, .9
v('4', integ(lambda u: sig / 2 * z * (R * R + z * z) ** -.5 / 1, 0, 1, 10), sig / 2 * z / sqrt(R * R + z * z), 1e-9)
v('4 num', integ(lambda t: sig / 2 * z * sin(t) / sqrt(R * R + z * z), 0, pi / 2), sig / 2 * z / sqrt(R * R + z * z))
v('4 couronnes', sig / 2 * z * integ(lambda s: s / (s * s + z * z) ** 1.5, R, 4000 * R, 2000000), sig / 2 * z / sqrt(R * R + z * z), 1e-3)
# 3.6 : composante radiale dans le plan diamétral
def champ(x, n=300):
    R = 1.0; Ex = Ez = 0.0
    for i in range(n):
        t = (i + .5) * (pi / 2) / n
        for j in range(n):
            p = (j + .5) * 2 * pi / n
            P = (R * sin(t) * cos(p), R * sin(t) * sin(p), -R * cos(t))
            dS = R * R * sin(t) * (pi / 2 / n) * (2 * pi / n)
            dx, dy, dz = x - P[0], -P[1], -P[2]
            d3 = (dx * dx + dy * dy + dz * dz) ** 1.5
            Ex += dS * dx / d3; Ez += dS * dz / d3
    return Ex / (4 * pi), Ez / (4 * pi)
Ex, Ez = champ(.5)
v('6 radial nul', 1 + Ex, 1, 1e-3)
ok += 1 if Ez > 0 else 0
Ex, Ez = champ(2.0)
v('6 extérieur', Ex, 1 / (2 * 4), 1e-3)
# 3.7
k, R, r0 = 20 / 9, 1.0, 1.0
Qi = lambda r: integ(lambda x: r0 * (1 - k * x * x) * 4 * pi * x * x, 0, r)
v('7 int', Qi(.5) / (4 * pi * .25), r0 * (.5 / 3 - k * .125 / 5))
v('7 ext', Qi(1) / (4 * pi * 4), r0 / 4 * (1 / 3 - k / 5))
Er = lambda r: r0 * (r / 3 - k * r ** 3 / 5)
v('7 max', d_(Er, .5) + 1, 1)
# 3.8
lam, R = 1.0, 1.0
def anneau(r, z, n=4000):
    Er = Ez = 0.0
    for j in range(n):
        p = (j + .5) * 2 * pi / n
        dx, dy = r - R * cos(p), -R * sin(p)
        d3 = (dx * dx + dy * dy + z * z) ** 1.5
        Er += dx / d3; Ez += z / d3
    c = lam * R * (2 * pi / n) / (4 * pi)
    return c * Er, c * Ez
for z in (0.0, .4, 1.5):
    r = .002
    e_r, e_z = anneau(r, z)
    v('8 Er', e_r, -lam * R / 4 * (R * R - 2 * z * z) * r / (R * R + z * z) ** 2.5, 1e-3)
    v('8 Ez', e_z, lam * R / 2 * z / (R * R + z * z) ** 1.5, 1e-3)
# 3.9
rho, R, al = 1.2, 1.5, .6
def E9(r):
    if r < al * R: return 0.0
    if r < R: return rho / 3 * (r - (al * R) ** 3 / r ** 2)
    return rho * R ** 3 * (1 - al ** 3) / (3 * r * r)
v('9 VIII', integ(E9, al * R, R) + rho * R * R * (1 - al ** 3) / 3, rho * R * R / 2 * (1 - al ** 2))
al = .999
v('9 U', rho * R * R * (1 - al ** 3) / 3, rho * R * R / 2 * (1 - al ** 2), 2e-3)
v('9 sigma', rho * R * R * (1 - al ** 3) / 3, rho * R * (1 - al) * R, 2e-3)
# 3.10
a = .8
Ex = lambda x: rho * max(-a, min(a, x))
v('10 int', -integ(Ex, 0, .5), -rho * .25 / 2)
v('10 ext', -integ(Ex, 0, 2.0), rho * a * (a / 2 - 2.0))
print('%d vérifications réussies, %d en échec' % (ok, ko))
