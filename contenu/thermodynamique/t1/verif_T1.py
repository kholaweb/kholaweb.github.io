"""Contrôle des résultats des exercices T1.1 à T1.11."""
import math

ok = ko = 0


def verifie(nom, a, b, tol=1e-9):
    global ok, ko
    if abs(a - b) <= tol * max(abs(b), 1e-30):
        ok += 1
    else:
        ko += 1
        print('ÉCHEC', nom, a, b)


def bisection(f, a, b):
    for _ in range(200):
        m = (a + b) / 2
        a, b = (m, b) if f(a) * f(m) > 0 else (a, m)
    return a


R = 8.31
# T1.1 : intégration d'Euler, unités τ = 3V/uS = 1
n1, n2, dt = 1.0, 0.0, 1e-5
for _ in range(100000):
    fl = (n1 - n2) / 2 * dt; n1 -= fl; n2 += fl
verifie('T1.1 N1', n1, (1 + math.exp(-1)) / 2, 1e-4)
# T1.2
u = math.sqrt(3 * R * 293.15 / .029)
verifie('T1.2 u', u, 502, 1e-3)
verifie('T1.2 S', 6 * 200 * math.log(2) / (u * 120), 1.38e-2, 1e-2)
# T1.3 : dérivées numériques
a, b, T, P = 2.0, .03, 300.0, 1e5
V = lambda T, P: R * T / P - a / T + b
h = 1e-3
verifie('T1.3 alpha', (V(T + h, P) - V(T - h, P)) / (2 * h) / V(T, P), R / (P * V(T, P)) + a / (V(T, P) * T * T), 1e-6)
verifie('T1.3 chi', -(V(T, P + 1) - V(T, P - 1)) / 2 / V(T, P), R * T / (V(T, P) * P * P), 1e-6)
# T1.5
verifie('T1.5', 1.12e-3 / 3.4e-5 * .5, 16.47, 5e-3)
# T1.6
verifie('T1.6', 2 * 1e-4 * 1000 * math.sin(math.pi / 4) ** 2, .1)
# T1.7 : grands volumes
a, b, T = .4, 4e-5, 300.0
Pd = lambda V, T: R * T / (V - b) * math.exp(-a / (R * T * V))
V0 = 5e-2
P0 = Pd(V0, T)
al = (1 / ((P0 - Pd(V0, T + 1e-3)) / 1e-3) if False else None)
dPdT = (Pd(V0, T + 1e-3) - Pd(V0, T - 1e-3)) / 2e-3
dPdV = (Pd(V0 + 1e-8, T) - Pd(V0 - 1e-8, T)) / 2e-8
D = V0 / (V0 - b) - a / (R * T * V0)
verifie('T1.7 alpha', -dPdT / dPdV / V0, (1 + a / (R * T * V0)) / (T * D), 1e-5)
verifie('T1.7 chi', -1 / (V0 * dPdV), 1 / (P0 * D), 1e-5)
verifie('T1.7 alpha approché', -dPdT / dPdV / V0, (1 + (2 * a / (R * T) - b) / V0) / T, 1e-4)
verifie('T1.7 chi approché', -1 / (V0 * dPdV), (1 + (a / (R * T) - b) / V0) / P0, 1e-4)
# T1.8
A, B, C = 2.0, 3.0, 5.0
V = lambda T, P: C * (A * T + B * P) / P
verifie('T1.8 chi', -(V(7, 4 + h) - V(7, 4 - h)) / (2 * h) / V(7, 4), 1 / 4 - B / (A * 7 + B * 4), 1e-6)
# T1.9
P0, V0, T0, s, x, T, rho, g = 1e5, 1e-3, 293.0, 1e-5, 1e-3, 300.0, 13600, 9.81
Tp = (P0 * V0 / T0 * T / (V0 + s * x) - 2 * rho * g * x) * (V0 - s * x) * T0 / (P0 * V0)
verifie('T1.9', T - Tp, 2 * x * (s * T / V0 + rho * g * T0 / P0), 2e-2)
# T1.10
P1, h, r = 1.5e5, .5, 373.15 / 273
P2 = P1 - 1360 * 9.81
d = bisection(lambda d: r * h * (P1 / (h + d) - P2 / (h - d)) - (P1 - P2), 0, .2)
verifie('T1.10', d, 6.2e-3, 1e-2)
# T1.11
gm, x, l = 1.4, 1e-4, 1.0
verifie('T1.11 force', (1 + x / l) ** -gm - (1 - x / l) ** -gm, -2 * gm * x / l, 1e-6)

print(ok, 'vérifications réussies,', ko, 'en échec')
