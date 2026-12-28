# -*- coding: utf-8 -*-
"""Contrôle numérique des résultats des corrigés détaillés de M9 (27 décembre 2026).
Chaque solution est confrontée à une intégration numérique de l'équation du mouvement,
ou chaque formule à un calcul indépendant."""
from math import sin, cos, tan, atan, acos, cosh, exp, sqrt, pi

ok = ko = 0


def ctl(nom, a, b, tol=1e-6):
    global ok, ko
    if abs(a - b) <= tol * max(1.0, abs(b)):
        ok += 1
    else:
        ko += 1
        print('ÉCHEC', nom, a, b)


def rk4(f, y, t1, n=20000):
    h, t = t1 / n, 0.0
    for _ in range(n):
        k1 = f(t, y)
        k2 = f(t + h / 2, [a + h / 2 * k for a, k in zip(y, k1)])
        k3 = f(t + h / 2, [a + h / 2 * k for a, k in zip(y, k2)])
        k4 = f(t + h, [a + h * k for a, k in zip(y, k3)])
        y = [a + h / 6 * (b + 2 * c + 2 * d + e) for a, b, c, d, e in zip(y, k1, k2, k3, k4)]
        t += h
    return y


def derivee(f, x, h=1e-5):
    return (f(x + h) - f(x - h)) / (2 * h)


g = 9.81

# M9.2 : amplitude maximale de la réponse, u_R et E_max
Q, So = 3.0, 1.0
E = lambda u: So / sqrt((1 / u**2 - 1)**2 + 1 / (u * Q)**2)
uR = 1 / sqrt(1 - 1 / (2 * Q * Q))
ctl('M9.2 uR', derivee(E, uR), 0, 1e-5)
ctl('M9.2 Emax', E(uR), Q * So / sqrt(1 - 1 / (4 * Q * Q)))

# M9.1 : période, avec l'ascenseur accéléré
l, zdd = 0.8, 2.0
T0 = 2 * pi * sqrt(l / (g + zdd))
ctl('M9.1', rk4(lambda t, y: [y[1], -(g + zdd) / l * y[0]], [0.01, 0], T0)[0], 0.01)

# M9.3 : loi horaire et réaction
w, ro, T = 2.0, 0.4, 0.9
r, rp = rk4(lambda t, y: [y[1], w * w * y[0]], [ro, 0], T)
ctl('M9.3 r', r, ro * cosh(w * T))
ctl('M9.3 R', sqrt((2 * w * rp)**2 + g**2), sqrt(g**2 + 4 * w**4 * ro**2 * (cosh(w * T)**2 - 1)))

# M9.6 : réaction nulle à z = g/ω²
a, w = 0.3, 8.0
td = acos(g / (a * w * w)) / w
ctl('M9.6', a * cos(w * td), g / w**2)

# M9.7 : trajectoire sur le plateau depuis le mouvement libre au sol
ro, w, t = 1.0, 1.0, 7.3
X, Y = ro, ro * w * t
ctl("M9.7 x'", X * cos(w * t) + Y * sin(w * t), ro * (cos(w * t) + w * t * sin(w * t)))
ctl("M9.7 y'", -X * sin(w * t) + Y * cos(w * t), ro * (w * t * cos(w * t) - sin(w * t)))

# M9.11 : énergie potentielle centrifuge par OM²
m, w, Rc, th = 0.2, 3.0, 0.5, 2.1
OM2 = (Rc + Rc * cos(th))**2 + (Rc * sin(th))**2
ctl('M9.11', -0.5 * m * w * w * (OM2 - 4 * Rc * Rc), m * w * w * Rc * Rc * (1 - cos(th)))

# M9.15 : la vitesse reste positive après le lâcher
k, w, xo = 0.3, 6.0, 0.2
def f15(t, y):
    return [y[1], w * w * y[0] - k * sqrt(g * g + 4 * w * w * y[1] ** 2)]
v = [rk4(f15, [xo, 0], T)[1] for T in (0.05, 0.2, 0.5, 1.0)]
ctl('M9.15 v>0', 1.0 if min(v) > 0 else 0.0, 1.0)

