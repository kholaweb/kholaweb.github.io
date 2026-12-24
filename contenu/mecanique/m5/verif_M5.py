"""Vérification de M5.1 à M5.5 : dérivations (différences finies), intégrations numériques.
    py contenu/mecanique/m5/verif_M5.py"""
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


import cmath

g = 9.81
def rk4(f, y, t1, n=4000):
    h = t1 / n
    for _ in range(n):
        p = f(y)
        q = f([a + h / 2 * b for a, b in zip(y, p)])
        r = f([a + h / 2 * b for a, b in zip(y, q)])
        s = f([a + h * b for a, b in zip(y, r)])
        y = [a + h / 6 * (b + 2 * c + 2 * d + e) for a, b, c, d, e in zip(y, p, q, r, s)]
    return y



def regime(f, T, t0, n=40000):
    """Intègre y' = f(t, y) depuis le repos jusqu'à t0 (le temps est la dernière variable)."""
    return rk4(f, [0.0, 0.0, 0.0], t0, n)


# M5.1 : amplitude de la vitesse en régime établi
m, al, k, F0, w = 10.0, 60.0, 1e4, 30.0, 40.0
lam, w0 = al / (2 * m), sqrt(k / m)
t = 12.0
y = regime(lambda y: [y[1], F0 / m * cos(w * y[2]) - 2 * lam * y[1] - w0 ** 2 * y[0], 1.0], None, t)
V = 1j * w * (F0 / m) / (w0 ** 2 - w ** 2 + 2j * lam * w)
proche('M5.1 vitesse', y[1], (V * cmath.exp(1j * w * t)).real, 1e-6)
proche('M5.1 module', abs(V), F0 / m / sqrt(4 * lam ** 2 + (w - w0 ** 2 / w) ** 2))
vrai('M5.1 omega_o', abs(sqrt(4e6 / 10) - 632) < 1 and abs(sqrt(1e6 / 10) - 316) < 1)
vrai('M5.1 k donne la plus grande réponse', abs(628 - 4e5 / 628) < 10 and abs(628 - 1e5 / 628 - 469) < 1)

# M5.2 : élongation et vitesse, déphasages
m, k, h, XA, w = .2, 30.0, .9, .04, 9.0
w0 = sqrt(k / m); Q = m * w0 / h; u = w / w0
t = 9.0
y = regime(lambda y: [y[1], w0 ** 2 * XA * cos(w * y[2]) - w0 / Q * y[1] - w0 ** 2 * y[0], 1.0], None, t)
Xm = XA / sqrt((1 - u * u) ** 2 + (u / Q) ** 2)
dph = -(math.atan2(u / Q, 1 - u * u))
proche('M5.2 élongation', y[0], Xm * cos(w * t + dph), 1e-6)
Vm = w0 * XA * Q / sqrt(1 + Q * Q * (u - 1 / u) ** 2)
proche('M5.2 amplitude vitesse', Vm, w * Xm)
proche('M5.2 phase vitesse', y[1], Vm * cos(w * t - math.atan(Q * (u - 1 / u))), 1e-6)

# M5.3 : décollage
z0, w = .025, pi * 60 / 3.6
tD = math.acos(-g / (z0 * w * w)) / w
zD = z0 * (1 - cos(w * tD)); vD = z0 * w * sin(w * tD)
proche('M5.3 z_D', zD, z0 + g / w ** 2)
proche('M5.3 z_M', zD + vD ** 2 / (2 * g), z0 + g / (2 * w * w) + z0 ** 2 * w * w / (2 * g))
proche('M5.3 durée', 2 * vD / g, 2 * z0 * w / g * sqrt(1 - g * g / (z0 ** 2 * w ** 4)))
vrai('M5.3 z_M = 11,4 cm', abs(zD + vD ** 2 / (2 * g) - .114) < .0005, zD + vD ** 2 / (2 * g))
vrai('M5.3 durée = 0,26 s', abs(2 * vD / g - .264) < .001, 2 * vD / g)
t = tD + 1e-4
while zD + vD * (t - tD) - g * (t - tD) ** 2 / 2 > z0 * (1 - cos(w * t)):
    t += 1e-5
vrai('M5.3 retour au sol après 0,25 s', abs(t - tD - .253) < .001, t - tD)
wm = sqrt(g / z0)
vrai('M5.3 v_max = 6,3 m/s = 23 km/h', abs(2 * wm / (2 * pi) - 6.31) < .01 and abs(2 * wm / (2 * pi) * 3.6 - 22.7) < .1)

# M5.4 : véhicule
m, k, h, a, w = 900.0, 4e4, 3000.0, .05, 11.0
t = 8.0
y = regime(lambda y: [y[1], (k * a * cos(w * y[2]) - h * a * w * sin(w * y[2]) - h * y[1] - k * y[0]) / m, 1.0], None, t)
Z = a * (k + 1j * h * w) / (k - m * w * w + 1j * h * w)
proche('M5.4 régime permanent', y[0], (Z * cmath.exp(1j * w * t)).real, 1e-6)
proche('M5.4 module', abs(Z), a * sqrt((k * k + h * h * w * w) / ((k - m * w * w) ** 2 + h * h * w * w)))
w0 = sqrt(k / m); w2 = sqrt(2) * w0
proche('M5.4 amplitude a en u = racine de 2', abs(a * (k + 1j * h * w2) / (k - m * w2 * w2 + 1j * h * w2)), a)

# M5.5 : oscillateur à point d'attache mobile
m, k, b, a0, w = .3, 25.0, .4, .02, 8.0
w0 = sqrt(k / m); Q = sqrt(m * k) / b
H = 1 / (1 + 1j * Q * (w / w0 - w0 / w))
proche('M5.5 B/A', 1j * w * (k / m) / (w0 ** 2 - w * w + 1j * b * w / m), k / b * H)
t = 20.0
y = regime(lambda y: [y[1], k / m * a0 * cos(w * y[2]) - b / m * y[1] - k / m * y[0], 1.0], None, t)
proche('M5.5 vitesse', y[1], (k / b * H * a0 * cmath.exp(1j * w * t)).real, 1e-6)
phi = lambda w: -math.atan(Q * (w / w0 - w0 / w))
proche('M5.5 pente de la phase', d1(phi, w0), -2 * Q / w0, 1e-6)

bilan()
