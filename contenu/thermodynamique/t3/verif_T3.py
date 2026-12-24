"""Contrôle des résultats des exercices T3.1 à T3.17."""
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


R = 8.31
# T3.1
g, T0 = 1.4, 298
TB = T0 * 2 ** ((g - 1) / g); TA = 4 * T0 - TB
verifie('T3.1 TB', TB, 363, 2e-3); verifie('T3.1 TA', TA, 829, 2e-3)
verifie('T3.1 Q', R / (g - 1) * (TA + TB - 2 * T0), 2 * R * T0 / (g - 1)); verifie('T3.1 num', 2 * R * T0 / (g - 1), 12400, 3e-3)
# T3.2
m = 4 * 10000 * math.pi * .1 ** 2 * .01
verifie('T3.2', .5 * 1000 * 400 / (m * 400), 40, 1e-2)
# T3.3
ga = 5 / 3
W = -quad(lambda v: 1e5 * (.01 / v) ** ga, .01, .02)
verifie('T3.3 AB', W, -555, 2e-3); verifie('T3.3 CA', 1000 * math.log(2), 693, 1e-3); verifie('T3.3 total', W + 1000 * math.log(2), 138, 1e-2)
# T3.4
atm = 101.3
verifie('T3.4 Q', 4 * 22.4 * atm, 9100, 5e-3)
dU = (5 * 44.8 - 22.4) * atm / (ga - 1)
verifie('T3.4 dU', dU, 30600, 5e-3); verifie('T3.4 BC', 2.5 * 5 * 22.4 * atm, 28400, 5e-3)
verifie('T3.4 AC', dU + 3 * 22.4 * atm, 37400, 5e-3)
# T3.5
g, k, l, T1 = 1.4, 500.0, .3, 300.0
X = (math.sqrt(k * k * l * l + 2 * (g + 1) * k * 8.314 * T1) - k * l) / ((g + 1) * k)
T2 = k * X * (l + X) / 8.314
verifie('T3.5', 8.314 / (g - 1) * (T2 - T1) + k * X * X / 2, 0 + 1e-30, 1) if False else None
verifie('T3.5 énergie', 8.314 / (g - 1) * (T1 - T2), k * X * X / 2)
# T3.6 : intégration numérique de (Cv - a) dT + P dV = 0
Cv, Cp, a = 12.5, 20.8, 5.0
T, V = 300.0, 1.0
kk = (Cp - a) / (Cv - a)
c0 = (Cp - Cv) * T / V * V ** kk
for _ in range(20000):
    h = 1 / 20000
    f = lambda T, V: -(Cp - Cv) * T / V / (Cv - a)
    k1 = f(T, V); k2 = f(T + h / 2 * k1, V + h / 2)
    T += h * k2; V += h
verifie('T3.6', (Cp - Cv) * T / V * V ** kk, c0, 1e-6)
# T3.7
for x in (2.5, 4, 6):
    verifie('T3.7 ordre', float(math.log(x) < x / 2 < x - 1), 1.0)
    verifie('T3.7 deux étapes', 1 + (x / 2 - 1), x / 2)
# T3.8
R8, P0, V0 = 8.32, 2e5, .014
T1 = 2 * P0 * V0 / R8
verifie('T3.8 T1', T1, 673, 1e-3)
W = -P0 * V0 - quad(lambda v: R8 * T1 / v, 2 * V0, V0)
verifie('T3.8 W', W, P0 * V0 * (2 * math.log(2) - 1), 1e-6); verifie('T3.8 num', W, 1080, 5e-3)
# T3.9
P0, P1, h0, g = 1e5, 3e5, .4, 5 / 3
hf = h0 * (3 * P0 + 2 * P1) / (5 * P1)
verifie('T3.9', (P1 * hf - P0 * h0) / (g - 1), -P1 * (hf - h0))
# T3.10
verifie('T3.10 W', 8.31 * 300 * math.log(2), 1730, 3e-3); verifie("T3.10 W'", 8.31 * 300, 2490, 3e-3)
# T3.11
a_, b_, T, v1, v2 = .14, 3.9e-5, 300, .02, .01
W = -quad(lambda v: 8.314 * T / (v - b_) - a_ / v ** 2, v1, v2)
verifie('T3.11', W, 8.314 * T * math.log((v1 - b_) / (v2 - b_)) + a_ * (1 / v1 - 1 / v2), 1e-6)
T = a_ / (8.314 * b_)
pv = lambda v: (8.314 * T / (v - b_) - a_ / v ** 2) * v
p_ = lambda v: pv(v) / v
verifie('T3.11 pente', 1 + (pv(10) - pv(20)) / (p_(10) - p_(20)) / b_, 1, 1e-4)
# T3.12
P0, V0, T0, T1 = 1e5, .01, 300, 450
V2 = V0 * (T1 / T0) ** 1.5
verifie('T3.12 Wc', -quad(lambda v: P0 * V0 / v, V2, V0), 1.5 * P0 * V0 * math.log(T1 / T0), 1e-6)
# T3.13
n, Cv, R0, E, T0 = 1.0, 20.8, 10.0, 12.0, 300.0
T = lambda t: T0 * math.sqrt(1 + 2 * E * E * t / (n * Cv * R0 * T0))
verifie('T3.13 T', n * Cv * (T(100.001) - T(99.999)) / .002, E * E * T0 / (R0 * T(100)), 1e-6)
V = lambda t: .02 * math.exp(E * E * t / (R0 * 1e5 * .02))
verifie('T3.13 V', 1e5 * .02 / V(50) * (V(50.001) - V(49.999)) / .002, E * E / R0, 1e-6)
# T3.14
P0, l0, x, rho, g_, s = 1e5, .5, .1, 13600, 9.81, 1e-3
RT0 = P0 * s * l0
Wd = -RT0 * math.log((l0 - x) / l0)
Wg = -quad(lambda u: (P0 * l0 / (l0 - u) + 2 * rho * g_ * u) * s, 0, x)
verifie('T3.14 Wg', Wg, -Wd - rho * g_ * s * x * x, 1e-6)
# T3.15
m, c, K, Ra, I, al = .01, 400, .05, 2.0, .3, .004
Kp = K - al * Ra * I * I
th = lambda t: Ra * I * I / Kp * (1 - math.exp(-Kp * t / (m * c)))
verifie('T3.15', m * c * (th(30.001) - th(29.999)) / .002, Ra * (1 + al * th(30)) * I * I - K * th(30), 1e-6)
# T3.16
g, al = 1.4, 10.0
y = al ** ((g - 1) / g)
W = lambda x: g * x + y / x - g - 1
x0 = math.sqrt(y / g)
verifie('T3.16 minimum', float(W(x0) < W(x0 * 1.01) and W(x0) < W(x0 * .99)), 1.0)
verifie('T3.16 p1', x0 ** (g / (g - 1)), math.sqrt(al) * g ** (-g / (2 * (g - 1))))
# T3.17
verifie('T3.17', 1e5 * .002 / 1.4, 143, 3e-3)

print(ok, 'vérifications réussies,', ko, 'en échec')