# M9.16 : oscillation autour de re
Km, lo, thz, Om = 400.0, 0.3, 0.6, 5.0
c = Km - Om**2 * sin(thz)**2
re = (Km * lo - g * cos(thz)) / c
X0 = 0.05
ctl('M9.16', rk4(lambda t, y: [y[1], -g * cos(thz) - Km * (y[0] - lo) + Om**2 * y[0] * sin(thz)**2], [re + X0, 0], 0.7)[0], re + X0 * cos(sqrt(c) * 0.7))

# M9.22 : petites oscillations autour de theta_o
a22, l22 = 3.0, g / (4 * pi**2)
th0 = -atan(a22 / g)
f22 = lambda t, y: [y[1], -g / l22 * sin(y[0]) - a22 / l22 * cos(y[0])]
w22 = sqrt(sqrt(g * g + a22 * a22) / l22)
ctl('M9.22', rk4(f22, [th0 + 1e-4, 0], 0.6)[0] - th0, 1e-4 * cos(w22 * 0.6))

# M9.4 : les trois régimes
lo, xo, m, T = 1.0, 1.3, 1.0, 1.7
for K, w in ((9.0, 2.0), (4.0, 2.0), (1.0, 2.0)):
    x = rk4(lambda t, y: [y[1], -(K / m - w * w) * y[0] + K * lo / m], [xo, 0], T)[0]
    if K > m * w * w:
        w1, xe = sqrt(K / m - w * w), K * lo / (K - m * w * w)
        ctl('M9.4 lent', x, xe + (xo - xe) * cos(w1 * T))
    elif K == m * w * w:
        ctl('M9.4 limite', x, xo + w * w * lo * T * T / 2)
    else:
        lam, xe = sqrt(w * w - K / m), K * lo / (K - m * w * w)
        ctl('M9.4 rapide', x, xe + (xo - xe) * cosh(lam * T))

# M9.5
al, w, a, T = 0.7, 3.0, 0.2, 1.1
Om = w * sin(al)
x0 = g * cos(al) / Om**2
ctl('M9.5', rk4(lambda t, y: [y[1], -g * cos(al) + Om**2 * y[0]], [x0 + a, 0], T)[0], x0 + a * cosh(Om * T))

# M9.7 : glaçon
w, ro, T = 1.4, 0.3, 2.0
r, rp, th = rk4(lambda t, y: [y[1], y[0] * (w * ro**2 / y[0]**2)**2, w * (ro**2 / y[0]**2 - 1)], [ro, 0, 0], T)
ctl('M9.7 r', r, ro * sqrt(1 + (w * T)**2))
ctl('M9.7 rp', rp, w * ro * sqrt(1 - ro**2 / r**2))
ctl('M9.7 theta', th, atan(w * T) - w * T)

# M9.9 : hors résonance et à la résonance
wo, X, l, T = 3.0, 0.02, g / 9.0, 2.3
for Om in (2.0, 3.0):
    th = rk4(lambda t, y: [y[1], -wo**2 * y[0] + X * Om**2 / l * sin(Om * t)], [0, 0], T)[0]
    if Om != wo:
        ex = X * Om**2 / (l * (wo**2 - Om**2)) * (sin(Om * T) - Om / wo * sin(wo * T))
    else:
        ex = X / (2 * l) * (sin(wo * T) - wo * T * cos(wo * T))
    ctl('M9.9', th, ex)

# M9.10 : équilibres (forces dans le référentiel de la tige)
m, w, a = 0.5, 4.0, 0.3
for k in (20.0, 3.0):
    r = m * a * w * w / abs(k - m * w * w)
    ca = 1 if k > m * w * w else -1
    ctl('M9.10', -k * r + m * w * w * (r + a * ca), 0)
    if k < m * w * w:
        ctl('M9.10 r-a', r - a, a * k / (m * w * w - k))

# M9.12 : dérivée seconde et forme carrée
R, w = 0.5, 6.0
U = lambda p: g * R * sin(p) + 0.5 * (w * R)**2 * sin(p)**2
d2 = lambda p: (U(p + 1e-4) - 2 * U(p) + U(p - 1e-4)) / 1e-8
p0 = -math_asin if False else None
from math import asin
p0 = asin(-g / (R * w * w))
ctl('M9.12 latérale', d2(p0) / R**2, w * w * cos(p0)**2, 1e-4)
ctl('M9.12 bas', d2(-pi / 2) / R**2, g / R - w * w, 1e-4)

