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
# M2.5 (réécrit) : gouttelettes, loi de Stokes
def _m2_5():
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
    rho, eta, g_ = 1.0e3, 1.8e-5, 9.81
    tau5, tau20 = [2 * rho * R_**2 / (9 * eta) for R_ in (5e-6, 20e-6)]
    for R_, tau in ((5e-6, tau5), (20e-6, tau20)):
        proche('M2.5 tau', (4 / 3) * pi * R_**3 * rho / (6 * pi * eta * R_), tau)
    vrai('M2.5 tau valeurs', round(tau5 * 1e3, 2) == 0.31 and round(tau20 * 1e3, 1) == 4.9, (tau5, tau20))
    vrai('M2.5 vitesses limites', round(g_ * tau5 * 1e3, 1) == 3.0 and round(g_ * tau20 * 100, 1) == 4.8, (g_ * tau5, g_ * tau20))
    v0, H, u = 1.0, 1.5, 0.50
    vrai('M2.5 portées', round(v0 * tau5 * 1e3, 2) == 0.31 and round(v0 * tau20 * 1e3, 1) == 4.9)
    for tau, t_att, x_att in ((tau5, 495.4, 248), (tau20, 31.0, 15.5)):
        tc = H / (g_ * tau) + tau
        z = lambda t: H - g_ * tau * t + g_ * tau**2 * (1 - exp(-t / tau))
        proche('M2.5 sol', z(tc) + 1, 1.0, 1e-9)
        r_, v_ = rk4(lambda t, y: [y[1], -g_ - y[1] / tau], [H, 0.0], 40 * tau, 4000)
        proche('M2.5 z(t)', r_, z(40 * tau))
        x = u * tc + (v0 - u) * tau * (1 - exp(-tc / tau))
        vrai('M2.5 chute %g' % t_att, abs(tc - t_att) / t_att < (1e-3 if t_att > 100 else 0.01) and abs(x - x_att) / x_att < 0.01, (tc, x))
        X, V = rk4(lambda t, y: [y[1], -(y[1] - u) / tau], [0.0, v0], 40 * tau, 4000)
        proche('M2.5 x(t) avec vent', X, u * 40 * tau + (v0 - u) * tau * (1 - exp(-40)))
    vrai('M2.5 Reynolds modéré', 1.2 * v0 * 2 * 20e-6 / eta < 5)


_m2_5()
# M2.6 (réécrit) : moment cinétique et aire balayée d'un point freiné
def _m2_6():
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
    m_, a_, v0, tau, w0 = 0.20, 0.20, 0.50, 4.0, 5.0
    K_, b_ = m_ * w0**2, m_ / tau
    Om = sqrt(w0**2 - 1 / (4 * tau**2))
    X = lambda t: -v0 / Om * exp(-t / (2 * tau)) * sin(Om * t)
    Y = lambda t: a_ * exp(-t / (2 * tau)) * (cos(Om * t) + sin(Om * t) / (2 * Om * tau))
    f = lambda t, y: [y[2], y[3], -(K_ * y[0] + b_ * y[2]) / m_, -(K_ * y[1] + b_ * y[3]) / m_]
    for t_ in (0.7, 3.0, 9.0):
        x, y, vx, vy = rk4(f, [0.0, a_, -v0, 0.0], t_, 6000)
        proche('M2.6 x(%g)' % t_, x, X(t_)); proche('M2.6 y(%g)' % t_, y, Y(t_))
        proche('M2.6 moment', m_ * (x * vy - y * vx), m_ * a_ * v0 * exp(-t_ / tau))
    x, y, vx, vy, A = rk4(lambda t, s: f(t, s[:4]) + [(s[0] * s[3] - s[1] * s[2]) / 2], [0.0, a_, -v0, 0.0, 0.0], 80.0, 60000)
    proche('M2.6 aire totale', A, a_ * v0 * tau / 2, 1e-5)
    vrai('M2.6 aire = 0,20 m2', round(a_ * v0 * tau / 2, 2) == 0.20)
    for n in (1, 2, 3):
        t_ = n * pi / Om
        proche('M2.6 traversée x', X(t_) + 1, 1.0); proche('M2.6 traversée y', Y(t_), (-1)**n * a_ * exp(-n * pi / (2 * Om * tau)))
    T_ = 2 * pi / Om
    y2 = Y(T_)
    proche('M2.6 tau retrouvé', T_ / (2 * math.log(a_ / y2)), tau)
    vrai('M2.6 valeurs', round(T_, 2) == 1.26 and round(y2 * 100, 1) == 17.1, (T_, y2))


_m2_6()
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
# M2.9 (réécrit) : anneau sur un cercle vertical retenu par un contrepoids
R9, m9, mu9 = .30, .050, 1.2
def _ep(th):                                         # énergie potentielle, à une constante près
    return m9 * g * R9 * (1 - cos(th)) + mu9 * m9 * g * 2 * R9 * cos(th / 2)
def _ec(th, w):
    return .5 * m9 * R9 ** 2 * w * w * (1 + mu9 * sin(th / 2) ** 2)
