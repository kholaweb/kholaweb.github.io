"""Vérification de M4.1 à M4.7 : dérivations (différences finies), intégrations numériques.
    py contenu/mecanique/m4/verif_M4.py"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'scripts'))
from verif_reseau import vrai, bilan   # noqa: E402

cos, sin, sqrt, exp, pi, log = math.cos, math.sin, math.sqrt, math.exp, math.pi, math.log


def proche(nom, a, b, tol=1e-6):
    vrai(nom, abs(a - b) <= tol * max(1, abs(b)), '%r / %r' % (a, b))


def d1(f, x, h=1e-5):
    return (f(x + h) - f(x - h)) / (2 * h)


def d2(f, x, h=1e-4):
    return (f(x + h) - 2 * f(x) + f(x - h)) / h ** 2


def integre(f, a, b, n=20000):
    h = (b - a) / n
    return h * sum(f(a + (i + .5) * h) for i in range(n))


g = 9.81
# M4.1 : force horizontale, pulsation
k1, k2, a, l0, m = 30.0, 50.0, .40, .25, .2
Ep = lambda x: .5 * (k1 + k2) * (sqrt(a * a + x * x) - l0) ** 2
proche('M4.1 pulsation', sqrt(d2(Ep, 0.0) / m), sqrt((k1 + k2) / m * (1 - l0 / a)), 1e-4)


def rk4(f, y, t1, n=4000):
    h = t1 / n
    for _ in range(n):
        p = f(y)
        q = f([a + h / 2 * b for a, b in zip(y, p)])
        r = f([a + h / 2 * b for a, b in zip(y, q)])
        s = f([a + h * b for a, b in zip(y, r)])
        y = [a + h / 6 * (b + 2 * c + 2 * d + e) for a, b, c, d, e in zip(y, p, q, r, s)]
    return y


# M4.2 : oscillateurs couplés, solution contre intégration numérique
w0, x1m, x2m, t = 5.0, .03, -.01, 2.3
y = rk4(lambda y: [y[2], y[3], w0 ** 2 * (-2 * y[0] + y[1]), w0 ** 2 * (y[0] - 2 * y[1])], [x1m, x2m, 0, 0], t)
s, dd = (x1m + x2m) / 2, (x1m - x2m) / 2
proche('M4.2 x1', y[0], s * cos(w0 * t) + dd * cos(sqrt(3) * w0 * t))
proche('M4.2 x2', y[1], s * cos(w0 * t) - dd * cos(sqrt(3) * w0 * t))

# M4.3 : viscosité retrouvée à partir des périodes
m, k, r, eta = .05, 20.0, .01, 1.2
lam = 3 * pi * eta * r / m
T0, T = 2 * pi / sqrt(k / m), 2 * pi / sqrt(k / m - lam ** 2)
proche('M4.3 eta', 2 * m * sqrt(T * T - T0 * T0) / (3 * r * T * T0), eta)

# M4.4 : microscope à force atomique
A, B = 1e-88, 1e-29
U = lambda z: A / z ** 7 - B / z
F = lambda z: 7 * A / z ** 8 - B / z ** 2
for z in (1.6e-10, 3e-10):
    proche('M4.4 F = -dU/dz', F(z) * 1e10, -d1(U, z, 1e-15) * 1e10, 1e-5)
zm, z1, z2 = (7 * A / B) ** (1 / 6), (28 * A / B) ** (1 / 6), (84 * A / B) ** (1 / 6)
vrai('M4.4 z_m = 2,0e-10 m', abs(zm - 2.03e-10) < .005e-10, zm)
vrai('M4.4 U(z_m) = -4,2e-20 J', abs(U(zm) + 4.22e-20) < .01e-20, U(zm))
proche('M4.4 U(z_m) formule', U(zm) * 1e20, -6 / 7 * B / zm * 1e20)
vrai('M4.4 U nul en 1,47e-10', abs((A / B) ** (1 / 6) - 1.468e-10) < .002e-10, (A / B) ** (1 / 6))
vrai('M4.4 z_1 = 2,6e-10', abs(z1 - 2.558e-10) < .002e-10, z1)
vrai('M4.4 F(z_1) = -1,15e-10 N', abs(F(z1) + 1.146e-10) < .002e-10, F(z1))
dF = lambda z: -56 * A / z ** 9 + 2 * B / z ** 3
vrai('M4.4 pente maximale de F = 0,46 N/m en 3,1e-10', abs(dF(z2) - .46) < .002 and abs(z2 - 3.07e-10) < .005e-10, (dF(z2), z2))
vrai('M4.4 maximum de F\'', dF(z2) > dF(z2 * 1.02) and dF(z2) > dF(z2 * .98))
vrai('M4.4 F\'(1,5e-10) = -140 N/m', abs(dF(1.5e-10) + 140) < 1, dF(1.5e-10))


def equilibre(d, k, lo, hi):
    f = lambda z: F(z) - k * (z - d)
    for _ in range(80):
        mi = (lo + hi) / 2
        lo, hi = (mi, hi) if f(mi) * f(lo) > 0 else (lo, mi)
    return lo


k, d0, dd = 1.0, .8e-10, 1e-13
z0 = equilibre(d0, k, 1.5e-10, 2.0e-10)
proche('M4.4 delta z', (equilibre(d0 + dd, k, 1.5e-10, 2.0e-10) - z0) / dd, 1 / (1 - dF(z0) / k), 1e-3)

# M4.5 : gravimètre
a, b, k, m = .30, .44, 60.0, .8
leq = sqrt(a * a + b * b)
l0 = leq * (1 - m * g / (k * a))
proche('M4.5 longueur à l\'équilibre', k * a * l0 / (k * a - m * g), leq)
E = lambda th: m * g * b * sin(th) + .5 * k * (sqrt(a * a + b * b - 2 * a * b * sin(th)) - l0) ** 2
vrai('M4.5 équilibre horizontal', abs(d1(E, 0.0)) < 1e-6, d1(E, 0.0))
proche('M4.5 période', 2 * pi * sqrt(m * b * b / d2(E, 0.0)), 2 * pi * sqrt(m * (a * a + b * b) / (a * (k * a - m * g))), 1e-4)


def periode(gg):
    """Période sur le même appareil (l0 fixé) quand g varie : l'équilibre se déplace."""
    E = lambda th: m * gg * b * sin(th) + .5 * k * (sqrt(a * a + b * b - 2 * a * b * sin(th)) - l0) ** 2
    lo, hi = -.5, .5
    for _ in range(60):
        mi = (lo + hi) / 2
        lo, hi = (mi, hi) if d1(E, mi) < 0 else (lo, mi)
    return 2 * pi * sqrt(m * b * b / d2(E, lo))


proche('M4.5 sensibilité', (periode(g + 1e-3) - periode(g - 1e-3)) / 2e-3 * g / periode(g), 3 * m * g / (2 * (k * a - m * g)), 1e-3)

bilan()
