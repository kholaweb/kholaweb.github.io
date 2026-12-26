import math
n = echecs = 0


def ok(nom, calc, attendu, tol=2):
    global n, echecs
    n += 1
    if isinstance(tol, int):                     # arrondi à tol chiffres significatifs
        bon = abs(float('%.*e' % (tol - 1, calc * (1 + 1e-9))) - attendu) <= 1e-9 * abs(attendu)
    else:
        bon = abs(calc - attendu) <= tol * abs(attendu)
    echecs += not bon
    print('%-6s %-30s %.6g (page : %g)' % ('ok' if bon else 'ECHEC', nom, calc, attendu))


# MF5.4
rho, eta, g, h, L, S, P0 = 1000., 1e-3, 9.8, 25., 100., 1e-4, 1.013e5
dP = rho * g * h
ok('rho g h (bar)', dP / 1e5, 2.5)
ok('Pe (bar)', (P0 + dP) / 1e5, 3.5)
R = math.sqrt(S / math.pi)
ok('R (mm)', R * 1e3, 5.6)
v = lambda r: dP / (4 * eta * L) * (R * R - r * r)
N = 20000
D = sum(v((i + .5) * R / N) * 2 * math.pi * (i + .5) * R / N * R / N for i in range(N))
ok('Poiseuille (intégrale)', D, math.pi * R ** 4 * dP / (8 * eta * L), 1e-6)
ok('Dv', D, 9.7e-4, 2)
ok('U', D / S, 9.7, 2)
ok('Re', rho * D / S * 2 * R / eta, 1.1e5)
d = 2 * R
U = 1.0
for _ in range(60):
    lam = 0.316 * (rho * U * d / eta) ** -0.25
    U = math.sqrt(2 * dP * d / (lam * L * rho))
ok('U turbulent', U, 1.4)
ok('forme réduite', 0.158 * rho ** .75 * eta ** .25 * L * d ** -1.25 * U ** 1.75, dP, 1e-6)
ok('Dv turbulent', U * S, 1.4e-4)
ok('Re turbulent', rho * U * d / eta, 1.6e4)
ok('durée (min)', 0.150 / (U * S) / 60, 18)
ok('2^(19/7)', 2 ** (19 / 7), 6.6)
ok('2^(4/7)', 2 ** (4 / 7), 1.5)
# MF5.9
r_, r0, k = 7800., 1260., 1.0e4
et = 2 * (r_ - r0) * g / (9 * k)
ok('eta', et, 1.4)
tau = 6e-3
r = math.sqrt(9 * et * tau / (2 * r_))
ok('r (mm)', r * 1e3, 2.2)
v1 = g * (1 - r0 / r_) * tau
ok('v1 = k r2', k * r * r, v1, 1e-9)
ok('v1 (cm/s)', v1 * 100, 4.9)
ok('Re bille', 2 * r0 * v1 * r / et, 0.2, 1)
# MF5.10
m, l, c, rh, et = 170., 15., .70, .60, 1.8e-5
Sa = l * c
i = math.radians(1.5)
Cz = .40 + .11 * 1.5
ok('Cz', Cz, 0.565, 3)
ok('finesse', 1 / math.tan(i), 38)
V = math.sqrt(2 * m * g * math.cos(i) / (rh * Sa * Cz))
ok('v', V, 31, 2)
ok('Re aile', rh * V * c / et, 7.1e5)
for Re, cx, cz, c0, f, perte, cs, ps in ((2.5e5, .022, 1.02, .45, 46, 22, 2, 2), (3e6, .007, .83, .35, 120, 8, 2, 1)):
    b = cx / (2 * cz * (cz - c0)); a = cx - b * (cz - c0) ** 2
    best = max((z / (a + b * (z - c0) ** 2), z) for z in [i_ / 1000 for i_ in range(1, 1500)])
    ok('f max polaire %g' % Re, best[0], f, cs)
    ok('Cz au max %g' % Re, best[1], cz, 5e-3)
    ok('altitude perdue %g' % Re, 1000 / best[0], perte, ps)
# MF5.11
ok('contrainte', 1.4 * .10 / 1e-3, 140)
ok('puissance', 1.4 * .10 ** 2 / 1e-3, 14)
print('%d contrôles, %d échec(s)' % (n, echecs))
