import math
n = echecs = 0


def ok(nom, calc, attendu, tol=1e-2):
    global n, echecs
    n += 1
    bon = abs(calc - attendu) <= tol * abs(attendu)
    echecs += not bon
    print('%-6s %-30s %.6g (page : %g)' % ('ok' if bon else 'ECHEC', nom, calc, attendu))


mu0 = 4e-7 * math.pi
# EM8.3
N, I, S, l1, l2, m1, m2, g = 100, 1.0, 4e-4, .20, .10, 2000, 500, 10
le = l1 / m1 + l2 / (2 * m2)
ok('le', le, 2.0e-4)
L = lambda x: mu0 * N * N * S / (le + 2 * x)
Em = lambda x: L(x) * I * I / 2
F = lambda x: -mu0 * N * N * S * I * I / (le + 2 * x) ** 2
h = 1e-9
ok('F = dEm/dx', (Em(1e-4 + h) - Em(1e-4 - h)) / (2 * h), F(1e-4), 1e-6)
B = lambda x: mu0 * N * I / (le + 2 * x)
ok('F = -B2S/mu0', -B(1e-4) ** 2 * S / mu0, F(1e-4), 1e-9)
ok('Ampère', B(1e-4) / (mu0 * m1) * l1 + B(1e-4) / (2 * mu0 * m2) * l2 + 2 * B(1e-4) / mu0 * 1e-4, N * I, 1e-9)
ok('m max', -F(0) / g, 13, 4e-2)
ok('B(0)', B(0), 0.63)
x1 = (math.sqrt(mu0 * N * N * S * I * I / (4 * g)) - le) / 2
ok('x1 (mm)', x1 * 1e3, 7.7e-2)
ok('F(x1) = poids', -F(x1), 4 * g, 1e-9)
lemax = math.sqrt(mu0 * N * N * S * I * I / (20 * g))
ok('mu_r2 min', l2 / (2 * (lemax - l1 / m1)), 8.5e2)
# EM8.5
mu, hb, B0, B1 = 1.4e-26, 1.055e-34, 1.5, 1e-5
ok('muB0', mu * B0, 2.1e-26)
gam = 2 * mu / hb
ok('gamma', gam, 2.65e8)
ok('omega0', gam * B0, 4.0e8)
ok('f0', gam * B0 / (2 * math.pi), 63e6, 2e-2)
ok('omega1', gam * B1, 2.65e3)
ok('t1', math.pi / (gam * B1), 1.2e-3, 2e-2)
ok('tours', gam * B0 / (2 * math.pi) * math.pi / (gam * B1), 75000, 1e-2)
# intégration de d(mu)/dt = gamma mu ^ B, à la résonance, avec B1/B0 = 0.02
def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])
def fin(signe, w0=1.0, w1=.02):
    v, t, T = (0.0, 0.0, 1.0), 0.0, math.pi / w1
    N_ = 40000; dt = T / N_
    f = lambda t, v: cross(v, (w1 * math.cos(signe * w0 * t), w1 * math.sin(signe * w0 * t), w0))
    for _ in range(N_):
        k1 = f(t, v); k2 = f(t + dt / 2, [a + dt / 2 * b for a, b in zip(v, k1)])
        k3 = f(t + dt / 2, [a + dt / 2 * b for a, b in zip(v, k2)]); k4 = f(t + dt, [a + dt * b for a, b in zip(v, k3)])
        v = [a + dt / 6 * (b + 2 * c + 2 * d + e) for a, b, c, d, e in zip(v, k1, k2, k3, k4)]; t += dt
    return v[2]
ok('retournement, omega=-omega0', fin(-1), -1.0, 1e-4)
n += 1; z = fin(+1); echecs += not z > .99; print('%-6s %-30s %.6g (reste proche de +1)' % ('ok' if z > .99 else 'ECHEC', 'sens opposé', z))
# EM8.7
M1, M2, r = 2.0, 3.0, 1.7
def Ep(R, a, b):
    d = math.sqrt(sum(c * c for c in R)); u = [c / d for c in R]
    s = lambda p, q: sum(i * j for i, j in zip(p, q))
    return -mu0 / (4 * math.pi * d ** 3) * (3 * s(a, u) * s(b, u) - s(a, b))
def grad(a, b):
    out = []
    for i in range(3):
        p = [r, 0, 0]; q = [r, 0, 0]; p[i] += 1e-5; q[i] -= 1e-5
        out.append((Ep(p, a, b) - Ep(q, a, b)) / 2e-5)
    return out
ok('Fr alignés', -grad((M1, 0, 0), (M2, 0, 0))[0], -3 * mu0 * M1 * M2 / (2 * math.pi * r ** 4), 1e-6)
ok('Fr perpendiculaires', -grad((0, M1, 0), (0, M2, 0))[0], 3 * mu0 * M1 * M2 / (4 * math.pi * r ** 4), 1e-6)
n += 1; t = max(abs(c) for c in grad((M1, 0, 0), (M2, 0, 0))[1:] + grad((0, M1, 0), (0, M2, 0))[1:]); bon = t < 1e-12; echecs += not bon
print('%-6s %-30s %.2g' % ('ok' if bon else 'ECHEC', 'force transverse nulle', t))
E = 1e-7 * 9.27e-24 ** 2 / (0.25e-9) ** 3
ok('E dipolaire', E, 5e-25, 0.11)
ok('T', E / 1.38e-23, 4e-2, 5e-2)
print('%d contrôles, %d échec(s)' % (n, echecs))

# EM8.3 : graphe de la masse portée
import math as _m
_k = 4e-7 * _m.pi * 100 ** 2 * 4e-4 * 1.0 ** 2 / 10.0
_le = .20 / 2000 + .10 / (2 * 500)
_masse = lambda x: _k / (_le + 2e-3 * x) ** 2
_x1 = (_m.sqrt(_k / 4.0) - _le) / 2 * 1e3
assert abs(_masse(0) - 12.57) < .01 and abs(_x1 - .0772) < .0005 and abs(_masse(_x1) - 4) < 1e-9 and _masse(.1) < 4
print('EM8.3 graphe : contrôlé')
