import math
"""Contrôle des résultats et des valeurs des sept exercices réécrits le 29 décembre 2026
(E3.14, E3.16, E3.17, EM10.10, EM10.11, EM10.12, EM10.13).

    py -X utf8 contenu/verif_7.py
"""
from math import pi, sqrt, exp, log, sin, cos, isclose
import sympy as sp
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq


def presque(v, attendu, rel=0.01):
    assert isclose(v, attendu, rel_tol=rel), (v, attendu)


t = sp.symbols('t')
R, C, E, I0, tau, T, r = sp.symbols('R C E I_0 tau T r', positive=True)

# ---------------------------------------------------------------- E3.14 découplage
u = E - R * I0 * (1 - sp.exp(-t / (R * C)))
assert sp.simplify(R * C * u.diff(t) + u - (E - R * I0)) == 0 and u.subs(t, 0) == E
presque(0.5 * 0.2, 0.10)
presque(-10e-9 / (0.5 * log(1 - 0.010 / 0.10)), 1.9e-7)
presque(0.5 * 200e-9 * log(100), 0.46e-6)
al, be, w1, w2, W = sp.symbols('alpha beta w1 w2 W')
sol = sp.solve([w2 - W - (w1 - W) * al, w1 - be * w2], [w1, w2], dict=True)[0]
assert sp.simplify(sol[w2] - sol[w1] - W * (1 - al) * (1 - be) / (1 - al * be)) == 0
a, b = exp(-10e-9 / 500e-9), exp(-30e-9 / 500e-9)
presque(0.1 * (1 - a) * (1 - b) / (1 - a * b), 1.5e-3, 0.01)
presque(0.1 * 10 / 40, 0.025)
# résistance série
uc = E - R * I0 * (1 - sp.exp(-t / ((R + r) * C)))
i = I0 + C * uc.diff(t)
assert sp.simplify((E - R * i) - (uc + r * (i - I0))) == 0
w = sp.simplify(R * i)
assert sp.simplify(w - R * I0 * (1 - R / (R + r) * sp.exp(-t / ((R + r) * C)))) == 0
assert sp.simplify(w.subs(t, 0) - R * r * I0 / (R + r)) == 0


def chute(res, cap=200e-9, t_=10e-9):
    return 0.1 * (1 - 0.5 / (0.5 + res) * exp(-t_ / ((0.5 + res) * cap)))


presque(chute(0.03), 14e-3, 0.02)
presque(chute(1.0), 68e-3, 0.01)
presque(chute(0.0), 9.5e-3, 0.01)
print('E3.14 : correct')

# ---------------------------------------------------------------- E3.16 tube au néon
Ev, Rv, RT, Cv, Ua, Ue = 120, 1e6, 2e3, 1e-6, 90, 60
presque(RT * (Ev / Ue - 1), 2e3)
Ep, taup = Ev * RT / (Rv + RT), Rv * RT / (Rv + RT) * Cv
presque(Ep, 0.24, 0.01), presque(taup, 2.0e-3, 0.01)
T0 = Rv * Cv * log((Ev - Ue) / (Ev - Ua))
presque(T0, 0.69, 0.01)
presque(taup * log((Ua - Ep) / (Ue - Ep)), 0.81e-3, 0.01)
e, ua, ue = sp.symbols('E U_a U_e', positive=True)
dlnT = sp.diff(sp.log(sp.log((e - ue) / (e - ua))), e) * e
formule = -e * (ua - ue) / ((e - ue) * (e - ua) * sp.log((e - ue) / (e - ua)))
assert abs(float((dlnT - formule).subs({e: 120, ua: 90, ue: 60}))) < 1e-12
presque(float(formule.subs({e: 120, ua: 90, ue: 60})), -2.9, 0.01)
presque(log(66 / 36), 0.61, 0.01)
presque(1 - log(66 / 36) / log(2), 0.13, 0.04)
presque(60 + 30 / 0.05, 660)
presque(0.5 * Cv * (Ua**2 - Ue**2), 2.25e-3)
presque(2.25e-3 / 0.81e-3, 2.8, 0.01)
presque(Ev * Cv * (Ua - Ue), 3.6e-3)
presque((Ua + Ue) / (2 * Ev), 0.63, 0.01), presque(150 / 1320, 0.11, 0.04)
# intégration numérique d'un éclair : énergie reçue par le tube, source comprise
f = lambda s, y: [(Ev - y[0]) / (Rv * Cv) - y[0] / (RT * Cv), y[0]**2 / RT]
fin = lambda s, y: y[0] - Ue
fin.terminal = True
s = solve_ivp(f, (0, 1), [Ua, 0], events=fin, rtol=1e-10, atol=1e-12)
presque(s.y[1, -1], 2.25e-3, 0.01)
print('E3.16 : correct (énergie exacte reçue par le tube : %.3f mJ)' % (1e3 * s.y[1, -1]))

