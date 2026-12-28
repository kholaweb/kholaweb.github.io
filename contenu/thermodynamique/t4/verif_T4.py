"""Contrôle des résultats des exercices T4.1 à T4.12."""
import math

ok = ko = 0


def verifie(nom, a, b, tol=1e-9):
    global ok, ko
    if abs(a - b) <= tol * max(abs(b), 1e-30):
        ok += 1
    else:
        ko += 1
        print('ÉCHEC', nom, a, b)


def quad(f, a, b, n=4000):
    h = (b - a) / n
    return sum(f(a + (k + .5) * h) for k in range(n)) * h


R = 8.314
# T4.1
g, T0 = 5 / 3, 273
x1 = 2 ** (-1 / g); x2 = 1 - x1
T1 = T0 * 2 ** (-(g - 1) / g); T2 = T0 / (2 * x2)
verifie('T4.1 x1T1', x1 * T1, T0 / 2); verifie('T4.1 rel', 1 / T1 + 1 / T2, 2 / T0)
verifie('T4.1 T1', T1, 207, 2e-3); verifie('T4.1 T2', T2, 401, 2e-3)
dS = x2 * R * (2.5 * math.log(T2 / T0) + math.log(2))
verifie('T4.1 SI', dS, 4.7, 1e-2); verifie('T4.1 S', R * math.log(2), 5.76, 2e-3); verifie('T4.1 diff', R * math.log(2) - dS, 1.1, 5e-2)
# T4.2
n2R = 1.0; n1R = 2.0
verifie('T4.2', n1R * math.log(4 / 3) + n2R * math.log(2 / 3), math.log(32 / 27))
# T4.3
verifie('T4.3', 1.5 * R * (300 / 273 - 1 - math.log(300 / 273)), .057, 1e-2)
# T4.4 : période d'une oscillation intégrée
g, m, S, Ve, Pe = 1.4, .02, 2e-4, .01, 1.02e5
tau = 2 * math.pi * math.sqrt(m * Ve / (g * Pe * S * S))
verifie('T4.4', 4 * math.pi ** 2 * m * Ve / (Pe * S * S * tau ** 2), g)
# T4.5
L = 2 * m * 9.81 * Ve / (g * Pe * S * S)
verifie('T4.5', m * 9.81 * L, quad(lambda x: g * Pe * S * S * x / Ve, 0, L), 1e-6)
# T4.6
x = 3.0
verifie('T4.6', -math.log(x) - (1 - x), x - 1 - math.log(x))
# T4.7
e = 1e-3
verifie('T4.7', math.log(1 + e) - 1 + 1 / (1 + e), e * e / 2, 2e-3)
# T4.8
T1, al, r = 290, 2 / 7, 5
Wm = 8.31 * T1 * math.log(r)
W1 = 8.31 * T1 / al * (r ** al - 1); W2 = 2 * 8.31 * T1 / al * (r ** (al / 2) - 1)
verifie('T4.8 eta1', W1 / Wm, 1.27, 4e-3); verifie('T4.8 eta2', W2 / Wm, 1.12, 5e-3)
verifie('T4.8 W1', W1, 4900, 1e-2); verifie('T4.8 W2', W2, 4360, 1e-2)
verifie('T4.8 limite', 10000 * 8.31 * T1 / al * (r ** (al / 10000) - 1), Wm, 1e-4)
verifie('T4.8 gain', W1 - W2, 560, 1e-2); verifie('T4.8 gain relatif', (W1 - W2) / W1, .114, 1e-2)
verifie('T4.8 reste', W2 - Wm, 480, 1e-2)
etaP = lambda u: (u ** al + (r / u) ** al - 2) / (al * math.log(r))
verifie('T4.8 bords', etaP(1), etaP(r)); verifie('T4.8 creux', etaP(math.sqrt(r)), W2 / Wm)
assert all(etaP(u) / etaP(math.sqrt(r)) < 1.02 for u in (1.7, 2, 2.5, 3))
for N, v in ((3, 1.08), (4, 1.06), (8, 1.03)):
    verifie('T4.8 etages', N * (r ** (al / N) - 1) / (al * math.log(r)), v, 5e-3)
verifie('T4.6 parabole', 2 - 1 - math.log(2), .307, 1e-2)
# T4.9 : intégration de du/((gamma-1)u) + dV/V = 0
k, b = .002, 1.3
u, V = 300.0, 1.0
C = lambda u, V: u * V ** (b - 1) / (k * u + b - 1)
c0 = C(u, V)
for _ in range(20000):
    h = 1 / 20000
    f = lambda u, V: -(k * u + b - 1) * u / V
    k1 = f(u, V); k2 = f(u + h / 2 * k1, V + h / 2)
    u += h * k2; V += h
verifie('T4.9', C(u, V), c0, 1e-6)
# T4.10
x = .3
verifie('T4.10', (1 - x) * math.log(1 - x) + x, -(-(1 - x) * math.log(1 - x) - x))
verifie('T4.10 petit', 1e-3 + (1 - 1e-3) * math.log(1 - 1e-3), 5e-7, 1e-2)
# T4.12
n, s0, T, P = 2.0, 1.3, 310.0, 1.7
S = 2.5 * n * R * math.log(T) - n * R * math.log(P) + n * s0
A = 2.5 * R * math.exp(-2 * s0 / (5 * R))
verifie('T4.12', A * math.exp(2 * S / (5 * n * R)) * P ** .4 * n, 2.5 * n * R * T)

print(ok, 'vérifications réussies,', ko, 'en échec')
