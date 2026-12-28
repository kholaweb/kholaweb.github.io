"""Contrôle de E1.12, E1.14, EM3.12, EM3.17, EM3.18, EM4.5, EM6.11, EM7.4 et EM7.10."""
import math

OK = KO = 0
pi = math.pi
eps0, mu0 = 8.8541878e-12, 4e-7 * pi


def v(nom, calc, attendu, tol=1e-2):
    global OK, KO
    ecart = abs(calc) if attendu == 0 else abs(calc / attendu - 1)
    if ecart <= tol:
        OK += 1
    else:
        KO += 1
        print('ÉCHEC', nom, calc, attendu)


def integre(f, a, b, n=20000):
    h = (b - a) / n
    return (f(a) + f(b) + 4 * sum(f(a + (2 * i + 1) * h) for i in range(n // 2))
            + 2 * sum(f(a + 2 * i * h) for i in range(1, n // 2))) * h / 3 if n % 2 == 0 else None


def resoudre(M, b):
    n = len(b)
    A = [r[:] + [x] for r, x in zip(M, b)]
    for i in range(n):
        p = max(range(i, n), key=lambda k: abs(A[k][i])); A[i], A[p] = A[p], A[i]
        for k in range(n):
            if k != i:
                f = A[k][i] / A[i][i]
                A[k] = [a - f * c for a, c in zip(A[k], A[i])]
    return [A[i][n] / A[i][i] for i in range(n)]


# ── E1.12 : pont résolu aux nœuds
def pont(E, R, rTB, rBN):
    """Potentiels de A et B, haut à E, bas à 0, voltmètre idéal."""
    gA = 2 / R; gB = 1 / rTB + 1 / rBN
    VA, VB = resoudre([[gA, 0], [0, gB]], [E / R, E / rTB])
    return VA, VB


E, R, K, eps = 5.0, 120.0, 2.0, 1e-3
al = K * eps
VA, VB = pont(E, R, R, R * (1 + al))
v('u exact', VB - VA, E * al / (2 * (2 + al)), 1e-9)
v('u approché', E * al / 4, 2.5e-3, 1e-6)
v('erreur relative', (E * al / 4) / (VB - VA) - 1, al / 2, 1e-6)
v('P générateur', E * E / R, 0.21, 2e-2)
v('P jauge', (E / 2) ** 2 / R, 0.052, 1e-2)
Em = 2 * math.sqrt(R * .10)
v('E max', Em, 6.9, 5e-3); v('u max', Em * al / 4, 3.5e-3, 2e-2)
VA, VB = pont(E, R, R * (1 - al), R * (1 + al))
v('deux jauges', VB - VA, E * al / 2, 1e-9)
for beta in (0.0, 0.01):
    VA, VB = pont(E, R, R * (1 - al + beta), R * (1 + al + beta))
    v('deux jauges température %g' % beta, VB - VA, E * al / (2 * (1 + beta)), 1e-9)
    VA, VB = pont(E, R, R, R * (1 + al + beta))
    v('une jauge température %g' % beta, VB - VA, E * (al + beta) / 4, 1e-2)

# ── E1.14
RV, RA = 1.0e6, 10.0
v('seuil courte', RV / 100, 1e4, 1e-12); v('seuil longue', 100 * RA, 1e3, 1e-12)
Rc = math.sqrt(RA * RV)
v('Rc', Rc, 3.2e3, 2e-2); v('erreur max', Rc / RV, 0.0032, 2e-2); v('erreurs égales', Rc / RV, RA / Rc, 1e-12)
Rm = 44.9e3
v('R corrigée', Rm * RV / (RV - Rm), 47.0e3, 2e-3); v('erreur 4,5 %', 1 - Rm / 47e3, 0.045, 3e-2)

# ── EM3.12
R1, R2 = 1e-3, 3e-3
G = 2 * pi * eps0 / math.log(R2 / R1)
v('gamma', G, 51e-12, 1e-2)
v('U par intégration', integre(lambda r: 1 / (2 * pi * eps0 * r), R1, R2), 1 / G, 1e-9)
v('gamma PE', 2.25 * G, 1.1e-10, 4e-2); v('énergie', .5 * 2.25 * G * 1e4, 5.7e-7, 1e-2)
Ec = 3e6
best = max((Ec * r * math.log(R2 / r), r) for r in [i * 1e-6 for i in range(1, 3000)])
v('R1 optimal', best[1], R2 / math.e, 1e-3); v('R1 1,1 mm', R2 / math.e, 1.1e-3, 1e-2)
v('U max', best[0], 3.3e3, 1e-2)

# ── EM3.17
RT, h, Es = 6370e3, 70e3, 100.0
Q = 4 * pi * eps0 * RT ** 2 * Es
v('Q', Q, 4.5e5, 5e-3); v('sigma', eps0 * Es, 8.9e-10, 1e-2); v('électrons', eps0 * Es / 1.6e-19, 5.5e9, 1e-2)
K4 = Q / (4 * pi * eps0)
U = integre(lambda r: K4 / r ** 2, RT, RT + h)
v('U', U, Es * RT * h / (RT + h), 1e-9); v('U 6,9 MV', U, 6.9e6, 5e-3); v('plan', Es * h, 7e6, 1e-9)
C = Q / U
v('C', C, 65e-3, 1e-2); v('C formule', C, 4 * pi * eps0 * RT * (RT + h) / h, 1e-9); v('W', .5 * Q * U, 1.56e12, 2e-2)
a1, a2 = RT + 60e3, RT + 70e3
rho = Q / (4 / 3 * pi * (a2 ** 3 - a1 ** 3))


def E2(r):
    charge_int = -Q + (rho * 4 / 3 * pi * (r ** 3 - a1 ** 3) if r > a1 else 0)
    return charge_int / (4 * pi * eps0 * r * r)


U2 = -(integre(E2, a1, a2) + integre(E2, RT, a1))
v('U second modèle', U2, 6.4e6, 1e-2)
Vr = lambda r: -K4 / (a2 ** 3 - a1 ** 3) * (a2 ** 3 * (1 / r - 1 / a2) - (a2 ** 2 - r ** 2) / 2)
for r in (a1, a1 + 3e3, a2 - 1e3):
    v('V(r) coquille %d' % r, Vr(r), integre(E2, r, a2, 2000), 1e-5)
v('V(RT)', Vr(a1) - K4 * (1 / RT - 1 / a1), -U2, 1e-6)
v('65 km', Es * RT * 65e3 / (RT + 65e3), U2, 3e-3)
v('tau', Q / 1e3, 4.5e2, 5e-3)

# ── EM3.18
S, e, Uc = 1e-2, 1e-3, 100.0
C = eps0 * S / e
Qc = C * Uc
v('C', C, 89e-12, 1e-2); v('W', .5 * C * Uc ** 2, 4.4e-7, 1e-2); v('Q', Qc, 8.9e-9, 1e-2)
v('F', Qc ** 2 / (2 * eps0 * S), 4.4e-4, 1e-2)
v('F = -dW/de à Q fixée', (Qc ** 2 * (e + 1e-8) / (2 * eps0 * S) - Qc ** 2 * e / (2 * eps0 * S)) / 1e-8, Qc ** 2 / (2 * eps0 * S), 1e-4)

# ── EM4.5 : forces calculées sur un dipôle de deux charges
q, p, r, ee = 1.6e-19, 6.2e-30, 0.30e-9, 1.60e-19
k = 8.99e9
d = 1e-13
qd = p / d
F_dip = k * q * qd * (1 / (r + d / 2) ** 2 - 1 / (r - d / 2) ** 2)
v('force sur le dipôle', F_dip, -2 * p * q * k / r ** 3, 1e-4)
F_q = k * q * qd * (1 / (r - d / 2) ** 2 - 1 / (r + d / 2) ** 2)
v('force sur la charge', F_q, 2 * p * q * k / r ** 3, 1e-4)
W = p * ee * k / r ** 2
v('W', W, 9.9e-20, 1e-2); v('W eV', W / ee, 0.62, 1e-2); v('kT', 1.38e-23 * 300, 4.1e-21, 2e-2)
v('rapport', W / (1.38e-23 * 300), 24, 2e-2)

# ── EM6.11
def B(x, y, IB=2.0):
    bx = by = 0.0
    for xa, i in ((-1, 1.0), (1, IB)):
        r2 = (x - xa) ** 2 + y ** 2
        bx += mu0 * i / (2 * pi) * (-y) / r2
        by += mu0 * i / (2 * pi) * (x - xa) / r2
    return bx, by


C6 = math.hypot(.6, .276) * (1.4 ** 2 + .276 ** 2)
lvl = lambda x, y: math.hypot(x + 1, y) * ((x - 1) ** 2 + y ** 2)
x, y = -.4, .28
IB = (1 + x) * ((x - 1) ** 2 + y ** 2) / ((1 - x) * ((x + 1) ** 2 + y ** 2))
v('I_B', IB, 2.0, 1e-2)
v('r_A²', .6 ** 2 + .28 ** 2, .438, 2e-3); v('r_B²', 1.4 ** 2 + .28 ** 2, 2.04, 2e-3)
v('B_y nul en -1/3', B(-1 / 3, 0)[1] + 1, 1, 1e-12)
for nom, xx in (('P', -1.263), ('Q', 1.705)):
    v('%s sur la ligne' % nom, lvl(xx, 0), C6, 5e-3)
v('tangente en M : B_y', abs(B(-.4, .276)[1] / B(-.4, .276)[0]) + 1, 1, 1e-2)
v('B_Q', B(1.71, 0)[1], 6.4e-7, 1e-2); v('B_P', -B(-1.26, 0)[1], 9.5e-7, 1e-2)
# la ligne est bien tangente au champ (gradient du niveau orthogonal à B)
for x0, y0 in ((.5, .7), (1.43, .594)):
    gx = (math.log(lvl(x0 + 1e-6, y0)) - math.log(lvl(x0 - 1e-6, y0))) / 2e-6
    gy = (math.log(lvl(x0, y0 + 1e-6)) - math.log(lvl(x0, y0 - 1e-6))) / 2e-6
    bx, by = B(x0, y0)
    v('tangence %g' % x0, (gx * bx + gy * by) / math.hypot(gx, gy) / math.hypot(bx, by) + 1, 1, 1e-6)

# ── EM7.4 : solénoïde long calculé par superposition de spires
n, I, a = 1000.0, 5.0, .02
v('B', mu0 * n * I, 6.3e-3, 1e-2)
axe = integre(lambda z: mu0 * n * I * a * a / (2 * (a * a + z * z) ** 1.5), -50, 50, 200000)
v('B axe par spires', axe, mu0 * n * I, 1e-5)
v('rapport Terre', mu0 * n * I / 50e-6 / 100, 1.26, 1e-2)
v('IRM n', 1.5 / (mu0 * 400), 3.0e3, 1e-2)

# ── EM7.10
I, gam = 30e3, 1.0e-2
for th in (2.0, 2.8):
    flux = integre(lambda b: I / (2 * pi) * 2 * pi * math.sin(b), 0, pi - th, 2000)
    v('courant calotte %g' % th, flux, I * (1 + math.cos(th)), 1e-9)
v('B sol', mu0 * I / (2 * pi * 10), 6.0e-4, 1e-2); v('douze fois', mu0 * I / (2 * pi * 10) / 50e-6, 12, 1e-2)
Upas = integre(lambda r: I / (2 * pi * gam * r * r), 10, 10.8, 2000)
v('tension de pas', Upas, 3.5e3, 2e-2); v('formule', Upas, I / (2 * pi * gam) * (1 / 10 - 1 / 10.8), 1e-9)

print('%d contrôles réussis, %d échec(s)' % (OK, KO))
