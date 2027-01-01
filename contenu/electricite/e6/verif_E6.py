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

# E6.1, étapes écrites du corrigé
for x in XS + (1e-3, 1e3):
    s = H1(x); vA = J * x / (1 + 2 * J * x) * s
    proche('E6.1 nœud A', J * x * vA + J * x * (vA - s) + vA, 0)
    proche('E6.1 entrée inverseuse', J * x / (1 + J * x) + s + J * x * vA, 0)
    proche('E6.1 coefficient de s', 1 - x * x / (1 + 2 * J * x), (1 + J * x) ** 2 / (1 + 2 * J * x))
    proche('E6.1 module', abs(s), x * math.sqrt(1 + 4 * x * x) / (1 + x * x) ** 1.5)
    proche('E6.1 gain (3)', dB(s), 20 * math.log10(x) + 10 * math.log10(1 + 4 * x * x) - 30 * math.log10(1 + x * x))
vrai('E6.1 équivalent BF', abs(H1(1e-4) / (-J * 1e-4) - 1) < 1e-3)
vrai('E6.1 équivalent HF', abs(H1(1e4) / (2 * J / 1e4) - 1) < 1e-3)
vrai('E6.1 valeurs aux cassures', round(dB(H1(.5)), 1) == -5.9 and round(30 * math.log10(2)) == 9 and round(10 * math.log10(5 / 4)) == 1)
um = (3 + math.sqrt(13)) / 4
proche('E6.1 racine du polynôme', 1 + 6 * um - 4 * um * um, 0)
proche('E6.1 numérateur réduit', (1 + 4 * 2.7) * (1 + 2.7) + 4 * 2.7 * (1 + 2.7) - 3 * 2.7 * (1 + 4 * 2.7), 1 + 6 * 2.7 - 4 * 2.7 ** 2)
vrai('E6.1 maximum', round(math.sqrt(um), 2) == 1.29 and round(dB(H1(math.sqrt(um))), 1) == -1.7 and round(abs(H1(math.sqrt(um))), 2) == .82)
phi1 = lambda x: -PI / 2 + math.atan(2 * x) - 3 * math.atan(x)
for x in XS:
    proche('E6.1 dérivée de la phase', (phi1(x + 1e-6) - phi1(x - 1e-6)) / 2e-6, -(1 + 10 * x * x) / ((1 + x * x) * (1 + 4 * x * x)), 1e-5)
vrai('E6.1 phase en degrés', round(math.degrees(phi1(.5))) == -125 and round(math.degrees(phi1(1))) == -162
     and round(math.degrees(phi1(.1))) == -96 and round(math.degrees(phi1(10))) == -256)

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


# E6.2, étapes écrites du corrigé
for x in (.3, .99, 1.0, 2.5):
    w = x * w0; s = H2(w); vA = -s / (J * R2 * c * w)
    proche('E6.2 relation (1)', vA * (1 / Rp + 2 * J * c * w), 1 / R1 + J * c * w * s, 1e-9)
    proche('E6.2 relation en s', s * (1 / (J * Rp * R2 * c * w) + 2 / R2 + J * c * w), -1 / R1)
    proche('E6.2 relation (3)', s, (-R2 / (2 * R1)) / (1 + J * (R2 * c * w / 2 - 1 / (2 * Rp * c * w))))
    proche('E6.2 forme en jx/Q', s, H0 * (J * x / Q) / (1 + J * x / Q + (J * x) ** 2))
    proche('E6.2 phase', cmath.exp(J * (-PI - math.atan(Q * (x - 1 / x)))), s / abs(s))
proche('E6.2 largeur', w0 / Q, 2 / (R2 * c))
for sg in (1, -1):
    xc = (sg + math.sqrt(1 + 4 * Q * Q)) / (2 * Q)
    proche('E6.2 coupure', abs(H2(xc * w0)), abs(H0) / math.sqrt(2))
