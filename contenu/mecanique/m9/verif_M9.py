# -*- coding: utf-8 -*-
"""Contrôles numériques des corrigés M9.1 à M9.22."""
from math import sin, cos, tan, atan, acos, pi, sqrt, cosh, sinh, exp

ok = ko = 0
H = 1e-4


def v(nom, a, b, tol=1e-4):
    global ok, ko
    a = a if isinstance(a, (list, tuple)) else [a]
    b = b if isinstance(b, (list, tuple)) else [b]
    if all(abs(x - y) <= tol * (1 + abs(y)) for x, y in zip(a, b)):
        ok += 1
    else:
        ko += 1
        print('ÉCHEC', nom, a, b)


def d1(f, t):
    return (f(t + H) - f(t - H)) / (2 * H)


def d2(f, t):
    return (f(t + H) - 2 * f(t) + f(t - H)) / H ** 2


def rk4(f, y, t0, t1, n=20000):
    h = (t1 - t0) / n
    t = t0
    for _ in range(n):
        k1 = f(t, y)
        k2 = f(t + h / 2, [a + h / 2 * b for a, b in zip(y, k1)])
        k3 = f(t + h / 2, [a + h / 2 * b for a, b in zip(y, k2)])
        k4 = f(t + h, [a + h * b for a, b in zip(y, k3)])
        y = [a + h / 6 * (b + 2 * c + 2 * e + g) for a, b, c, e, g in zip(y, k1, k2, k3, k4)]
        t += h
    return y


g = 9.8
# M9.2
Q, S0 = 1.0, 1.0
Em = lambda u, Q: S0 * u * u / sqrt((1 - u * u) ** 2 + u * u / Q ** 2)
for Q in (1.0, 2.0, .9):
    um = 1 / sqrt(1 - 1 / (2 * Q * Q))
    v('9.2 extremum', d1(lambda u: Em(u, Q), um), 0.0)
    v('9.2 max', Em(um, Q), S0 * Q / sqrt(1 - 1 / (4 * Q * Q)))
v('9.2 Q=1', Em(sqrt(2), 1.0), 1.1547)
# M9.3
w, r0 = 2.0, .5
r = lambda t: r0 * cosh(w * t)
x = lambda t: r(t) * cos(w * t)
y = lambda t: r(t) * sin(w * t)
for t in (.3, .8):
    ax, ay = d2(x, t), d2(y, t)
    radial = ax * cos(w * t) + ay * sin(w * t)
    ortho = -ax * sin(w * t) + ay * cos(w * t)
    v('9.3 radial', radial, 0.0, 1e-3)
    v('9.3 R', sqrt(ortho ** 2 + g * g), sqrt(g * g + 4 * w ** 4 * (r(t) ** 2 - r0 ** 2)))
# M9.4
K, m, l0, x0, t = 30.0, 1.0, .4, .6, .7
for w in (2.0, 7.0):
    num = rk4(lambda t, y: [y[1], w * w * y[0] - K / m * (y[0] - l0)], [x0, 0.0], 0, t)[0]
    xe = K * l0 / (K - m * w * w)
    ana = xe + (x0 - xe) * (cos(sqrt(K / m - w * w) * t) if K > m * w * w else cosh(sqrt(w * w - K / m) * t))
    v('9.4', num, ana)
w = sqrt(K / m)
v('9.4 limite', rk4(lambda t, y: [y[1], w * w * y[0] - K / m * (y[0] - l0)], [x0, 0.0], 0, t)[0], x0 + w * w * l0 * t * t / 2)
# M9.5
al, w, a, t = .7, 4.0, .2, .5
O2 = (w * sin(al)) ** 2
xe = g * cos(al) / O2
v('9.5', rk4(lambda t, y: [y[1], O2 * y[0] - g * cos(al)], [xe + a, 0.0], 0, t)[0], xe + a * cosh(sqrt(O2) * t))
# M9.7
r0, w, t = 1.0, 2.0, .6
rr = r0 * sqrt(1 + w * w * t * t)
th = atan(w * t) - w * t
v('9.7 r2(theta+w)', rr ** 2 * (d1(lambda t: atan(w * t) - w * t, t) + w), r0 ** 2 * w)
v('9.7 radial', d2(lambda t: r0 * sqrt(1 + w * w * t * t), t), rr * (d1(lambda t: atan(w * t) - w * t, t) + w) ** 2)
# M9.8
a, d, w = 1.0, .3, 2.5
ts = __import__('math').acosh(a / d) / w
v('9.8', sqrt((d * w * sinh(w * ts)) ** 2 + (a * w) ** 2), w * sqrt(2 * a * a - d * d))
# M9.9
l, X = 1.0, .02
w0 = sqrt(g / l)
for Om in (2.0, 5.0):
    num = rk4(lambda t, y: [y[1], -w0 ** 2 * y[0] + X * Om ** 2 / l * sin(Om * t)], [0.0, 0.0], 0, 1.3)[0]
    ana = X * Om ** 2 / (l * (w0 ** 2 - Om ** 2)) * (sin(Om * 1.3) - Om / w0 * sin(w0 * 1.3))
    v('9.9', num, ana)
