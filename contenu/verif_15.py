"""Contrôle des résultats et des valeurs des exercices rédigés le 29 décembre 2026.

    py -X utf8 contenu/verif_15.py
"""
from math import pi, sqrt, isclose
import sympy as sp


def presque(v, attendu, rel=0.01):
    assert isclose(v, attendu, rel_tol=rel), (v, attendu)


# ---------------------------------------------------------------- MF7.6 hélice
rho, S, vA, vB, v, p0 = sp.symbols('rho S v_A v_B v p_0', positive=True)
p1 = p0 + rho * vA**2 / 2 - rho * v**2 / 2
p2 = p0 + rho * vB**2 / 2 - rho * v**2 / 2
assert sp.simplify(p2 - p1 - rho * (vB**2 - vA**2) / 2) == 0
sol = sp.solve(sp.Eq((p2 - p1) * S, rho * S * v * (vB - vA)), v)
assert [sp.simplify(s - (vA + vB) / 2) for s in sol] == [0]
x = sp.symbols('x')
Cp = (1 + x) * (1 - x**2) / 2
Dm = rho * S * (vA + x * vA) / 2
assert sp.simplify(-Dm * ((x * vA)**2 - vA**2) / 2 / (rho * S * vA**3 / 2) - Cp) == 0
assert sp.simplify(sp.diff(Cp, x) - (1 + x) * (1 - 3 * x) / 2) == 0
assert Cp.subs(x, sp.Rational(1, 3)) == sp.Rational(16, 27)
presque(16 / 27, 0.59)
print('MF7.6 : correct')

# ---------------------------------------------------------------- MF7.8 microcentrale
mu, eta, g = 1.0e3, 1.0e-3, 9.8
La, Da, Ua = 60, 0.30, 1.2
Lb, Db, Ub = 87, 0.20, 2.7
Dd, H, etat = 0.30, 89.0, 0.82
zg, zr, z1, z2, zd, la, lb = 1.75, 0.079, 0.47, 0.55, 0.18, 15e-3, 16e-3
Qa, Qb = Ua * pi * Da**2 / 4, Ub * pi * Db**2 / 4
presque(Qa, 85e-3, 0.005); presque(Qb, 85e-3, 0.005)
presque(mu * Ua * Da / eta, 3.6e5); presque(mu * Ub * Db / eta, 5.4e5)
ha = Ua**2 / (2 * g) * (zg + la * La / Da)
ch = ha + Ub**2 / (2 * g) * (1 + zr)
presque(ch, 0.75)
Ud = Ub * (Db / Dd)**2
presque(Ud, 1.2)
dPa = mu * Ua**2 / 2 * (zg + la * La / Da)
dPb = mu * Ub**2 / 2 * (zr + z1 + lb * Lb / Db + z2)
PtE = mu * g * H - dPa - dPb                        # pressions comptées depuis P0 + mu g z0
PtF = mu * Ud**2 / 2 + mu * Ub**2 / 2 * zd
D = Qb
P = etat * D * (PtE - PtF)
presque(P, 58e3)
presque(mu * g * H, 8.72e5, 0.002)
presque(mu * g * H - (PtE - PtF), 3.4e4, 0.02)
presque((mu * g * H - (PtE - PtF)) / (mu * g * H), 0.04, 0.05)
presque(Ub**2 / 2, 3.65, 0.005); presque(Ud**2 / 2 + zd * Ub**2 / 2, 1.38, 0.005)
presque(Ub**2 / 2 - Ud**2 / 2 - zd * Ub**2 / 2, 2.27, 0.005)
presque(PtE - PtF, 8.38e5, 0.001)
presque(ha, 0.35, 0.01); presque(ch - ha, 0.40, 0.01)
gain = etat * mu * D * (Ub**2 / 2 - Ud**2 / 2 - zd * Ub**2 / 2)
presque(gain, 0.16e3, 0.02)
presque(Ub**2 / (2 * g), 0.37, 0.01)
print('MF7.8 : correct (Dv = %.1f L/s, zh-zch = %.3f m, P = %.2f kW, gain = %.0f W)' % (D * 1e3, ch, P / 1e3, gain))

