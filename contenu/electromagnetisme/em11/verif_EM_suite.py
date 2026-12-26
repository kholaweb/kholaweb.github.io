"""Contrôle des exercices EM11.13, 19, 22, 23, 24 et 25."""
import cmath, math
n = echecs = 0
pi = math.pi
mu0, eps0, c = 4e-7 * pi, 8.854187e-12, 2.99792458e8


def bilan(nom, bon, info=''):
    global n, echecs
    n += 1
    echecs += not bon
    print('%-6s %-34s %s' % ('ok' if bon else 'ECHEC', nom, info))


def arr(nom, calc, page, chiffres=2):        # arrondi aux chiffres affichés
    v = float('%.*e' % (chiffres - 1, calc))
    bilan(nom, abs(v - page) <= 1e-9 * abs(page), '%.6g (page : %g)' % (calc, page))


def eg(nom, a, b, tol=1e-5):
    bilan(nom, abs(a - b) <= tol * max(abs(a), abs(b), 1e-30), '%.6g / %.6g' % (abs(a), abs(b)))


def d(f, x, h):
    return (f(x + h) - f(x - h)) / (2 * h)


# EM11.13
g = 6.0e7
arr('tau', eps0 / g, 1.5e-19)
arr('wtau 1 GHz', 2 * pi * 1e9 * eps0 / g, 9.3e-10)
delta = lambda f: math.sqrt(2 / (mu0 * g * 2 * pi * f))
arr('delta 50 Hz (mm)', delta(50) * 1e3, 9.2)
arr('delta 1 MHz (um)', delta(1e6) * 1e6, 65)
w = 2 * pi * 1e6; de = delta(1e6); k = (1 - 1j) / de
eg('k2 = -j mu0 g w', k * k, -1j * mu0 * g * w)
E = lambda z, t: math.exp(-z / de) * math.cos(w * t - z / de)
B = lambda z, t: math.sqrt(2) / (w * de) * math.exp(-z / de) * math.cos(w * t - z / de - pi / 4)
z, t = .7 * de, 1.3e-7
eg('diffusion', d(lambda u: d(lambda v: E(v, t), u, de * 1e-3), z, de * 1e-3), mu0 * g * d(lambda s: E(z, s), t, 1e-11))
eg('Faraday', d(lambda u: E(u, t), z, de * 1e-4), -d(lambda s: B(z, s), t, 1e-11))
eg('cB/E', c * math.sqrt(2) / (w * de), math.sqrt(g / (eps0 * w)), 1e-4)
arr('cB/E ordre', c * math.sqrt(2) / (w * de), 1e6, 1)
# EM11.19
N = 4000
I3 = sum(math.sin((i + .5) * pi / N) ** 3 for i in range(N)) * pi / N
eg('int sin3', I3, 4 / 3)
p0, om, a, r = 2.0e-12, 2 * pi * 3e8, .01, 50.
lam = 2 * pi * c / om
S = mu0 * p0 ** 2 * om ** 4 / (32 * pi ** 2 * r ** 2 * c)
P = S * r ** 2 * 2 * pi * I3
eg('Pm', P, mu0 * p0 ** 2 * om ** 4 / (12 * pi * c))
i0 = om * p0 / a
K = 2 * pi * mu0 * c / 3
eg('Pm = Rr i02/2', P, K * (a / lam) ** 2 * i0 ** 2 / 2)
arr('K (ohm)', K, 790, 2)
arr('Rr (mohm)', K * 1e-4 * 1e3, 79)
# EM11.22
E0, kk, A = 3.0, 5.0, .8
w = kk * c
Ei = lambda x, t: (E0 * math.cos(w * t - kk * x), 2 * E0 * math.cos(w * t - kk * x + pi / 4))
Er = lambda x, t: (-E0 * math.cos(w * t + kk * x - 2 * kk * A), -2 * E0 * math.cos(w * t + kk * x - 2 * kk * A + pi / 4))
tot = lambda x, t: tuple(p + q for p, q in zip(Ei(x, t), Er(x, t)))
chi = lambda t: w * t - kk * A
Eform = lambda x, t: (-2 * E0 * math.sin(kk * (A - x)) * math.sin(chi(t)),
                      -4 * E0 * math.sin(kk * (A - x)) * math.sin(chi(t) + pi / 4))
