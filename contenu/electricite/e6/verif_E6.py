"""Vérification de E6.1 à E6.8 : analyse nodale complexe du réseau, indépendante du corrigé.
    py contenu/electricite/e6/verif_E6.py"""
import cmath, math, os, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'scripts'))
from verif_reseau import vrai, bilan   # noqa: E402

PI = math.pi
J = 1j


def resoudre(dipoles, sources, aops=()):
    """dipoles : (a, b, admittance) ; sources : (plus, f.é.m.) ; aops : (plus, moins, sortie).
    La masse est le nœud '0'. Rend les potentiels."""
    noeuds = sorted(({n for d in dipoles for n in d[:2]} | {s[0] for s in sources}
                     | {n for a in aops for n in a}) - {'0'})
    idx = {n: k for k, n in enumerate(noeuds)}
    N, S = len(noeuds), len(sources)
    dim = N + S + len(aops)
    M, b = np.zeros((dim, dim), complex), np.zeros(dim, complex)
    for a, c, y in dipoles:
        for p, q in ((a, c), (c, a)):
            if p != '0':
                M[idx[p], idx[p]] += y
                if q != '0':
                    M[idx[p], idx[q]] -= y
    for k, (p, v) in enumerate(sources):
        M[N + k, idx[p]] = 1
        M[idx[p], N + k] = -1
        b[N + k] = v
    for k, (p, m, o) in enumerate(aops):
        r = N + S + k
        for n, sg in ((p, 1), (m, -1)):
            if n != '0':
                M[r, idx[n]] += sg
        M[idx[o], r] -= 1
    x = np.linalg.solve(M, b)
    V = {n: x[idx[n]] for n in noeuds}
    V['0'] = 0
    return V


def proche(nom, a, b, tol=1e-8):
    vrai(nom, abs(a - b) <= tol * max(1, abs(b)), '%r au lieu de %r' % (a, b))


def arg_mod(nom, h, phi):
    proche(nom, cmath.exp(J * cmath.phase(h)), cmath.exp(J * phi))


def dB(h):
    return 20 * math.log10(abs(h))


R, C = 1000.0, 1e-7
G = 1 / R
XS = (.07, .37, .7, 1.4, 2.7, 9.0)


def jc(x, k=1.0):
    return J * x / (R * C) * k * C          # admittance d'un condensateur kC à la pulsation réduite x


# E6.1
def H1(x):
    return -J * x * (1 + 2 * J * x) / (1 + J * x) ** 3


for x in XS:
    V = resoudre([('E', 'a', jc(x)), ('a', 'm', G), ('m', 'S', G), ('m', 'A', jc(x)), ('A', 'S', jc(x)),
                  ('A', '0', G), ('p', '0', G)], [('E', 1)], [('p', 'm', 'S')])
    proche('E6.1 H', V['S'], H1(x))
    arg_mod('E6.1 phase', H1(x), -PI / 2 + math.atan(2 * x) - 3 * math.atan(x))
proche('E6.1 G(1)', dB(H1(1)), 20 * math.log10(math.sqrt(5) / 2 ** 1.5))
vrai('E6.1 -2,0 dB', round(dB(H1(1)), 1) == -2.0)
xm = max((k / 10000 for k in range(1000, 30000)), key=lambda x: abs(H1(x)))
print('E6.1 maximum : x = %.3f, G = %.2f dB' % (xm, dB(H1(xm))))
vrai('E6.1 asymptote BF', abs(dB(H1(1e-3)) - 20 * math.log10(1e-3)) < .01)
vrai('E6.1 asymptote HF', abs(dB(H1(1e3)) - (20 * math.log10(2) - 20 * math.log10(1e3))) < .01)
proche('E6.1 phase(1)', -PI / 2 + math.atan(2) - 3 * PI / 4, -2.819842099193151, 1e-6)

# E6.2
r, R1, R2, c = 560.0, 22000.0, 220000.0, 1e-9
Rp = r * R1 / (r + R1)
H0, w0 = -R2 / (2 * R1), 1 / (c * math.sqrt(Rp * R2))
Q = .5 * math.sqrt(R2 / Rp)


def H2(w):
    return H0 / (1 + J * Q * (w / w0 - w0 / w))


for w in (.3 * w0, w0, 2.5 * w0):
    V = resoudre([('E', 'A', 1 / R1), ('A', '0', 1 / r), ('A', 'm', J * c * w), ('A', 'S', J * c * w),
                  ('m', 'S', 1 / R2)], [('E', 1)], [('0', 'm', 'S')])
    proche('E6.2 H', V['S'], H2(w))