vrai('E6.2 coupures', round((-1 + math.sqrt(1 + 4 * Q * Q)) / (2 * Q), 3) == .951 and round((1 + math.sqrt(1 + 4 * Q * Q)) / (2 * Q), 2) == 1.05)
vrai('E6.2 fréquences', round(w0 / (2 * PI) / 1000, 1) == 14.5 and round(w0 / (2 * PI * Q) / 1000, 2) == 1.45 and round(w0 / (2 * PI * 4800), 2) == 3.03)
vrai('E6.2 -6, 14 et -26 dB', round(20 * math.log10(abs(H0) / Q)) == -6 and round(20 * math.log10(abs(H0))) == 14 and round(dB(H2(10 * w0))) == -26)
for n, xx, mod, amp, ph in ((1, .331, .185, .12, -1.61), (3, .992, 4.93, 1.05, -2.98), (5, 1.65, .47, .060, 1.67), (7, None, None, .024, None)):
    h = H2(n * 2 * PI * 4800); a = 2 / (n * PI) * abs(h)
    vrai('E6.2 rang %d' % n, abs(a - amp) < .006 * max(1, amp) and (xx is None or (abs(n * 2 * PI * 4800 / w0 - xx) < .006 and abs(abs(h) - mod) < .006 and abs(cmath.phase(h) - ph) < .006)))
_s2 = lambda u: sum(2 / (n * PI) * abs(H2(n * 2 * PI * 4800)) * math.sin(2 * PI * n * u + cmath.phase(H2(n * 2 * PI * 4800))) for n in range(1, 402, 2))
vrai('E6.2 valeur extrême de la sortie', round(max(abs(_s2(k / 2000)) for k in range(2000)), 2) == 1.22)
vrai('E6.2 créneau', abs(sum(math.sin((2 * p + 1) * 1.3) / (2 * p + 1) for p in range(200000)) * 2 / PI - .5) < 1e-4)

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


# E6.3 et E6.4, étapes écrites des corrigés
for x in XS + (1e-3, 1e3):
    vs = H3(x); vA = -vs / (J * x)
    proche('E6.3 nœud A', (vA - 1) + vA + J * x * (vA - vs) + J * x * vA, 0)
    proche('E6.3 relation (1)', 2 * (1 + J * x) * vA, 1 + J * x * vs)
    proche('E6.3 forme passe-bande', vs, -.5 / (1 + J * (x / 2 - 1 / x)))
    proche('E6.3 équation différentielle', ((J * x) ** 2 + 2 * J * x + 2) * vs, -J * x)
    proche('E6.3 module simplifié', 4 + (x - 2 / x) ** 2, x * x + 4 / x ** 2)
    proche('E6.3 gain (4)', dB(vs), -10 * math.log10(x * x + 4 / x ** 2))
    proche('E6.3 symétrie', abs(H3(2 / x)), abs(vs))
    vs = H4(x); vA = -vs / (J * x)
    proche('E6.4 nœud A', J * x * (vA - 1) + J * x * (vA - vs) + J * x * vA + vA, 0)
    proche('E6.4 relation (1)', (1 + 3 * J * x) * vA, J * x * (1 + vs))
    proche('E6.4 carré du dénominateur', (1 - x * x) ** 2 + 9 * x * x, 1 + 7 * x * x + x ** 4)
    proche('E6.4 gain (4)', dB(vs), -10 * math.log10(1 + 7 / x ** 2 + 1 / x ** 4))
    proche('E6.4 équation différentielle', ((J * x) ** 2 + 3 * J * x + 1) * vs, -(J * x) ** 2)
    proche('E6.4 phase', cmath.phase(vs) if cmath.phase(vs) <= 0 else cmath.phase(vs) - 2 * PI, math.atan((1 - x * x) / (3 * x)) - PI / 2)
