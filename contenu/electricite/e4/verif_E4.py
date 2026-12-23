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

# E4.4
L, C, E = .1, 1e-5, 2.0
w0 = 1 / math.sqrt(L * C)
for x in (.4, 1.7):
    w = x * w0
    V, _ = resoudre([('P', 'A', yL(L, w)), ('A', '0', yC(C, w))], [('P', '0', E)])
    proche('E4.4 LC', V['A'], E / (1 - x**2))
for Q in (.6, 1.5, 5.0):
    R = L * w0 / Q

    def amp(x):
        w = x * w0
        V, _ = resoudre([('P', 'M', yL(L, w)), ('M', 'A', yR(R)), ('A', '0', yC(C, w))], [('P', '0', E)])
        return V['A']

    proche('E4.4 RLC', amp(1.3), E / (1 - 1.3**2 + 1j * 1.3 / Q))
    xs = np.linspace(.001, 3, 30000)
    a = [abs(amp(x)) for x in xs[::10]]
    if Q > 1 / math.sqrt(2):
        xr = math.sqrt(1 - 1 / (2 * Q**2))
        proche('E4.4 amplitude à la résonance', abs(amp(xr)), Q * E / math.sqrt(1 - 1 / (4 * Q**2)))
        vrai('E4.4 maximum en xr', abs(amp(xr)) >= max(a) - 1e-9)
    else:
        vrai('E4.4 pas de résonance', all(y2 <= y1 + 1e-12 for y1, y2 in zip(a, a[1:])))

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

bilan()
