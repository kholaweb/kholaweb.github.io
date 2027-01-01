"""Vérification de E5.1 à E5.17 : analyse nodale complexe et simulation transitoire du réseau,
indépendantes du corrigé.   py contenu/electricite/e5/verif_E5.py"""
import cmath, math, os, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'scripts'))
from verif_reseau import vrai, bilan, transitoire   # noqa: E402

PI = math.pi


def resoudre(dipoles, sources, aops=(), masse='0'):
    """dipoles : (a, b, admittance) ; sources : (plus, moins, f.é.m.) ; aops : (plus, moins, sortie)."""
    noeuds = sorted({n for d in list(dipoles) + list(sources) for n in d[:2]} |
                    {n for a in aops for n in a} - {masse})
    noeuds = [n for n in noeuds if n != masse]
    idx = {n: k for k, n in enumerate(noeuds)}
    N, S = len(noeuds), len(sources)
    dim = N + S + len(aops)
    M, b = np.zeros((dim, dim), complex), np.zeros(dim, complex)
    for a, c, y in dipoles:
        for x, z in ((a, c), (c, a)):
            if x != masse:
                M[idx[x], idx[x]] += y
                if z != masse:
                    M[idx[x], idx[z]] -= y
    for k, (p, m, v) in enumerate(sources):
        for n, sg in ((p, 1), (m, -1)):
            if n != masse:
                M[N + k, idx[n]] += sg
                M[idx[n], N + k] -= sg
        b[N + k] = v
    for k, (p, m, o) in enumerate(aops):
        r = N + S + k
        for n, sg in ((p, 1), (m, -1)):
            if n != masse:
                M[r, idx[n]] += sg
        M[idx[o], r] -= 1
    x = np.linalg.solve(M, b)
    V = {n: x[idx[n]] for n in noeuds}
    V[masse] = 0
    return V, x[N:N + S], x[N + S:]


def proche(nom, a, b, tol=1e-8):
    vrai(nom, abs(a - b) <= tol * max(1, abs(b)), '%r au lieu de %r' % (a, b))


yR = lambda R: 1 / R
yL = lambda L, w: 1 / (1j * L * w)
yC = lambda C, w: 1j * C * w
XS = (.13, .7, 1.4, 6.0)

# E5.1
R, C = 1000.0, 1e-7
for x in XS:
    w = x / (R * C)
    V, *_ = resoudre([('E', 'M', yC(C, w)), ('M', 'S', yR(R)), ('S', '0', yR(R)), ('S', '0', yC(C, w))], [('E', '0', 1)])
    proche('E5.1 H', V['S'], 1 / (3 + 1j * (x - 1 / x)))
for x in ((math.sqrt(13) - 3) / 2, (math.sqrt(13) + 3) / 2):
    proche('E5.1 coupure', abs(1 / (3 + 1j * (x - 1 / x))), 1 / 3 / math.sqrt(2))
vrai('E5.1 X = 0,52', round(math.log10((math.sqrt(13) + 3) / 2), 2) == .52)

# E5.2
R, L, C = 200.0, .1, 1e-6
w0, Q = 1 / math.sqrt(L * C), None
Q = 1 / (R * C * w0)
for x in XS:
    w = x * w0
    V, *_ = resoudre([('E', 'S', yR(R)), ('S', 'M', yC(C, w)), ('M', '0', yL(L, w))], [('E', '0', 1)])
    H = V['S']
    proche('E5.2 H', H, (1 - x * x) / (1 - x * x + 1j * x / Q))
    proche('E5.2 phase', cmath.phase(H), -math.atan(x / (Q * (1 - x * x))))
x1 = math.sqrt(1 + 1 / (4 * Q * Q)) - 1 / (2 * Q)
for x in (x1, x1 + 1 / Q):
    proche('E5.2 bande', abs((1 - x * x) / (1 - x * x + 1j * x / Q)), 1 / math.sqrt(2))
proche('E5.2 largeur', w0 / Q, R / L)

# E5.3
for Q in (.4, 2.0, 5.0):
    L, C = .1, 1e-6
    w0 = 1 / math.sqrt(L * C)
    R = Q * L * w0

    def H(x):
        w = x * w0
        V, *_ = resoudre([('E', 'S', yL(L, w)), ('S', '0', yC(C, w)), ('S', '0', yR(R))], [('E', '0', 1)])
        return V['S']

    for x in XS:
        proche('E5.3 H', H(x), 1 / (1 - x * x + 1j * x / Q))
    xs = np.linspace(.001, 3, 3000)
    a = np.array([abs(H(x)) for x in xs])
    if Q > 1 / math.sqrt(2):
        xr = math.sqrt(1 - 1 / (2 * Q * Q))
        proche('E5.3 maximum', abs(H(xr)), Q / math.sqrt(1 - 1 / (4 * Q * Q)))
        vrai('E5.3 en xr', abs(H(xr)) >= a.max() - 1e-9)
    else:
        vrai('E5.3 décroissant', np.all(np.diff(a) <= 1e-12))