vrai('E6.3 équivalent BF', abs(H3(1e-4) / (-J * 1e-4 / 2) - 1) < 1e-3)
vrai('E6.3 équivalent HF', abs(H3(1e4) / (J / 1e4) - 1) < 1e-3)
x1, x2 = math.sqrt(3) - 1, math.sqrt(3) + 1
proche('E6.3 produit des coupures', x1 * x2, 2)
vrai('E6.3 abscisses', round(math.log10(x1), 2) == -.14 and round(math.log10(x2), 2) == .44 and round(math.log10(r2), 2) == .15 and round(dB(H3(x1))) == -9)
proche('E6.3 phase en x1', cmath.phase(H3(x1)), -3 * PI / 4)
proche('E6.3 phase en x2', cmath.phase(H3(x2)), 3 * PI / 4)
vrai('E6.4 G(0) = -9,5 dB', round(dB(H4(1)), 1) == -9.5)
vrai('E6.4 phases', round(math.degrees(cmath.phase(H4(.1)))) in (-17, 343) and round(math.degrees(math.atan((1 - 100) / 30) - PI / 2)) == -163)
vrai('E6.4 haute fréquence', abs(H4(1e5) + 1) < 1e-4)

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


# E6.6 et E6.7, étapes écrites des corrigés
for x in (.1, .5, .9, 1.1, 2.0, 7.0):
    s = J / (x - 1 / x)
    vA = s / (2 * (1 + J * x)); vB = J * x * s / (2 * (1 + J * x))
    proche('E6.6 nœud A', vA + (vA - s) + 2 * J * x * vA, 0)
    proche('E6.6 nœud B', J * x * vB + J * x * (vB - s) + 2 * vB, 0)
    Z = 2 * (1 + J * x) / (J * x)
    proche('E6.6 impédance d entrée', Z, 2 + 2 / (J * x))
    proche('E6.6 entrée inverseuse', 1 / Z + vA + J * x * vB, 0)
    proche('E6.6 équation différentielle', ((J * x) ** 2 + 1) * s, -J * x)
    vrai('E6.6 phase', abs(cmath.phase(s) - (-PI / 2 if x < 1 else PI / 2)) < 1e-9)
proche('E6.6 compensation en x = 1', 1 / (2 * (1 + J)) + J * J / (2 * (1 + J)), 0)
T2 = r3 * c
for f in (.4 * f0, .9 * f0, 3 * f0):
    w = 2 * PI * f; s = H7(f); s3 = s / (J * T2 * w)
    proche('E6.7 nœud N', 1 / r + s * (1 / r + J * w * c) + s3 / r3, 0, 1e-9)
    proche('E6.7 équation différentielle', ((J * w) ** 2 + w0 / Q * J * w + w0 ** 2) * s, -w0 / Q * J * w, 1e-9)
for sg in (1, -1):
    xc = math.sqrt(1 + 1 / (4 * Q * Q)) + sg / (2 * Q)
    proche('E6.7 coupure', abs(H7(xc * f0)), 1 / math.sqrt(2))
vrai('E6.7 points à -3 dB', round(1 - 1 / (2 * Q), 3) == .997 and round(1 + 1 / (2 * Q), 3) == 1.003)
vrai('E6.7 constante de temps', round(2 * r * c * 1000, 1) == 9.2)
for n, mod, amp in ((1, 2.6e-3, .033), (5, 6.6e-3, .017)):
    vrai('E6.7 rang %d' % n, abs(abs(H7(n * 1650)) - mod) < 5e-5 and abs(40 / (n * PI) * abs(H7(n * 1650)) - amp) < 5e-4)
vrai('E6.7 rang 3', round(4950 / f0, 3) == .994 and round(Q * (4950 / f0 - f0 / 4950), 2) == -1.74 and round(cmath.phase(H7(4950)), 2) == -2.09 and round(abs(H7(4950)), 2) == .50)
vrai('E6.7 écart à la résonance', round(f0 - 4950) == 30 and round(df / 2) == 17 and abs(40 / (3 * PI) / (40 / (3 * PI) * abs(H7(4950))) - 2) < .01)
_s3 = lambda u: sum(40 / (n * PI) * abs(H7(n * 1650) / (T2 * 2 * PI * n * 1650)) * math.sin(2 * PI * n * u + cmath.phase(H7(n * 1650)) - PI / 2) for n in range(1, 402, 2))
vrai('E6.7 sortie de l intégrateur', max(abs(_s3(k / 2000)) for k in range(2000)) < 2.6)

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