# ---------------------------------------------------------------- E3.17 capacités commutées
C1, C2 = 1.0e-12, 10e-12
q = C2 / (C1 + C2)
u_, en = 0.0, 1.0
W_source = 0.0
for n in range(1000):
    assert isclose(u_, 1 - q**n, rel_tol=1e-9, abs_tol=1e-12)
    W_source += C1 * (1 - u_) * 1.0
    u_ += C1 / (C1 + C2) * (en - u_)
W_J = W_source - 0.5 * (C1 + C2)
presque(W_J, 0.5 * (C1 + C2), 1e-6)
assert 1 - q**48 < 0.99 <= 1 - q**49
presque(100 * C1, 1.0e-10), presque(100 * C1 * C2 / (C1 + C2), 9.1e-11)
presque(10e-6 / C1, 1.0e7), presque(C1 / (2 * pi * C2 * 10e-6), 1.6e3)
import cmath
Hn = lambda f: abs((1 - q) / (cmath.exp(2j * pi * f * 10e-6) - q))
presque(Hn(0), 1), presque(Hn(50e3), C1 / (C1 + 2 * C2), 1e-9), presque(Hn(100e3), 1)
print('E3.17 : correct')

# ---------------------------------------------------------------- EM10.10 microphone
m, S, F, Rm = 0.20e-3, 5.0e-4, 10, 1.2e3
f1, f2 = 150, 7.0e3
k, ht = 4 * pi**2 * m * f1 * f2, 2 * pi * m * (f2 - f1)
presque(k, 8.3e3), presque(ht, 8.6), presque(F * S / ht, 0.58e-3), presque(F**2 / Rm, 0.083)
G = lambda f: abs(F * S / (ht + 1j * (m * 2 * pi * f - k / (2 * pi * f))))
presque(G(f1), F * S / ht / sqrt(2), 1e-9), presque(G(f2), F * S / ht / sqrt(2), 1e-9)
presque(G(sqrt(f1 * f2)), F * S / ht, 1e-9)
print('EM10.10 : correct')

# ---------------------------------------------------------------- EM10.11 aimant dans un tube
mu0, mm, M, ar, bt, sig, g = 4e-7 * pi, 6.0e-3, 0.60, 8.0e-3, 1.0e-3, 6.0e7, 9.8
# coefficient 45/1024 retrouvé par intégration des anneaux
z, a_ = sp.symbols('z a', positive=True)
Brho = lambda zz: 3 * mu0 * M / (4 * pi) * ar * zz / (ar**2 + zz**2)**2.5
integ = 2 * quad(lambda zz: Brho(zz)**2, 0, 1.0, points=[ar, 5 * ar, 20 * ar], limit=200)[0]
K = 45 / 1024 * mu0**2 * M**2 * sig * bt / ar**4
presque(2 * pi * ar * sig * bt * integ, K, 1e-6)
vl, tc = mm * g / K, mm / K
presque(K, 0.37, 0.02), presque(vl, 0.16, 0.01), presque(tc, 16e-3, 0.03)
presque(mu0 * sig * vl * bt, 1.2e-2, 0.02)
ap, N = 9.0e-3, 100
U = lambda zz: 1.5 * N * mu0 * M * ap**2 * vl * zz / (ap**2 + zz**2)**2.5
umax = 0.75 * 0.8**2.5 * N * mu0 * M * vl / ap**2
presque(U(ap / 2), umax, 1e-9)
assert U(ap / 2) > U(0.49 * ap) and U(ap / 2) > U(0.51 * ap)
presque(umax, 64e-3), presque(ap / vl, 56e-3, 0.01)
presque(quad(lambda s: U(vl * s), 0, 5.0, points=[0.05, 0.5], limit=200)[0], N * mu0 * M / (2 * ap), 1e-4)
print('EM10.11 : correct')