# E5.4
R1, R2, C1, C2 = 1000.0, 3300.0, 2e-7, 5e-8
for w in (300.0, 3000.0, 4e4):
    V, *_ = resoudre([('E', 'A', yR(R1)), ('A', '0', yC(C1, w)), ('A', 'S', yR(R2)), ('S', '0', yC(C2, w))], [('E', '0', 1)])
    proche('E5.4 H', V['S'], 1 / (1 - R1 * R2 * C1 * C2 * w * w + 1j * w * (R1 * C1 + R2 * C2 + R1 * C2)))
    s_ = 1 / (R1 * C1) + 1 / (R2 * C2) + 1 / (R2 * C1)
    p_ = 1 / (R1 * R2 * C1 * C2)
    a, b = np.roots([1, -s_, p_])
    proche('E5.4 factorisation', V['S'], 1 / ((1 + 1j * w / a) * (1 + 1j * w / b)))
xc = math.sqrt((math.sqrt(53) - 7) / 2)
proche('E5.4 coupure', abs(1 / (1 - xc**2 + 3j * xc)), 1 / math.sqrt(2))
vrai('E5.4 valeurs', round(xc, 2) == .37 and round(math.log10(xc), 2) == -.43 and round(20 * math.log10(1 / 3), 1) == -9.5
     and round((3 - math.sqrt(5)) / 2, 2) == .38 and round((3 + math.sqrt(5)) / 2, 1) == 2.6)

# E5.5
R, C = 1000.0, 1e-7
for x in XS:
    w = x / (R * C)
    V, *_ = resoudre([('E', 'M', yR(2 * R)), ('M', 'S', yR(2 * R)), ('E', 'P', yR(R)), ('P', '0', yC(C, w))],
                     [('E', '0', 1)], [('P', 'M', 'S')])
    proche('E5.5 H', V['S'], (1 - 1j * x) / (1 + 1j * x))
    proche('E5.5 phase', cmath.phase(V['S']), -2 * math.atan(x))

# E5.6
for Q in (.4, 2.0, 5.0):
    L, C = .1, 1e-6
    w0 = 1 / math.sqrt(L * C)
    R = 1 / (Q * C * w0)

    def H(x):
        w = x * w0
        V, *_ = resoudre([('E', 'M', yR(R)), ('M', 'S', yC(C, w)), ('S', '0', yL(L, w))], [('E', '0', 1)])
        return V['S']

    for x in XS:
        proche('E5.6 H', H(x), -x * x / (1 - x * x + 1j * x / Q))
        p = cmath.phase(H(x))
        att = PI - math.atan(x / (Q * (1 - x * x))) if x < 1 else -math.atan(x / (Q * (1 - x * x)))
        proche('E5.6 phase', p, att)
    if Q > 1 / math.sqrt(2):
        xr = 1 / math.sqrt(1 - 1 / (2 * Q * Q))
        proche('E5.6 maximum', abs(H(xr)), Q / math.sqrt(1 - 1 / (4 * Q * Q)))
        vrai('E5.6 en xr', abs(H(xr)) >= max(abs(H(x)) for x in np.linspace(.01, 8, 3000)) - 1e-9)

# E5.7
R, C = 1000.0, 1e-7
for x in XS:
    w = x / (R * C)
    V, *_ = resoudre([('E', 'A', yR(R)), ('A', 'S', yR(R)), ('A', '0', yC(2 * C, w)),
                      ('E', 'B', yC(C, w)), ('B', 'S', yC(C, w)), ('B', '0', yR(R / 2))], [('E', '0', 1)])
    proche('E5.7 H', V['S'], (1 - x * x) / (1 - x * x + 4j * x))
for x in (math.sqrt(5) - 2, math.sqrt(5) + 2):
    proche('E5.7 bande', abs((1 - x * x) / (1 - x * x + 4j * x)), 1 / math.sqrt(2))
vrai('E5.7 X = 0,63', round(math.log10(math.sqrt(5) + 2), 2) == .63)