print('E6.2 : R\' = %.1f, H0 = %.2f, Q = %.3f, w0 = %.4g' % (Rp, H0, Q, w0))
vrai('E6.2 valeurs', round(Q, 1) == 10.0 and round(w0 / 1e4, 2) == 9.12 and H0 == -5)
w = 2 * PI * 4800
for n in (1, 3, 5):
    a = 2 / (n * PI)
    print('  rang %d : x = %.4f |H| = %.4f sortie %.4f E0, phase %.3f rad' %
          (n, n * w / w0, abs(H2(n * w)), a * abs(H2(n * w)), cmath.phase(H2(n * w))))
vrai('E6.2 harmonique 3', round(2 / (3 * PI) * abs(H2(3 * w)), 2) == 1.05)


# E6.3 et E6.4
def H3(x):
    return -1 / (2 + J * (x - 2 / x))


def H4(x):
    return x * x / (1 - x * x + 3 * J * x)


for x in XS:
    for nom, entree, H in (('E6.3', G, H3), ('E6.4', jc(x), H4)):
        V = resoudre([('E', 'A', entree), ('A', '0', G), ('A', 'B', jc(x)), ('A', 'S', jc(x)), ('B', 'S', G)],
                     [('E', 1)], [('0', 'B', 'S')])
        proche(nom + ' H', V['S'], H(x))
    arg_mod('E6.3 phase', H3(x), -PI - math.atan(x / 2 - 1 / x))
r2 = math.sqrt(2)
proche('E6.3 max', abs(H3(r2)), .5)
for x in (math.sqrt(3) - 1, math.sqrt(3) + 1):
    proche('E6.3 coupure', abs(H3(x)), .5 / r2)
proche('E6.3 asymptotes', 20 * math.log10(r2 / 2), -20 * math.log10(r2))
proche('E6.4 G(1)', abs(H4(1)), 1 / 3)
xc = math.sqrt((7 + math.sqrt(53)) / 2)
proche('E6.4 coupure', abs(H4(xc)), 1 / r2)
vrai('E6.4 x = 2,67', round(xc, 2) == 2.67)
vrai('E6.4 gain croissant', all(abs(H4(k / 100 + .01)) > abs(H4(k / 100)) for k in range(1, 3000)))


# E6.5
def H5(x):
    return -1 / (1 - x * x + 3 * J * x)


for x in XS:
    V = resoudre([('A', 'B', G), ('B', '0', jc(x)), ('B', 'm', G), ('B', 'S', G), ('m', 'S', jc(x))],
                 [('A', 1)], [('0', 'm', 'S')])
    proche('E6.5 H', V['S'], H5(x))
xc = math.sqrt((-7 + math.sqrt(53)) / 2)
proche('E6.5 coupure', abs(H5(xc)), 1 / r2)
vrai('E6.5 x = 0,37', round(xc, 2) == .37 and round(math.log10(xc), 2) == -.43)
proche('E6.5 phase(1)', cmath.phase(H5(1)), PI / 2)
vrai('E6.5 gain décroissant', all(abs(H5(k / 100 + .01)) < abs(H5(k / 100)) for k in range(1, 3000)))

# E6.5 : étapes du corrigé détaillé
for x in XS:
    s = H5(x)
    vB = -J * x * s
    proche('E6.5 nœud B', (1 - vB) + J * x * (0 - vB) + (s - vB) + (0 - vB), 0)
    proche('E6.5 relation (2)', (3 + J * x) * vB, 1 + s)
    proche('E6.5 module', abs(s), 1 / math.sqrt(1 + 7 * x * x + x ** 4))
    proche('E6.5 phase', cmath.phase(s), PI / 2 + math.atan((1 - x * x) / (3 * x)))
    proche('E6.5 symétrie', cmath.phase(H5(1 / x)), PI - cmath.phase(s))
    if abs(x - 1) > 1e-3:
        proche('E6.5 phase par cas', cmath.phase(s), (PI if x < 1 else 0) - math.atan(3 * x / (1 - x * x)))
proche('E6.5 limite basse', H5(1e-6), -1, 1e-4)
proche('E6.5 limite haute', H5(1e4) * 1e8, 1, 1e-3)
proche('E6.5 racine', xc ** 2, (math.sqrt(53) - 7) / 2)
for X, g, p in ((-1, -0.3, 163), (1, -40.3, 17)):
    vrai('E6.5 point X=%d' % X, round(20 * math.log10(abs(H5(10.0 ** X))), 1) == g
         and round(math.degrees(cmath.phase(H5(10.0 ** X)))) == p)
