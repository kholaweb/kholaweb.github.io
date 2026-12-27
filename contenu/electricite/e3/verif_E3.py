"""Vérification de E3.1 à E3.12 : chaque formule écrite est comparée à l'intégration numérique
du réseau, construite à partir des seuls composants.  py contenu/electricite/e3/verif_E3.py"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'scripts'))
from verif_reseau import transitoire, vrai, bilan   # noqa: E402

exp, cos, sin, sqrt, log, pi = math.exp, math.cos, math.sin, math.sqrt, math.log, math.pi
zero = lambda t: 0.0
un = lambda v: (lambda t: v)


def courbe(nom, obtenu, formule, instants, echelle, tol=2e-3):
    """Écart entre la solution numérique et la formule, rapporté à une grandeur d'échelle."""
    pire = max(abs(obtenu(t) - formule(t)) for t in instants) / abs(echelle)
    vrai(nom, pire < tol, 'écart relatif %.2e' % pire)


def dates(a, b, n=40):
    return [a + (b - a) * (k + .5) / n for k in range(n)]


# E3.1 (réécrit) : échelon, paliers, rampe
R, C, E = 2.0, .5, 3.0
tau = R * C


def _charge(e, fin, n=40000):
    u, W, t, h = 0.0, 0.0, 0.0, fin / n
    for _ in range(n):
        f = lambda t_, u_: (e(t_) - u_) / tau
        k1 = f(t, u); k2 = f(t + h / 2, u + h * k1 / 2); k3 = f(t + h / 2, u + h * k2 / 2); k4 = f(t + h, u + h * k3)
        um = u + h * (k1 + k2) / 4 + h * h * (k1 - k2) / 16
        um = u + h / 2 * (k1 + k2) / 2
        W += R * (C * (e(t + h / 2) - um) / tau) ** 2 * h
        u += h * (k1 + 2 * k2 + 2 * k3 + k4) / 6; t += h
    return u, W


vrai('E3.1 échelon', abs(_charge(un(E), 30 * tau)[1] - C * E * E / 2) < 1e-4)
for T in (.3 * tau, 2 * tau):
    a = exp(-T / tau)
    W = _charge(lambda t: E / 2 if t < T else E, T + 30 * tau)[1]
    vrai('E3.1 deux paliers T=%g' % T, abs(W - C * E * E * (1 + a) / 4) < 2e-3 * C * E * E)
    u = _charge(lambda t: E / 2 if t < T else E, T + 1.0)[0]
    vrai('E3.1 u après T=%g' % T, abs(u - (E - E / 2 * (1 + a) * exp(-1.0 / tau))) < 2e-3 * E)
vrai('E3.1 quatre paliers', abs(_charge(lambda t: E * min(4, 1 + int(t / (20 * tau))) / 4, 100 * tau, 100000)[1] - C * E * E / 8) < 2e-3 * C * E * E)
for T0 in (.05 * tau, tau, 10 * tau):
    b = exp(-T0 / tau)
    W = _charge(lambda t: E * min(t / T0, 1.0), T0 + 30 * tau)[1]
    vrai('E3.1 rampe T0=%g' % T0, abs(W - C * E * E * tau / T0 * (1 - tau / T0 * (1 - b))) < 2e-3 * C * E * E)
    u = _charge(lambda t: E * min(t / T0, 1.0), T0)[0]
    vrai('E3.1 u rampe T0=%g' % T0, abs(u - E / T0 * (T0 - tau * (1 - b))) < 1e-3 * E)
_b = exp(-10)
vrai('E3.1 AN', abs(1e-7 * 25 / 2 - 1.25e-6) < 1e-12 and abs(1e-7 * 25 / 4 - .625e-6) < 1e-12
     and round(1e-7 * 25 * .1 * (1 - .1 * (1 - _b)) * 1e6, 3) == .225)