# E5.8
for x in XS + (math.sqrt(2),):
    w = x / (R * C)
    V, *_ = resoudre([('M', '0', yR(R)), ('M', 'S', yR(R)), ('M', 'S', yC(C, w)), ('E', 'P', yR(5000)), ('P', '0', yR(5000))],
                     [('E', '0', 1)], [('P', 'M', 'S')])
    proche('E5.8 H', V['S'], .5 * (2 + 1j * x) / (1 + 1j * x))
    proche('E5.8 phase', cmath.phase(V['S']), math.atan(x / 2) - math.atan(x))
ph = [math.atan(x / 2) - math.atan(x) for x in np.linspace(.01, 20, 20000)]
vrai('E5.8 valeurs', abs(min(ph) + .34) < 3e-3 and abs(abs(.5 * (2 + 1j * 2**.5) / (1 + 1j * 2**.5)) - 2**-.5) < 1e-12
     and round(math.log10(math.sqrt(2)), 2) == .15 and round(math.degrees(min(ph))) == -19)

# E5.9 : avant l'ouverture puis après, par simulation
R, C, E = 1000.0, 1e-6, 12.0
tau = R * C
el = [('E', 's', 'P', '0', lambda t: E), ('R', 'a', 'P', 'A', R), ('R', 'b', 'A', 'B', R), ('C', 'c', 'A', 'B', C, E / 2),
      ('R', 'd', 'B', '0', R), ('C', 'e', 'B', '0', C, 0.0)]
el = [('E', 's', 'P', '0', lambda t: E)] + el[1:]
releve = transitoire(el, 6 * tau, pas=60000)
for k in (.2, 1.0, 3.0):
    V, _ = releve(k * tau)
    u1 = E * (2 / 3 - math.exp(-3 * k) / 6)
    u2 = E * (1 / 3 - math.exp(-k) / 4 - math.exp(-3 * k) / 12)
    vrai('E5.9 u1', abs(V['A'] - u1) < 2e-3, '%g %g' % (V['A'], u1))
    vrai('E5.9 u2', abs(V['B'] - u2) < 2e-3, '%g %g' % (V['B'], u2))
for x in XS:
    w = x / tau
    z = 1 / (1 / R + 1j * C * w)
    V, *_ = resoudre([('E', 'S', 1 / z), ('S', '0', 1 / z)], [('E', '0', 1)])
    proche('E5.9 H = 1/2', V['S'], .5)

# E5.10
R1, R2, R3, C, f = 4700.0, 5600.0, 2000.0, 15e-9, 5200.0
w = 2 * PI * f
V, I, Ia = resoudre([('E', 'M', yR(R1)), ('M', 'S', yR(R2)), ('M', 'S', yC(C, w)), ('S', '0', yR(R3))],
                    [('E', '0', 8.0)], [('0', 'M', 'S')])
fc = 1 / (2 * PI * R2 * C)
proche('E5.10 H', V['S'] / 8, -(R2 / R1) / (1 + 1j * f / fc))
vrai('E5.10 fc', abs(fc - 1895) < 1)
vrai('E5.10 Us', round(abs(V['S']), 1) == 3.3, '%g' % abs(V['S']))
vrai('E5.10 phase', round(math.degrees(cmath.phase(V['S']))) == 110)
vrai('E5.10 Is', round(abs(Ia[0]) * 1000, 1) == 2.7, '%g' % abs(Ia[0]))
proche('E5.10 Is formule', abs(Ia[0]), abs(V['S']) * math.hypot(1 / R3 + 1 / R2, C * w))

# E5.11
L, C = 2e-3, 1e-9
R = math.sqrt(2 * L / C)
w0 = 1 / math.sqrt(2 * L * C)


def H11(x):
    w = x * w0
    V, *_ = resoudre([('E', 'B', yL(L, w)), ('B', '0', yC(C, w)), ('B', 'S', yL(L, w)), ('S', '0', yR(R))], [('E', '0', 1)])
    return V['S']


for x in XS:
    proche('E5.11 H', H11(x), 1 / (1 - x * x / 2 + 1j * x * (1 - x * x / 4)))
    proche('E5.11 module', abs(H11(x)), 1 / math.sqrt(1 - x**4 / 4 + x**6 / 16))
for x, g in ((1, .9), (math.sqrt(8 / 3), 3.9), (2, 0.0), (math.sqrt(10), -15.9), (10, -47.8)):
    vrai('E5.11 gain %.3g' % x, abs(20 * math.log10(abs(H11(x))) - g) < .05, '%g' % (20 * math.log10(abs(H11(x)))))
proche('E5.11 haute fréquence', H11(1e4) * 1e12, 4j, 1e-3)