# ---------------------------------------------------------------- EM10.12 champ tournant
wt = sp.symbols('wt')
th = [0, 2 * sp.pi / 3, 4 * sp.pi / 3]
Bx = sum(sp.cos(wt - x) * sp.cos(x) for x in th)
By = sum(sp.cos(wt - x) * sp.sin(x) for x in th)
for v in (0.3, 1.7, 4.1):
    assert abs(float((Bx - sp.Rational(3, 2) * sp.cos(wt)).subs(wt, v))) < 1e-12
    assert abs(float((By - sp.Rational(3, 2) * sp.sin(wt)).subs(wt, v))) < 1e-12
    px = Bx - sp.cos(wt - th[2]) * sp.cos(th[2])
    py = By - sp.cos(wt - th[2]) * sp.sin(th[2])
    assert abs(float((px - (sp.cos(wt) - sp.cos(2 * th[2] - wt) / 2)).subs(wt, v))) < 1e-12
    assert abs(float((py - (sp.sin(wt) - sp.sin(2 * th[2] - wt) / 2)).subs(wt, v))) < 1e-12
MB, J, Gr = 1.0, 1.0e-3, 0.50
W0 = sqrt(MB * cos(pi / 6) / J)
presque(W0, 29, 0.02), presque(W0 / 2 / pi, 4.7, 0.01)
ds = brentq(lambda d: sin(d) * (pi - d) - 1 - cos(d), 0.3, 1.4)
presque(ds, 0.81, 0.01), presque(sin(ds), 0.72, 0.01)


def angle_max(G1):
    mouv = lambda s, y: [y[1], (G1 - MB * sin(y[0])) / J]
    s = solve_ivp(mouv, (0, 1.0), [0, 0], rtol=1e-10, atol=1e-12, max_step=1e-3)
    return max(s.y[0])


assert angle_max(0.72) < pi and angle_max(0.73) > 10
presque((MB - Gr) / J, 5.0e2), presque(2 * pi * 50 / 500, 0.63, 0.01)
print('EM10.12 : correct (delta_s = %.4f rad)' % ds)

# ---------------------------------------------------------------- EM10.13 rails à deux largeurs
m1, m2, a1, a2, B, V0, Rr = sp.symbols('m1 m2 a1 a2 B V0 R', positive=True)
mu1, mu2 = m1 / a1**2, m2 / a2**2
ta = Rr / (B**2 * (1 / mu1 + 1 / mu2))
v1 = V0 * (mu1 + mu2 * sp.exp(-t / ta)) / (mu1 + mu2)
v2 = a1 / a2 * mu1 / (mu1 + mu2) * V0 * (1 - sp.exp(-t / ta))
ii = B * (a1 * v1 - a2 * v2) / Rr
assert sp.simplify(m1 * v1.diff(t) + ii * B * a1) == 0
assert sp.simplify(m2 * v2.diff(t) - ii * B * a2) == 0
assert sp.simplify(m1 * v1 / a1 + m2 * v2 / a2 - m1 * V0 / a1) == 0
WJ = B**2 * a1**2 * V0**2 * ta / (2 * Rr)
final = m1 * V0**2 / 2 - m1 * (V0 * mu1 / (mu1 + mu2))**2 / 2 - m2 * (a1 / a2 * V0 * mu1 / (mu1 + mu2))**2 / 2
assert sp.simplify(WJ - final) == 0
assert sp.simplify(WJ - m1 * V0**2 / 2 * mu2 / (mu1 + mu2)) == 0
qq = sp.symbols('q', positive=True)
assert sp.solve(sp.diff(qq / (1 + qq)**2, qq), qq) == [1]
print('EM10.13 : correct')


# EM10.11, tube fendu (tube mince, fente étroite, aimant ponctuel) : rapport des coefficients de freinage
def _K1(x, n=600):
    T = math.acosh(1 + 40 / x); h = T / n
    return h * sum((0.5 if i in (0, n) else 1) * math.exp(-x * math.cosh(i * h)) * math.cosh(i * h) for i in range(n + 1))
_num = _den = 0.0
for _i in range(1, 3000):
    _x = _i * 0.01
    _w = _x**4 * _K1(_x) ** 2
    _num += _w * (1 - math.tanh(math.pi * _x) / (math.pi * _x)); _den += _w
assert abs(_num / _den - 0.768) < 0.002
print("EM10.11 tube fendu : K_fendu / K = %.3f" % (_num / _den))
