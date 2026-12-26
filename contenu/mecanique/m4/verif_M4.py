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

# M4.4 : microscope à force atomique, saut au contact, mode vibrant, bruit thermique
H, R, a, ks, kr, f0, ze, T, kB = 1.2e-19, 20e-9, .20e-9, .10, 40.0, 300e3, 5.0e-9, 300.0, 1.38e-23
C = H * R / 6
proche('M4.4 C = HR/6 = 4,0e-28', C * 1e28, 4.0)
Ep = lambda z, d, k: .5 * k * (z - d) ** 2 - C / z
zc, dc = (2 * C / ks) ** (1 / 3), 1.5 * (2 * C / ks) ** (1 / 3)
proche('M4.4 z_c = 2,0 nm', zc * 1e9, 2.0)
proche('M4.4 d_c = 3,0 nm', dc * 1e9, 3.0)
dz = lambda z: z + C / (ks * z ** 2)
vrai('M4.4 minimum de d(z_e) en z_c', dz(zc) < dz(zc * 1.01) and dz(zc) < dz(zc * .99) and abs(dz(zc) - dc) < 1e-18)
# forces : dE_p/dz nulle à l'équilibre, signe de la dérivée seconde
for z, stable in ((1.0e-9, False), (4.0e-9, True)):
    d = dz(z)
    vrai('M4.4 équilibre en %g nm' % (z * 1e9), abs(d1(lambda y: Ep(y, d, ks), z, 1e-13)) < 1e-4 * C / z ** 2)
    vrai('M4.4 stabilité en %g nm' % (z * 1e9), (d2(lambda y: Ep(y, d, ks), z, 1e-12) > 0) == stable)
vrai('M4.4 pas d\'équilibre hors contact si d < d_c', all(ks * (z - .9 * dc) + C / z ** 2 > 0 for z in (a + i * 1e-11 for i in range(1000))))
# descente quasi statique : la pointe suit le minimum stable jusqu'à d_c puis tombe
def relaxe(z, d, k):
    pas = 1e-12
    for _ in range(200000):
        g = k * (z - d) + C / z ** 2
        if g > 0 and z - pas < a:
            return a
        nz = z - pas if g > 0 else z + pas
        if (k * (nz - d) + C / nz ** 2) * g < 0:
            return nz
        z = nz
    return z
z = 10e-9
suivi = []
for d in (8e-9, 5e-9, 3.5e-9, 3.05e-9, 2.95e-9):
    z = relaxe(z, d, ks); suivi.append(z)
vrai('M4.4 avant d_c la pointe reste au-dessus de z_c', all(x > zc for x in suivi[:-1]), suivi)
vrai('M4.4 sous d_c la pointe est au contact', suivi[-1] == a, suivi[-1])
dr = a + C / (ks * a ** 2)
proche('M4.4 d_r = 100 nm', dr * 1e9, 100.2, 1e-3)
vrai('M4.4 contact maintenu avant d_r', relaxe(a, .99 * dr, ks) == a)
vrai('M4.4 décollement après d_r', relaxe(a + 2e-12, 1.01 * dr, ks) > 50e-9)
proche('M4.4 force de décollement 10 nN', C / a ** 2 * 1e9, 10.0)
proche('M4.4 déflexion avant le saut z_c/2', (dc - zc) * 1e9, 1.0)
km = 2 * C / a ** 3
proche('M4.4 k_m = 100 N/m', km, 100.0)
# oscillations : intégration numérique du mouvement près de l'équilibre
m = kr / (2 * pi * f0) ** 2
d = ze + C / (kr * ze ** 2)
def acc(z): return (-kr * (z - d) - C / z ** 2) / m
h, z, v, t, passages = 1 / f0 / 4000, ze + 1e-11, 0.0, 0.0, []
while len(passages) < 21:
    k1, l1 = v, acc(z); k2, l2 = v + h / 2 * l1, acc(z + h / 2 * k1)
    k3, l3 = v + h / 2 * l2, acc(z + h / 2 * k2); k4, l4 = v + h * l3, acc(z + h * k3)
    nz = z + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4); v += h / 6 * (l1 + 2 * l2 + 2 * l3 + l4)
    if (z - ze) < 0 <= (nz - ze): passages.append(t + h * (ze - z) / (nz - z))
    z = nz; t += h
f = 20 / (passages[-1] - passages[0])
ff = f0 * sqrt(1 - 2 * C / (kr * ze ** 3))
vrai('M4.4 fréquence intégrée = formule', abs(f - ff) < .05, (f, ff))
proche('M4.4 décalage approché -24 Hz', -f0 * C / (kr * ze ** 3), -24.0)
vrai('M4.4 approximation du décalage', abs((ff - f0) + f0 * C / (kr * ze ** 3)) < .01, ff - f0)
for k, e, F in ((ks, 2.035e-10, 2.035e-11), (kr, 1.0173e-11, 4.069e-10)):
    ee = sqrt(kB * T / k)
    proche('M4.4 écart quadratique k=%g' % k, ee * 1e12, e * 1e12, 1e-3)
    proche('M4.4 force de bruit k=%g' % k, k * ee * 1e12, F * 1e12, 1e-3)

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
