"""Contrôle des résultats des exercices E3.13 et E3.15.  py contenu/electricite/e3/verif_E3b.py"""
from math import exp, log, sqrt

N, KO = [0], [0]


def ok(nom, a, b, tol=1e-6):
    N[0] += 1
    if abs(a - b) > tol * max(1, abs(b)):
        KO[0] += 1
        print('ÉCHEC', nom, a, b)


def rk4(f, y, t0, t1, n=4000):
    h = (t1 - t0) / n
    t = t0
    for _ in range(n):
        k1 = f(t, y); k2 = f(t + h / 2, y + h * k1 / 2)
        k3 = f(t + h / 2, y + h * k2 / 2); k4 = f(t + h, y + h * k3)
        y += h * (k1 + 2 * k2 + 2 * k3 + k4) / 6
        t += h
    return y


# ------------------------------------------------------------------ E3.13
E, R, L, C = 5.0, 1000.0, 1.0, 7e-8
# montage 2 : L di/dt = E - R i
i = rk4(lambda t, i: (E - R * i) / L, 0.0, 0, 2e-3)
ok('17 RL', E - R * i, E * exp(-2e-3 / (L / R)))
u = rk4(lambda t, u: (10 - u) / (R * C), 0.0, 0, 2e-4)
ok('17 RC', u, 10 * (1 - exp(-2e-4 / (R * C))))
ok('17 u(tau1)', 5 * exp(-1), 1.8, .03)
ok('17 u(tau2)', 10 * (1 - exp(-1)), 6.3, .005)
ok('17 point 0,05 ms', 10 * (1 - exp(-.05 / .07)), 5.1, .002)

# ------------------------------------------------------------------ E3.15
R, Rp, C, Eo = 2.0e3, 3.0e3, 1.0e-6, 5.0
tau, al = R * Rp * C / (R + Rp), Rp / (R + Rp)
u = rk4(lambda t, u: ((Eo - u) / R - u / Rp) / C, 0.0, 0, 3e-3)
ok('21 u(t)', u, al * Eo * (1 - exp(-3e-3 / tau)))
lam, g, gam, l = 6.0e9, 5.6e-4, 3.2e-6, 1.0e-2
delta = 1 / sqrt(lam * g)
ok('21 delta mm', delta * 1e3, .55, .01)
ok('21 rapport', exp(-l * sqrt(lam * g)), 1.1e-8, .01e-8)
ok('21 rapport relatif', exp(-l / delta) / 1.1e-8, 1.0, .01)
# chaîne discrète de pas dx, fermée loin de l'entrée : impédance itérative
dx, n = delta / 2000, 20000
z = 1 / (g * dx)
for _ in range(n):                       # résistance vue en remontant la chaîne
    z = 1 / (g * dx + 1 / (lam * dx + z))
v = 1.0
for _ in range(4000):                    # diviseur de tension cellule par cellule
    zp = 1 / (g * dx + 1 / (lam * dx + z))
    v *= zp / (lam * dx + zp)
ok('21 chaîne', v, exp(-4000 * dx / delta), 2e-3)

# E3.14 : découplage d'un circuit logique, valeurs numériques
from math import log
R14, I0, tau14, T14, C14 = 0.50, 0.20, 10e-9, 40e-9, 200e-9
ok('14 sans C', R14 * I0, 100e-3)
ok('14 Cmin', -tau14 / (R14 * log(1 - 10e-3 / (R14 * I0))), 1.9e-7, 0.01 * 1.9e-7)
ok('14 retour', R14 * C14 * log(100), 0.46e-6, 0.01)
ok('14 moyenne', R14 * I0 * tau14 / T14, 25e-3)


def ondulation(C):
    a, b = exp(-tau14 / (R14 * C)), exp(-(T14 - tau14) / (R14 * C))
    return R14 * I0 * (1 - a) * (1 - b) / (1 - a * b)


ok('14 ondulation 200 nF', round(ondulation(200e-9) * 1e3, 1), 7.5)
ok('14 ondulation 1 uF', round(ondulation(1e-6) * 1e3, 1), 1.5)


def chute(r, pas=20000):
    """Chute E-u à la fin du basculement, par intégration de la tension du condensateur."""
    w, h = 0.0, tau14 / pas                                     # w = E - u_C
    for _ in range(pas):
        i = (w + r * I0) / (R14 + r)                           # courant fourni par la source
        w += h * (I0 - i) / C14
    return R14 * (w + r * I0) / (R14 + r)


ok('14 idéal', round(chute(0) * 1e3, 1), 9.5)
ok('14 céramique', round(chute(30e-3) * 1e3), 14)
ok('14 électrolytique', round(chute(1.0) * 1e3), 68)

print('%d contrôles, %d échec(s)' % (N[0], KO[0]))