# ---------------------------------------------------------------- MF3.5 Venturi
S1, S2, h, gs = sp.symbols('S1 S2 h g', positive=True)
Dv = S1 * S2 * sp.sqrt(2 * gs * h / (S1**2 - S2**2))
assert sp.simplify(rho * gs * h - rho * Dv**2 / 2 * (1 / S2**2 - 1 / S1**2)) == 0
q = lambda hh: 20e-4 * 5e-4 * sqrt(2 * 9.81 * hh / (20e-4**2 - 5e-4**2))
presque(q(0.10), 0.72e-3); presque(q(0.40), 1.45e-3)
print('MF3.5 : correct (Dv(10 cm) = %.4f L/s)' % (q(0.10) * 1e3))

# ---------------------------------------------------------------- MF3.6 Pitot
presque(1.0**2 / (2 * 9.81), 0.051); presque(0.10**2 / (2 * 9.81), 0.5e-3, 0.03)
presque(0.5**2 / (2 * 9.81), 1.3e-2, 0.03)
print('MF3.6 : correct')


# ================================================================ optique
from math import asin, sin, cos, sqrt, radians as rad, degrees as deg, log10

# ---------------------------------------------------------------- O1.6 fibre
n0, n1, n2, c = 1.0, 1.456, 1.410, 3.0e8
presque(deg(asin(.99)), 81.9, 0.001)
th0 = asin(sqrt(1.5**2 - (1.5 * .99)**2))
presque(sin(th0), 0.212, 0.005); presque(deg(th0), 12.2, 0.005)
presque(90 - deg(asin(.99)), 8.1, 0.01)
presque(sqrt(n1**2 - n2**2), 0.363, 0.002); presque(deg(asin(sqrt(n1**2 - n2**2))), 21.3, 0.002)
presque(sqrt(3.9**2 - 3.0**2), 2.49, 0.002)
presque(10 / 50 * log10(10), 0.20, 1e-9)
dt = n1 * (n1 - n2) * 1000 / (n2 * c)
presque(dt, 1.58e-7, 0.005); presque(1 / dt, 6.3e6, 0.005)
presque((1 / dt) / 64e3, 100, 0.02); presque(100e6 / (1 / dt), 16, 0.02); presque(1000 * (1 / dt) / 100e6, 63, 0.01)
assert abs(n1 * 1000 / c * (n1 / n2 - 1) - dt) < 1e-15
print('O1.6 : correct (dt = %.3e s, D = %.3f Mb/s)' % (dt, 1e-6 / dt))

# ---------------------------------------------------------------- O1.8 Abbe
N_, A_ = 1.732, rad(60)
r = asin(sin(rad(18)) / N_)
n_liq = N_ * sin(A_ - r)
presque(deg(r), 10.3, 0.005); presque(deg(A_ - r), 49.7, 0.002); presque(n_liq, 1.32, 0.002)
il = lambda n: deg(asin(N_ * sin(A_ - asin(n / N_))))
presque(il(1.0), 46.4, 0.002); presque(il(1.73199), -60, 0.01); presque(N_ * sin(A_), 1.50, 0.001)
nn = lambda i: N_ * sin(A_ - asin(sin(rad(i)) / N_))
presque((nn(17.5) - nn(18.5)), 0.011, 0.02)
print('O1.8 : correct (n = %.4f, i(n=1) = %.2f deg)' % (n_liq, il(1.0)))

# ---------------------------------------------------------------- O5.8 doublet
lm, d_ = 589.3e-9, 0.15e-3
dl = lm**2 / (4 * d_)
presque(dl, 0.58e-9, 0.005); presque(2 * d_ / lm, 509, 0.001); presque(lm**2 / dl, 0.60e-3, 1e-9)
l1, l2, dta = lm - dl / 2, lm + dl / 2, 0.123e-3
E = (2 + cos(2 * pi * dta / l1) + cos(2 * pi * dta / l2)) * 2
Eb = 4 * (1 + cos(pi * dta * (1 / l1 - 1 / l2)) * cos(pi * dta * (1 / l1 + 1 / l2)))
assert abs(E - Eb) < 1e-9
presque(1 / l1 - 1 / l2, dl / lm**2, 1e-5); presque(1 / l1 + 1 / l2, 2 / lm, 1e-5)
presque(2 * d_ * (1 / l1 - 1 / l2), 0.5, 1e-5)
print('O5.8 : correct (dlambda = %.4f nm)' % (dl * 1e9))