# E6.8 et E6.9, étapes écrites des corrigés
for q in (.1, 1.0, 10.0):
    H8 = lambda x, q=q: (1 - J * q * (x - 1 / x)) / (1 + J * q * (x - 1 / x))
    for x in (.2, .9, 1.0, 1.7):
        s = H8(x); y = q * (x - 1 / x)
        proche('E6.8 diviseurs', (1 + s) / 2, 1 / (1 + J * y))
        p = J * x
        proche('E6.8 équation différentielle', (p * p + p / q + 1) * s, -(p * p - p / q + 1))
    proche('E6.8 pente en f_o', (cmath.phase(H8(1 + 1e-6)) - cmath.phase(H8(1 - 1e-6))) / 2e-6, -4 * q, 1e-5)
    for sg in (1, -1):
        xx = math.sqrt(1 + 1 / (4 * q * q)) + sg / (2 * q)
        proche('E6.8 phase à pi/2', abs(cmath.phase(H8(xx))), PI / 2)
    print('E6.8 Q = %s : x à ±pi/2 : %.4f %.4f' % (q, math.sqrt(1 + 1 / (4 * q * q)) - 1 / (2 * q), math.sqrt(1 + 1 / (4 * q * q)) + 1 / (2 * q)))
phi5 = -2 * math.atan(10 * (5 / 10 - 10 / 5))
vrai('E6.8 écart à pi au rang 5', round(PI - phi5, 2) == .13 and all(PI - abs(-2 * math.atan(10 * (n / 10 - 10 / n))) < .14 for n in (1, 2, 3, 4, 5)))
R9, L9, C9 = 1e4, 1e-3, 1e-7
w09 = 1 / math.sqrt(2 * L9 * C9); m9 = math.sqrt(L9 / (2 * C9)) / R9
H9 = lambda x: J * m9 * x / (1 - x * x + 2 * J * m9 * x)
for x in (.1, .5, 1.0, 3.0, 10.0):
    w = x * w09; s = H9(x); v = 2 * s
    proche('E6.9 loi des nœuds', (1 - v) / R9, J * C9 * w * v + v / (2 * J * L9 * w), 1e-9)
    proche('E6.9 relation (1)', s, J * L9 / R9 * w / (1 + 2 * J * L9 / R9 * w + 2 * L9 * C9 * (J * w) ** 2))
    proche('E6.9 forme en x', s, .5 * 2 * m9 * J * x / (1 + 2 * m9 * J * x + (J * x) ** 2))
vrai('E6.9 valeurs', round(w09 / 1e4, 2) == 7.07 and round(m9, 4) == .0071 and round(20 * math.log10(m9)) == -43 and round(20 * math.log10(.5), 1) == -6.0)
vrai('E6.9 largeur', abs(2 * m9 * w09 - 1 / (R9 * C9)) < 1e-6)
for x in (math.sqrt(1 + m9 * m9) - m9, math.sqrt(1 + m9 * m9) + m9):
    proche('E6.9 coupure', abs(H9(x)), .5 / math.sqrt(2))
vrai('E6.9 erreur à une décade', abs(abs(H9(.1)) / (m9 * .1) - 1) < .011 and abs(abs(H9(10)) / (m9 / 10) - 1) < .011 and abs(H9(.1)) < 1e-3)
for k, mod, amp in ((1, 2.7e-3, 3.4), (3, .5, 212), (5, 6.6e-3, 1.7)):
    vrai('E6.9 rang %d' % k, abs(abs(H9(k / 3)) - mod) < 6e-5 and abs(4000 / (k * PI) * abs(H9(k / 3)) - amp) < .5)