vrai('E6.5 pas de saturation', all(abs(H5(k / 100)) < 1 for k in range(1, 3000)))
vrai('E6.5 radians', round(cmath.phase(H5(.1)), 2) == 2.85 and round(cmath.phase(H5(10)), 2) == .29)
vrai('E6.5 écart au coude', round(20 * math.log10(abs(H5(1))), 1) == -9.5)
# schémas équivalents : basses fréquences (condensateurs ouverts), hautes fréquences (fils)
V = resoudre([('A', 'B', G), ('B', 'm', G), ('B', 'S', G)], [('A', 1)], [('0', 'm', 'S')])
proche('E6.5 figure (a) s', V['S'], -1)
proche('E6.5 figure (a) vB', V['B'], 0)

# E6.6
for x in XS:
    V = resoudre([('E', 'a', G / 2), ('a', 'm', jc(x, .5)), ('m', 'A', G), ('A', 'S', G), ('A', '0', jc(x, 2)),
                  ('m', 'B', jc(x)), ('B', 'S', jc(x)), ('B', '0', 2 * G)], [('E', 1)], [('0', 'm', 'S')])
    proche('E6.6 H', V['S'], J / (x - 1 / x))

# E6.7
r, r3, c = 6800.0, 47.0, 680e-9
w0, Q = 1 / (c * r3), r / r3
f0 = w0 / (2 * PI)


def H7(f):
    return -1 / (1 + J * Q * (f / f0 - f0 / f))


for f in (.5 * f0, .99 * f0, 2 * f0):
    w = 2 * PI * f
    V = resoudre([('E', 'N', 1 / r), ('N', 'S', 1 / r), ('N', 'S', J * c * w), ('S', 'm2', 1 / 1000.0),
                  ('m2', 'S2', 1 / 1000.0), ('S2', 'm3', 1 / r3), ('m3', 'S3', J * c * w), ('S3', 'N', 1 / r3)],
                 [('E', 1)], [('0', 'N', 'S'), ('0', 'm2', 'S2'), ('0', 'm3', 'S3')])
    proche('E6.7 H', V['S'], H7(f))
df = 1 / (2 * PI * r * c)
print('E6.7 : f0 = %.1f Hz, Q = %.2f, df = %.2f Hz, sommet %.2f dB' % (f0, Q, df, -20 * math.log10(Q)))
proche('E6.7 bande', df, f0 / Q)
vrai('E6.7 valeurs', round(f0, -1) == 4980 and round(Q) == 145 and round(df) == 34)
E = 10.0
for n in (1, 2, 3, 4, 5):
    N = 200000
    a = 2 / N * sum((1 if (k + .5) / N < .5 else -1) * E * math.sin(2 * PI * n * (k + .5) / N) for k in range(N))
    proche('E6.7 a%d' % n, a, 2 * E / (n * PI) * (1 - (-1) ** n), 1e-6)
for n in (1, 3, 5):
    f = n * 1650
    a = 4 * E / (n * PI)
    print('  rang %d : a = %.2f V, |H| = %.5f, sortie %.4f V, phase %.3f rad' %
          (n, a, abs(H7(f)), a * abs(H7(f)), cmath.phase(H7(f))))
vrai('E6.7 sortie 2,1 V', round(4 * E / (3 * PI) * abs(H7(4950)), 1) == 2.1)


# E6.8
for f, q in ((.1, .1), (.1, 1), (.1, 10), (1.0, 10), (2.3, 1)):
    L, c = 1e-3, 1e-7
    w0 = 1 / math.sqrt(L * c)
    res = math.sqrt(L / c) / q
    w = f * w0
    z = J * L * w + 1 / (J * c * w)
    V = resoudre([('E', 'm', 1 / 1000.0), ('m', 'S', 1 / 1000.0), ('E', 'p', 1 / z), ('p', '0', 1 / res)],
                 [('E', 1)], [('p', 'm', 'S')])
    y = q * (f - 1 / f)
    proche('E6.8 H', V['S'], (1 - J * y) / (1 + J * y))
    proche('E6.8 module', abs(V['S']), 1)
    arg_mod('E6.8 phase', V['S'], -2 * math.atan(y))
for q in (.1, 1, 10):
    print('E6.8 Q = %s : phase à f0/10 = %.3f rad' % (q, -2 * math.atan(q * (.1 - 10))))
bilan()