# M9.13 : travail de la réaction le long de la trajectoire
m, w, Xo = 1.0, 2.0, 0.5
n, W = 20000, 0.0
for i in range(n):
    X_ = Xo + Xo * (i + 0.5) / n
    W += 2 * m * w * w * X_ * (Xo / n)
ctl('M9.13', W, 3 * m * w * w * Xo**2)

# M9.14 : pente et dérivée seconde
Oc, O = 3.0, 4.0
te = lambda o: acos(Oc**2 / o**2)
ctl('M9.14 pente', derivee(te, O), 2 * Oc**2 / (O**3 * sqrt(1 - Oc**4 / O**4)), 1e-5)
b = (O / Oc)**2
Ep = lambda t: -cos(t) * (1 - b / 2 * cos(t))
d2 = (Ep(te(O) + 1e-4) - 2 * Ep(te(O)) + Ep(te(O) - 1e-4)) / 1e-8
ctl('M9.14 d2', d2, b * (1 - 1 / b**2), 1e-4)

# M9.18 : réponse apériodique
tau, wo, a_ = 0.1, 3.0, 0.5
s1 = -1 / (2 * tau) + sqrt(1 / (4 * tau**2) - wo**2)
s2 = -1 / (2 * tau) - sqrt(1 / (4 * tau**2) - wo**2)
T = 0.8
th = rk4(lambda t, y: [y[1], -y[1] / tau - wo**2 * y[0] - wo**2 * a_ / g], [0, 0], T)[0]
ctl('M9.18', th, -a_ / g * (1 - (s2 * exp(s1 * T) - s1 * exp(s2 * T)) / (s2 - s1)))
a_ = 4.0
te = -atan(a_ / g)
ctl('M9.18 w1', g * cos(te) - a_ * sin(te), sqrt(g * g + a_ * a_))

# M9.19 : f
f = lambda u: u * u + 0.8 * u
ctl('M9.19 f(-1)', f(-1), 0.2)
ctl('M9.19 min', f(-0.4), -0.16)

# M9.21 : dérivée de F et nombre de solutions
F = lambda t: tan(t) / (1 + sin(t))
for t in (0.4, 1.2, -2.8, -2.0):
    ctl('M9.21 F\'', derivee(F, t), (1 + sin(t)**3) / (cos(t)**2 * (1 + sin(t))**2), 1e-5)
for eta in (0.3, 2.0):
    h = lambda t: tan(t) - eta * (1 + sin(t))
    n, c, prec = 200000, 0, None
    for i in range(n):
        t = -pi + 2 * pi * (i + 0.5) / n
        v = h(t)
        if prec is not None and v * prec < 0 and abs(v - prec) < 1:
            c += 1
        prec = v
    ctl('M9.21 nombre', c, 2)

# M9.22
ctl('M9.22 l', 9.8 / (4 * pi**2), 0.248, 2e-3)

# M9.26
s, c, f_ = sin(pi / 6), cos(pi / 6), 0.10
ctl('M9.26 fmin', 2 * tan(pi / 6) / 7, 0.165, 2e-3)
ctl('M9.26 acc', g * (s - f_ * c), 4.055, 1e-3)
ctl('M9.26 bilan', s * (s - f_ * c) - (s - f_ * c)**2 - 2.5 * f_**2 * c**2, f_ * c * (s - 3.5 * f_ * c))

# M9.30
a, mu = 4.0, 0.40
ctl('M9.30 Omin', sqrt(g / (mu * a)), 2.476, 1e-3)
ctl('M9.30 N', 9 * a / g, 3.67, 1e-2)
ctl('M9.30 beta', atan(g / (9 * a)) * 180 / pi, 15.2, 1e-2)
ctl('M9.30 gamma', g - mu * 4 * a, 3.41)
t1 = sqrt(a * a - 3.7**2) / (3 * 3.7)
ctl('M9.30 t1', t1, 0.137, 3e-3)
ctl('M9.30 h', g * t1**2 / 2, 0.092, 5e-3)
phi = acos(3.7 / a)
ctl('M9.30 d', a * (tan(phi) - phi), 0.084, 5e-3)
ctl('M9.30 frein', sqrt(sqrt(g * g + (a * 0.2)**2) / (mu * a)), 2.480, 1e-3)

print(ok, 'contrôles réussis,', ko, 'échecs')
