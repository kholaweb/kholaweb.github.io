"""Contrôle des résultats des exercices EM5.1 à EM5.7 par intégration numérique."""
from math import pi, sin, cos, sqrt, exp, atan2, asin, hypot
ok = ko = 0


def v(nom, calcule, annonce, tol=1e-5):
    global ok, ko
    if abs(calcule - annonce) <= tol * max(abs(annonce), 1):
        ok += 1
    else:
        ko += 1
        print('ÉCHEC', nom, calcule, annonce)


def rk(f, s, T, n=4000):
    h = T / n
    for _ in range(n):
        k1 = f(s)
        k2 = f([a + h / 2 * b for a, b in zip(s, k1)])
        k3 = f([a + h / 2 * b for a, b in zip(s, k2)])
        k4 = f([a + h * b for a, b in zip(s, k3)])
        s = [a + h / 6 * (b + 2 * c + 2 * d + e) for a, b, c, d, e in zip(s, k1, k2, k3, k4)]
    return s


# 5.1 : oscillateur de Lorentz dans un champ magnétique, électron (q = -e)
w0, wc = 50.0, 3.0
wL = wc / 2
wp = sqrt(w0 * w0 + wL * wL)
O1, O2 = wp - wL, -(wp + wL)
for O in (O1, O2):
    v('1 solution circulaire', -O * O - wc * O + w0 * w0, 0.0, 1e-9)


def f51(s):
    x, z, vx, vz = s
    # m a = -k OM - e v ∧ B, B = B e_y : e_x∧e_y = e_z, e_z∧e_y = -e_x
    return [vx, vz, -w0 * w0 * x + wc * vz, -w0 * w0 * z - wc * vx]


for T in (.1, .7, 2.0):
    x, z, vx, vz = rk(f51, [1.0, 0.0, 0.0, 0.0], T, 20000)
    xa = cos(wL * T) * cos(wp * T) + wL / wp * sin(wL * T) * sin(wp * T)
    za = -sin(wL * T) * cos(wp * T) + wL / wp * cos(wL * T) * sin(wp * T)
    v('1 x(t)', x, xa, 1e-5); v('1 z(t)', z, za, 1e-5)
    v('1 énergie conservée', (vx * vx + vz * vz + w0 * w0 * (x * x + z * z)) / (w0 * w0), 1.0, 1e-6)
eem, B, lam0, cel = 1.76e11, 1.0, 500e-9, 3.0e8
wL = eem * B / 2
df = wL / (2 * pi)
v('1 Δf = 14 GHz', df / 1e10, 1.40, 3e-3)
v('1 Δλ = 0,012 nm', lam0 ** 2 * df / cel * 1e9, .01167, 3e-3)
v('1 quart de tour 18 ps', pi / 2 / wL * 1e12, 17.85, 3e-3)
v('1 nombre d\'oscillations', cel / lam0 * pi / 2 / wL / 1e4, 1.071, 3e-3)

# 5.2 et 5.4
v0, tau, w = 1.3, .7, 4.0
f = lambda s: [s[2], s[3], -s[2] / tau + w * s[3], -s[3] / tau - w * s[2]]
xl, yl = v0 * tau / (1 + (w * tau) ** 2), -w * v0 * tau ** 2 / (1 + (w * tau) ** 2)
s = rk(f, [0, 0, v0, 0], 25 * tau, 40000)
v('2 xinf', s[0], xl); v('2 yinf', s[1], yl)
t = 1.1
s = rk(f, [0, 0, v0, 0], t)
r0 = v0 * tau / sqrt(1 + (w * tau) ** 2)
v('2 r', hypot(s[0] - xl, s[1] - yl), r0 * exp(-t / tau))
a0, a1 = atan2(-yl, -xl), atan2(s[1] - yl, s[0] - xl)
v('2 theta horaire', cos(a0 - a1 - w * t), 1); v('2 sens', sin(a0 - a1 - w * t) + 1, 1)
v('4 vx', s[2], v0 * exp(-t / tau) * cos(w * t)); v('4 vy', s[3], -v0 * exp(-t / tau) * sin(w * t))
# 5.3 : cycloïde (q/m = 2, B = 1.5, E = .8)
g, B, E = 2.0, 1.5, .8
w = g * B; R = E / (B * w)
s = rk(lambda s: [s[2], s[3], w * s[3], g * E - w * s[2]], [0, 0, 0, 0], t)
v('3 x', s[0], R * (w * t - sin(w * t))); v('3 y', s[1], R * (1 - cos(w * t)))
v('3 v', hypot(s[2], s[3]), 2 * E / B * abs(sin(w * t / 2)))
# 5.5
for q in (1.0, -1.0):
    s = rk(lambda s: [s[2], s[3], q * 3 * s[3], -q * 3 * s[2]], [0, 0, 2, 0], .9)
    v('5 x', s[0], 2 / (q * 3) * sin(q * 3 * .9)); v('5 y', s[1], 2 / (q * 3) * (cos(q * 3 * .9) - 1))
v('5 b/a', 2 * pi / sqrt(10), 1.99, 3e-3)
# 5.6 : électron, B selon y ; force -e v^B
eB_m, v0, L = 2.0, 3.0, 1.0
rho = v0 / eB_m
# état (x, z, vx, vz) : v^B pour B = u_y vaut (-vz, 0, vx)
f = lambda s: [s[2], s[3], eB_m * s[3], -eB_m * s[2]]
ts = asin(L / rho) / eB_m
s = rk(f, [0, 0, 0, v0], ts)
v('6 sortie', s[1], L); v('6 déviation', atan2(s[2], s[3]), asin(L / rho)); v('6 x', s[0], rho * (1 - cos(eB_m * ts)))
# 5.7
R, w, al = 1.0, 2.0, pi / 3
for beta in (.35, 1.0001, 3.0):
    v0 = beta * R * w
    ts = atan2(2 * beta * cos(al), beta ** 2 - 1) / w
    s = rk(lambda s: [s[2], s[3], -w * w * s[0], -w * w * s[1]], [R, 0, -v0 * cos(al), v0 * sin(al)], ts)
    v('7 sortie r = R', hypot(s[0], s[1]), R)
    mi = rk(lambda s: [s[2], s[3], -w * w * s[0], -w * w * s[1]], [R, 0, -v0 * cos(al), v0 * sin(al)], ts / 2)
    v('7 à l\'intérieur', float(hypot(mi[0], mi[1]) < R), 1.0)
for beta, attendu in ((1e-4, pi), (1e4, pi - 2 * al)):
    ts = atan2(2 * beta * cos(al), beta ** 2 - 1)
    v('7 angle de sortie', atan2(beta * sin(al) * sin(ts), cos(ts) - beta * cos(al) * sin(ts)), attendu, 1e-3)
print('%d vérifications réussies, %d en échec' % (ok, ko))

# EM5.7 : angle de sortie (figures)
import math
def _sortie(beta, al=math.radians(60)):
    ts = math.atan2(2 * beta * math.cos(al), beta * beta - 1)
    x, y = math.cos(ts) - beta * math.cos(al) * math.sin(ts), beta * math.sin(al) * math.sin(ts)
    assert abs(x * x + y * y - 1) < 1e-9
    return math.degrees(math.atan2(y, x))
assert abs(_sortie(1e-6) - 180) < .01 and abs(_sortie(1e6) - 60) < .01 and abs(_sortie(1) - 120) < 1e-9
assert all(_sortie(b / 10) > _sortie((b + 1) / 10) for b in range(1, 100))
print('EM5.7 angle de sortie : contrôlé')