# ---------------------------------------------------------------- O5.9 indice de l'air
l0, e_, Pa, dP, Nf = 633.0e-9, 35e-3, 1013, 900, 29
na1 = Nf * l0 * Pa / (2 * e_ * dP)
presque(na1, 2.95e-4, 0.002); presque(dP / Nf, 31, 0.002); presque(na1 / Nf, 1.0e-5, 0.02)
print('O5.9 : correct (n - 1 = %.4e)' % na1)

# ---------------------------------------------------------------- O5.13 gravimètre
g_, T = 9.81, 0.400
l0 = 632.991e-9      # longueur d'onde du laser He-Ne dans le vide
h = g_ * T**2 / 8
Ng = 4 * h / l0
presque(h, 0.196, 0.002); presque(Ng, 1.24e6, 0.002); presque(g_ * T / l0, 6.2e6, 0.002)
presque(2 * Ng * l0 / T**2, g_, 1e-9)
assert 2 / Ng < 2e-6
print('O5.13 : correct (N = %.4e, f max = %.3f MHz)' % (Ng, g_ * T / l0 / 1e6))

# ---------------------------------------------------------------- O6.10 pas du réseau
amax = 400e-9 / sin(0.10)
presque(amax, 4.0e-6, 0.002); presque(1e-3 / amax, 250, 0.002); presque(1e-3 / 750e-9, 1333, 0.001)
presque(400 / (750 - 400), 1.14, 0.005)
for a in (0.76e-6, 1.0e-6, 2e-6, 4.0e-6):                # l'écart le plus faible est entre les ordres 0 et 1
    for lam in (400e-9, 750e-9):
        th = [asin(p * lam / a) for p in range(int(a / lam) + 1)]
        ecarts = [y - x for x, y in zip(th, th[1:])]
        if ecarts:
            assert min(ecarts) == ecarts[0] and ecarts[0] >= 0.0999
assert 2 * 400 > 750 and 3 * 400 < 2 * 750
print('O6.10 : correct (a max = %.3f um)' % (amax * 1e6))

# ---------------------------------------------------------------- O6.11 monochromateur
a, Nt, fp, b, l0 = 2.0e-6, 1.0e4, 0.200, 0.100e-3, 550e-9
i = asin(-2 * l0 / a)
presque(deg(i), -33.4, 0.002)
dth = l0 / (Nt * a)
dx = fp * dth
presque(2 * fp / a, 2.0e5, 1e-9); presque(dth, 2.75e-5, 1e-9); presque(dx, 5.5e-6, 1e-9)
Dl = a / fp * (b / 2 + dx)
presque(Dl, 0.56e-9, 0.01); presque(a * b / (2 * fp), 0.50e-9, 1e-9)
presque(-a * sin(i), 1100e-9, 1e-9); presque(1100 / 3, 367, 0.002)
# premier zéro de l'intensité du réseau à (2 pi / N) de phase
phi = 4 * pi + 2 * pi / Nt
assert abs(sin(Nt * phi / 2) / sin(phi / 2)) < 1e-6
print('O6.11 : correct (dx = %.2f um, Dlambda = %.3f nm)' % (dx * 1e6, Dl * 1e9))


# ================================================================ thermodynamique
import math
from math import exp, pi, log, e as E_

