"""Vérification de M2.1 à M2.11 : substitution dans les équations et intégration numérique (RK4).
    py contenu/mecanique/m2/verif_M2.py"""
import math, os, sys
import sympy as sp
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'scripts'))
from verif_reseau import vrai, bilan   # noqa: E402

cos, sin, sqrt, exp, pi = math.cos, math.sin, math.sqrt, math.exp, math.pi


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


g = 9.81
# M2.1 : les deux projections sont satisfaites
l, al = 0.8, 0.6
v = sin(al) * sqrt(g * l / cos(al)); r = l * sin(al); T = 1 / cos(al) * g
proche('M2.1 radiale', T * sin(al), v ** 2 / r)
# M2.3
m, a, mu, k, v0, gg, h = 1.4, 0.035, 860, 0.5, 2.0, 9.8, 2.35
mf = mu * 4 / 3 * pi * a ** 3
vl, tau = (m - mf) * gg / k, m / k
proche('M2.3 vL', vl, 24.4, 2e-3); proche('M2.3 tau', tau, 2.8)
z = lambda t: vl * t + tau * (v0 - vl) * (1 - exp(-t / tau))
zn = rk4(lambda t, y: [y[1], gg * (m - mf) / m - k / m * y[1]], [0, v0], 0.5)
proche('M2.3 z(t)', z(0.5), zn[0])
A2 = (vl - v0) / (2 * tau); D = h - 2 * a
T2 = (-v0 + sqrt(v0 ** 2 + 4 * A2 * D)) / (2 * A2)
proche('M2.3 coefficient', A2, 4.00, 1e-3); proche('M2.3 h-2a', D, 2.28)
vrai('M2.3 T = 0,55 s', round(T2, 2) == 0.55, T2)
lo, hi = 0.0, 2.0
for _ in range(60):
    mi = (lo + hi) / 2
    lo, hi = (mi, hi) if z(mi) < D else (lo, mi)
vrai('M2.3 solution exacte à 3 % près', abs(lo - T2) / lo < 0.03, lo)
# M2.4
a_, eps = 1.0, 0.3
th, w = rk4(lambda t, y: [y[1], g / a_ * sin(y[0])], [eps, 0], 0.5)
vrai('M2.4 avant décollage', cos(th) > 2 / 3 * cos(eps))
proche('M2.4 R', g * cos(th) - a_ * w * w, g * (3 * cos(th) - 2 * cos(eps)))
# M2.5
m_, h_, V, al = 0.5, 0.2, 30, 0.7
tau = m_ / h_
x, zz, vx, vz = rk4(lambda t, y: [y[2], y[3], -y[2] / tau, -g - y[3] / tau], [0, 0, V * cos(al), V * sin(al)], 2.0)
K1, K2, K3 = (V * sin(al) + g * tau) / (V * cos(al)), g * tau ** 2, 1 / (tau * V * cos(al))
proche('M2.5 z(x)', K1 * x + K2 * math.log(1 - K3 * x), zz)
# M2.6 et M2.10
m_, K, b, a_ = 1.0, 5.0, 1.2, 0.7
om = sqrt(K / m_ - b * b / (4 * m_ * m_))
X, Y = rk4(lambda t, y: [y[2], y[3], (-K * y[0] - b * y[2]) / m_, (-K * y[1] - b * y[3]) / m_],
           [0, a_, -a_ * om, -a_ * b / (2 * m_)], 1.5)[:2]
