"""Vérification de E2.1 à E2.18 par analyse nodale complète.  py contenu/electricite/e2/verif_E2.py"""
import os, sys
import sympy as sp
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'scripts'))
from verif_reseau import resoudre, egal, vrai, bilan   # noqa: E402

R, r, E, e, Rp, Io, eta, k, a = sp.symbols("R r E e R' I_o eta k a", positive=True)
E1, E2, E3, e1, e2, r1, r2, R1, R2, R3, R4, Rd, Ep = sp.symbols('E1 E2 E3 e1 e2 r1 r2 R1 R2 R3 R4 R_d Ep', positive=True)


def requiv(res, A, B):
    """Résistance équivalente entre A et B (source de courant unité)."""
    V, I = resoudre(res + [('J', 'j', B, A, 1)], B)
    return sp.simplify(V[A])


# E2.1
V, I = resoudre([('E', 'e', 'N', 'M', E), ('R', 'h', 'N', 'A', R), ('R', 'g', 'A', 'M', R),
                 ('R', 'd', 'A', 'M', R), ('R', 'b', 'A', 'M', R)], 'M')
egal('E2.1 u_AB', V['A'], E / 4)

# E2.2
def _r22(v1, v2, v3, X=None):
    res = [('E', 'e2', 'P', 'D', v2), ('R', 'g', 'P', 'A', R), ('R', 'ad', 'A', 'D', R),
           ('E', 'e3', 'A', 'Q', v3), ('R', 'h', 'Q', 'B', R), ('E', 'e1', 'S', 'C', v1),
           ('R', 'd', 'S', 'B', R), ('R', 'dc', 'D', 'C', R)]
    if X is not None:
        res.append(('R', 'I', 'B', 'C', X))
    return resoudre(res, 'C')


V, I = _r22(E1, E2, E3, R)
egal('E2.2 I', I['I'], (5 * E1 + E2 - 2 * E3) / (12 * R))
V, I = _r22(E1, E2, E3)
egal('E2.2 E_Th', V['B'], (5 * E1 + E2 - 2 * E3) / 7)
V, I = _r22(0, 0, 0, sp.Symbol('X', positive=True))
V0, I0 = resoudre([('J', 'j', 'C', 'B', 1), ('R', 'g', 'D', 'A', R), ('R', 'ad', 'A', 'D', R), ('R', 'h', 'A', 'B', R),
                   ('R', 'd', 'C', 'B', R), ('R', 'dc', 'D', 'C', R)], 'C')
egal('E2.2 R_Th', V0['B'], 5 * R / 7)
V, I = _r22(E, E, E, R)
debit = lambda: (I['d'], I['g'], -I['h'])
egal('E2.2 I1', debit()[0], 2 * E / (3 * R)); egal('E2.2 I2', debit()[1], E / (3 * R)); egal('E2.2 I3', debit()[2], E / (3 * R))
egal('E2.2 U_AD', V['A'] - V['D'], 2 * E / 3)
egal('E2.2 puissance', E * sum(debit()), 4 * E ** 2 / (3 * R)); egal('E2.2 part de X', R * I['I'] ** 2, E ** 2 / (9 * R))
V, I = _r22(E, E, 3 * E, sp.Symbol('X', positive=True))
egal('E2.2 I nul', I['I'], 0); egal('E2.2 I1 (3E)', I['d'], E / R); egal('E2.2 I2 (3E)', I['g'], 0)
egal('E2.2 I3 (3E)', -I['h'], E / R); egal('E2.2 U_AD (3E)', V['A'] - V['D'], E)
_eth, _rth = 4 * 12 / 7, 500 / 7
vrai('E2.2 AN', round(_eth, 1) == 6.9 and round(_rth) == 71 and abs(12 / 300 - .040) < 1e-9
     and round(_eth ** 2 / (4 * _rth), 3) == .165 and round(100 * .04 ** 2, 3) == .160 and round(4 * 144 / 300, 2) == 1.92)

# E2.3
res = [('R', 'r1', 'P', 'A', r1), ('R', 'R1', 'A', 'M', R1), ('R', 'R', 'A', 'B', R),
       ('R', 'R2', 'B', 'M', R2), ('R', 'r2', 'Q', 'B', r2)]
V, I = resoudre(res + [('E', 's1', 'P', 'M', E1), ('E', 's2', 'Q', 'M', E2)], 'M')
f1, f2 = R1 * E1 / (r1 + R1), R2 * E2 / (r2 + R2)
p1, p2 = r1 * R1 / (r1 + R1), r2 * R2 / (r2 + R2)
egal('E2.3 I', I['R'], (f1 - f2) / (R + p1 + p2))
egal('E2.3 développée', I['R'], (R1 * (r2 + R2) * E1 - R2 * (r1 + R1) * E2)
     / (r1 * R1 * (r2 + R2) + r2 * R2 * (r1 + R1) + R * (r1 + R1) * (r2 + R2)))