# E3.2
R, L, C, q0 = .3, 1.3, .7, 2.0
lam, w0 = R / (2 * L), 1 / sqrt(L * C)
W = sqrt(w0**2 - lam**2)
s = transitoire([('C', 'c', 'a', '0', C, q0 / C), ('L', 'l', 'a', 'm', L, 0.0), ('R', 'r', 'm', '0', R)], 12.0)
q = lambda t: q0 * exp(-lam * t) * (cos(W * t) + lam / W * sin(W * t))
courbe('E3.2 q', lambda t: C * s(t)[0]['a'], q, dates(0, 12), q0)
energie = lambda t: (C * s(t)[0]['a']**2 + L * s(t)[1]['l']**2) / 2
Tp = 2 * pi / W
vrai('E3.2 décroissance de W', abs(energie(1 + Tp) / energie(1) - exp(-2 * lam * Tp)) < 1e-3)
vrai('E3.2 Q = omega0 / (2 lambda)', abs(w0 / (2 * lam) - sqrt(L / C) / R) < 1e-12)

# E3.3 : avec le saut de la tension d'entrée en t = T
R, C, Cp, k, T = 10.0, .6, .4, 2.0, .9
tau, a = R * (C + Cp), C / (C + Cp)
s = transitoire([('E', 'e', 'p', '0', lambda t: k * t if t <= T else 0.0), ('C', 'c', 'p', 's', C, 0.0),
                 ('C', 'cp', 's', '0', Cp, 0.0), ('R', 'r', 's', '0', R)], 4.0)
avant = lambda t: a * k * tau * (1 - exp(-t / tau))
saut = a * k * (tau * (1 - exp(-T / tau)) - T)
courbe('E3.3 0<t<T', lambda t: s(t)[0]['s'], avant, dates(0, T), a * k * T)
courbe('E3.3 t>T', lambda t: s(t)[0]['s'], lambda t: saut * exp(-(t - T) / tau), dates(T + .01, 4), a * k * T)
vrai('E3.3 le saut est négatif et petit', saut < 0 and abs(saut) < .06 * a * k * T)
vrai('E3.3 approximation du saut', abs(saut / (-a * k * T**2 / (2 * tau)) - 1) < .04)

# E3.4
R, C, u0 = 1.0, 1.0, 3.0
s = transitoire([('C', 'c1', 'a', '0', C, u0), ('R', 'r1', 'a', 'b', R), ('R', 'r2', 'b', '0', R),
                 ('C', 'c2', 'b', '0', C, 0.0)], 8.0)
v = lambda t: u0 / sqrt(5) * (exp((-3 + sqrt(5)) / 2 * t) - exp((-3 - sqrt(5)) / 2 * t))
courbe('E3.4 v', lambda t: s(t)[0]['b'], v, dates(0, 8), u0)
tm = log((3 + sqrt(5)) / (3 - sqrt(5))) / sqrt(5)
vrai('E3.4 tm', abs(tm - 0.8608) < 1e-3 and v(tm) >= max(v(tm - .02), v(tm + .02)), str(tm))
vrai('E3.4 v max', abs(v(tm) - 0.825) < 2e-3, str(v(tm)))

# E3.5 (réécrit) : L en série, R et C en parallèle
R, E = 2.0, 5.0
for L, C in ((1.6, .4), (.2, .4), (20.0, .4)):
    t1, t2 = L / R, R * C
    s = transitoire([('E', 'e', 'p', '0', un(E)), ('L', 'l', 'p', 'm', L, 0.0), ('R', 'r1', 'm', 'b', R),
                     ('C', 'c', 'b', '0', C, 0.0), ('R', 'r2', 'b', '0', R)], 8.0)
    u = lambda t: s(t)[0]['b']
    h = 2e-2
    for t in (1.0, 2.5, 5.0):
        d1 = (u(t + h) - u(t - h)) / (2 * h); d2 = (u(t + h) - 2 * u(t) + u(t - h)) / h ** 2
        vrai('E3.5 équation L=%g t=%g' % (L, t), abs(t1 * t2 * d2 + (t1 + t2) * d1 + 2 * u(t) - E) < 2e-2 * E)
tau = .8
L, C = R * tau, tau / R
s = transitoire([('E', 'e', 'p', '0', un(E)), ('L', 'l', 'p', 'm', L, 0.0), ('R', 'r1', 'm', 'b', R),
                 ('C', 'c', 'b', '0', C, 0.0), ('R', 'r2', 'b', '0', R)], 8.0)
