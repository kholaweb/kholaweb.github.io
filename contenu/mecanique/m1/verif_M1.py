"""Vérification de M1.1 à M1.11 : dérivation formelle des lois horaires (sympy).
    py contenu/mecanique/m1/verif_M1.py"""
import os, sys
import sympy as sp
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'scripts'))
from verif_reseau import vrai, bilan   # noqa: E402

t, w, a, b, c, l, k, tau, r0 = sp.symbols('t omega a b c l k tau r_0', positive=True)
th = sp.Function('theta')(t)
cos, sin, exp, sqrt, pi, D = sp.cos, sp.sin, sp.exp, sp.sqrt, sp.pi, sp.diff


def nul(nom, e, valeurs=None):
    """L'expression est nulle : contrôle numérique en plusieurs points."""
    ok = True
    for tv in (0.13, 0.57, 1.21):
        x = e.subs(t, tv) if valeurs is None else e.subs(t, tv)
        x = x.subs({w: 1.3, a: 0.7, b: 2.1, c: 0.9, l: 1.1, k: 0.8, tau: 1.7, r0: 1.4})
        ok = ok and abs(complex(sp.N(x, 30))) < 1e-12
    vrai(nom, ok, str(e)[:80])


def polaire(r, q):
    """(v_r, v_q, a_r, a_q)"""
    return (D(r, t), r * D(q, t), D(r, t, 2) - r * D(q, t) ** 2, 2 * D(r, t) * D(q, t) + r * D(q, t, 2))


def cart(x, y):
    return D(x, t), D(y, t), D(x, t, 2), D(y, t, 2)


q = w * t
# M1.1
r = a / 2 * (1 + cos(q))
x, y = r * cos(q), r * sin(q)
nul('M1.1 x', x - a / 4 * (1 + 2 * cos(q) + cos(2 * q))); nul('M1.1 y', y - a / 4 * (2 * sin(q) + sin(2 * q)))
nul('M1.1 vx', D(x, t) + a * w / 2 * (sin(q) + sin(2 * q))); nul('M1.1 vy', D(y, t) - a * w / 2 * (cos(q) + cos(2 * q)))
for nom, e, f in zip(('vr', 'vq', 'ar', 'aq'), polaire(r, q),
                     (-a * w / 2 * sin(q), a * w / 2 * (1 + cos(q)), -a * w ** 2 / 2 * (1 + 2 * cos(q)), -a * w ** 2 * sin(q))):
    nul('M1.1 ' + nom, e - f)
# M1.2
x, y, z = a * cos(th), a * sin(th), a * (2 * pi - th)
r_, q_ = sp.Matrix([cos(th), sin(th), 0]), sp.Matrix([-sin(th), cos(th), 0])
acc = sp.Matrix([D(x, t, 2), D(y, t, 2), D(z, t, 2)])
att = -a * D(th, t) ** 2 * r_ + a * D(th, t, 2) * q_ - a * D(th, t, 2) * sp.Matrix([0, 0, 1])
vrai('M1.2 a', sp.simplify(acc - att) == sp.zeros(3, 1))
# M1.3 (limaçon : vitesse, accélération, courbure)
r = b - c * cos(q)
for nom, e, f in zip(('vr', 'vq', 'ar', 'aq'), polaire(r, q),
                     (c * w * sin(q), w * r, w ** 2 * (2 * c * cos(q) - b), 2 * c * w ** 2 * sin(q))):
    nul('M1.3 ' + nom, e - f)
_u = sp.Symbol('u', real=True)
_x, _y = (b - c * cos(_u)) * cos(_u), (b - c * cos(_u)) * sin(_u)
_det = D(_x, _u) * D(_y, _u, 2) - D(_y, _u) * D(_x, _u, 2)
_v2 = D(_x, _u) ** 2 + D(_y, _u) ** 2
_val = {b: 3.0, c: 2.0}
vrai('M1.3 v2', max(abs(float((_v2 - (b * b + c * c - 2 * b * c * cos(_u))).subs(_val).subs(_u, k / 3))) for k in range(19)) < 1e-9)
vrai('M1.3 déterminant', max(abs(float((_det - (b * b + 2 * c * c - 3 * b * c * cos(_u))).subs(_val).subs(_u, k / 3))) for k in range(19)) < 1e-9)
_rho = lambda u: float((_v2 ** 1.5 / sp.Abs(_det)).subs(_val).subs(_u, u))
_thI = sp.acos(sp.Rational(17, 18))
vrai('M1.3 AN', abs(_rho(0) - 1.0) < 1e-9 and round(_rho(sp.pi), 1) == 3.6 and round(float(_thI) * 180 / 3.141592653589793) == 19
     and abs(float(_det.subs(_val).subs(_u, _thI))) < 1e-9)
