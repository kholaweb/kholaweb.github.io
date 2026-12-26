"""Vérification de M3.1 à M3.16 : dérivations (différences finies), intégrations numériques.
    py contenu/mecanique/m3/verif_M3.py"""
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
# M3.1
K, m, al = 0.7, 0.3, 0.4
Ep = lambda x: m * g * x * sin(al) + K / x
xe = sqrt(K / (m * g * sin(al)))
proche('M3.1 équilibre', d1(Ep, xe), 0)
proche('M3.1 pulsation', d2(Ep, xe) / m, 2 * sqrt(m * (g * sin(al)) ** 3 / K) , 1e-5)
# M3.2
W = .5 * .01 * 16 - .01 * 10 * 1
proche('M3.2 travail', W, -0.02); proche('M3.2 force', -W / (pi / 2), 0.0127, 5e-3)
# M3.3
a, M_, N_ = 1.3, 2.0, 3.0
y = lambda x: M_ * (1 - x / N_)
proche('M3.3 MN', integre(lambda x: a * (y(x) ** 2 - x * x * (-M_ / N_)), 0, N_), a * M_ * N_ * (M_ + N_) / 3, 1e-6)
# M3.5
a_, b_, w = 3.0, 2.0, 1.7
t = pi / (4 * w)
r2 = (a_ * cos(w * t)) ** 2 + (b_ * sin(w * t)) ** 2
proche('M3.5 équipartition', r2, (a_ ** 2 + b_ ** 2) / 2)
for k in range(4):
    t = pi / (4 * w) + k * pi / (2 * w)
    proche('M3.5 instants %d' % k, (a_ * cos(w * t)) ** 2 + (b_ * sin(w * t)) ** 2, (a_ ** 2 + b_ ** 2) / 2)
# M3.6
E0, a_, m = 2.0, 0.8, 0.5
Ep = lambda x: -E0 * exp(-x * x / a_ ** 2)
proche('M3.6 xm', .5 * m * (E0 / m) + Ep(0), Ep(a_ * sqrt(log(2))))
proche('M3.6 vmin', .5 * m * (2 * E0 / m) + Ep(0), 0)
proche('M3.6 pulsation', d2(Ep, 0) / m, 2 * E0 / (m * a_ ** 2), 1e-5)
# M3.7
a_, K, l, M = 0.5, 40.0, 0.75, 0.2
Ep = lambda th: -M * g * a_ * cos(th) + .5 * K * (2 * a_ * cos(th / 2) - l) ** 2
def Fv(th):
    u, v = (cos(th), sin(th)), (-sin(th), cos(th))
    PW = (-a_ - a_ * cos(th), -a_ * sin(th))
    n = sqrt(PW[0] ** 2 + PW[1] ** 2)
    proche('M3.7 module %g' % th, n, 2 * a_ * cos(th / 2))
    T = (K * (n - l) * PW[0] / n, K * (n - l) * PW[1] / n)
    return (T[0] + M * g) * v[0] + T[1] * v[1]
for th in (0.3, 1.1):
    proche('M3.7 F_v %g' % th, Fv(th), -M * g * sin(th) + K * (2 * a_ * cos(th / 2) - l) * sin(th / 2))
    proche('M3.7 Ep %g' % th, -d1(Ep, th) / a_, -M * g * sin(th) + K * (2 * a_ * cos(th / 2) - l) * sin(th / 2), 1e-6)
ti = 2 * math.acos(K * l / (2 * (K * a_ - M * g)))
vrai('M3.7 existence', 0 < ti < pi / 2, ti)
proche('M3.7 équilibre', d1(Ep, ti), 0)
proche('M3.7 stabilité', d2(Ep, ti), a_ * (K * a_ - M * g) * sin(ti / 2) ** 2, 1e-5)
vrai('M3.7 origine instable', d2(Ep, 0) < 0)
# M3.8
K1, K2 = 3.0, 5.0
V = lambda r: K1 * r * r / 2 + K2 / r
r0 = (K2 / K1) ** (1 / 3)
proche('M3.8 V(r0)', V(r0), 1.5 * (K1 * K2 ** 2) ** (1 / 3)); proche('M3.8 V\'\'', d2(V, r0), 3 * K1, 1e-4)
# M3.9
k, m, a_ = 30.0, 0.5, None
a_ = m * g / k
Ep = lambda th: -m * g * a_ * sin(th) + 2 * k * a_ ** 2 * sin(th / 2) ** 2
proche('M3.9 équilibre', d1(Ep, pi / 4), 0, 1e-8)
proche('M3.9 pulsation', d2(Ep, pi / 4) / (m * a_ ** 2), sqrt(2) * k / m, 1e-4)
# M3.10
m, a_, b_, k = 0.2, 1.0, 1.8, 2.0
lam = (k * b_ / (m * g)) ** (1 / 3)
Ep = lambda th: -m * g * a_ * cos(th) + k / sqrt(a_ ** 2 + b_ ** 2 - 2 * a_ * b_ * cos(th))
for th in (0.4, 2.0):
    r = sqrt(a_ ** 2 + b_ ** 2 - 2 * a_ * b_ * cos(th))
    proche('M3.10 équation %g' % th, -d1(Ep, th) / (m * a_ ** 2), g / a_ * sin(th) * (lam ** 3 / r ** 3 - 1), 1e-6)