u = lambda t: E / 2 * (1 - exp(-t / tau) * (cos(t / tau) + sin(t / tau)))
i = lambda t: E / (2 * R) * (1 - exp(-t / tau) * (cos(t / tau) - sin(t / tau)))
courbe('E3.5 u', lambda t: s(t)[0]['b'], u, dates(0, 8), E)
courbe('E3.5 i', lambda t: s(t)[1]['l'], i, dates(0, 8), E / R)
vrai('E3.5 première arrivée', abs(u(3 * pi / 4 * tau) - E / 2) < 1e-9 and all(u(k * .01) < E / 2 for k in range(1, int(235 * tau))))
vrai('E3.5 maximum u', abs(u(pi * tau) - E / 2 * (1 + exp(-pi))) < 1e-9 and u(pi * tau) > max(u(pi * tau - .05), u(pi * tau + .05)))
vrai('E3.5 maximum i', abs(i(pi * tau / 2) - E / (2 * R) * (1 + exp(-pi / 2))) < 1e-9 and i(pi * tau / 2) > max(i(pi * tau / 2 - .05), i(pi * tau / 2 + .05)))
q = lambda x: sqrt(2 * x) / (x + 1)
vrai('E3.5 Q maximal', abs(q(1) - 1 / sqrt(2)) < 1e-12 and max(q(k / 100) for k in range(1, 2000)) <= q(1) + 1e-12)
vrai('E3.5 apériodique', abs(q(3 - 2 * sqrt(2)) - .5) < 1e-12 and abs(q(3 + 2 * sqrt(2)) - .5) < 1e-12)
vrai('E3.5 AN', abs(1e3 ** 2 * 1e-7 - .1) < 1e-12 and round(3 * pi / 4 * 100) == 236 and round(pi * 100) == 314
     and round(2.5 * (1 + exp(-pi)), 2) == 2.61 and round(2.5 * (1 + exp(-pi / 2)), 1) == 3.0 and round(pi / 2 * 100) == 157
     and round((3 - 2 * sqrt(2)) * 100) == 17 and round((3 + 2 * sqrt(2)) * .1, 2) == .58 and round(100 * exp(-pi / 2)) == 21)

# E3.6 (réécrit) : établissement du courant dans un électroaimant
def _e3_6():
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
    L_, R2, I = 2.0, 10.0, 2.0
    for R1, t95_att, u0_att, P_att in ((10.0, 0.30, 40.0, 80.0), (90.0, 0.060, 200.0, 44.4)):
        tau = L_ / (R1 + R2); I0 = I * (R1 + R2) / R1
        h = tau / 2000; i = 0.0
        for n in range(int(round(3 * tau / h))):
            f = lambda x: (R1 * (I0 - x) - R2 * x) / L_
            k1 = f(i); k2 = f(i + h / 2 * k1); k3 = f(i + h / 2 * k2); k4 = f(i + h * k3)
            i += h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        assert abs(i - I * (1 - _m.exp(-3))) < 1e-9
        t95 = tau * _m.log(20)
        assert abs(t95 - t95_att) / t95_att < 0.01, t95
        assert abs(R1 * I0 - u0_att) < 1e-9 and abs((R1 + R2) * I * tau - L_ * I) < 1e-12
        assert abs(R2 * I - R1 * (I0 - I)) < 1e-9
        P = R2 * I * I0
        assert abs(P - R2 * I**2 * (1 + R2 / R1)) < 1e-9 and abs(P - P_att) < 0.05, P
        # coupure de la source
        W1 = sum(R1 * (I * _m.exp(-(k + .5) * tau / 1000 / tau))**2 * tau / 1000 for k in range(20000))
        assert abs(W1 - R1 / (R1 + R2) * L_ * I**2 / 2) < 1e-4
    Rm = 300.0 / I - R2
    assert Rm == 140.0
    assert abs(L_ * _m.log(20) / (Rm + R2) - 0.040) < 1e-4
    assert abs(R2 * I**2 * (1 + R2 / Rm) - 42.86) < 0.01
    print('E3.6 réécrit : contrôles passés')


_e3_6()
# E3.7
R, C, E, Re = 1.5, .8, 2.0, 1.0
tau = R * C
s = transitoire([('E', 'e', 'in', '0', un(E)), ('R', 'a', 'in', 'p', Re), ('R', 'b', 'p', '0', Re),
                 ('R', 'g', 'm', '0', R), ('R', 'f', 'o', 'm', R), ('C', 'c', 'o', 'm', C, 0.0),
                 ('AOP', 'aop', 'p', 'm', 'o')], 6.0)