vrai('M1.3 abscisse si b = 2c', sp.expand(_x.subs(b, 2 * c) - c * (1 - (1 - cos(_u)) ** 2)) == 0)

# M1.4
x, y = l * (q - sin(q)), l * (1 - cos(q))
vx, vy, ax, ay = cart(x, y)
nul('M1.4 v', sqrt(vx ** 2 + vy ** 2) - 2 * l * w * sqrt(sin(q / 2) ** 2)); nul('M1.4 a', sqrt(ax ** 2 + ay ** 2) - l * w ** 2)
# M1.5
r = a * exp(q)
x, y = r * cos(q), r * sin(q)
vx, vy, ax, ay = cart(x, y)
nul('M1.5 vx', vx - a * w * exp(q) * (cos(q) - sin(q))); nul('M1.5 vy', vy - a * w * exp(q) * (cos(q) + sin(q)))
nul('M1.5 ax', ax + 2 * a * w ** 2 * exp(q) * sin(q)); nul('M1.5 ay', ay - 2 * a * w ** 2 * exp(q) * cos(q))
nul('M1.5 v', sqrt(vx ** 2 + vy ** 2) - sqrt(2) * a * w * exp(q))
nul('M1.5 s', D(sqrt(2) * a * (exp(q) - 1), t) - sqrt(2) * a * w * exp(q))
pol = polaire(r, q)
nul('M1.5 ar', pol[2]); nul('M1.5 aq', pol[3] - 2 * a * w ** 2 * exp(q))
# M1.6 (réécrit) : mobiles qui se poursuivent
def _m1_6():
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
    def poursuite(N, c, v, frac_t, n=20000):
        T = c / (v * (1 - cos(2 * pi / N)))
        r0 = c / (2 * sin(pi / N))
        etat = []
        for i in range(N):
            etat += [r0 * cos(2 * pi * i / N), r0 * sin(2 * pi * i / N)]
        def f(t, y):
            out = []
            for i in range(N):
                j = (i + 1) % N
                dx, dy = y[2 * j] - y[2 * i], y[2 * j + 1] - y[2 * i + 1]
                d = math.hypot(dx, dy)
                out += [v * dx / d, v * dy / d]
            return out
        return T, r0, rk4(f, etat, frac_t * T, n)
    c, v = 2.0, 0.5
    T, r0, y = poursuite(4, c, v, 0.9)
    proche('M1.6 T', T, c / v)
    r = math.hypot(y[0], y[1])
    proche('M1.6 r(t)', r, (c - v * 0.9 * T) / sqrt(2), 1e-6)
    th = math.atan2(y[1], y[0])
    att = math.log(c / (c - v * 0.9 * T))
    proche('M1.6 theta', (th - att + pi) % (2 * pi) - pi + 1, 1.0, 1e-6)
    proche('M1.6 carré', math.hypot(y[2] - y[0], y[3] - y[1]), c - v * 0.9 * T, 1e-6)
    # accélération : dérivées numériques de la trajectoire analytique
    pos = lambda t: ((c - v * t) / sqrt(2) * cos(math.log(c / (c - v * t))), (c - v * t) / sqrt(2) * sin(math.log(c / (c - v * t))))
    t_, h = 1.3, 1e-4
    p0, pm, pp = pos(t_), pos(t_ - h), pos(t_ + h)
    vit = [(pp[i] - pm[i]) / (2 * h) for i in (0, 1)]
    acc = [(pp[i] - 2 * p0[i] + pm[i]) / h**2 for i in (0, 1)]
    rr = math.hypot(*p0); ur = (p0[0] / rr, p0[1] / rr); ut = (-ur[1], ur[0])
    proche('M1.6 v', math.hypot(*vit), v, 1e-5)
    proche('M1.6 ar', acc[0] * ur[0] + acc[1] * ur[1], -v**2 / (2 * rr), 1e-4)
    proche('M1.6 at', acc[0] * ut[0] + acc[1] * ut[1], -v**2 / (2 * rr), 1e-4)
    proche('M1.6 a perp v', acc[0] * vit[0] + acc[1] * vit[1] + 1, 1.0, 1e-4)
    for N in (3, 6):
        T, r0, y = poursuite(N, c, v, 0.8)
        proche('M1.6 N=%d' % N, math.hypot(y[0], y[1]), r0 * 0.2, 1e-5)
    proche('M1.6 T3', c / (v * (1 - cos(2 * pi / 3))), 2 * c / (3 * v))
    proche('M1.6 T6', c / (v * (1 - cos(pi / 3))), 2 * c / v)


