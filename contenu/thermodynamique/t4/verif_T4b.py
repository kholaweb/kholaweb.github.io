# -*- coding: utf-8 -*-
"""Contrôle numérique des corrigés T4.18, T4.20 et T4.25."""
from math import log

n_ = echec = 0


def ok(nom, valeur, attendu, tol=0.005):
    global n_, echec
    n_ += 1
    if abs(valeur - attendu) > tol * max(abs(attendu), 1e-12):
        echec += 1
        print('ÉCHEC', nom, valeur, 'au lieu de', attendu)


# T4.18
V, m, T0, T1, T2 = 5.0e-3, 2.0e-3, 290, 350, 373
Ps1, Ps2, cL, l1, l2, M, R, Cv = .46e5, 1.0e5, 4190, 2.30e6, 2.24e6, .018, 8.31, 21
mg = M * Ps1 * V / (R * T1)
ok('mg', mg * 1e3, 1.42); ok('ml', (m - mg) * 1e3, .58, .01)
Q = m * cL * (T1 - T0) + Ps1 * V * (M * l1 / (R * T1) - 1)
ok('Q', Q / 1e3, 3.55, .002); ok('Q par mg', m * cL * (T1 - T0) + mg * l1 - Ps1 * V, Q, 1e-9)
dS = m * cL * log(T1 / T0) + mg * l1 / T1
Se = Q / T1
a, b = m * cL * (log(T1 / T0) - (T1 - T0) / T1), Ps1 * V / T1
ok('ΔS', dS, 10.9, .004); ok('Se', Se, 10.1, .004); ok('Sc', dS - Se, a + b, 1e-9)
ok('terme chauffage', a, .14, .01); ok('terme vide', b, .66, .006); ok('Sc val', a + b, .80, .006)
P2 = m * R * T2 / (M * V)
ok('P2', P2 / 1e5, .69, .003); ok('sec', float(P2 < Ps2), 1)
Qp = (m - mg) * (l1 - R * T1 / M) + m / M * Cv * (T2 - T1)
ok('Q’', Qp / 1e3, 1.29, .004)
Qpp = m * cL * (T2 - T1) + m * (l2 - R * T2 / M) - mg * (l1 - R * T1 / M)
ok('Q’ par l2', Qpp / 1e3, 1.28, .005)

# T4.20 (tables de l'eau à 1 bar : saturation et vapeur à 500 K)
hI, hF, sI, sF, m4, Te = 417.5, 2928.7, 1.303, 7.943, 3.0, 500
ok('lecture hI', hI, 420, .01); ok('lecture hF', hF, 2930, .002)
ok('ΔH', m4 * (2930 - 420), 7.5e3, .006); ok('ΔH tables', m4 * (hF - hI), 7.53e3, .002)
ok('ΔS', m4 * (7.9 - 1.3), 20, .02); ok('ΔS tables', m4 * (sF - sI), 19.9, .003)
ok('Sc', 20 - 7.5e3 / Te, 5); ok('Sc tables', m4 * (sF - sI) - m4 * (hF - hI) / Te, 4.9, .02)

# T4.25
V, n, T1, T2 = 4.0e-3, .100, 373, 353
Ps1, Ps2, CL, L, R, g = 1.0e5, .50e5, 75.2, 40.7e3, 8.314, 1.40
p1 = n * R * T1 / V
ok('p1', p1 / 1e5, .775, .002); ok('sec initial', float(p1 < Ps1), 1)
ok('p à T2', n * R * T2 / V / 1e5, .734, .002)
x = Ps2 * V / (n * R * T2)
ok('x', x, .68, .003); ok('volume liquide mL', (1 - x) * n * .018 / 1000 * 1e6, .57, .02)
c = g * R / (g - 1)
dH = x * n * c * (T2 - T1) + (1 - x) * n * (CL * (T2 - T1) - L)
ok('ΔH', dH / 1e3, -1.38, .004)
Q = dH + n * R * (T1 - x * T2)
ok('Q', Q / 1e3, -1.27, .006); ok('Q = ΔH - Δ(pV)', dH - (Ps2 * V - p1 * V), Q, 1e-9)
dS = x * n * (c * log(T2 / T1) - R * log(Ps2 / p1)) + (1 - x) * n * (CL * log(T2 / T1) - R * log(Ps1 / p1) - L / T1)
ok('ΔS', dS, -3.54, .003); ok('Se', Q / T2, -3.61, .003); ok('Sc', dS - Q / T2, .07, .06)

print('%d contrôles, %d échec(s)' % (n_, echec))