courbe('E3.7 Vs', lambda t: s(t)[0]['o'], lambda t: E * (1 - exp(-t / tau) / 2), dates(0, 6), E)

# E3.8 et E3.9
R, C, L, E = 4700.0, 10e-9, 10e-3, 5.0
lam, w0 = 1 / (2 * R * C), 1 / sqrt(L * C)
Om = sqrt(w0**2 - lam**2)
Tp = 2 * pi / Om
s = transitoire([('E', 'e', 'p', '0', un(E)), ('C', 'c', 'p', 'a', C, 0.0), ('R', 'r', 'a', '0', R),
                 ('L', 'l', 'a', '0', L, 0.0)], 6 * Tp, pas=300000)
u38 = lambda t: E * exp(-lam * t) * (cos(Om * t) - lam / Om * sin(Om * t))
courbe('E3.8 u', lambda t: s(t)[0]['a'], u38, dates(0, 5 * Tp), E)
for t1, u1 in ((61e-6, 2.61), (124e-6, 1.33)):
    vrai('E3.8 maximum relevé %g µs' % (t1 * 1e6), abs(u38(t1) - u1) < .01 and u38(t1) > u38(t1 - 2e-6) and u38(t1) > u38(t1 + 2e-6), u38(t1))
T, delta = 63e-6, log(2.61 / 1.33)
vrai('E3.8 delta = T/2RC', abs(Tp / (2 * R * C) - log(u38(61.047e-6) / u38(124.237e-6))) < 1e-4)
vrai('E3.8 δ = 0,674', abs(delta - .674) < 5e-4, delta)
Ci = T / (2 * R * delta)
Li = T**2 / (Ci * (4 * pi**2 + delta**2))
vrai('E3.8 C = 9,9 nF', abs(Ci * 1e9 - 9.94) < .01, Ci)
vrai('E3.8 L = 10 mH', abs(Li * 1e3 - 10.0) < .01, Li)
vrai('E3.8 R critique 500 Ω', abs(.5 * sqrt(L / C) - 500) < 1e-9)
vrai('E3.8 durée au centième 433 µs', abs(2 * R * C * log(100) * 1e6 - 432.9) < .1)
vrai('E3.8 énergie CE²/2 = 125 nJ', abs(C * E * E / 2 - 125e-9) < 1e-15)
# énergie dissipée : intégrale de u²/R
W_J = sum(u38((k + .5) * 2e-8)**2 / R * 2e-8 for k in range(100000))
vrai('E3.8 énergie dissipée', abs(W_J / (C * E * E / 2) - 1) < 1e-3, W_J)

R, C, L, E = 100.0, 100e-6, 10e-3, 12.0
tau, w0 = R * C, 1 / sqrt(L * C)
Q = R * sqrt(C / L)
Om = sqrt(w0**2 - 1 / (4 * tau**2))
s = transitoire([('E', 'e', 'p', '0', un(E)), ('C', 'c', 'p', 'a', C, 0.0), ('R', 'r', 'a', '0', R),
                 ('L', 'l', 'a', '0', L, 0.0)], .12, pas=400000)
i39 = lambda t: E / R * exp(-t / (2 * tau)) * (cos(Om * t) + tau / Om * (w0**2 - 1 / (2 * tau**2)) * sin(Om * t))
courbe('E3.9 i', lambda t: s(t)[1]['c'], i39, dates(.0005, .03), 1.2)
vrai('E3.9 Q = 10', abs(Q - 10) < 1e-12)
vrai('E3.9 pente initiale', abs((i39(1e-8) - i39(0)) / 1e-8 - E / L * (1 - 1 / Q**2)) < 1.0)
im = max(i39(k * 1e-6) for k in range(1, 4000))
vrai('E3.9 maximum voisin de 1,1 A', abs(im - 1.11) < .01, im)
vrai('E3.9 estimation sans amortissement 1,2 A', abs(E * sqrt(C / L) - 1.2) < 1e-9)
vrai('E3.9 quart de période 1,6 ms', abs(pi / 2 / w0 * 1e3 - 1.57) < .01)
# régime critique
Rc = .5 * sqrt(L / C)
s = transitoire([('E', 'e', 'p', '0', un(E)), ('C', 'c', 'p', 'a', C, 0.0), ('R', 'r', 'a', '0', Rc),
                 ('L', 'l', 'a', '0', L, 0.0)], .01, pas=200000)
