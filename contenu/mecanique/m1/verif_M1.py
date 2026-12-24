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
# M1.3
r = b - c * cos(q)
for nom, e, f in zip(('vr', 'vq', 'ar', 'aq'), polaire(r, q),
                     (c * w * sin(q), w * r, w ** 2 * (2 * c * cos(q) - b), 2 * c * w ** 2 * sin(q))):
    nul('M1.3 ' + nom, e - f)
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
# M1.6
r = b * exp(-t / tau)
p = polaire(r, q)
for nom, e, f in zip(('vr', 'vq', 'ar', 'aq'), p,
                     (-r / tau, r * w, r * (1 / tau ** 2 - w ** 2), -2 * w * r / tau)):
    nul('M1.6 ' + nom, e - f)
nul('M1.6 cos', p[0] / sqrt(p[0] ** 2 + p[1] ** 2) - cos(pi - sp.atan(w * tau)))
nul('M1.6 sin', p[1] / sqrt(p[0] ** 2 + p[1] ** 2) - sin(pi - sp.atan(w * tau)))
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
