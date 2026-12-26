"""Contrôle des résultats des exercices EM13."""
import sympy as sp

n = e = 0


def ok(cond, quoi):
    global n, e
    n += 1
    if not cond:
        e += 1
        print('ÉCHEC :', quoi)


def nul(x):
    return sp.simplify(x) == 0


# ── EM13.1 ──
t, R1, R2, N1, N2, L0, E = sp.symbols('t R1 R2 N1 N2 L0 E', positive=True)
L1, L2, M = L0 * N1**2, L0 * N2**2, L0 * N1 * N2
ok(nul(M**2 - L1 * L2), 'couplage parfait')
tau = L1 / R1 + L2 / R2
i10 = E / (R1 + (N1 / N2)**2 * R2)
i20 = -N1 / N2 * i10
i1 = E / R1 - (E / R1 - i10) * sp.exp(-t / tau)
i2 = i20 * sp.exp(-t / tau)
ok(nul(R1 * i1 + L1 * sp.diff(i1, t) + M * sp.diff(i2, t) - E), 'maille primaire')
ok(nul(R2 * i2 + M * sp.diff(i1, t) + L2 * sp.diff(i2, t)), 'maille secondaire')
ok(nul(N1 * i1.subs(t, 0) + N2 * i2.subs(t, 0)), 'flux continu')
ok(nul(i1 - (E + N1 / N2 * R2 * i2) / R1), 'relation (4)')
# équation (5) avec e(t) quelconque
ee, y = sp.Function('e')(t), sp.Function('i2')(t)
x = (ee + N1 / N2 * R2 * y) / R1
maille2 = R2 * y + M * sp.diff(x, t) + L2 * sp.diff(y, t)
eq5 = tau * sp.diff(y, t) + y + M / (R1 * R2) * sp.diff(ee, t)
ok(nul(maille2 / R2 - eq5), 'équation (5)')

# ── EM13.2 ──
m = sp.Rational(12, 220)
E2, P = 220, 40
R = sp.Rational(12**2, P)
ok(round(float(m), 3) == 0.055 and float(R) == 3.6, 'm et R')
I2 = m * E2 / R
I1 = m * I2
ok(round(float(I2), 1) == 3.3 and round(float(I1), 2) == 0.18, 'intensités')
ok(nul(E2 * I1 - 40), 'puissance apparente')
r1, r2 = 5, sp.Rational(1, 2)
J2 = m * E2 / (R + r2 + m**2 * r1)
U2 = R * J2
J1 = m * J2
ok(round(float(U2), 1) == 10.5, 'tension réelle')
ok(round(float(m**2 * r1), 3) == 0.015, 'résistance ramenée')
Pcu = r1 * J1**2 + r2 * J2**2
ok(round(float(Pcu), 1) == 4.4, 'pertes cuivre')
ok(round(float(Pcu / (R * J2**2)), 2) == 0.14, 'rapport')
ok(round(float(R * J2**2)) == 31, 'puissance utile')
ok(nul((r2 + R) * J2 - m * (E2 - r1 * J1)), 'mailles')

print('%d contrôles, %d échec(s)' % (n, e))