# E5.12
L, f0 = 10e-3, 1000.0
C = 1 / (4 * PI**2 * f0**2 * L)
vrai('E5.12 C', round(C * 1e6, 1) == 2.5)
for Q, Rv in ((10, 6.3), (.1, 628)):
    R = 2 * PI * f0 * L / Q
    vrai('E5.12 R', abs(R - Rv) < .5 and abs(f0 / Q - R / (2 * PI * L)) < 1e-9)
    for x in XS:
        w = x * 2 * PI * f0
        V, *_ = resoudre([('E', 'S', yR(R)), ('S', 'M', yL(L, w)), ('M', '0', yC(C, w))], [('E', '0', 1)])
        proche('E5.12 H', V['S'], (1 - x * x) / (1 - x * x + 1j * x / Q))
x1 = math.sqrt(26) - 5
vrai('E5.12 limites Q = 0,1', round(x1 * f0) == 99 and round((x1 + 10) * f0 / 100) == 101)
# réponse au créneau : la tension du condensateur reste petite pour Q = 0,1
R = 2 * PI * f0 * L / .1
creneau = lambda t: .5 if (t * f0) % 1 < .5 else -.5
releve = transitoire([('E', 's', 'P', '0', creneau), ('R', 'r', 'P', 'S', R), ('L', 'l', 'S', 'M', L, 0.0),
                      ('C', 'c', 'M', '0', C, 0.0)], 20e-3, pas=200000)
s = [releve(19e-3 + k * 1e-5)[0]['S'] for k in range(1, 100)]
apres = releve(19.2e-3)[0]
vrai('E5.12 retour rapide à la tension du condensateur', abs(apres['S'] - apres['M']) < .02 and abs(apres['M']) < .09,
     '%g %g' % (apres['S'], apres['M']))

# E5.13
R1, R2, C = 100e3, 11.1e3, .5e-9
K, tau = (R1 + R2) / R2, R1 * R2 * C / (R1 + R2)
for w in (5e3, 6.3e4, 4e5):
    V, *_ = resoudre([('E', 'S', yR(R1)), ('E', 'S', yC(C, w)), ('S', '0', yR(R2))], [('E', '0', 1)])
    T = V['S']
    proche('E5.13 H', T, (1 + 1j * w * K * tau) / (K * (1 + 1j * w * tau)))
    proche('E5.13 AM/BM', (T - 1 / K) / (T - 1), -1j * tau * w)
    proche('E5.13 cercle', abs(T - (1 + 1 / K) / 2), (1 - 1 / K) / 2)
vrai('E5.13 valeurs', round(K, 1) == 10.0 and round(tau * 1e6, 1) == 5.0 and round(math.degrees(
    math.atan(math.sqrt(K)) - math.atan(1 / math.sqrt(K)))) == 55 and round(1 / (tau * math.sqrt(K)) / 1e4, 1) == 6.3)

# E5.14
L, w0, R, Rp = .1, 1e4, 1e5, 1e4
C = 1 / (L * w0**2)
H0, Re = R / (R + Rp), R * Rp / (R + Rp)
Q = Re / (L * w0)


def H14(w):
    V, *_ = resoudre([('A', 'S', yR(Rp)), ('S', '0', yL(L, w)), ('S', '0', yR(R)), ('S', '0', yC(C, w))], [('A', '0', 1)])
    return V['S']


for x in (.5, .97, 1.0, 1.8):
    proche('E5.14 H', H14(x * w0), H0 / (1 + 1j * Q * (x - 1 / x)))
w1 = w0 * (math.sqrt(1 + 1 / (4 * Q * Q)) - 1 / (2 * Q))
w2 = w1 + w0 / Q
for w in (w1, w2):
    proche('E5.14 coupure', abs(H14(w)), H0 / math.sqrt(2))
proche('E5.14 largeur', w2 - w1, 1 / (Re * C))
vrai('E5.14 valeurs', round(H0, 2) == .91 and round(Re / 1000, 1) == 9.1 and round(C * 1e6, 2) == .1
     and round((w2 - w1) / 100) == 11 and round(w1 / 10) == 947 and round(w2 / 100) == 106 and round(Q, 1) == 9.1,
     '%g %g %g' % (w1, w2, Q))

# affirmations ajoutées après la relecture indépendante
for Q_ in (.8, 2, 8):
    f3 = lambda y, Q_=Q_: (1 - y)**2 + y / Q_**2
    y0 = 1 - 1 / (2 * Q_**2)
    proche('relecture E5.3 minimum', f3(y0), 1 / Q_**2 - 1 / (4 * Q_**4))
    vrai('relecture E5.3 extremum', f3(y0) < min(f3(y0 - 1e-3), f3(y0 + 1e-3)))
