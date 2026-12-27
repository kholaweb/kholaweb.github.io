"""Contrôle des résultats des exercices M11.1 à M11.9."""
import math
from math import pi, sin, cos, sqrt, exp, tan, atan

ok = ko = 0


def verifie(nom, a, b, tol=1e-6):
    global ok, ko
    if abs(a - b) <= tol * max(1.0, abs(b)):
        ok += 1
    else:
        ko += 1
        print('ÉCHEC', nom, a, b)


def rk4(f, y, t, dt, n):
    for _ in range(n):
        k1 = f(t, y)
        k2 = f(t + dt / 2, [a + dt / 2 * k for a, k in zip(y, k1)])
        k3 = f(t + dt / 2, [a + dt / 2 * k for a, k in zip(y, k2)])
        k4 = f(t + dt, [a + dt * k for a, k in zip(y, k3)])
        y = [a + dt / 6 * (p + 2 * q + 2 * r + s) for a, p, q, r, s in zip(y, k1, k2, k3, k4)]
        t += dt
    return y


# M11.1 : équations exactes (Lagrange) et petites oscillations
m1, m2, l, g = 1.3, .7, .9, 9.81


def f1(t, y):
    x, th, vx, w = y
    # (m1+m2) ax + m2 l cos th aw = m2 l w^2 sin th ; cos th ax + l aw = -g sin th
    a, b, c, d = m1 + m2, m2 * l * cos(th), cos(th), l
    e, h = m2 * l * w * w * sin(th), -g * sin(th)
    det = a * d - b * c
    return [vx, w, (e * d - b * h) / det, (a * h - c * e) / det]


def energie(y):
    x, th, vx, w = y
    return .5 * (m1 + m2) * vx ** 2 + m2 * l * vx * w * cos(th) + .5 * m2 * l * l * w * w - m2 * g * l * cos(th)


y0 = [0, .8, 0, 0]
y = rk4(f1, y0, 0, 1e-4, 17000)
x, th, vx, w = y
verifie('quantité de mouvement', (m1 + m2) * vx + m2 * l * w * cos(th), 0, 1e-8)
verifie('énergie réduite', .5 * m2 * l * l * w * w * (m1 + m2 * sin(th) ** 2) / (m1 + m2) - m2 * g * l * cos(th), energie(y0), 1e-8)
th0 = .01
om = sqrt(g * (m1 + m2) / (l * m1))
y = rk4(f1, [0, th0, 0, 0], 0, 1e-4, int(.7 / 1e-4))
verifie('theta petit', y[1], th0 * cos(om * .7), 1e-5)
verifie('x petit', y[0], m2 * l * th0 / (m1 + m2) * (1 - cos(om * .7)), 1e-6)

# M11.2 : équations de Newton avec la tension du fil
m1, m2, k = .8, .35, 40.0
# m2 z2'' = T - m2 g ; m1 z1'' = -k (z1 - z0) - m1 g - 2 T ; z2'' = 2 z1''
def a1(z):
    return (-k * z - m1 * g - 2 * m2 * g) / (m1 + 4 * m2)


zeq = -g * (m1 + 2 * m2) / k
verifie('équilibre', a1(zeq), 0)
T = 2 * pi * sqrt((m1 + 4 * m2) / k)
y = rk4(lambda t, y: [y[1], a1(y[0])], [zeq + .05, 0], 0, T / 4000, 4000)
verifie('période', y[0], zeq + .05)

# M11.3 : sommation directe
m, l, w = 1.7, .6, 2.3
h = l / sqrt(2)
pts = [(0, 0), (-h, -h), (0, -2 * h), (h, -h)]
v = [(-w * y, w * x) for x, y in pts]
px, py = sum(m * a for a, b in v), sum(m * b for a, b in v)
verifie('px', px, 2 * sqrt(2) * m * w * l)
verifie('py', py, 0)
verifie('L_A', sum(m * (x * vy - y * vx) for (x, y), (vx, vy) in zip(pts, v)), 4 * m * l * l * w)
verifie('Ec', sum(.5 * m * (a * a + b * b) for a, b in v), 2 * m * l * l * w * w)

# M11.5 : intégration numérique de la chute
G, M, m, r0 = 1.0, 3.0, 1.0, 2.0
n = 200000
s = 0.0
for i in range(n):
    th = (i + .5) * (pi / 2) / n
    r = r0 * sin(th) ** 2
    dr = 2 * r0 * sin(th) * cos(th) * (pi / 2) / n
    s += dr / sqrt(2 * G * (M + m) * (1 / r - 1 / r0))
verifie('t0', s, pi * sqrt(r0 ** 3 / (8 * G * (M + m))), 1e-5)

# M11.6 et M11.9 : diffusion, intégration de la trajectoire
K, mm, v0, b = 1.0, 2.0, 1.3, .7


