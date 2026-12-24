"""Vérification de M6.1 à M6.7 : dérivations (différences finies), intégrations numériques.
    py contenu/mecanique/m6/verif_M6.py"""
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




# M6.1 : pendule conique, accélération de la trajectoire circulaire contre les forces
l, al, m = .8, .6, .3
v = sin(al) * sqrt(g * l / cos(al))
r = l * sin(al)
T = m * g / cos(al)
proche('M6.1 composante horizontale', T * sin(al), m * v * v / r)

# M6.2 : équilibres et période
R, k, m = .5, 12.0, .4
the = math.atan(k * R / (m * g))
f = lambda th: -(g / R) * sin(th) + (k / m) * cos(th)
vrai('M6.2 équilibres', abs(f(the)) < 1e-9 and abs(f(the + pi)) < 1e-9)
proche('M6.2 pulsation stable', -d1(f, the), g / (R * cos(the)), 1e-6)
proche('M6.2 autre forme', g / (R * cos(the)), sqrt((g / R) ** 2 + (k / m) ** 2))
vrai('M6.2 second équilibre instable', d1(f, the + pi) > 0)

# M6.4 : cercle passant par le centre de force
R, C, m = .7, 1.3, .2
u = lambda th: 1 / (2 * R * cos(th))
for th in (.3, .9):
    r = 2 * R * cos(th)
    vm = C / (2 * R)
    v2 = C * C * (d1(u, th) ** 2 + u(th) ** 2)
    proche('M6.4 vitesse', sqrt(v2), vm * (2 * R / r) ** 2, 1e-6)
    a = -C * C * u(th) ** 2 * (d2(u, th) + u(th))
    proche('M6.4 force', m * a, -32 * m * R ** 4 * vm ** 2 / r ** 5, 1e-5)

# M6.5 : tige y = x + d puis mouvement libre
m, k, d, a, v0 = .5, 8.0, 1.0, .3, .2
w0 = sqrt(k / m)
t = 1.7
y = rk4(lambda y: [y[1], -k * (2 * y[0] + d) / (2 * m)], [a, 0.0], t)
proche('M6.5 sur la tige', y[0], (a + d / 2) * cos(w0 * t) - d / 2)
y = rk4(lambda y: [y[2], y[3], -k / m * y[1], -k / m * y[0]], [a, a, v0, -v0], t)
proche('M6.5 x libre', y[0], a * cos(w0 * t) + v0 / w0 * math.sinh(w0 * t))
proche('M6.5 y libre', y[1], a * cos(w0 * t) - v0 / w0 * math.sinh(w0 * t))

# M6.6 : conique d'excentricité e > 1
p, e, C, th = .9, 1.6, 1.1, .7
u = lambda th: (1 + e * cos(th)) / p
proche('M6.6 loi de force', C * C * u(th) ** 2 * (d2(u, th) + u(th)), C * C * u(th) ** 2 / p, 1e-6)

# M6.7 : sismographe
a, K, m, l, al = .05, 40.0, .2, .08, 1.2
b = m * g * a / (K * l * sin(al))
f = lambda th: -(g / a) * cos(th) + K * l * b / (m * a * a) * sin(al - th)
proche('M6.7 repos horizontal', f(0), 0.0)
for th in (-.4, .7):
    proche('M6.7 équation exacte', f(th), -g / (a * math.tan(al)) * sin(th))
al0 = math.atan(g * 20 ** 2 / (4 * pi ** 2 * a))
vrai('M6.7 tan alpha = 1988', abs(math.tan(al0) - 1988) < 1, math.tan(al0))
vrai('M6.7 alpha = 89,97°', abs(math.degrees(al0) - 89.971) < .001, math.degrees(al0))

bilan()
