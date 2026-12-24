# -*- coding: utf-8 -*-
"""Contrôles des corrigés M8.1 à M8.11 par différences finies."""
from math import sin, cos, pi, sqrt

ok = ko = 0
H = 1e-4


def v(nom, a, b, tol=1e-5):
    global ok, ko
    if all(abs(x - y) <= tol * (1 + abs(y)) for x, y in zip(a, b)):
        ok += 1
    else:
        ko += 1
        print('ÉCHEC', nom, a, b)


def d1(f, t):
    return [(a - b) / (2 * H) for a, b in zip(f(t + H), f(t - H))]


def d2(f, t):
    return [(a - 2 * c + b) / H ** 2 for a, c, b in zip(f(t + H), f(t), f(t - H))]


def rot(x, y, a):
    return (x * cos(a) - y * sin(a), x * sin(a) + y * cos(a))


w, t = 1.3, .7
# M8.1
v0 = 2.0
P = lambda t: (v0 * t * sin(w * t), v0 * t * cos(w * t))
v('8.1 pos', P(t), rot(0, v0 * t, -w * t))
v('8.1 v', d1(P, t), (v0 * sin(w * t) + v0 * w * t * cos(w * t), v0 * cos(w * t) - v0 * w * t * sin(w * t)))
v('8.1 a', d2(P, t), (2 * v0 * w * cos(w * t) - v0 * w * w * t * sin(w * t), -2 * v0 * w * sin(w * t) - v0 * w * w * t * cos(w * t)))
# M8.2
l, w2 = 1.7, .9
M = lambda t: tuple(a + b for a, b in zip(rot(l, 0, w * t), rot(l, 0, (w + w2) * t)))
v('8.2', d2(M, t), [-(w + w2) ** 2 * b - w * w * a for a, b in zip(rot(l, 0, w * t), rot(l, 0, (w + w2) * t))])
# M8.3
r0 = 1.4
r = lambda t: r0 * (cos(w * t) + sin(w * t))
M = lambda t: rot(r(t), 0, w * t)
v('8.3 v', d1(M, t), rot(r0 * w * (cos(w * t) - sin(w * t)), r0 * w * (cos(w * t) + sin(w * t)), w * t))
v('8.3 |v|', [sqrt(sum(x * x for x in d1(M, t)))], [sqrt(2) * r0 * w])
c, s = cos(w * t), sin(w * t)
v('8.3 a', d2(M, t), rot(-2 * r0 * w * w * (c + s), 2 * r0 * w * w * (c - s), w * t))
v('8.3 cercle', [(M(t)[0] - r0 / 2) ** 2 + (M(t)[1] - r0 / 2) ** 2], [r0 ** 2 / 2])
# M8.4
a, R = .4, 1.5
phid = R * w / a


def roue(t):
    # point du pourtour au sommet à t = 0
    ph = phid * t
    er, et, ez = (cos(w * t), sin(w * t), 0), (-sin(w * t), cos(w * t), 0), (0, 0, 1)
    return [R * er[i] + a * sin(ph) * et[i] + a * cos(ph) * ez[i] for i in range(3)]


v('8.4 v', d1(roue, 0), (0, 2 * R * w, 0))
v('8.4 a', d2(roue, 0), (-3 * R * w * w, 0, -R * R * w * w / a))
# M8.5
R = 1.2
Phi = lambda t: .3 + .8 * t + .5 * t * t


def anneau(t):
    y = R * cos(Phi(t))
    return (-y * sin(w * t), y * cos(w * t), R * sin(Phi(t)))


def base(vec, t):
    return (vec[0] * cos(w * t) - vec[1] * sin(w * t), vec[0] * sin(w * t) + vec[1] * cos(w * t), vec[2])


F, Fp, Fs = Phi(t), .8 + t, 1.0
v('8.5 v', d1(anneau, t), base((-R * w * cos(F), -R * Fp * sin(F), R * Fp * cos(F)), t))
v('8.5 a', d2(anneau, t), base((2 * R * w * Fp * sin(F), -(R * Fp ** 2 * cos(F) + R * Fs * sin(F) + R * w * w * cos(F)),
                               -R * Fp ** 2 * sin(F) + R * Fs * cos(F)), t), 1e-4)