num = rk4(lambda t, y: [y[1], -w0 ** 2 * y[0] + X * w0 ** 2 / l * sin(w0 * t)], [0.0, 0.0], 0, 1.3)[0]
v('9.9 résonance', num, X / (2 * l) * (sin(w0 * 1.3) - w0 * 1.3 * cos(w0 * 1.3)))
# M9.10 : accélération absolue
a, w = 1.0, 2.0
R = lambda t: .5 + .3 * t * t
A = lambda t: .2 + .7 * t + .4 * t * t
px = lambda t: a * cos(w * t) + R(t) * cos(w * t + A(t))
py_ = lambda t: a * sin(w * t) + R(t) * sin(w * t + A(t))
t = .6
ax, ay = d2(px, t), d2(py_, t)
phi = w * t + A(t)
rad = ax * cos(phi) + ay * sin(phi)
ort = -ax * sin(phi) + ay * cos(phi)
v('9.10 radial', rad, d2(R, t) - R(t) * (w + d1(A, t)) ** 2 - a * w * w * cos(A(t)))
v('9.10 ortho', ort, R(t) * d2(A, t) + 2 * d1(R, t) * (w + d1(A, t)) + a * w * w * sin(A(t)))
# M9.11 : énergie conservée
R_, w = 1.0, 2.0
E = lambda s: .5 * R_ ** 2 * s[1] ** 2 - w * w * R_ ** 2 * (1 + cos(s[0]))
s = rk4(lambda t, y: [y[1], -w * w * sin(y[0])], [1.0, .5], 0, 2)
v('9.11', E(s), E([1.0, .5]))
# M9.12 : Ep'' aux équilibres
R_, w = 1.0, 5.0
Ep = lambda p: g * R_ * sin(p) - .5 * w * w * R_ ** 2 * cos(p) ** 2
pe = __import__('math').asin(-g / (R_ * w * w))
v('9.12 équilibre', d1(Ep, pe), 0.0)
v('9.12 d2', d2(Ep, pe), w * w * R_ ** 2 * (1 - (g / (R_ * w * w)) ** 2))
v('9.12 bas', d2(Ep, -pi / 2), g * R_ - w * w * R_ ** 2)
# M9.13
m, w, X0 = 1.0, 2.0, .5
T = __import__('math').acosh(2) / w
W = 0.0
n = 20000
for k in range(n):
    t = (k + .5) * T / n
    X = X0 * cosh(w * t)
    Xp = X0 * w * sinh(w * t)
    W += 2 * m * w * Xp * X * w * T / n
v('9.13 travail', W, 3 * m * w * w * X0 ** 2)
v('9.13 Ec', .5 * m * (X0 * w * sinh(w * T)) ** 2, 1.5 * m * w * w * X0 ** 2)
# M9.14
r, Om = 1.0, 4.0
beta = Om ** 2 * r / g
Ep = lambda th: -g * r * cos(th) * (1 - beta / 2 * cos(th))
te = acos(1 / beta)
v('9.14 eq', d1(Ep, te), 0.0)
v('9.14 d2', d2(Ep, te), g * r * (beta - 1 / beta))
# M9.15, M9.16, M9.17
th0, K, m, l0, Om = .6, 50.0, 1.0, .5, 3.0
w02 = K / m
re = (w02 * l0 - g * cos(th0)) / (w02 - Om ** 2 * sin(th0) ** 2)
v('9.16', -w02 * (re - l0) - g * cos(th0) + Om ** 2 * re * sin(th0) ** 2, 0.0)
phi, a, w, t = .5, .7, 2.0, .4
r = lambda t: g * sin(phi) / (w * cos(phi)) ** 2 + .2 * exp(w * cos(phi) * t) + .1 * exp(-w * cos(phi) * t)
P = [lambda t: r(t) * cos(phi), lambda t: a, lambda t: r(t) * sin(phi)]
X = lambda t: P[0](t) * cos(w * t) - a * sin(w * t)
Y = lambda t: P[0](t) * sin(w * t) + a * cos(w * t)
Z = P[2]
e = (cos(phi) * cos(w * t), cos(phi) * sin(w * t), sin(phi))
acc = (d2(X, t), d2(Y, t), d2(Z, t) + g)
v('9.17 projection', sum(i * j for i, j in zip(acc, e)), 0.0)
# M9.18
l, tau, acc_ = 1.0, .1, 1.5
w0 = sqrt(g / l)
r1 = (-1 / tau + sqrt(1 / tau ** 2 - 4 * w0 ** 2)) / 2
r2 = (-1 / tau - sqrt(1 / tau ** 2 - 4 * w0 ** 2)) / 2
ana = -acc_ / g * (1 - (r2 * exp(r1 * .8) - r1 * exp(r2 * .8)) / (r2 - r1))
v('9.18', rk4(lambda t, y: [y[1], -y[1] / tau - w0 ** 2 * y[0] - acc_ / l], [0.0, 0.0], 0, .8)[0], ana)
te = -atan(acc_ / g)
v('9.18 eq', g * sin(te) + acc_ * cos(te), 0.0)
v('9.18 raideur', g * cos(te) - acc_ * sin(te), sqrt(g * g + acc_ ** 2))
# M9.19
f = lambda u: u * u + .8 * u
v('9.19', [f(-1), f(-.8), f(-.4)], [.2, 0.0, -.16])
# M9.21
eta = 1.0


def racine(lo, hi):
    for _ in range(80):
        mi = (lo + hi) / 2
        if tan(mi) - eta * (1 + sin(mi)) > 0:
            hi = mi
        else:
            lo = mi
    return lo


n = 0
prec = None
for k in range(1, 20000):
    th = -pi + 2 * pi * k / 20000
    val = -g * sin(th) + g * eta * (1 + sin(th)) * cos(th)
    if prec is not None and val * prec < 0:
        n += 1
    prec = val
v('9.21 nombre', n, 2)
# M9.22
v('9.22 l', g / (4 * pi ** 2), .248, 2e-3)

print('%d contrôles réussis, %d échec(s)' % (ok, ko))
