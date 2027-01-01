"""Vérification de E4.1 à E4.8 : analyse nodale complexe du réseau, indépendante du corrigé.
py contenu/electricite/e4/verif_E4.py"""
import cmath, math, os, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'scripts'))
from verif_reseau import vrai, bilan   # noqa: E402


def resoudre(dipoles, sources, masse='0'):
    """dipoles : (a, b, admittance) ; sources de tension : (plus, moins, valeur)."""
    noeuds = sorted({n for d in dipoles + sources for n in d[:2] if n != masse})
    idx = {n: k for k, n in enumerate(noeuds)}
    dim = len(noeuds) + len(sources)
    M, b = np.zeros((dim, dim), complex), np.zeros(dim, complex)
    for a, c, y in dipoles:
        for x, z in ((a, c), (c, a)):
            if x != masse:
                M[idx[x], idx[x]] += y
                if z != masse:
                    M[idx[x], idx[z]] -= y
    for k, (p, m, v) in enumerate(sources):
        r = len(noeuds) + k
        for n, sg in ((p, 1), (m, -1)):
            if n != masse:
                M[r, idx[n]] += sg
                M[idx[n], r] -= sg
        b[r] = v
    x = np.linalg.solve(M, b)
    V = {n: x[idx[n]] for n in noeuds}
    V[masse] = 0
    return V, x[len(noeuds):]                      # courants sortant des bornes positives


def proche(nom, a, b, tol=1e-9):
    vrai(nom, abs(a - b) <= tol * max(1, abs(b)), '%r au lieu de %r' % (a, b))


yR = lambda R: 1 / R
yL = lambda L, w: 1 / (1j * L * w)
yC = lambda C, w: 1j * C * w

# E4.1
L, C, w, E = .3, 2e-6, 1500.0, 5.0
for R in (10.0, 300.0, 5000.0):
    V, _ = resoudre([('G', 'A', yR(R)), ('A', '0', yC(C, w)), ('G', 'B', yL(L, w)), ('B', '0', yL(L, w))],
                    [('G', '0', E)])
    u = V['A'] - V['B']
    proche('E4.1 u', u, E / 2 * (1 - 1j * R * C * w) / (1 + 1j * R * C * w))
    proche('E4.1 module', abs(u), E / 2)
    proche('E4.1 phase', cmath.phase(u), -2 * math.atan(R * C * w))

# E4.2
R, L, C, E = 100.0, .2, 5e-6, 3.0
for w in (200.0, 1000.0, 3000.0):
    V, _ = resoudre([('P', 'A', yR(R)), ('A', '0', yL(L, w)), ('A', '0', yC(C, w))], [('P', '0', E)])
    proche('E4.2 u', V['A'], E / (1 + 1j * R * (C * w - 1 / (L * w))))
w0 = 1 / math.sqrt(L * C)
V, _ = resoudre([('P', 'A', yR(R)), ('A', '0', yL(L, w0)), ('A', '0', yC(C, w0))], [('P', '0', E)])
proche('E4.2 maximum', abs(V['A']), E)
Q = R * math.sqrt(C / L)
for w in (w0 * (math.sqrt(1 + 1 / (4 * Q * Q)) - 1 / (2 * Q)), w0 * (math.sqrt(1 + 1 / (4 * Q * Q)) + 1 / (2 * Q))):
    V, _ = resoudre([('P', 'A', yR(R)), ('A', '0', yL(L, w)), ('A', '0', yC(C, w))], [('P', '0', E)])
    proche('E4.2 à -3 dB', abs(V['A']), E / math.sqrt(2))