def f6(t, y):
    X, Y, VX, VY = y
    r3 = (X * X + Y * Y) ** 1.5
    return [VX, VY, K * X / (mm * r3), K * Y / (mm * r3)]


D = 2 * atan(K / (mm * v0 * v0 * b))
X0 = 4000.0
# vitesse et paramètre d'impact corrigés du départ à distance finie
y = [X0, b, -v0, 0.0]
dt = 0.02
t = 0.0
while True:
    y = rk4(f6, y, t, dt if abs(y[0]) < 40 else 1.0, 1)
    t += dt
    if y[0] < 0 and sqrt(y[0] ** 2 + y[1] ** 2) > X0:
        break
verifie('déviation', math.atan2(y[3], -y[2]), D, 1e-3)
p = mm * b * b * v0 * v0 / K
e = 1 / sin(D / 2)
verifie('b et p', p * tan(D / 2), b)
verifie('e', e, sqrt(1 + (p / b) ** 2))
phi = (pi - D) / 2
verifie('asymptote entrante', e * cos(phi), 1)
verifie('asymptote sortante', e * cos(pi - D - phi), 1)

# M11.7 : vecteur de Runge-Lenz constant et orbite
mu, k = .8, -2.0


def f7(t, y):
    X, Y, VX, VY = y
    r3 = (X * X + Y * Y) ** 1.5
    return [VX, VY, k * X / (mu * r3), k * Y / (mu * r3)]


def runge(y):
    X, Y, VX, VY = y
    L = mu * (X * VY - Y * VX)
    r = sqrt(X * X + Y * Y)
    return (VY * L + k * X / r, -VX * L + k * Y / r), L


y0 = [1.0, 0.0, .3, 1.4]
R0, L = runge(y0)
y = rk4(f7, y0, 0, 1e-4, 30000)
R1, _ = runge(y)
verifie('Rx', R1[0], R0[0])
verifie('Ry', R1[1], R0[1])
Rn = math.hypot(*R0)
th = math.atan2(y[1], y[0]) - math.atan2(R0[1], R0[0])
p, e = L * L / (mu * abs(k)), Rn / abs(k)
verifie('orbite', math.hypot(y[0], y[1]), p / (1 + e * cos(th)))

# M11.8 : Morse
A, a, r0, mu = 2.0, 1.5, 1.0, .4
Ep = lambda r: A * (1 - exp(-a * (r - r0))) ** 2
for r in (.8, 1.2, 2.0):
    verifie('force', -(Ep(r + 1e-6) - Ep(r - 1e-6)) / 2e-6, -2 * a * A * (1 - exp(-a * (r - r0))) * exp(-a * (r - r0)), 1e-6)
T = 2 * pi / (a * sqrt(2 * A / mu))
y = rk4(lambda t, y: [y[1], -2 * a * A * (1 - exp(-a * y[0])) * exp(-a * y[0]) / mu], [1e-4, 0], 0, T / 4000, 4000)
verifie('fréquence', y[0], 1e-4, 1e-4)

# Depuis la distance Terre-Soleil (GM du Soleil, unités SI), en jours
verifie('65 jours', round(pi * sqrt(1.496e11 ** 3 / (8 * 1.327e20)) / 86400), 65)

# M11.9 : la loi de Rutherford
d0 = 2 * 79 * 1.44 / 5.0                      # fm
verifie('M11.9 distance minimale', d0, 45.504, 1e-4)
for phi_ in (.4, 1.2, 2.5):
    k_, m_, v_ = 1.7, 2.0, 1.3
    b_ = k_ / (m_ * v_ * v_ * tan(phi_ / 2))
    psi0 = (pi - phi_) / 2
    N = 4000
    I = sum(cos(-psi0 + 2 * psi0 * (i + .5) / N) for i in range(N)) * 2 * psi0 / N
    verifie('M11.9 intégrale de la force', k_ / (b_ * v_) * I, 2 * m_ * v_ * sin(phi_ / 2), 1e-6)
    dpx, dpy = m_ * v_ * (cos(phi_) - 1), m_ * v_ * sin(phi_)
    verifie('M11.9 norme', sqrt(dpx ** 2 + dpy ** 2), 2 * m_ * v_ * sin(phi_ / 2))
    verifie('M11.9 direction', math.atan2(dpy, dpx), (pi + phi_) / 2)
sig = pi * (d0 / 2) ** 2 * 1e-30
verifie('M11.9 section (1e-27)', sig / 1e-27, 1.626, 1e-3)
f_ = 5.9e28 * 0.40e-6 * sig
verifie('M11.9 fraction (1e-5)', f_ / 1e-5, 3.838, 1e-3)
assert 25500 < 1 / f_ < 26500
verifie('M11.9 rapport 60/90', tan(pi / 4) ** 2 / tan(pi / 6) ** 2, 3)

print('%d contrôles réussis, %d échec(s)' % (ok, ko))