def _acc(th, w):
    return (g * (mu9 * sin(th / 2) - sin(th)) - mu9 * R9 / 4 * w * w * sin(th)) / (R9 * (1 + mu9 * sin(th / 2) ** 2))
_th, _w, _h = 1.0, 0.0, 1e-4
_e0 = _ep(_th) + _ec(_th, _w)
for _k in range(20000):
    _th, _w = rk4(lambda t, y: [y[1], _acc(y[0], y[1])], [_th, _w], _h, 1)
proche('M2.9 énergie conservée', _ep(_th) + _ec(_th, _w), _e0, 1e-7)
_te = 2 * math.acos(mu9 / 2)
for _t in (0.0, _te, -_te):
    proche('M2.9 équilibre %g' % _t, _acc(_t, 0), 0, 1e-9)
vrai('M2.9 stabilité en 0', _acc(1e-4, 0) < 0)
vrai('M2.9 instabilité en theta_e', _acc(_te + 1e-4, 0) > 0)
proche('M2.9 période', 2 * pi * sqrt(-1e-6 / _acc(1e-6, 0)), 2 * pi * sqrt(2 * R9 / (g * (2 - mu9))), 1e-5)
_s = sin(_te / 2)
proche('M2.9 temps', sqrt(1e-6 / _acc(_te + 1e-6, 0)) if _acc(_te + 1e-6, 0) > 0 else 0, sqrt(R9 * (1 + mu9 * _s * _s) / (g * _s * _s)), 1e-4)
_ok = lambda th: abs(sin(th) - mu9 * sin(th / 2)) <= .20 * abs(mu9 * cos(th / 2) - cos(th)) + 1e-12
_bornes = [k / 100 for k in range(0, 18001) if k and _ok(math.radians(k / 100)) != _ok(math.radians((k - 1) / 100))]
vrai('M2.9 arcs de repos', len(_bornes) == 3 and abs(_bornes[0] - 5.9) < .1 and abs(_bornes[1] - 88.0) < .1 and abs(_bornes[2] - 123.6) < .1, _bornes)
vrai('M2.9 AN', round(math.degrees(_te), 1) == 106.3 and round(2 * pi * sqrt(2 * R9 / (g * (2 - mu9))), 2) == 1.74
     and round(sqrt(R9 * (1 + mu9 * _s * _s) / (g * _s * _s)), 2) == .29)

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
# M2.10 (réécrit) : centre attractif tournant
def _m2_10():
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
    m_, K_, b_, a_ = 0.20, 5.0, 0.20, 0.050
    w0 = sqrt(K_ / m_); Q = m_ * w0 / b_
    vrai('M2.10 w0 et Q', abs(w0 - 5) < 1e-12 and abs(Q - 5) < 1e-12)
    def regime(w):
        A = K_ * a_ / complex(K_ - m_ * w * w, b_ * w)
        return abs(A), -math.atan2(A.imag, A.real)
    for w in (2.0, 5.0, 8.0):
        r_, ph = regime(w); x_ = w / w0
        proche('M2.10 rayon %g' % w, r_, a_ / sqrt((1 - x_**2)**2 + x_**2 / Q**2))
        proche('M2.10 retard %g' % w, ph, math.atan2(x_ / Q, 1 - x_**2))
        f = lambda t, y: [y[2], y[3], -(K_ * (y[0] - a_ * cos(w * t)) + b_ * y[2]) / m_, -(K_ * (y[1] - a_ * sin(w * t)) + b_ * y[3]) / m_]
        t1 = 40.0
        x, y, vx, vy = rk4(f, [0.0, 0.0, 0.0, 0.0], t1, 80000)
        proche('M2.10 x', x, r_ * cos(w * t1 - ph), 1e-6); proche('M2.10 y', y, r_ * sin(w * t1 - ph), 1e-6)
        # puissance de l'opérateur : force -K CP appliquée en C, vitesse de C
        Cx, Cy = a_ * cos(w * t1), a_ * sin(w * t1)
        P = -K_ * ((x - Cx) * (-a_ * w * sin(w * t1)) + (y - Cy) * (a_ * w * cos(w * t1)))
        proche('M2.10 puissance %g' % w, P, b_ * w * w * r_ * r_, 1e-5)
    xm = sqrt(1 - 1 / (2 * Q**2))
    rm = a_ * Q / sqrt(1 - 1 / (4 * Q**2))
    proche('M2.10 maximum', regime(xm * w0)[0], rm)
    vrai('M2.10 maximum local', regime(xm * w0)[0] >= max(regime(xm * w0 * 1.001)[0], regime(xm * w0 * .999)[0]))
    vrai('M2.10 valeurs', round(xm * w0, 2) == 4.95 and round(rm * 100, 1) == 25.1 and abs(regime(w0)[0] - .25) < 1e-12)
    vrai('M2.10 puissance à w0', abs(b_ * w0**2 * .25**2 - 0.3125) < 1e-12)


_m2_10()
bilan()