vrai('E6.9 domination', 4 / (3 * PI) * abs(H9(1)) / max(4 / PI * abs(H9(1 / 3)), 4 / (5 * PI) * abs(H9(5 / 3))) > 60)
Om = math.sqrt(w09 ** 2 - 1 / (2 * R9 * C9) ** 2)
r9 = complex(-1 / (2 * R9 * C9), Om)
proche('E6.9 racine', 2 * L9 * C9 * r9 * r9 + 2 * L9 / R9 * r9 + 1, 0)
vrai('E6.9 échelon', round(1000 / (2 * R9 * C9 * Om), 1) == 7.1 and abs(Om / w09 - math.sqrt(1 - m9 * m9)) < 1e-12 and 2e-5 < 1 - Om / w09 < 3e-5 and 20 < 2e-3 * Om / (2 * PI) < 25)
# E6.7 : courants demandés par les résistances de 47 ohms
s3f = 2.1
w3 = 2 * PI * 4950
s3 = s3f / (47 * 680e-9 * w3)
vrai('E6.7 courants', 44 < 1000 * s3f / 47 < 46 and 44 < 1000 * s3 / 47 < 46 and 60 < 1000 * s3 * abs(1 / 47 + J * 680e-9 * w3) < 65)
# E6.7 : courant de sortie du 3e amplificateur et phase du rang 3, valeurs exactes
w7 = 2 * PI * 1650 * 3
x7 = w7 * 680e-9 * 47
y7 = 6800 / 47 * (x7 - 1 / x7)
s7 = 40 / (3 * PI) * abs(-1 / (1 + J * y7))
s37 = s7 / (47 * 680e-9 * w7)
vrai('E6.7 64 mA', round(1000 * s37 * abs(1 / 47 + J * 680e-9 * w7)) == 64 and round(1000 * s7 / 47) == 45)
proche('E6.7 phase', cmath.phase(-1 / (1 + J * y7)), PI - math.atan(y7) - 2 * PI)
# E6.8 et E6.9 : précisions ajoutées après relecture
phi = lambda q, n: -2 * math.atan(q * (n / 10 - 10 / n))
proche('E6.8 phi1', round(phi(1, 1), 2), 2.94); proche('E6.8 phi2', round(phi(1, 2), 2), 2.73)
vrai('E6.8 pas de retard commun', round((2 * phi(1, 1)) - 2 * PI, 2) == -.40 and all(abs(cmath.phase(cmath.exp(J * (phi(q, 2) - 2 * phi(q, 1))))) > .5 for q in (.1, 1, 10)))
vrai('E6.8 rangs 9 et 11', round(4 / (9 * PI), 2) == .14 and round(4 / (11 * PI), 2) == .12)
for x in (.1, .7, 2.0):
    p = J * x; y = 10 * (x - 1 / x)
    proche('E6.8 forme en p', (1 - J * y) / (1 + J * y), -(p * p - p / 10 + 1) / (p * p + p / 10 + 1))
for x in (.5, 1.0, 1.3):
    proche('E6.9 forme en x - 1/x', H9(x), .5 / (1 + J * (x - 1 / x) / (2 * m9)))
proche('E6.9 rang 1', abs(H9(1 / 3)), 3 * m9 / math.sqrt(64 + 36 * m9 ** 2))
proche('E6.9 rang 5', abs(H9(5 / 3)), 15 * m9 / math.sqrt(256 + 900 * m9 ** 2))
proche('E6.9 discriminant', (L9 / R9) ** 2 - 2 * L9 * C9, 2 * L9 * C9 * (m9 ** 2 - 1), 1e-9)
vrai('E6.9 valeurs ajoutées', round(1 / (R9 * C9) / (2 * PI), -1) == 160 and [round(4 / (k * PI), 2) for k in (1, 3, 5)] == [1.27, .42, .25])
vrai('E6.8 écart à pi dès le rang 20', all(PI - abs(-2 * math.atan(10 * (n / 10 - 10 / n))) < .14 for n in range(20, 400)))
bilan()
