"""Contrôle des résultats de M3.17 et M3.18."""
import math

OK = KO = 0


def v(nom, calc, attendu, tol=1e-2, absolu=False):
    global OK, KO
    ecart = abs(calc - attendu) if absolu or attendu == 0 else abs(calc / attendu - 1)
    if ecart <= tol:
        OK += 1
    else:
        KO += 1
        print('ÉCHEC', nom, calc, attendu)


def periode(acc, th0, h=2e-4):
    """Période d'une oscillation lâchée en th0 sans vitesse (4 demi-arches par passage)."""
    x, u, t, passages = th0, 0.0, 0.0, []
    while len(passages) < 2:
        um = u + acc(x) * h / 2
        x2 = x + um * h
        u2 = um + acc(x2) * h / 2
        if u * u2 < 0 or (u != 0 and u2 == 0):
            passages.append(t + h * u / (u - u2))
        x, u, t = x2, u2, t + h
    return 2 * (passages[1] - passages[0])


# ── M3.17
a, g, lam = .25, 9.81, 2.0
w0 = math.sqrt(g / a)


def u(t, l=lam):
    return 1 - math.cos(t) - l / 2 * math.sin(t) ** 2


the = math.acos(1 / lam)
v('17 theta_e', math.degrees(the), 60)
v('17 Omega', math.sqrt(lam) * w0, 8.9); v('17 tr/min', math.sqrt(lam) * w0 * 60 / (2 * math.pi), 85)
v('17 u(e)', u(the), -.25, 1e-12); v('17 u(pi)', u(math.pi), 2, 1e-12); v('17 u(90)', u(math.pi / 2), 0, 1e-12, True)
v('17 vmax', w0 / math.sqrt(2), 4.4); v('17 ordonnée', math.sqrt(2 * .25), .71)
T = 2 * math.pi / (w0 * math.sqrt(lam - 1 / lam))
v('17 T', T, .82)
acc = lambda x: w0 ** 2 * math.sin(x) * (lam * math.cos(x) - 1)
v('17 T simulée', periode(acc, the + .02), T, 2e-3)
v('17 rapport', math.sqrt(lam - 1 / lam), 1.22)
# intégrale première : l'accélération est bien -w0² u'(theta)
for x in (.3, 1.2, 2.5):
    v('17 dérivée %g' % x, -w0 ** 2 * (u(x + 1e-6) - u(x - 1e-6)) / 2e-6, acc(x), 1e-5)
# lambda = 1
N = 200000
I = sum((1 / math.sqrt(1 - math.sin((i + .5) / N * math.pi / 2) ** 4)) * math.cos((i + .5) / N * math.pi / 2)
        for i in range(N)) * (math.pi / 2) / N
v('17 intégrale', I, 1.311, 1e-3); v('17 8I', 8 * I, 10.5)
acc1 = lambda x: w0 ** 2 * math.sin(x) * (math.cos(x) - 1)
for deg, att in ((20, 4.8), (10, 9.6)):
    tm = math.radians(deg)
    v('17 T %d formule' % deg, 8 * I / (w0 * tm), att)
    v('17 T %d simulée' % deg, periode(acc1, tm), att, 1.5e-2)

# ── M3.18
D, al, re, m, eV, kB = .34, 1.36e10, 2.87e-10, 1.06e-25, 1.60e-19, 1.38e-23
D *= eV
Ep = lambda r: D * ((1 - math.exp(-al * (r - re))) ** 2 - 1)
k = 2 * D * al ** 2
v('19 k', k, 20); v('19 f', math.sqrt(k / m) / (2 * math.pi), 2.2e12); v('19 E', k / re, 7.0e10)
v('19 k numérique', (Ep(re + 1e-13) - 2 * Ep(re) + Ep(re - 1e-13)) / 1e-26, k, 1e-4)
h = 2e-12
v('19 terme cubique', (Ep(re + 2 * h) - 2 * Ep(re + h) + 2 * Ep(re - h) - Ep(re - 2 * h)) / (2 * h ** 3), -6 * D * al ** 3, 1e-2)
v('19 alpha_L', 3 * kB / (4 * D * al * re), 4.9e-5)
# position moyenne sur une période de l'oscillateur de Morse, à faible énergie
for amp in (.01, .005):
    x, u_ = amp / al, 0.0
    acc19 = lambda x: -2 * D * al / m * math.exp(-al * x) * (1 - math.exp(-al * x))
    dt = 2 * math.pi / math.sqrt(k / m) / 20000
    t = 0.0; X = X2 = 0.0; n = 0; sens = []
    while len(sens) < 2:
        um = u_ + acc19(x) * dt / 2
        x2 = x + um * dt
        u2 = um + acc19(x2) * dt / 2
        if len(sens) == 1:
            X += x; X2 += x * x; n += 1
        if u_ > 0 >= u2:
            sens.append(t)
        x, u_, t = x2, u2, t + dt
    v('19 <x>/<x2> %g' % amp, (X / n) / (X2 / n), 1.5 * al, 1e-2)
print(OK, 'contrôles réussis,', KO, 'échec(s)')