r = a_ * exp(-b * 1.5 / (2 * m_))
proche('M2.6 x', X, r * cos(pi / 2 + om * 1.5)); proche('M2.6 y', Y, r * sin(pi / 2 + om * 1.5))
# M2.7 : bille lancée depuis le bas d'une gouttière, frottement fluide
b, v0 = 8.0, 0.50
Rc = 4 * g / b ** 2
T = 2 / b
th, om = rk4(lambda t, y: [y[1], -b * y[1] - g / Rc * y[0]], [0, v0 / Rc], T)[:2]
proche('M2.7 loi critique', th, v0 / Rc * T * exp(-b * T / 2))
proche('M2.7 angle maximal', th, b * v0 / (2 * g * math.e))
proche('M2.7 maximum', om, 0.0)
proche('M2.7 énergie restante', g * Rc * th ** 2 / 2, v0 ** 2 / 2 * exp(-2))
R = Rc / 2
T = 2 * pi / b
th, om = rk4(lambda t, y: [y[1], -b * y[1] - g / R * y[0]], [0, v0 / R], T)[:2]
proche('M2.7 retour en O', th, 0.0)
proche('M2.7 vitesse au retour', R * om, -v0 * exp(-pi))
proche('M2.7 numérique Rc', 4 * g / b ** 2, 0.613, 1e-3)
proche('M2.7 numérique angle', b * v0 / (2 * g * math.e), 0.0750)
proche('M2.7 numérique date', 2 / b, 0.25)
proche('M2.7 numérique arc', v0 * 2 / b / math.e, 0.0460, 1e-3)
# M2.8
V = 20.0; H = V * V / (2 * g)
for y in (5.0, 18.0, 33.0):
    zmax = H - y * y / (4 * H)
    u = V * V / (g * y)
    proche('M2.8 enveloppe y=%g' % y, y * u - g * y * y * (1 + u * u) / (2 * V * V), zmax)
    vrai('M2.8 maximum y=%g' % y, all(y * w - g * y * y * (1 + w * w) / (2 * V * V) <= zmax + 1e-9 for w in [i / 50 for i in range(0, 600)]))
# M2.9
m_, r_, k = 0.2, 0.5, 3.0
for th in (0.4, 2.2):
    MA = (-r_ - r_ * cos(th), -r_ * sin(th))
    ftheta = k * (MA[0] * -sin(th) + MA[1] * cos(th)) - m_ * g * cos(th)
    proche('M2.9 projection %g' % th, ftheta / (m_ * r_), k / m_ * sin(th) - g / r_ * cos(th))
te = math.atan(m_ * g / (k * r_))
for t_, stable in ((te, False), (te + pi, True)):
    c = g / r_ * sin(t_) + k / m_ * cos(t_)
    proche('M2.9 équilibre', g / r_ * cos(t_) - k / m_ * sin(t_), 0, 1e-9)
    vrai('M2.9 stabilité', (c < 0) == stable)
proche('M2.9 pulsation', abs(g / r_ * sin(te) + k / m_ * cos(te)), sqrt((g / r_) ** 2 + (k / m_) ** 2))
# M2.11
tau = math.acosh(0.10 / 0.010) / 2
vrai('M2.11 tau = 1,50 s', round(tau, 2) == 1.50, tau)
proche('M2.11 r(tau)', 0.010 * math.cosh(2 * tau), 0.10)
mu = (0.5 ** 2 + 2 ** 2 * 0.1 ** 2) / (2 * 9.81 * 0.1)
vrai('M2.11 mu = 0,15', round(mu, 2) == 0.15, mu)
T = 0.2
r, v = rk4(lambda t, y: [y[1], 4 * y[0] - mu * 9.81], [0, 0.5], T)
proche('M2.11 loi vitesse', v * v, 0.25 + 4 * r * r - 2 * mu * 9.81 * r)
exact = lambda t, y: [y[1], 4 * y[0] - mu * sqrt(9.81 ** 2 + 16 * y[1] ** 2)]
r, v, t = 0.0, 0.5, 0.0
while v > 0:
    r, v = rk4(exact, [r, v], 1e-3, 4); t += 1e-3
vrai('M2.11 approximation : arrêt à 2 % près', abs(r - 0.1) / 0.1 < 0.02, r)
vrai('M2.11 reste arrêtée', 4 * 0.1 < mu * 9.81)
bilan()