egal('E2.3 V_A', V['A'], f1 - p1 * I['R'])
egal('E2.3 V_B', V['B'], f2 + p2 * I['R'])

# E2.4
res = [('R', 'g', 'A', 'M', 2 * R), ('R', 's1', 'A', 'P', 2 * R), ('R', 'h', 'A', 'B', R),
       ('R', 's2', 'B', 'Q', 2 * R), ('R', 'i', 'B', 'M', 2 * R)]
V, I = resoudre(res + [('E', 'e1', 'P', 'M', e1), ('E', 'e2', 'Q', 'M', e2)], 'M')
egal('E2.4 i', I['i'], (e1 + 2 * e2) / (12 * R))
V, I = resoudre(res + [('E', 'e1', 'P', 'M', e1), ('E', 'e2', 'Q', 'M', 0)], 'M')
egal('E2.4 V_A état I', V['A'], e1 / 3)
egal('E2.4 i1', I['i'], e1 / (12 * R))
V, I = resoudre(res + [('E', 'e1', 'P', 'M', 0), ('E', 'e2', 'Q', 'M', e2)], 'M')
egal('E2.4 V_B état II', V['B'], e2 / 3)
egal('E2.4 i2', I['i'], e2 / (6 * R))

# E2.5
V, I = resoudre([('E', 'e1', 'A', 'P', E1), ('R', 'R1', 'P', 'C', R1), ('E', 'e2', 'A', 'Q', E2),
                 ('R', 'R2', 'Q', 'D', R2), ('R', 'R4', 'C', 'B', R4), ('R', 'R3', 'B', 'D', R3),
                 ('E', 'e3', 'C', 'D', E3)], 'D')
egal('E2.5 u_AB', V['A'] - V['B'], R2 * E1 / (R1 + R2) + R1 * E2 / (R1 + R2)
     + (R2 / (R1 + R2) - R3 / (R3 + R4)) * E3)

# E2.6
cube = [('R', a_ + b_, a_, b_, r) for a_, b_ in
        ('AD', 'DH', 'HF', 'FA', 'GC', 'CB', 'BE', 'EG', 'AG', 'DC', 'HB', 'FE')]
egal('E2.6 AB', requiv(cube, 'A', 'B'), sp.Rational(5, 6) * r)
egal('E2.6 AC', requiv(cube, 'A', 'C'), sp.Rational(3, 4) * r)
egal('E2.6 AD', requiv(cube, 'A', 'D'), sp.Rational(7, 12) * r)

# E2.7 : résistances proportionnelles aux longueurs
pos = {'A': (0, 0), 'E': (1, 1), 'B': (3, 1), 'F': (5, 1), 'C': (6, 0),
       'G': (1, -1), 'D': (3, -1), 'H': (5, -1), 'M': (2, 0), 'N': (4, 0)}
treillis = []
for x, y in ('AE', 'AG', 'EB', 'BF', 'FC', 'HC', 'GD', 'DH', 'EM', 'MD', 'GM', 'MB', 'BN', 'NH', 'DN', 'NF'):
    longueur = sp.sqrt((pos[x][0] - pos[y][0])**2 + (pos[x][1] - pos[y][1])**2)
    treillis.append(('R', x + y, x, y, r * longueur / sp.sqrt(2)))
Vt, It = resoudre(treillis + [('J', 'j', 'C', 'A', 1)], 'C')
vrai('E2.7 R_AC', abs(float((Vt['A'] / r).evalf(30)) - float(2 * sp.sqrt(2) - 1)) < 1e-12)

# E2.8
g = []
for y in (0, 1, 2):
    for x in (0, 1):
        g.append(('R', 'h%d%d' % (x, y), '%d%d' % (x, y), '%d%d' % (x + 1, y), R))
for x in (0, 1, 2):
    for y in (0, 1):
        g.append(('R', 'v%d%d' % (x, y), '%d%d' % (x, y), '%d%d' % (x, y + 1), R))
egal('E2.8', requiv(g, '00', '22'), 3 * R / 2)

# E2.9
Ri = (sp.sqrt(3) - 1) * R
vrai('E2.9 R itérative', sp.simplify(R * (2 * R + Ri) / (3 * R + Ri) - Ri) == 0)
vrai('E2.9 rapport', sp.simplify(Ri / (2 * R + Ri) - (2 - sp.sqrt(3))) == 0)
ech, n = [], 4
for i in range(n):
    ech += [('R', 'v%d' % i, 'a%d' % i, 'b%d' % i, R), ('R', 'h%d' % i, 'a%d' % i, 'a%d' % (i + 1), R),
            ('R', 'l%d' % i, 'b%d' % i, 'b%d' % (i + 1), R)]
