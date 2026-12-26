# -*- coding: utf-8 -*-
"""Contrôle numérique des corrigés T5.19 et T5.23."""
from math import sqrt

n_ = echec = 0


def ok(nom, valeur, attendu, tol=0.005):
    global n_, echec
    n_ += 1
    if abs(valeur - attendu) > tol * max(abs(attendu), 1e-12):
        echec += 1
        print('ÉCHEC', nom, valeur, 'au lieu de', attendu)


# T5.19 : tables de l'eau à 450 K et 350 K (interpolation des tables usuelles)
P1, hl1, hv1, sl1, sv1 = 9.32, 749.2, 2774.4, 2.109, 6.610
P3, hl3, hv3, sl3, sv3 = .4163, 321.8, 2637.7, 1.038, 7.656
x3 = (sv1 - sl3) / (sv3 - sl3); x4 = (sl1 - sl3) / (sv3 - sl3)
h3 = hl3 + x3 * (hv3 - hl3); h4 = hl3 + x4 * (hv3 - hl3)
ok('x3', x3, .84); ok('x4', x4, .16, .015)
ok('h1', hl1, 750, .002); ok('h2', hv1, 2775, .001); ok('h3', h3, 2270, .002); ok('h4', h4, 695, .004)
qc, qf = 2775 - 750, 695 - 2270
ok('qc', qc, 2030, .003); ok('qf', qf, -1580, .004); ok('w', -(qc + qf), -450)
ok('eta', (qc + qf) / qc, .22, .015); ok('Carnot', 1 - 350 / 450, .2222, .001)
ok('qf réversible', 350 * (sl1 - sv1), h4 - h3, .002)

# T5.23
R, M, T1, T3, r, b = 8.314, 4.00e-3, 300, 1300, 4, .4
cp = 5 * R / (2 * M)
T2, T4 = T1 * r ** b, T3 * r ** -b
w12, w34, q23, q41 = cp * (T2 - T1), cp * (T4 - T3), cp * (T3 - T2), cp * (T1 - T4)
ok('cp', cp, 5196, .001); ok('T2', T2, 522, .002); ok('T4', T4, 747, .002)
ok('w12', w12 / 1e6, 1.16, .005); ok('w34', w34 / 1e6, -2.88, .003)
ok('q23', q23 / 1e6, 4.04, .002); ok('q41', q41 / 1e6, -2.32, .002)
ok('bilan', w12 + w34 + q23 + q41 + 1, 1, 1e-6)
e = -(w12 + w34) / q23
ok('e', e, 1 - r ** -b, 1e-9); ok('e val', e, .43, .012); ok('Carnot', 1 - T1 / T3, .77, .003)
wal = lambda x: cp * (T3 * (1 - x ** -b) - T1 * (x ** b - 1))
ok('wal', wal(r), -(w12 + w34), 1e-9)
rm = (T3 / T1) ** (1 / (2 * b))
ok('rm', rm, 6.25, .002); ok('maximum', float(wal(rm) > wal(rm * .9) and wal(rm) > wal(rm * 1.1)), 1)
h = 1e-6
ok('dérivée', (wal(r + h) - wal(r - h)) / (2 * h), cp * b * r ** (-b - 1) * (T3 - T1 * r ** (2 * b)), 1e-5)
ok('e à rm', 1 - sqrt(T1 / T3), .52, .002); ok('T4>T2', float(T4 > T2), 1)
ep = 1 - (T2 - T1) / (T3 - T4)
ok('e’', ep, 1 - T1 / T3 * r ** b, 1e-9); ok('e’ val', ep, .60, .005)

print('%d contrôles, %d échec(s)' % (n_, echec))
