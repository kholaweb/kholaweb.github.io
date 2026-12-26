import math
h, kB, m, a = 6.626e-34, 1.381e-23, 3.345e-27, 74.14e-12
E0, al, L = 7.716e-19, 2.002e10, 0.10
hb = h / (2 * math.pi)
n = echecs = 0


def ok(nom, calc, attendu, tol=5e-3):
    global n, echecs
    n += 1
    bon = abs(calc - attendu) <= tol * abs(attendu)
    echecs += not bon
    print('%-6s %-28s %.6g (page : %g)' % ('ok' if bon else 'ECHEC', nom, calc, attendu))


ok('Theta_tr', h * h / (m * L * L * kB), 9.5e-16)
I = m * a * a / 4
ok('I', I, 4.60e-48, 2e-3)
ok('Theta_rot', hb * hb / (I * kB), 175)
k = 2 * E0 * al ** 2
ok('k', k, 619, 1e-3)
u = 1e-15
ep = lambda r: E0 * (math.exp(-2 * al * (r - a)) - 2 * math.exp(-al * (r - a)) + 1)
ok('k (dérivée seconde)', (ep(a + u) - 2 * ep(a) + ep(a - u)) / u ** 2, k, 1e-3)
ok('forme carrée', E0 * (1 - math.exp(-al * 3e-11)) ** 2, ep(a + 3e-11), 1e-9)
nu = math.sqrt(4 * k / m) / (2 * math.pi)
ok('nu', nu, 1.37e14)
ok('Theta_vib', h * nu / kB, 6.57e3, 2e-3)
for T, attendu in ((1000, 2.5), (10000, 3.5)):          # ordre de grandeur (modèle d'Einstein)
    x = h * nu / kB / T
    ok('Cv/R vib à %d K' % T, 2.5 + x * x * math.exp(x) / (math.exp(x) - 1) ** 2, attendu, 3e-2)
print('%d contrôles, %d échec(s)' % (n, echecs))