# ---------------------------------------------------------------- T2.19 montgolfière et ballon-sonde
V0, M0, rho0, P0, T0, T1, g_ = 1200, 400, 1.30, 1.0e5, 273, 290, 9.81
T1p = T1 / (1 - M0 * T1 / (rho0 * V0 * T0))
presque(T1p, 399, 0.002); presque(T1p - 273, 126, 0.005)
rho1 = rho0 * T0 / T1
P2 = P0 - rho1 * g_ * 200
presque(rho1, 1.22, 0.005); presque(P2, 9.76e4, 0.001)
T2p = 1 / (1 / 289 - M0 * P0 / (rho0 * V0 * T0 * P2))
presque(T1p, 398.6, 0.0002); presque(T2p, 400.3, 0.0002); presque(T2p - T1p, 1.8, 0.015)
R, Ma, Mh, mb, Vm = 8.31, .029, .004, 250, 1200
mmin = mb * Mh / (Ma - Mh)
presque(mmin, 40, 1e-9); presque(mmin / Mh * R * T1 / P0, 241, 0.002)
nh = P0 * 300 / (R * T1); mh = nh * Mh
f0 = (mh * (Ma / Mh - 1) - mb) * g_
presque(nh, 1.245e4, 0.001); presque(mh, 49.8, 0.001); presque(f0, 6.0e2, 0.005)
m, k = mb + mh, 15.0
vl = sqrt(f0 / k); tau = m * vl / f0
presque(m, 3.0e2, 0.005); presque(vl, 6.3, 0.01); presque(tau, 3.2, 0.02)
presque(math.tanh(3), .995, 0.001)
rb = (3 * 300 / (4 * pi)) ** (1 / 3)
presque(.5 * 1.2 * .47 * pi * rb**2, 15, 0.05)      # ordre de grandeur de k
PT = mb * R / ((Ma - Mh) * Vm)
z0 = R * T1 / (Ma * g_)
H = z0 * log(P0 / (PT * T1))
presque(PT, 69.3, 0.001); presque(z0, 8470, 0.002); presque(H, 13.6e3, 0.003); presque(z0 * log(4), 11.7e3, 0.005)
presque(Ma * PT / R, 0.24, 0.01)
# atmosphère à gradient : -6,5 K/km jusqu'à 11 km puis isotherme
a_ = 6.5e-3; cible = PT / (P0 / T1); n_ = Ma * g_ / (R * a_)
r11 = (1 - a_ * 11000 / T1) ** (n_ - 1)
assert r11 > cible
H2 = 11000 + R * (T1 - a_ * 11000) / (Ma * g_) * log(r11 / cible)
presque(H2, 13.5e3, 0.004)
# stabilité : df/dz < 0 à T' fixée
f_ = lambda z: rho0 * V0 * g_ * T0 / P0 * (P0 - rho1 * g_ * z) * (1 / (T1 - z / 200) - 1 / T2p) - M0 * g_
assert f_(150) > f_(250)
print('T2.19 : correct (T1p = %.1f K, dTp = %.2f K, f = %.1f N, H = %.2f km, gradient %.2f km)' % (T1p, T2p - T1p, f0, H / 1000, H2 / 1000))

# ---------------------------------------------------------------- T2.22 manomètre différentiel
r1, r2, g2 = 995, 1010, 9.8
sig = lambda s_S, r2_=r2: 1000 / (g2 * ((r2_ - r1) + s_S * (r2_ + r1)))
presque((r2 - r1) + (r2 + r1) / 50, 55.1, 0.001); presque((r2 - r1) + (r2 + r1) / 150, 28.4, 0.002)
presque(sig(1 / 50), 1.85, 0.003); presque(sig(1 / 150), 3.60, 0.003)
s1 = 1000 / (2 * 1000 * g2)
presque(s1, .051, 0.002); presque(sig(1 / 50) / s1, 36, 0.01); presque(sig(1 / 150) / s1, 70, 0.01)
presque(1000 / (g2 * r1 * 2 / 50), 2.6, 0.02); presque(1000 / (g2 * r1 * 2 / 150), 7.7, 0.005)
# égalité des pressions, contrôle direct
s_S, dh = 1 / 50, .01
h1 = .5; h2 = r1 * h1 / r2
dP = r2 * g2 * (h2 + s_S * dh + dh) - r1 * g2 * (h1 - s_S * dh + dh)
presque(dh / dP * 1000, sig(s_S), 1e-9)
print('T2.22 : correct (%.3f et %.3f mm/Pa)' % (sig(1 / 50), sig(1 / 150)))

