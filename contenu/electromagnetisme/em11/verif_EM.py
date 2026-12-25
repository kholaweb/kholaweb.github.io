"""Contrôles des corrigés EM11.1 à EM11.7 : équations de Maxwell par différences finies."""
import math, cmath, random
from math import sin, cos, sqrt, pi
ok = ko = 0
def v(nom, a, b, tol=1e-6):
    global ok, ko
    if abs(a - b) <= tol * max(1, abs(a), abs(b)): ok += 1
    else: ko += 1; print('ECHEC', nom, a, b)
rnd = random.Random(11)
h = 1e-5
def D(f, p, i):
    a = list(p); b = list(p); a[i] += h; b[i] -= h
    return tuple((x - y) / (2 * h) for x, y in zip(f(*a), f(*b)))
def rot(F, p):
    dx, dy, dz = D(F, p, 0), D(F, p, 1), D(F, p, 2)
    return (dy[2] - dz[1], dz[0] - dx[2], dx[1] - dy[0])
def div(F, p): return sum(D(F, p, i)[i] for i in range(3))
def maxwell(nom, E, B, p, c=1.0):
    """E et B réels, fonctions de (x, y, z, t)."""
    rE, rB = rot(E, p), rot(B, p)
    dE, dB = D(E, p, 3), D(B, p, 3)
    for i in range(3):
        v(nom + ' Faraday', rE[i], -dB[i], 1e-5); v(nom + ' Ampère', rB[i], dE[i] / c ** 2, 1e-5)
    v(nom + ' div E', div(E, p), 0, 1e-5); v(nom + ' div B', div(B, p), 0, 1e-5)
for _ in range(10):
    a = rnd.uniform(1, 2); w = rnd.uniform(1.1, 2) * pi / a; k = sqrt(w*w - (pi/a)**2)
    p = [rnd.uniform(.1, .9) for _ in range(4)]
    # EM11.1 (c = 1)
    E = lambda x, y, z, t: (0, sin(pi*z/a)*cos(w*t - k*x), 0)
    B = lambda x, y, z, t: (pi/(a*w)*cos(pi*z/a)*sin(w*t - k*x), 0, k/w*sin(pi*z/a)*cos(w*t - k*x))
    maxwell('11.1', E, B, p)
    N = 200
    W = sum(.5*(E(x, 0, z, t)[1]**2 + sum(q*q for q in B(x, 0, z, t))) for x in (0,) for z in ((i+.5)*a/N for i in range(N))
            for t in ((j+.5)*2*pi/w/40 for j in range(40)))*a/N/40
    P = sum(E(0, 0, z, t)[1]*B(0, 0, z, t)[2] for z in ((i+.5)*a/N for i in range(N)) for t in ((j+.5)*2*pi/w/40 for j in range(40)))*a/N/40
    v('11.1 W', W, a/4); v('11.1 P', P, k*a/(4*w)); v('11.1 ve', P/W, k/w)
    # EM11.2
    n = 3; wn = n*pi/a
    E = lambda x, y, z, t: (0, sin(n*pi*x/a)*cos(wn*t), 0)
    B = lambda x, y, z, t: (0, 0, -cos(n*pi*x/a)*sin(wn*t))
    maxwell('11.2', E, B, p)
    # EM11.3
    E = lambda x, y, z, t: (0, 0, cos(w*t - w*x) - cos(w*t + w*x))
    B = lambda x, y, z, t: (0, -(cos(w*t - w*x) + cos(w*t + w*x)), 0)
    maxwell('11.3', E, B, p)
    v('11.3 E', E(*p)[2], 2*sin(w*p[0])*sin(w*p[3])); v('11.3 B', B(*p)[1], -2*cos(w*p[0])*cos(w*p[3]))
    pv = E(*p)[2]*(-B(*p)[1])
    v('11.3 Poynting', pv, sin(2*w*p[0])*sin(2*w*p[3]))
    v('11.3 js', -B(0, 0, 0, p[3])[1] * (1), 2*cos(w*p[3]))     # js_z = -B_y(0-) avec n = -u_x
    # EM11.4 et 11.5
    for m in (0, 1, 2):
        kap = m*pi/a; ww = sqrt(kap**2 + 4); kk = 2.0
        f = lambda x: cos(m*pi*(x/a + .5)); fp = lambda x: -kap*sin(m*pi*(x/a + .5))
        ph = lambda z, t: cmath.exp(1j*(ww*t - kk*z))
        E = lambda x, y, z, t: ((kk/ww*f(x)*ph(z, t)).real, 0, (-1j/ww*fp(x)*ph(z, t)).real)
        B = lambda x, y, z, t: (0, (f(x)*ph(z, t)).real, 0)
        maxwell('11.4', E, B, p)
        v('11.4 CL', fp(a/2), 0); v('11.4 CL-', fp(-a/2), 0)
        M = 400
        P = kk/(2*ww)*sum(f(-a/2+(i+.5)*a/M)**2 for i in range(M))*a/M
        Wm = .25*sum(f(x)**2*(1+kk*kk/ww**2) + fp(x)**2/ww**2 for x in (-a/2+(i+.5)*a/M for i in range(M)))*a/M
        v('11.4 ve', P/Wm, kk/ww, 1e-5)
    n = 2; kt = n*pi/a; kg = 1.5; ww = sqrt(kt**2 + kg**2)
    ph = lambda z, t: cmath.exp(1j*(ww*t - kg*z))
    E = lambda x, y, z, t: (0, (sin(kt*x)*ph(z, t)).real, 0)
    B = lambda x, y, z, t: ((-kg/ww*sin(kt*x)*ph(z, t)).real, 0, (1j*kt/ww*cos(kt*x)*ph(z, t)).real)
    maxwell('11.5', E, B, p)
    P = sum(E(x, 0, 0, t)[1]*(-B(x, 0, 0, t)[0]) for x in ((i+.5)*a/200 for i in range(200)) for t in ((j+.5)*2*pi/ww/40 for j in range(40)))*a/200/40
    v('11.5 P', P, kg*a/(4*ww))
    v('11.5 zigzag', (cmath.exp(1j*kt*p[0]) - cmath.exp(-1j*kt*p[0]))/2j, sin(kt*p[0]))
# EM11.5 numérique
v('11.5 f', 3.0e8/(2*.05), 3.0e9)
# EM11.6
e, me, eps = 1.60e-19, 9.11e-31, 8.85e-12
n0 = lambda f: (2*pi*f)**2*eps*me/e**2
v('11.6 bas', n0(3e5), 1.1e9, 3e-2); v('11.6 haut', n0(1e8), 1.2e14, 4e-2)
# EM11.7 : retard
c, K, L = 3e8, 1e-2, 1e6
t = lambda lam: L/c*sqrt(1 + (K*lam/(2*pi))**2)
v('11.7 dt', (t(2.0) - t(1.0))/(L*K*K/(8*pi*pi*c)*3.0), 1, 1e-3)
for _ in range(5):
    k = rnd.uniform(.5, 3); K = rnd.uniform(.5, 2); w = lambda k: sqrt(k*k + K*K)
    v('11.7 vg', (w(k+h)-w(k-h))/(2*h), 1/sqrt(1 + K*K/k/k), 1e-6)
print('%d controles reussis, %d echecs' % (ok, ko))