ic = lambda t: E / Rc * (1 - w0 * t / 2) * exp(-w0 * t)
courbe('E3.9 i critique', lambda t: s(t)[1]['c'], ic, dates(.00005, .008), E / Rc)
vrai('E3.9 changement de signe à 2/ω0', abs(ic(2 / w0)) < 1e-12)
vrai('E3.9 minimum en 3/ω0', ic(3 / w0) < ic(2.9 / w0) and ic(3 / w0) < ic(3.1 / w0))
vrai('E3.9 minimum -E e^-3/2R = -60 mA', abs(ic(3 / w0) + E * exp(-3) / (2 * Rc)) < 1e-12 and abs(ic(3 / w0) * 1e3 + 59.7) < .1)
q = sum(i39((k + .5) * 2e-6) * 2e-6 for k in range(100000))
vrai('E3.9 charge totale CE', abs(q / (C * E) - 1) < 2e-3, q)

# E3.10
R, Rp, C, E = 2.0, 3.0, .7, 5.0
tp = R * Rp * C / (R + Rp)
s = transitoire([('E', 'e', 'p', '0', un(E)), ('R', 'r', 'p', 'a', R), ('C', 'c', 'a', '0', C, 0.0),
                 ('R', 'rp', 'a', '0', Rp)], 6.0)
courbe('E3.10 u', lambda t: s(t)[0]['a'], lambda t: E * Rp / (R + Rp) * (1 - exp(-t / tp)), dates(0, 6), E)

# E3.11
R, r, L, C, E = 4.0, 6.0, .5, .2, 3.0
s = transitoire([('E', 'e', 'p', '0', un(E)), ('R', 'R', 'p', 'a', R), ('L', 'l', 'a', '0', L, 0.0),
                 ('C', 'c', 'a', '0', C, 0.0), ('R', 'r', 'a', '0', r)], 20.0, pas=800000)
h = .01
lam, w0 = (R + r) / (2 * R * r * C), 1 / sqrt(L * C)
for t in (.3, .8, 1.7):
    i3 = [s(t + d)[1]['r'] for d in (-h, 0, h)]
    res = (i3[2] - 2 * i3[1] + i3[0]) / h**2 + 2 * lam * (i3[2] - i3[0]) / (2 * h) + w0**2 * i3[1]
    vrai('E3.11 équation en i3 à t = %s' % t, abs(res) / (w0**2 * E / r) < 2e-3, str(res))
debut, fin_ = s(.0001)[1], s(20.0)[1]
vrai('E3.11 à 0+', abs(debut['R'] - E / R) < 2e-3 and abs(debut['c'] - E / R) < 2e-3
     and abs(debut['r']) < 2e-3 and abs(debut['l']) < 2e-3, str(debut))
vrai('E3.11 à l’infini', abs(fin_['l'] - E / R) < 2e-3 and abs(fin_['r']) < 2e-3 and abs(fin_['c']) < 2e-3)
vrai('E3.11 condition', (lam < w0) == (sqrt(L / C) < 2 * R * r / (R + r)))

# E3.12
C, L, R, Q0 = .5, 1.0, .6, 1.0
lam, w0 = R / (2 * L), sqrt(2 / (L * C))
W = sqrt(w0**2 - lam**2)
s = transitoire([('C', 'g', 'a', '0', C, Q0 / C), ('L', 'l', 'a', 'm', L, 0.0), ('R', 'r', 'm', 'd', R),
                 ('C', 'd', 'd', '0', C, 0.0)], 10.0, pas=400000)
courbe('E3.12 u', lambda t: s(t)[0]['a'],
       lambda t: Q0 / (2 * C) * (1 + exp(-lam * t) * (cos(W * t) + lam / W * sin(W * t))), dates(0, 10), Q0 / C)
courbe('E3.12 i', lambda t: s(t)[1]['l'],
       lambda t: Q0 * w0**2 / (2 * W) * exp(-lam * t) * sin(W * t), dates(0, 10), Q0)

bilan()