# ---------------------------------------------------------------- T8.14 panache
qm, U, H_, Dy, Dz = 32.6, 3.0, 180, 36, 9.0
cs = lambda x: qm * 1e6 / (2 * pi * x * sqrt(Dy * Dz)) * exp(-H_**2 * U / (4 * Dz * x))
xm = H_**2 * U / (4 * Dz)
cmax = 2 * qm * 1e6 / (pi * E_ * U * H_**2) * sqrt(Dz / Dy)
presque(xm, 2700, 1e-9); presque(cs(xm), cmax, 1e-9); presque(cmax, 39.3, 0.002); presque(cs(1e5), 2.8, 0.01)
presque(U * xm / Dy, 2e2, 0.15); presque(Dy / U, 12, 1e-9)
Hmin = sqrt(2 * qm * 1e6 / (pi * E_ * U * 37.6) * sqrt(Dz / Dy))
presque(Hmin, 184, 0.002)
xs = [x for x in range(500, 8000) if cs(x) > 37.6]
presque(xs[0], 2000, 0.05); presque(xs[-1], 3700, 0.05)
# débit à travers un demi-plan et condition au sol (intégration numérique)
c3 = lambda x, y, z: qm / (4 * pi * x * sqrt(Dy * Dz)) * exp(-y*y*U/(4*Dy*x)) * (exp(-(z-H_)**2*U/(4*Dz*x)) + exp(-(z+H_)**2*U/(4*Dz*x)))
x_, h_ = 2700.0, 4.0
flux = sum(U * c3(x_, -1500 + (i + .5) * h_, (j + .5) * h_) * h_ * h_ for i in range(750) for j in range(300))
presque(flux, qm, 1e-3)
presque(c3(x_, 0, 1e-3), c3(x_, 0, 0), 1e-9)
# équation de convection-diffusion (hors terme en Dx)
def res(x, y, z, h=1e-2, hx=1e-1):
    cx = (c3(x + hx, y, z) - c3(x - hx, y, z)) / (2 * hx)
    cyy = (c3(x, y + 1, z) - 2 * c3(x, y, z) + c3(x, y - 1, z))
    czz = (c3(x, y, z + 1) - 2 * c3(x, y, z) + c3(x, y, z - 1))
    return U * cx, Dy * cyy + Dz * czz
a1, a2 = res(2700, 100, 120)
presque(a1, a2, 1e-3)
print('T8.14 : correct (cmax = %.2f, H = %.1f m, depassement %d-%d m)' % (cmax, Hmin, xs[0], xs[-1]))

# ---------------------------------------------------------------- T8.16 Kelvin
D, G = 1.0e-6, .030
for dT, age in ((1000, 11), (2000, 45)):
    t = dT**2 / (pi * D * G**2)
    presque(t / (365.25 * 86400 * 1e6), age, 0.02)
presque(1000**2 / (pi * D * G**2), 3.5e14, 0.02)
presque(2 * sqrt(D * 1000**2 / (pi * D * G**2)) / 1000, 40, 0.07); presque(2 * sqrt(D * 2000**2 / (pi * D * G**2)) / 1000, 75, 0.02)
presque(4.5e9 / 45e6, 100, 0.01)
j = lambda z, t: -1.0 / sqrt(D * t) * exp(-z*z / (4 * D * t))
t_, z_ = 1e14, 1.3e4
dt, dz = 1e9, 10.0
presque((j(z_, t_ + dt) - j(z_, t_ - dt)) / (2 * dt), D * (j(z_ + dz, t_) - 2 * j(z_, t_) + j(z_ - dz, t_)) / dz**2, 1e-4)
integ = sum(exp(-((i + .5) * 10)**2 / (4 * D * t_)) * 10 for i in range(20000))
presque(integ, sqrt(pi * D * t_), 1e-6)
print('T8.16 : correct')

# relecture O5.9 : indice de l'air à 20 °C
presque(2.93e-4 * 273.15 / 293.15, 2.7e-4, 0.015)

# T2.19 : atmosphère à gradient, valeurs intermédiaires écrites dans le corrigé
from math import log as _ln
_P11 = 1.0e5 * (218.5 / 290) ** (9.81 * 0.029 / (8.31 * 0.0065))
_z0 = 8.31 * 218.5 / (0.029 * 9.81)
_PH = (250 * 8.31 / (0.025 * 1200)) * 218.5
assert abs(_P11 / 2.25e4 - 1) < 3e-3 and abs(_z0 / 6380 - 1) < 3e-3 and abs(_PH / 1.51e4 - 1) < 3e-3
assert abs(11 + 6.38 * _ln(2.25 / 1.51) - 13.54) < 0.02
print('T2.19 gradient : P(11 km) = %.4e Pa, z0 = %.0f m, P plafond = %.4e Pa' % (_P11, _z0, _PH))