# M3.11
m, r, k = 0.2, 0.5, 3.0
Ep = lambda th: m * g * r * sin(th) + .5 * k * (2 * r * cos(th / 2)) ** 2
te = math.atan(m * g / (k * r))
proche('M3.11 équilibres', d1(Ep, te), 0); proche('M3.11 équilibre 2', d1(Ep, te + pi), 0)
vrai('M3.11 stabilité', d2(Ep, te) < 0 < d2(Ep, te + pi))
# M3.12
m, E, r0, v0 = 0.7, 0.9, 1.2, 0.4
Kp = (E - .5 * m * v0 ** 2) * r0 ** 2
r = lambda t: sqrt(2 * E / m * t * t + 2 * r0 * v0 * t + r0 ** 2)
for t in (0.5, 2.0):
    proche('M3.12 énergie t=%g' % t, .5 * m * d1(r, t) ** 2 + Kp / r(t) ** 2, E, 1e-6)
# M3.13
proche('M3.13 travail', -5 * 1 * 1, -5)
# M3.14
m, P, vl = 900.0, 60e3, 40.0
beta = P / (m * vl ** 3)
x = integre(lambda v: m * v * v / (P - beta * m * v ** 3), 0, vl / 2)
proche('M3.14 x', x, 42.7, 2e-3); proche('M3.14 beta', beta, 1.04e-3, 3e-3)
# M3.15 : perle sur un cercle, ressort de longueur à vide a, masse variable
a_, k = 0.30, 20.0
mc = k * a_ / (2 * g)
Ep = lambda th, m: .5 * k * (2 * a_ * cos(th / 2) - a_) ** 2 - m * g * a_ * cos(th)
for x in (.3, .5, .8):
    m = x * mc
    te = 2 * math.acos(1 / (2 - x))
    proche('M3.15 équilibre m/mc=%g' % x, d1(lambda t: Ep(t, m), te), 0, 1e-7)
    vrai('M3.15 stabilité latérale', d2(lambda t: Ep(t, m), te) > 0)
    vrai('M3.15 origine instable', d2(lambda t: Ep(t, m), 0) < 0)
for x in (1.2, 2.0, 5.0):
    m = x * mc
    w2 = d2(lambda t: Ep(t, m), 0) / (m * a_ ** 2)
    proche('M3.15 pulsation en bas m/mc=%g' % x, w2, g / a_ * (1 - 1 / x), 1e-4)
    T = 2 * pi / sqrt(w2)
    proche('M3.15 masse déduite de T', mc / (1 - 4 * pi ** 2 * a_ / (g * T * T)), m, 1e-4)
    vrai('M3.15 pas d\'autre équilibre', all(d1(lambda t: Ep(t, m), t) > 0 for t in (.2 * n for n in range(1, 15))))
m = mc / 2
te = 2 * math.acos(2 / 3)
proche('M3.15 w² = 5g/3a', d2(lambda t: Ep(t, m), te) / (m * a_ ** 2), 5 * g / (3 * a_), 1e-4)
proche('M3.15 barrière = ka²/6', Ep(0, m) - Ep(te, m), k * a_ ** 2 / 6, 1e-9)
proche('M3.15 vitesse minimale', sqrt(2 * (Ep(0, m) - Ep(te, m)) / m), 2 * sqrt(g * a_ / 3), 1e-9)
proche('M3.15 numérique mc', mc, .3058, 1e-3)
T1 = 2 * pi * sqrt(3 * a_ / (5 * g))
proche('M3.15 numérique période latérale', T1, .851, 1e-3)
proche('M3.15 numérique vitesse', 2 * sqrt(g * a_ / 3), 1.981, 1e-3)

# M3.16
a_, al, lam = 0.5, 0.6, 1.6
l0 = 1 / sqrt(math.tan(al)); w0 = sqrt(g / a_)
Eeff = lambda r: a_ ** 2 * w0 ** 2 * (a_ ** 2 * lam ** 2 / (2 * r * r) + l0 ** 2 * r / a_)
rm = a_ * (lam / l0) ** (2 / 3)
proche('M3.16 minimum', d1(Eeff, rm), 0, 1e-6)
u = lam / (4 * l0 ** 2) * (lam + sqrt(lam ** 2 + 8 * l0 ** 2))
proche('M3.16 seconde racine', Eeff(u * a_), Eeff(a_))
# intégration du mouvement : r reste entre a et la seconde racine
tan = math.tan(al)
def acc(r):
    return (a_ ** 4 * lam ** 2 * w0 ** 2 / r ** 3 - g / tan) / (1 + 1 / tan ** 2)
r, v, h = a_, 0.0, 2e-4
lo = hi = a_
for _ in range(20000):
    v += h / 2 * acc(r); r += h * v; v += h / 2 * acc(r)
    lo, hi = min(lo, r), max(hi, r)
proche('M3.16 r min', lo, min(a_, u * a_), 1e-4); proche('M3.16 r max', hi, max(a_, u * a_), 1e-4)
bilan()