for al, be, ga in ((1.0, 2.0, .3), (5.0, .2, 7.0)):
    proche('relecture E5.4 discriminant', (al + be + ga)**2 - 4 * al * be,
           (al - be)**2 + ga**2 + 2 * ga * (al + be))
for x in (.3, 1.0, 4.0):
    proche('relecture E5.5 s', 2 / (1 + 1j * x) - 1, (1 - 1j * x) / (1 + 1j * x))
    proche('relecture E5.7', 2 * (1 + 1j * x)**2 - (1 - x * x), 1 - x * x + 4j * x)
    proche('relecture E5.8 forme', .5 * (2 + 1j * x) / (1 + 1j * x), (1 + 1j * x / 2) / (1 + 1j * x))
    proche('relecture E5.11 module', (1 - x * x / 2)**2 + x * x * (1 - x * x / 4)**2,
           1 - x**4 / 4 + x**6 / 16)


def bande(Q_, f0=1000.0):
    a = math.sqrt(1 + 1 / (4 * Q_**2))
    return f0 * (a - 1 / (2 * Q_)), f0 * (a + 1 / (2 * Q_))


vrai('relecture E5.12 bandes', [round(v) for v in bande(10)] == [951, 1051]
     and round(bande(.1)[0]) == 99 and round(bande(.1)[1] / 100) == 101)
vrai('relecture E5.12 RC', (2 * PI * 1000 * .01 / .1) / (4 * PI**2 * 1000**2 * .01) > 3 * .0005)
K_ = 111.1 / 11.1
for X_, att in ((-.5, -17), (0, -10), (.5, -3)):
    x = 10**X_
    g_ = 20 * math.log10(abs((1 + 1j * x * math.sqrt(K_)) / (K_ * (1 + 1j * x / math.sqrt(K_)))))
    vrai('relecture E5.13 gain en X=%s' % X_, round(g_) == att, repr(g_))

# E5.15 : réseau complet, fonction de transfert et réponse au signal du multiplieur
R, L, C = 1000.0, 2e-3, 5e-9
w0 = 2 / math.sqrt(3 * L * C)
Q = R / (L * w0)
proche('E5.15 Q', Q, R / 2 * math.sqrt(3 * C / L))
for x in (.13, .95, 1.0, 1.4, 6.0, 201.0):
    w = x * w0
    V, *_ = resoudre([('E', 'A', yR(R)), ('A', '0', yL(L, w)), ('A', 'S', yC(C, w)), ('S', '0', yC(3 * C, w))], [('E', '0', 1)])
    proche('E5.15 H', V['S'], .25 / (1 + 1j * Q * (x - 1 / x)))
vrai('E5.15 asymptotes', round(20 * math.log10(.25 / 10)) == -32 and round(20 * math.log10(.25)) == -12)
for x in (math.sqrt(1 + 1 / 400) - .05, math.sqrt(1 + 1 / 400) + .05):
    proche('E5.15 bande', abs(.25 / (1 + 10j * (x - 1 / x))), .25 / math.sqrt(2))
vrai('E5.15 harmonique haute', abs(abs(.25 / (1 + 10j * (201 - 1 / 201))) - 1.2e-4) < 5e-6)
# E5.16 : filtre à vide et chargé
R, C = 1000.0, .22e-6
fa = 1 / (2 * PI * R * C)
Rc = R / (865 / fa - 1)
vrai('E5.16 coupures', round(fa) == 723 and abs(Rc - 5.1e3) < 60, repr((fa, Rc)))
for f in (100.0, 865.0, 5000.0):
    w = 2 * PI * f
    V, *_ = resoudre([('E', 'S', yC(C, w)), ('S', '0', yR(R)), ('S', '0', yR(Rc))], [('E', '0', 1)])
    proche('E5.16 Hb', V['S'], 1j * f / 865 / (1 + 1j * f / 865))
# E5.17 : passe-bas du premier ordre
wc, ws = 1.0e4, 2 * PI * 100
vrai('E5.17 bruit', abs(2 * PI * 50e3 / wc - 31.4) < .1 and round(-20 * math.log10(math.hypot(1, 31))) == -30)
vrai('E5.17 rang 5', 1 / math.hypot(1, 5 * ws / wc) > .95 > 1 / math.hypot(1, 6 * ws / wc))
vrai('E5.17 phases', abs(math.atan(.314) - .304) < 1e-3 and abs(math.atan(.628) - .56) < 5e-3 and abs(1 / math.hypot(1, .628) - .85) < 5e-3)

bilan()