w1 = (-1 / R + math.sqrt(1 / R ** 2 + 4 * C / L)) / (2 * C); w2 = w1 + 1 / (R * C)
proche('E4.2 produit', w1 * w2, w0 ** 2)
proche('E4.2 courants', abs(E * yL(L, w0)), Q * E / R); proche('E4.2 courants C', abs(E * yC(C, w0)), Q * E / R)
qm = math.sqrt(99) / (1.1 - 1 / 1.1)
proche('E4.2 sélectivité', 1 / math.sqrt(1 + (qm * (1.1 - 1 / 1.1)) ** 2), 0.1)
Ca = 1 / ((2 * math.pi * 1e6) ** 2 * 200e-6); Qa = 1e5 * math.sqrt(Ca / 200e-6)
vrai('E4.2 AN', round(Ca * 1e12) == 127 and round(Qa) == 80 and round(1e3 / Qa, 1) == 12.6 and round(qm) == 52
     and round(math.sqrt(1 + (Qa * (1.1 - 1 / 1.1)) ** 2)) == 15)

# E4.3
def courant43(R1, R2, L, C, w):
    V, I = resoudre([('A', 'M', yR(R1)), ('M', '0', yC(C, w)), ('A', 'N', yR(R2)), ('N', '0', yL(L, w))],
                    [('A', '0', 1.0)])
    return I[0]


L, C = .4, 1e-4                                   # sqrt(L/C) = 63,2 ohms
for R1, R2 in ((100.0, 200.0), (20.0, 40.0)):
    w = math.sqrt((R2**2 - L / C) / (R1**2 - L / C) / (L * C))
    vrai('E4.3 en phase', abs(cmath.phase(courant43(R1, R2, L, C, w))) < 1e-9)
for R1, R2 in ((100.0, 20.0), (20.0, 100.0)):
    phases = [cmath.phase(courant43(R1, R2, L, C, w)) for w in np.logspace(0, 5, 4000)]
    vrai('E4.3 jamais en phase', all(p > 0 for p in phases) or all(p < 0 for p in phases))
r0 = math.sqrt(L / C)
vrai('E4.3 cas R1 = R2 = racine', all(abs(courant43(r0, r0, L, C, w) - 1 / r0) < 1e-9 for w in (1.0, 100.0, 1e4)))

# E4.4 : bobine (L, R) et condensateur variable
f, E, Cr, dC = 1.0e6, 0.10, 100e-12, 2.5e-12
w = 2 * math.pi * f
Q = 2 * Cr / dC
L = Q**2 / (1 + Q**2) / (Cr * w**2)
R = L * w / Q


def amp(c):
    V, _ = resoudre([('P', 'M', yR(R)), ('M', 'A', yL(L, w)), ('A', '0', yC(c, w))], [('P', '0', E)])
    return abs(V['A'])


proche('E4.4 capacité de résonance', L / (R**2 + (L * w)**2), Cr)
proche('E4.4 maximum', amp(Cr), E * math.sqrt(1 + Q**2))
vrai('E4.4 maximum local', amp(Cr) > max(amp(Cr * 1.001), amp(Cr * .999)))
for s_ in (-1, 1):
    proche('E4.4 bords de la bande', amp(Cr * (1 + s_ / Q)), amp(Cr) / math.sqrt(2))
proche('E4.4 Q', Q, 80.0)
proche('E4.4 L en µH', L * 1e6, 253.3, 1e-3)
proche('E4.4 R', R, 19.9, 2e-3)
proche('E4.4 U max', amp(Cr), 8.0, 2e-3)

# E4.5
R, w, E = 50.0, 1000.0, 7.0
L, C = R / w, 1 / (R * w)
V, _ = resoudre([('A', 'K', yR(R)), ('K', '0', yL(L, w)), ('K', 'C', yR(R)), ('C', '0', yC(C, w))], [('A', '0', E)])
proche('E4.5 v', V['C'], E / (2 + 1j))
proche('E4.5 phase', round(cmath.phase(V['C']), 2), -0.46)

# E4.6
w, L, C, R = 2 * math.pi * 500, .5, .1e-6, 500.0
U = 127 * math.sqrt(2)
V, I = resoudre([('A', 'M', yL(L, w)), ('M', '0', yR(R)), ('A', '0', yC(C, w))], [('A', '0', U)])
iL, iC, i = (V['A'] - V['M']) * yL(L, w), V['A'] * yC(C, w), I[0]
proche('E4.6 i = iL + iC', i, iL + iC)
for nom, z, mod, deg in (('iL', iL, .109, -72.3), ('iC', iC, .0564, 90.0), ('i', i, .0578, -55.1)):
    vrai('E4.6 ' + nom, abs(abs(z) - mod) < 6e-4 * (1 if mod > .1 else .2) and abs(math.degrees(cmath.phase(z)) - deg) < .06,
         '%.5f A, %.2f°' % (abs(z), math.degrees(cmath.phase(z))))