Bform = lambda x, t: (-4 * E0 / c * math.cos(kk * (A - x)) * math.cos(chi(t) + pi / 4),      # By
                      2 * E0 / c * math.cos(kk * (A - x)) * math.cos(chi(t)))                # Bz
x, t = .23, 1.1e-9
for i in (0, 1):
    eg('E total composante %d' % i, tot(x, t)[i], Eform(x, t)[i], 1e-9)
    bilan('E nul sur le métal %d' % i, abs(tot(A, t)[i]) < 1e-9)
# rot E = -dB/dt : (rot E)_y = -dEz/dx, (rot E)_z = dEy/dx
eg('Faraday y', -d(lambda u: Eform(u, t)[1], x, 1e-6), -d(lambda s: Bform(x, s)[0], t, 1e-14))
eg('Faraday z', d(lambda u: Eform(u, t)[0], x, 1e-6), -d(lambda s: Bform(x, s)[1], t, 1e-14))
ER = lambda s: (E0 * math.cos(s), 2 * E0 * math.cos(s + pi / 4))
prod = lambda s: ER(s)[0] * d(lambda u: ER(u)[1], s, 1e-6) - ER(s)[1] * d(lambda u: ER(u)[0], s, 1e-6)
bilan('sens de rotation négatif', all(prod(s) < 0 for s in (0, .7, 2, 4)))
T = 2 * pi / w; M = 2000
B2 = sum(sum(v * v for v in Bform(A, i * T / M)) for i in range(M)) / M
eg('<B2(a)>', B2, 10 * E0 ** 2 / c ** 2)
eg('pression', B2 / (2 * mu0), 5 * eps0 * E0 ** 2, 1e-5)
# EM11.23
arr('f1 (GHz)', c / (2 * .15) / 1e9, 1.0)
L, nm, E1 = .15, 3, 2.0
kn = nm * pi / L; wn = kn * c
En = lambda x, t: 2 * E1 * math.sin(kn * x) * math.sin(wn * t)
Bn = lambda x, t: -2 * E1 / c * math.cos(kn * x) * math.cos(wn * t)
x, t = .041, 3.3e-10
eg('partie réelle', (-2j * E1 * math.sin(kn * x) * cmath.exp(1j * wn * t)).real, En(x, t))
eg('Faraday', d(lambda s: Bn(x, s), t, 1e-15), d(lambda u: En(u, t), x, 1e-7))
for t in (0, 2e-10, 7e-10):
    U = sum(eps0 * En((i + .5) * L / N, t) ** 2 / 2 + Bn((i + .5) * L / N, t) ** 2 / (2 * mu0) for i in range(N)) * L / N
    eg('énergie t=%g' % t, U, eps0 * E1 ** 2 * L)
# EM11.24
e, m, e0, cc, R = 1.6e-19, 9.1e-31, 8.85e-12, 3.0e8, 1e-10
w0 = math.sqrt(e * e / (4 * pi * e0 * m * R ** 3))
arr('omega0', w0, 1.6e16)
arr('lambda (um)', 2 * pi * cc / w0 * 1e6, 0.12)
tau = 6 * pi * e0 * m * cc ** 3 / (e * e * w0 * w0)
arr('tau', tau, 6.3e-10)
arr('omega0 tau', w0 * tau, 1e7, 1)
z0 = 3e-11
En_ = m * w0 ** 2 * z0 ** 2 / 2
eg('P = E/tau', (e * z0) ** 2 * w0 ** 4 / (12 * pi * e0 * cc ** 3), En_ / tau, 1e-9)
# EM11.25
F = lambda th: math.cos(pi / 2 * math.cos(th)) / math.sin(th)
I = sum(F((i + .5) * pi / N) ** 2 * math.sin((i + .5) * pi / N) for i in range(N)) * pi / N
arr('intégrale', I, 1.22, 3)
arr('mu0 c', mu0 * c, 377, 3)
Rr = 1.22 * mu0 * c / (2 * pi)
arr('R (ohm)', Rr, 73)
bilan('F2 <= sin2', all(F(th) ** 2 <= math.sin(th) ** 2 + 1e-12 for th in [i * pi / 200 for i in range(1, 200)]))
arr('longueur (m)', 3.0e8 / 162e3 / 2, 9.3e2)
arr('I0 (A)', math.sqrt(2 * 2.1e6 / Rr), 2.4e2)
print('%d contrôles, %d échec(s)' % (n, echecs))
