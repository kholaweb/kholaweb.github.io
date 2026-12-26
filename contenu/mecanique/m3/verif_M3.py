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
# M3.10 (réécrit) : pendule électrostatique
def _m3_10():
    import math, os, sys
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'scripts'))
    from math import cos, sin, sqrt, exp, pi, log, atan, atan2
    def proche(nom, a, b, tol=1e-6):
        vrai(nom, abs(a - b) <= tol * max(1, abs(b)), '%r / %r' % (a, b))
    def rk4(f, y, t1, n=4000):
        h, t = t1 / n, 0.0
        for _ in range(n):
            k1 = f(t, y)
            k2 = f(t + h / 2, [u + h / 2 * k for u, k in zip(y, k1)])
            k3 = f(t + h / 2, [u + h / 2 * k for u, k in zip(y, k2)])
            k4 = f(t + h, [u + h * k for u, k in zip(y, k3)])
            y = [u + h / 6 * (a + 2 * b + 2 * c + d) for u, a, b, c, d in zip(y, k1, k2, k3, k4)]
            t += h
        return y
    from verif_reseau import vrai
    import math as _m
    m_, a_, g_ = 0.50e-3, 0.40, 9.81
    def Ep(th, k): return -m_ * g_ * a_ * _m.cos(th) + k / (2 * a_ * _m.sin(th / 2))
    th = _m.radians(30)
    r_ = 2 * a_ * _m.sin(th / 2)
    k_ = m_ * g_ * r_**3 / a_
    q = _m.sqrt(k_ / 9.0e9)
    assert abs(r_ - 0.207) < 5e-4 and abs(q - 1.10e-7) < 5e-10, (r_, q)
    h = 1e-5
    assert abs((Ep(th + h, k_) - Ep(th - h, k_)) / (2 * h)) < 1e-9
    d2 = (Ep(th + h, k_) - 2 * Ep(th, k_) + Ep(th - h, k_)) / h**2
    assert abs(d2 - 3 * m_ * g_ * a_ * _m.cos(th / 2)**2) / d2 < 1e-4
    w = _m.sqrt(3 * g_ / a_) * _m.cos(th / 2)
    assert abs(d2 / (m_ * a_**2) - w**2) / w**2 < 1e-4
    assert abs(2 * _m.pi / w - 0.758) < 5e-4, 2 * _m.pi / w
    frac = (_m.sin(_m.radians(10)) / _m.sin(_m.radians(15)))**1.5
    assert abs(frac - 0.55) < 0.005, frac
    assert k_ < 8 * m_ * g_ * a_**2
    print('M3.10 réécrit : contrôles passés')


_m3_10()
# M3.11 (réécrit) : anneau, ressort et pesanteur apparente
def _m3_11():
    import math, os, sys
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'scripts'))
    from math import cos, sin, sqrt, exp, pi, log, atan, atan2
    def proche(nom, a, b, tol=1e-6):
        vrai(nom, abs(a - b) <= tol * max(1, abs(b)), '%r / %r' % (a, b))
    def rk4(f, y, t1, n=4000):
        h, t = t1 / n, 0.0
        for _ in range(n):
            k1 = f(t, y)
            k2 = f(t + h / 2, [u + h / 2 * k for u, k in zip(y, k1)])
            k3 = f(t + h / 2, [u + h / 2 * k for u, k in zip(y, k2)])
            k4 = f(t + h, [u + h * k for u, k in zip(y, k3)])
            y = [u + h / 6 * (a + 2 * b + 2 * c + d) for u, a, b, c, d in zip(y, k1, k2, k3, k4)]
            t += h
        return y
    from verif_reseau import vrai
    import math as _m
    m_, r_, k_, g_ = 0.10, 0.25, 3.0, 9.81
    gp = _m.hypot(g_, k_ * r_ / m_); al = _m.atan(k_ * r_ / (m_ * g_))
    assert abs(gp - 12.35) < 0.005 and abs(_m.degrees(al) - 37.4) < 0.05, (gp, _m.degrees(al))
    for th in (0.3, 2.0, -1.4):                      # th = angle (OB, OM), z vers le haut
        M = (r_ * _m.cos(th), r_ * _m.sin(th))
        F = (k_ * (-r_ - M[0]), k_ * (0 - M[1]) - m_ * g_)
        G = (-m_ * gp * _m.sin(al), -m_ * gp * _m.cos(al))
        assert abs(F[0] - (G[0] - k_ * M[0])) < 1e-12 and abs(F[1] - (G[1] - k_ * M[1])) < 1e-12
    T_ = 2 * _m.pi * _m.sqrt(r_ / gp)
    assert abs(T_ - 0.894) < 5e-4, T_
    vm = 2 * _m.sqrt(gp * r_)
    assert abs(vm - 3.51) < 0.005, vm
    def N_(phi, v0): return k_ * r_ - m_ * v0**2 / r_ + 2 * m_ * gp - 3 * m_ * gp * _m.cos(phi)
    for phi in (0.4, 2.5):
        v2 = vm**2 - 2 * gp * r_ * (1 - _m.cos(phi))
        assert abs(N_(phi, vm) - (k_ * r_ - m_ * gp * _m.cos(phi) - m_ * v2 / r_)) < 1e-12
    c0 = (k_ * r_ - 2 * m_ * gp) / (3 * m_ * gp)
    assert abs(N_(_m.acos(c0), vm)) < 1e-12 and abs(_m.degrees(_m.acos(c0)) - 117.7) < 0.05, _m.degrees(_m.acos(c0))
    assert N_(0, vm) < 0 < N_(_m.pi, vm)
    print('M3.11 réécrit : contrôles passés')


_m3_11()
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