# M8.6
b, th, k = 1.1, .6, .4


def m86(t):
    A = (0, 0, 2 * b * sin(th))
    s = b * (1 + sin(w * t))
    ex = (cos(k * t * t), sin(k * t * t), 0)
    return [A[i] + s * (cos(th) * ex[i] - (sin(th) if i == 2 else 0)) for i in range(3)]


def base6(vec, t):
    ps = k * t * t
    return (vec[0] * cos(ps) - vec[1] * sin(ps), vec[0] * sin(ps) + vec[1] * cos(ps), vec[2])


s, c = sin(w * t), cos(w * t)
v('8.6 v', d1(m86, t), base6((b * w * c * cos(th), 2 * k * b * t * cos(th) * (1 + s), -b * w * sin(th) * c), t))
v('8.6 a', d2(m86, t), base6((-b * w * w * cos(th) * s - 4 * k * k * t * t * b * cos(th) * (1 + s),
                              2 * k * b * cos(th) * (1 + s) + 4 * k * t * b * w * cos(th) * c,
                              b * w * w * sin(th) * s), t), 1e-4)
# M8.7
l = 2.0
B = lambda t: tuple(p + q for p, q in zip(rot(l, 0, w * t), rot(l / 2, 0, 3 * w * t)))
v('8.7', d1(B, t), rot(-1.5 * w * l * sin(2 * w * t), w * l * (1 + 1.5 * cos(2 * w * t)), w * t))
# M8.8
u, al, b = 3.0, 1.0, .5
vr, vo = u * sin(al), b * w - u * cos(al)
v('8.8', [vr ** 2 + vo ** 2], [u * u + b * b * w * w - 2 * u * b * w * cos(al)])
# M8.9
h, l, d = 2.0, 1.5, .6
TH = lambda t: .2 + .9 * t + .3 * t * t
A = lambda t: (h - (l - d) * sin(TH(t)), -d * cos(TH(t)))
T, Tp, Ts = TH(t), .9 + .6 * t, .6
v('8.9 v', d1(A, t), (-(l - d) * Tp * cos(T), d * Tp * sin(T)))
v('8.9 a', d2(A, t), (-(l - d) * (Ts * cos(T) - Tp ** 2 * sin(T)), d * (Ts * sin(T) + Tp ** 2 * cos(T))), 1e-4)
v('8.9 ellipse', [((A(t)[0] - h) / (l - d)) ** 2 + (A(t)[1] / d) ** 2], [1.0])
# M8.10
d, R = 2.0, .7
M = lambda t: tuple(p + q for p, q in zip(rot(d, 0, w * t), rot(R, 0, (w + w2) * t)))
v('8.10', d2(M, t), [-d * w * w * p - R * (w + w2) ** 2 * q for p, q in zip(rot(1, 0, w * t), rot(1, 0, (w + w2) * t))])
# M8.11
R = 1.6
M = lambda t: rot(R * cos(w * t), 0, w * t)
a = d2(M, t)
v('8.11 |a|', [sqrt(a[0] ** 2 + a[1] ** 2)], [2 * R * w * w])
v('8.11 centre', a, (-4 * w * w * (M(t)[0] - R / 2), -4 * w * w * M(t)[1]))
M2 = lambda t: rot(R / 2 * (1 + cos(w * t)), 0, w * t)
vit, a = d1(M2, t), d2(M2, t)
v('8.11 |v|', [sqrt(vit[0] ** 2 + vit[1] ** 2)], [R * w * abs(cos(w * t / 2))])
v('8.11 |a| 2', [sqrt(a[0] ** 2 + a[1] ** 2)], [R * w * w / 2 * sqrt(5 + 4 * cos(w * t))])

print('%d contrôles réussis, %d échec(s)' % (ok, ko))