vrai('E4.6 Lw et 1/Cw', abs(L * w - 1571) < 1 and abs(1 / (C * w) - 3183) < 1 and abs(abs(R + 1j * L * w) - 1648) < 1)

# E4.7
L, C = 2e-3, 1e-9
wc = math.sqrt(2 / (L * C))
proche('E4.7 pulsation de coupure', wc, 1e6)
proche('E4.7 Rc0', math.sqrt(2 * L / C), 2000.0)
for w in (2e5, 7e5, 1.4e6):
    Zc = cmath.sqrt((L / C) * (2 - L * C * w**2))
    V, I = resoudre([('A', 'K', yL(L, w)), ('K', '0', yC(C, w)), ('K', 'B', yL(L, w)), ('B', '0', 1 / Zc)],
                    [('A', '0', 1.0)])
    proche('E4.7 Z1 = Zc', 1 / I[0], Zc, 1e-8)
    Z2 = 137.0 + 45j
    V, I = resoudre([('A', 'K', yL(L, w)), ('K', '0', yC(C, w)), ('K', 'B', yL(L, w)), ('B', '0', 1 / Z2)],
                    [('A', '0', 1.0)])
    proche('E4.7 Z1', 1 / I[0], 1j * L * w + (Z2 + 1j * L * w) / (1 - L * C * w**2 + 1j * C * w * Z2), 1e-8)

# E4.8
R, E, w = 10.0, 20.0, 1000.0
L, C = R / w, 1 / (R * w)
V, _ = resoudre([('P', 'K', yL(2 * L, w)), ('K', '0', yC(C, w)), ('K', 'M', yR(2 * R)), ('M', '0', yL(L, w)),
                 ('M', '0', yR(R))], [('P', '0', E * math.sqrt(2))])
i = V['M'] / R
proche('E4.8 i', i, E * math.sqrt(2) / R / (-1 + 4j))
vrai('E4.8 valeurs', abs(abs(i) - .686) < 5e-4 and abs(cmath.phase(i) + 1.816) < 5e-4
     and abs(math.degrees(cmath.phase(i)) + 104) < .1, '%.4f %.4f' % (abs(i), cmath.phase(i)))

# points ajoutés à la reprise du 1er janvier 2027
vrai('E4.5 degrés et nœud K', round(math.degrees(math.atan(.5))) == 27 and abs(abs((1 + 1j) / (2 + 1j)) - math.sqrt(.4)) < 1e-12)
vrai('E4.6 en phase', round(57.8 * math.cos(math.radians(55.1))) == 33 and round(109 * math.cos(math.radians(72.3))) == 33)
vrai('E4.7 courbe', abs(math.sqrt(2e-3 / 1e-9 * (2 - 2e-3 * 1e-9 * 5e5 ** 2)) - 2000 * math.sqrt(.75)) < 1e-6)
L, C = 2e-3, 1e-9
for w in (5e5, 2e6, 1e7):
    Zc = cmath.sqrt((L / C) * (2 - L * C * w**2)) if w < 1e6 else 1j * math.sqrt(L * L * w * w - 2 * L / C)
    V, _ = resoudre([('A', 'K', yL(L, w)), ('K', '0', yC(C, w)), ('K', 'B', yL(L, w)), ('B', '0', 1 / Zc)], [('A', '0', 1.0)])
    proche('E4.7 transmission', V['B'], (Zc - 1j * L * w) / (Zc + 1j * L * w), 1e-8)
vrai('E4.8 phases', abs(math.degrees(cmath.phase(3 - 2j)) + 34) < .4 and abs(-104 - 34 + 138) < 1e-9)
bilan()
