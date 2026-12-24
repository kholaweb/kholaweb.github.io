"""Contrôle des résultats des exercices AO1.1 à AO7.2."""
from math import pi, sqrt, log, exp, cos
ok = ko = 0


def v(nom, calcule, annonce, tol=.006):
    global ok, ko
    if abs(calcule - annonce) <= tol * max(abs(annonce), 1e-9):
        ok += 1
    else:
        ko += 1
        print('ÉCHEC', nom, calcule, annonce)


def resoudre(M, b):
    n = len(b)
    A = [r[:] + [s] for r, s in zip(M, b)]
    for i in range(n):
        p = max(range(i, n), key=lambda k: abs(A[k][i]))
        A[i], A[p] = A[p], A[i]
        for k in range(n):
            if k != i:
                f = A[k][i] / A[i][i]
                A[k] = [a - f * c for a, c in zip(A[k], A[i])]
    return [A[i][n] / A[i][i] for i in range(n)]


# AO1.1
def gain(R0, R1, R2, R, r, ue=1.0):
    X = R0 + R1
    vp = (R + r) / (R + X) * ue
    us = vp * (1 + R2 / X) - ue * R2 / X
    ie = (ue - vp) / X + ue / (R + X)
    return us / ue, ue / ie


v('1.1 G N', gain(.5, 3.5, 20, 2, 3.5)[0], .5); v('1.1 G O', gain(.5, 3.5, 20, 2, 0)[0], -3)
v('1.1 Re min', gain(.5, 3.5, 20, 2, 0)[1], 3.0); v('1.1 Re max', gain(.5, 3.5, 20, 2, 3.5)[1], 5.33)
R = 7.5
v('1.1 GM', R / (R + 4) * (3 + 20) / 3, 5); v('1.1 GN', 20 / 4, 5)
# AO1.3 : nœuds A, B, D
E, R0, X = 1.3, 4.7, 2.2
# vF = -(E+U), vC = -vF, U = vD = vC X/(R0+X)
U = X * E / (R0 + X) / (1 - X / (R0 + X))
v('1.3 U', U, X * E / R0, 1e-9); v('1.3 courant', U / X, E / R0, 1e-9)
# AO1.4
tau, mu = 5e-2, 1e5
v('1.4 w0', 1 / tau, 20); v('1.4 f0', 1 / tau / 2 / pi, 3.2, .01)
v('1.4 wc', (1 + mu) / tau, 2e6, 1e-3); v('1.4 fc', (1 + mu) / tau / 2 / pi, 318e3, .002)
v('1.4 tau instable', tau / (mu - 1), .5e-6, .001)
# AO2.1
C, R = 1e-7, 1e4
v('2.1 ip', C * 4, .4e-6); v('2.1 Vd', R * C * 4, 4e-3); v('2.1 derive ip', 200e-12 / C, 2e-3)
# AO2.2
v('2.2 tau', 1e5 * 1e-8, 1e-3); v('2.2 fc', 1 / (2 * pi * 1e5 * 1e-8), 160, .006)
t = 1e-4
v('2.2 ecart', 1 - (1 - exp(-t / 1e-3)) / (t / 1e-3), .05, .04)
# AO3.2
mu, f0, RC = 1e5, 1e6, 1e-3
tau = mu / (2 * pi * f0)
fr = sqrt(f0 / (2 * pi * RC)); Q = sqrt(2 * pi * f0 * RC)
v('3.2 fr', fr, 13e3, .04); v('3.2 Q', Q, 79, .006); v('3.2 Hmax', Q * Q, 6.3e3, .006)
from math import log10
v('3.2 dB', 40 * log10(Q), 76, .006); v('3.2 periode', 1 / fr, 80e-6, .02)
w = 2 * pi * fr
H = -1j * RC * w / (1 + (1 + 1j * tau * w) * (1 + 1j * RC * w) / mu)
v('3.2 exact', abs(H), Q * Q, .08)
for w in (100.0, 3e4, 1e6):
    s = resoudre([[1j * RC * w + 1, -1], [1, (1 + 1j * tau * w) / mu]], [1j * RC * w * 1, 0])
    v('3.2 nœud %g' % w, abs(s[1]), abs(-1j * RC * w / (1 + (1 + 1j * tau * w) * (1 + 1j * RC * w) / mu)), 1e-9)
# AO4.1
b = 4.7 / 14.7
v('4.1 beta', b, .32); v('4.1 mubeta', 2e5 * b, 6.4e4); v('4.1 tau', 1 / ((2e5 * b - 1) * 100), .16e-6, .03)
v('4.1 seuil', b * 14.7, 4.7, 1e-9)
# AO5.3 : intégration numérique
k, rc = .3, 1.0
ve, s, t, dt, bascules = -k, 1.0, 0.0, 1e-5, []
while len(bascules) < 3:
    ve += (s - ve) / rc * dt; t += dt
    if s * ve >= k:
        bascules.append(t); s = -s
v('5.3 T', bascules[2] - bascules[0], 2 * rc * log((1 + k) / (1 - k)), 1e-3)
v('5.3 T2', 2 * log((1 + k) / (1 - k)), 2 * log(1 + 2 * 3 / 7), 1e-9)
# AO6.1 : montage 2
vr, ve = .7, -1.9
vs = 2 * vr - ve
v('6.1 v-', (ve / 2 + vs / 2) / (1 / 2 + 1 / 2 + 1), vr / 2, 1e-9)
# AO7.1
x = (sqrt(13) - 3) / 2
v('7.1 x1', x, .30, .01); v('7.1 x2', x + 3, 3.3)
v('7.1 coupure', abs(1 / (3 + 1j * (x - 1 / x))), 1 / 3 / sqrt(2), 1e-9)
# AO7.2
RN, R, Vs = 1.0, 1.6, 12.0
V0 = Vs * sqrt(4 / 3 * (1 - RN / R))
N = 2000
p = sum((V0 * cos(2 * pi * i / N)) ** 2 / R + (V0 * cos(2 * pi * i / N)) ** 2 / RN * ((V0 * cos(2 * pi * i / N) / Vs) ** 2 - 1) for i in range(N)) / N
v('7.2 bilan', 1 + p, 1, 1e-9)
print('%d vérifications réussies, %d en échec' % (ok, ko))