_m1_6()
# M1.7
q7 = 4 * sp.atan(exp(k * t / 2)) - pi
r = a / cos(q7 / 2) ** 2
p = polaire(r, q7)
vrai('M1.7 theta(0)', q7.subs(t, 0) == 0)
nul('M1.7 v = kr', sqrt(p[0] ** 2 + p[1] ** 2) - k * r)
nul('M1.7 vr', p[0] - k * a * sin(q7 / 2) / cos(q7 / 2) ** 2); nul('M1.7 vq', p[1] - k * a / cos(q7 / 2))
nul('M1.7 parabole', r + r * cos(q7) - 2 * a)
# M1.8
x, y, z = r0 * exp(q) * cos(q), r0 * exp(q) * sin(q), a * r0 * exp(q)
v = sp.Matrix([D(x, t), D(y, t), D(z, t)]); g = sp.Matrix([D(x, t, 2), D(y, t, 2), D(z, t, 2)])
nul('M1.8 v', sqrt(v.dot(v)) - r0 * w * exp(q) * sqrt(2 + a ** 2))
nul('M1.8 a', sqrt(g.dot(g)) - r0 * w ** 2 * exp(q) * sqrt(4 + a ** 2))
s = k * t
q8 = sp.log(1 + s / (r0 * sqrt(2 + a ** 2)))
x, y, z = r0 * exp(q8) * cos(q8), r0 * exp(q8) * sin(q8), a * r0 * exp(q8)
nul('M1.8 uniforme', sqrt(D(x, t) ** 2 + D(y, t) ** 2 + D(z, t) ** 2) - k)
# M1.9
r = 4 * b * cos(q / 3) ** 3
p = polaire(r, q)
s_ = q / 3
for nom, e, f in zip(('vr', 'vq', 'ar', 'aq'), p,
                     (-4 * b * w * cos(s_) ** 2 * sin(s_), 4 * b * w * cos(s_) ** 3,
                      -sp.Rational(8, 3) * b * w ** 2 * cos(s_) * (3 * cos(s_) ** 2 - 1),
                      -8 * b * w ** 2 * cos(s_) ** 2 * sin(s_))):
    nul('M1.9 ' + nom, e - f)
u = sp.symbols('u')
vrai('M1.9 longueur', sp.simplify(sp.integrate(4 * b * cos(u / 3) ** 2, (u, 0, 3 * pi / 2)) - 3 * pi * b) == 0)
# M1.10
x, y, z = r0 * exp(q) * cos(q), r0 * exp(q) * sin(q), r0 * sp.log(1 + q)
v = sp.Matrix([D(x, t), D(y, t), D(z, t)]); g = sp.Matrix([D(x, t, 2), D(y, t, 2), D(z, t, 2)])
nul('M1.10 v', sqrt(v.dot(v)) - r0 * w * sqrt(2 * exp(2 * q) + 1 / (1 + q) ** 2))
nul('M1.10 a', sqrt(g.dot(g)) - r0 * w ** 2 * sqrt(4 * exp(2 * q) + 1 / (1 + q) ** 4))
# M1.11
u0 = k
q11 = -sp.log(1 - 2 * u0 * t / 4) / 2
p = polaire(a * exp(q11), q11)
nul('M1.11 loi', p[3] - 2 * p[2]); vrai('M1.11 conditions', q11.subs(t, 0) == 0 and D(q11, t).subs(t, 0) == k / 4)
nul('M1.11 r', a * exp(q11) - a / sqrt(1 - 2 * u0 * t / 4))
bilan()