ech.append(('R', 'fin', 'a%d' % n, 'b%d' % n, sp.Symbol('X', positive=True)))
X = sp.Symbol('X', positive=True)
num = [(t, m, x, y, v.subs({R: 1, X: sp.sqrt(3) - 1}) if v != 0 else v) for t, m, x, y, v in ech]
V, I = resoudre(num + [('E', 's', 'a0', 'b0', 1)], 'b0')
vrai('E2.9 u_n', abs(float((V['a4'] - V['b4']).evalf(30)) - float((2 - sp.sqrt(3))**4)) < 1e-12)

# E2.10  (η = 2e/r)
V, I = resoudre([('R', 'r', 'A', 'P', r), ('E', '2e', 'P', 'C', 2 * e), ('J', 'eta', 'C', 'B', 2 * e / r),
                 ('R', 'm', 'C', 'B', r), ('E', 'e', 'Q', 'C', e), ('R', '2r', 'Q', 'B', 2 * r),
                 ('E', 'b', 'S', 'B', e), ('R', 'rb', 'A', 'S', r)], 'B')
egal('E2.10 e_th', V['A'], 3 * e / 4)
res = [('R', 'r', 'A', 'P', r), ('E', '2e', 'P', 'C', 0), ('R', 'm', 'C', 'B', r), ('E', 'e', 'Q', 'C', 0),
       ('R', '2r', 'Q', 'B', 2 * r), ('E', 'b', 'S', 'B', 0), ('R', 'rb', 'A', 'S', r)]
egal('E2.10 r_th', requiv(res, 'A', 'B'), 5 * r / 8)


# E2.11
def r211(e_, j_):
    return [('E', 'e1', 'B', 'P', e_), ('R', 'R1', 'A', 'P', R), ('R', 'R2', 'A', 'Q', R),
            ('J', 'j1', 'B', 'Q', j_), ('J', 'j2', 'B', 'A', j_), ('R', 'h', 'A', 'F', R),
            ('R', 'R3', 'F', 'B', R), ('J', 'j3', 'F', 'B', j_), ('E', 'e2', 'F', 'B', e_)]


V, I = resoudre(r211(E, Io), 'B')
egal('E2.11 E_th', V['A'], R * Io)
V, I = resoudre(r211(0, 0) + [('J', 't', 'B', 'A', 1)], 'B')
egal('E2.11 R_th', V['A'], R / 2)

# E2.12
base = [('E', 'e', 'P', 'B', e), ('R', 'h', 'P', 'N', R), ('R', '2R', 'N', 'B', 2 * R), ('R', 'v', 'N', 'A', R)]
V, I = resoudre(base + [('J', 'eta', 'A', 'N', eta)], 'B')
egal('E2.12 E_th', V['A'], 2 * e / 3 - R * eta)
V, I = resoudre(base + [('J', 'eta', 'B', 'N', eta)], 'B')
egal('E2.12 E_th 2', V['A'], sp.Rational(2, 3) * (e + R * eta))
V, I = resoudre(base + [('J', 'eta', 'B', 'N', eta), ('E', 'cc', 'A', 'B', 0)], 'B')
egal('E2.12 eta_N', -I['cc'], sp.Rational(2, 5) * (eta + e / R))

# E2.13
V, I = resoudre([('E', 'e1', 'A', 'D', E1), ('E', 'e2', 'A', 'F', E2), ('R', 'ac', 'A', 'C', R),
                 ('R', 'cd', 'C', 'D', R), ('R', 'ab', 'A', 'B', R), ('R', 'bf', 'B', 'F', R),
                 ('R', 'm', 'C', 'B', Rp)], 'A')
egal('E2.13 I1', I['e1'], ((3 * R + 2 * Rp) * E1 - R * E2) / (4 * R * (R + Rp)))
egal('E2.13 I2', I['e2'], ((3 * R + 2 * Rp) * E2 - R * E1) / (4 * R * (R + Rp)))
egal('E2.13 V_C+V_B', V['C'] + V['B'], -(E1 + E2) / 2)
egal('E2.13 V_C-V_B', V['C'] - V['B'], Rp * (E2 - E1) / (2 * (R + Rp)))


# E2.14
def r214(e_, ep):
    V, I = resoudre([('E', 'e', 'P', 'M', e_), ('R', 'R', 'P', 'N', R), ('R', 'r', 'N', 'M', r),
                     ('E', 'ep', 'Q', 'M', ep), ('R', 'Rp', 'Q', 'S', Rp),
                     ('J', 'ki', 'S', 'N', lambda V, I: k * I['R'])], 'M')
    return I


