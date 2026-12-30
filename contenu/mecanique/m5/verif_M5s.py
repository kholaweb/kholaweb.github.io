"""Contrôle des résultats de M5.6."""
import math

OK = KO = 0


def v(nom, calc, attendu, tol=1e-2, absolu=False):
    global OK, KO
    ecart = abs(calc - attendu) if absolu or attendu == 0 else abs(calc / attendu - 1)
    if ecart <= tol:
        OK += 1
    else:
        KO += 1
        print('ÉCHEC', nom, calc, attendu)


L, g, pi = .0500, 9.81, math.pi
dg = 4 * pi * pi * L * (1 / 6.000 ** 2 - 1 / 6.050 ** 2)
v('g2-g1', dg, 9.0e-4)
dT = .05 / 100
d1 = 8 * pi * pi * L / 6 ** 3 * dT
v('δg', d1, 9e-6, 3e-2); v('pendule simple', 2 * g * dT / 6, 1.6e-3, 3e-2)
v('rapport', 2 * g * dT / 6 / d1, 180, 3e-2)
C_mL = g + 4 * pi * pi * L / 36


def periode(th0, h=2e-4):
    acc = lambda x: g / L * math.sin(x) - C_mL / L * x
    x, u, t, p = th0, 0.0, 0.0, []
    while len(p) < 3:
        um = u + acc(x) * h / 2
        x2 = x + um * h
        u2 = um + acc(x2) * h / 2
        if u * u2 < 0:
            p.append(t + h * u / (u - u2))
        x, u, t = x2, u2, t + h
    return p[2] - p[0]


v('période aux petits angles', periode(1e-4), 6.0, 1e-4)
th = math.radians(1.0)
T1 = periode(th)
g_est = C_mL - 4 * pi * pi * L / T1 ** 2
v('erreur amplitude simulée', g_est - g, -g * th ** 2 / 8, 1e-2)
v('erreur 1°', g * th ** 2 / 8, 3.7e-4)
tm = math.sqrt(8e-5 / g)
v('θ max', tm, 2.8e-3, 3e-2); v('θ max °', math.degrees(tm), .16, 3e-2)
al = 2e-5
v('excès de C/mL', (C_mL - g) / g, 0, 1e-2, True)
v('erreur par kelvin', al * C_mL, 2e-4, 3e-2); v('ΔΘ', 1e-5 / (al * C_mL), .05, 3e-2)
print(OK, 'contrôles réussis,', KO, 'échec(s)')
