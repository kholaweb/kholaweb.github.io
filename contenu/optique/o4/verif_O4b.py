# -*- coding: utf-8 -*-
"""Contrôle numérique des corrigés O4.13, O4.19, O4.20 et O4.25."""
from math import sqrt

n = echec = 0


def ok(nom, valeur, attendu, tol=0.005):
    global n, echec
    n += 1
    bon = abs(valeur - attendu) <= tol * max(abs(attendu), 1e-12)
    if not bon:
        echec += 1
        print('ÉCHEC', nom, valeur, 'au lieu de', attendu)


def image(oa, f):
    """OA' pour un objet à la distance algébrique oa d'une lentille de focale f."""
    return 1 / (1 / f + 1 / oa)


# O4.13
d, OP, OR, delta = .015, -.323, 1.11, .25
p = -OP
fr = d * OR / (OR - d); fa = d * p / (d + p)
ok('f_r', fr * 1e3, 15.2, .002); ok('f_a', fa * 1e3, 14.3, .003)
ok('image de R sur la rétine', image(OR, fr), d, 1e-9)
ok('image de P sur la rétine', image(OP, fa), d, 1e-9)
ok('amplitude', 1 / fa - 1 / fr, 4.00, .002)
ok('1/OA nul entre Vr et Va', float(1 / fr < 1 / d < 1 / fa), 1)
Vc = 1 / OR
ok('f_c au repos', 1 / Vc, 1.11, 1e-9)
ok('oeil corrigé à l’infini', 1 / (1 / fr + Vc), d, 1e-9)
fc2 = p * delta / (p - delta)
ok('f_c près', fc2, 1.11, .005); ok('V_c', Vc, .90, .005)
ok('oeil corrigé à 25 cm', image(-delta, 1 / (1 / fa + 1 / fc2)), d, 1e-9)

# O4.19
dmin, dmax, Vi, eps = .50, 2.00, 2.5, 5.0e-4
Vs = -1 / dmax
ok('Vs', Vs, -.50)
d1 = dmin * dmax / (dmax - dmin)
ok('d’min', d1, .67, .006)
ok('image de d’min au PP', image(-d1, 1 / Vs), -dmin, 1e-9)
d2 = dmin / (1 + dmin * (Vs + Vi))
ok('d’’min', d2, .25)
ok('image de d’’min au PP', image(-d2, 1 / (Vs + Vi)), -dmin, 1e-9)
ok('loin par le bas', 1 / (1 / dmax + Vs + Vi), .40)
ok('AB', eps * d2 * 1e3, .125)

# O4.20 (unités : cm)
D, dd, f2 = 42, 20, -6.5
O2A1 = dd * f2 / (f2 - dd)
ok('O2A1', O2A1, 4.9, .002)
f1 = dd * (D - 2 * dd + O2A1) / (D - dd + O2A1)
ok('f1', f1, 5.1, .007)
x = image(-dd, f1) - (D - 2 * dd)
ok('A1', x, O2A1, 1e-9); ok('Ai sur E', image(x, f2), dd, 1e-9)
Gt = -(D - 2 * dd + O2A1) / O2A1
ok('Gt', Gt, -1.41, .002); ok('Sc/Sd', Gt ** 2, 2.0, .012)
y1 = image(-dd, f2); y2 = y1 - (D - 2 * dd)
ok('montage (b) net sur E', image(y2, f1), dd, 1e-9)
Gp = (y1 / -dd) * (image(y2, f1) / y2)
ok('G’ = 1/Gt', Gp, 1 / Gt, 1e-9); ok('G’', Gp, -.71, .002); ok('S’/S', Gp ** 2, .50, .01)

# O4.25
V0, AA, e, f2p, Dd = 8.0, 1.00, .0050, 12.5, 6.5
V = 4 / AA - V0
ok('V accolées', V, -4.0); ok('f’', 100 / V, -25.0)
ok('grandissement -1', image(-AA / 2, 1 / (V0 + V)) / (-AA / 2), -1, 1e-9)
Vg = (4 - V0) / (1 - e * V0)
ok('Gullstrand', Vg, -4.17, .001); ok('f’ Gullstrand', 100 / Vg, -24.0, .001)
ok('écart 4 %', (V - Vg) / V, -.0417, .01)
f = -f2p ** 2 / Dd
ok('Badal', f, -24.0, .002)
# trajet direct : objet de L2 en F' (position f comptée depuis F2 = L)
ok('A’ à D de F’2', image(f - f2p, f2p) - f2p, Dd, 1e-9)

print('%d contrôles, %d échec(s)' % (n, echec))