egal('E2.14 I', r214(E, Ep)['r'], (k + 1) * E / (R + (k + 1) * r))
egal('E2.14 état II', r214(0, Ep)['r'], 0)

# E2.15
y = sp.Symbol('y', positive=True)


def I215(y_):
    return sp.Rational(30) * y_ * 2 / (30 * 10 + 1 * y_**2)


vrai('E2.15 optimum continu', abs(float(sp.solve(sp.diff(I215(y), y), y)[0]) - 17.32) < 0.01)
valeurs = {d: float(I215(d)) for d in (1, 2, 3, 5, 6, 10, 15, 30)}
vrai('E2.15 meilleur diviseur', max(valeurs, key=valeurs.get) == 15)
vrai('E2.15 I', abs(valeurs[15] - 1.714) < 1e-3 and abs(valeurs[30] - 1.5) < 1e-9)

# E2.16
_pont = [('R', '1', 'A', 'B', R1), ('R', '2', 'B', 'C', R2), ('R', '3', 'D', 'C', R3), ('R', '4', 'A', 'D', R4)]
_S = R1 + R2 + R3 + R4
V, I = resoudre([('J', 'o', 'C', 'A', Io)] + _pont, 'C')
egal('E2.16 u0', V['B'] - V['D'], (R2 * R4 - R1 * R3) * Io / _S)
V, I = resoudre([('J', 'o', 'C', 'A', Io)] + _pont + [('R', 'd', 'B', 'D', Rd)], 'C')
egal('E2.16 i', I['d'], (R2 * R4 - R1 * R3) * Io / _S / (Rd + (R1 + R4) * (R2 + R3) / _S))
_x, _l = sp.symbols('x lambda', positive=True)
_u = lambda a, b, c, d: (b * d - a * c) * Io / (a + b + c + d)
egal('E2.16 quatre jauges', _u(R * (1 + _x), R * (1 - _x), R * (1 + _x), R * (1 - _x)), -R * Io * _x)
egal('E2.16 une jauge', _u(R * (1 + _x), R, R, R), -R * Io * _x / (4 + _x))
egal('E2.16 une jauge en tension', R * Io * (sp.Rational(1, 2) - (1 + _x) / (2 + _x)), -R * Io * _x / (4 + 2 * _x))
egal('E2.16 température', _u(R1 * (1 + _l), R2 * (1 + _l), R3 * (1 + _l), R4 * (1 + _l)), (1 + _l) * _u(R1, R2, R3, R4))
_xx = 2e-3
vrai('E2.16 AN', round(-120 * .01 * _xx * 1000, 1) == -2.4 and round(-120 * .01 * _xx / (4 + _xx) * 1000, 2) == -.60
     and round(100 * _xx / (4 + _xx), 2) == .05 and round(100 * 2 * _xx / (4 + 2 * _xx), 2) == .10)

# E2.17
def module(i, A, C, D, B):
    return [('R', 'ac%d' % i, A, C, r), ('R', 'ab%d' % i, A, B, r), ('R', 'cb%d' % i, C, B, r),
            ('R', 'bd%d' % i, B, D, r)]


X = sp.Symbol('X', positive=True)
Req = requiv(module(0, 'A', 'C', 'D', 'B') + [('R', 'f', 'C', 'D', X)], 'A', 'D')
vrai('E2.17 R = r', sp.solve(sp.Eq(Req, X), X) == [r])
egal('E2.17 R_AD', Req, r * (9 * r + 15 * X) / (15 * r + 9 * X))
chaine = []
for i in range(3):
    chaine += module(i, 'A%d' % i, 'A%d' % (i + 1), 'D', 'B%d' % i)
chaine.append(('R', 'f', 'A3', 'D', r))
V, I = resoudre(chaine + [('E', 's', 'A0', 'D', E)], 'D')
egal('E2.17 u_3', V['A3'], E / 8)
egal('E2.17 courant', I['s'], E / r)

# E2.18
res = [('E', 'e', 'P', 'M', a * Ep), ('R', 'R', 'P', 'A', R), ('R', 'r', 'A', 'M', r),
       ('E', 'ep', 'Q', 'M', Ep), ('R', 'Rp', 'Q', 'A', Rp)]
V, I = resoudre(res, 'M')
egal('E2.18 i', I['r'], (a * Rp + R) * Ep / (r * (R + Rp) + R * Rp))
V, I = resoudre(res + [('E', 'K', 'A', 'M', 0)], 'M')
egal('E2.18 i fermé', I['r'], 0)
egal('E2.18 I_K', -I['K'], (a * Rp + R) * Ep / (R * Rp))

bilan()
