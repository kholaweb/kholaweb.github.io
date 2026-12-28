"""Vérification des exercices M9.23, M9.25, M9.27, M9.28, M9.29 et M9.32."""
import math
import sympy as sp

ok = ko = 0


def v(nom, cond):
    global ok, ko
    if cond:
        ok += 1
    else:
        ko += 1
        print('ECHEC', nom)


def nul(e):
    return sp.simplify(e) == 0


def rk4(f, y, t, dt, fin):
    """Intègre y' = f(y) jusqu'à ce que fin(t, y) soit vrai."""
    while not fin(t, y):
        k1 = f(y)
        k2 = f([a + dt / 2 * b for a, b in zip(y, k1)])
        k3 = f([a + dt / 2 * b for a, b in zip(y, k2)])
        k4 = f([a + dt * b for a, b in zip(y, k3)])
        y = [a + dt / 6 * (b + 2 * c + 2 * d + e) for a, b, c, d, e in zip(y, k1, k2, k3, k4)]
        t += dt
    return t, y


t, w, w0, r0, v0 = sp.symbols('t omega omega0 r0 v0', positive=True)

# ---------------- M9.23
r = r0 * sp.cosh(w * t) + v0 / w * sp.sinh(w * t)
v('23 edo', nul(r.diff(t, 2) - w ** 2 * r) and r.subs(t, 0) == r0 and nul(r.diff(t).subs(t, 0) - v0))
v('23 premiere integrale', nul((r.diff(t) ** 2 - w ** 2 * r ** 2 - (v0 ** 2 - w ** 2 * r0 ** 2)).rewrite(sp.exp)))
tau = math.acosh(0.10 / 0.010) / 2.0
rp = 0.010 * 2 * math.sinh(2 * tau)
va = math.hypot(rp, 2 * 0.10)
ang = math.degrees(math.atan2(2 * 0.10, rp))
print('23 tau=%.4f  rdot=%.4f  v=%.4f  angle=%.2f  wtau=%.4f' % (tau, rp, va, ang, 2 * tau))
v('23 tau', abs(tau - 1.497) < 5e-4 and abs(rp - 0.199) < 5e-4 and abs(va - 0.282) < 5e-4 and abs(ang - 45.14) < 0.1)
# ressort
W = sp.sqrt(w0 ** 2 - w ** 2)
re = 2 * r0 * w0 ** 2 / (w0 ** 2 - w ** 2)
r = re + (r0 - re) * sp.cos(W * t) + v0 / W * sp.sin(W * t)
v('23 ressort w<w0', nul(r.diff(t, 2) - (w ** 2 * r - w0 ** 2 * (r - 2 * r0))) and nul(r.subs(t, 0) - r0))
v('23 rmax', nul((2 * re - r0) - r0 * (3 * w0 ** 2 + w ** 2) / (w0 ** 2 - w ** 2)))
r = r0 + v0 * t + w0 ** 2 * r0 * t ** 2
v('23 ressort w=w0', nul(r.diff(t, 2) - (w0 ** 2 * r - w0 ** 2 * (r - 2 * r0))))
G = sp.sqrt(w ** 2 - w0 ** 2)
rq = 2 * r0 * w0 ** 2 / G ** 2
r = -rq + (r0 + rq) * sp.cosh(G * t) + v0 / G * sp.sinh(G * t)
v('23 ressort w>w0', nul(r.diff(t, 2) - (w ** 2 * r - w0 ** 2 * (r - 2 * r0))) and nul(r.subs(t, 0) - r0))
x = sp.sqrt(sp.Rational(7, 11))
v('23 sortie l=10r0', nul((3 + x ** 2) / (1 - x ** 2) - 10))
print('23 sqrt(7/11)=%.3f' % math.sqrt(7 / 11))

# ---------------- M9.25
x, Q = sp.symbols('x Q', positive=True)
H = x ** 2 / (1 - x ** 2 + sp.I * x / Q)
mod2 = sp.simplify(H * sp.conjugate(H))
v('25 module', nul(mod2 - x ** 4 / ((1 - x ** 2) ** 2 + x ** 2 / Q ** 2)))
u = sp.symbols('u', positive=True)                        # u = 1/x^2
D = (u - 1) ** 2 + u / Q ** 2                             # 1/|H/S|^2
um = sp.solve(D.diff(u), u)[0]
v('25 maximum', nul(um - (1 - 1 / (2 * Q ** 2))))
v('25 valeur max', nul(D.subs(u, um) - (1 - 1 / (4 * Q ** 2)) / Q ** 2))
for q, xm, hm in ((5, 1.0102, 5.025),):
    um_ = 1 - 1 / (2 * q * q)
    print('25 Q=%g x_max=%.4f Hmax=%.4f' % (q, 1 / math.sqrt(um_), q / math.sqrt(1 - 1 / (4 * q * q))))
    v('25 pic Q=5', abs(1 / math.sqrt(um_) - xm) < 1e-3 and abs(q / math.sqrt(1 - 1 / (4 * q * q)) - hm) < 1e-3)
W0 = 0.10
x1, x2 = 2 * math.pi / 10 / W0, 2 * math.pi / 1 / W0


def mod(x_, q):
    return x_ ** 2 / math.hypot(1 - x_ ** 2, x_ / q)


print('25 w0=%.2f x=%.2f..%.1f  H/S=%.5f..%.6f  allongement=%.0f m' % (W0, x1, x2, mod(x1, 1 / math.sqrt(2)), mod(x2, 1 / math.sqrt(2)), 9.81 / W0 ** 2))
v('25 bande', abs(x1 - 6.28) < .01 and abs(mod(x1, 1 / math.sqrt(2)) - 0.9997) < 1e-4 and abs(9.81 / W0 ** 2 - 981) < 0.5)
v('25 basse frequence', abs(mod(0.1, 1 / math.sqrt(2)) - 0.01) < 1e-4)

# ---------------- M9.27
M, m, R, a, l, g, Gam, f, A = sp.symbols('M m r a l g Gamma f A', positive=True)
acc = 2 * Gam / (R * (M + 6 * m))
J = m * R ** 2 / 2
T1 = -J * acc / R ** 2
T2 = Gam / R - J * acc / R ** 2
v('27 resultante', nul((M + 4 * m) * acc - 2 * (T1 + T2)))
v('27 T1', nul(T1 + m * Gam / (R * (M + 6 * m))))
v('27 T2', nul(T2 - Gam / R * (1 - m / (M + 6 * m))) and nul(T2 - (M + 5 * m) * acc / 2))
N1, N2 = sp.symbols('N1 N2')
h = a + R
sol = sp.solve([2 * N1 + 2 * N2 - (M + 4 * m) * g,
                2 * l * (N1 - N2) - h * (M + 4 * m) * A - 2 * m * R * A], [N1, N2])
# moment en G : somme des (-x N - h T) = 4 J dw/dt
T = [T1, T2]
mom = 2 * (-(-l) * sol[N1] - h * T1) + 2 * (-(l) * sol[N2] - h * T2)
v('27 moment en G', nul(mom.subs(A, acc) - 4 * J * acc / R))
Amax = f * (M + 4 * m) * g * l / (2 * (M + 5 * m) * l + f * (2 * m * R + (M + 4 * m) * h))
v('27 amax', nul((M + 5 * m) * Amax / 2 - f * sol[N2].subs(A, Amax)))
v('27 limite m=0', nul(Amax.subs(m, 0) - f * g * l / (2 * l + f * h)))
num = {M: 1000, m: 15, R: 0.30, a: 0.25, l: 1.30, g: 9.81, f: 0.8}
am = float(Amax.subs(num))
gm = (1000 + 90) * 0.30 * am / 2
print('27 amax=%.3f  Gmax=%.1f  N1=%.0f N2=%.0f' % (am, gm, float(sol[N1].subs(num).subs(A, am)), float(sol[N2].subs(num).subs(A, am))))
v('27 valeurs', abs(am - 3.31) < 5e-3 and abs(gm - 541) < 1)

# ---------------- M9.28
F, al, c = sp.symbols('F alpha c', positive=True)
X2 = (F - (M + 4 * m) * g * sp.sin(al)) / (M + 6 * m)
Tw = -m * X2 / 2
v('28 resultante', nul((M + 4 * m) * X2 - (F - (M + 4 * m) * g * sp.sin(al) + 4 * Tw)))
Na, Nb = sp.symbols('Na Nb')                                  # avant, arrière
s = sp.solve([2 * Na + 2 * Nb - (M + 4 * m) * g * sp.cos(al),
              2 * l * (Na - Nb) + 4 * c * Tw - 4 * J * (-X2 / R)], [Na, Nb])
v('28 avant', nul(s[Na] - ((M + 4 * m) * g * sp.cos(al) / 4 + m * X2 * (c - R) / (2 * l))))
v('28 arriere', nul(s[Nb] - ((M + 4 * m) * g * sp.cos(al) / 4 - m * X2 * (c - R) / (2 * l))))
Xmax = f * (M + 4 * m) * g * sp.cos(al) * l / (2 * m * (l + f * (c - R)))
v('28 limite', nul(m * Xmax / 2 - f * ((M + 4 * m) * g * sp.cos(al) / 4 - m * Xmax * (c - R) / (2 * l))))

# ---------------- M9.29 (version modifiée)
L, om, mu, gg = 0.10, 2.0, 0.030, 9.81
ra = mu * gg / om ** 2
v1 = math.sqrt(om ** 2 * L ** 2 + 2 * mu * gg * L)
v3 = math.sqrt(v1 ** 2 + om ** 2 * ra ** 2)
v2 = math.sqrt(v3 ** 2 - 4 * om ** 2 * ra ** 2)
print('29 ra=%.4f v1=%.4f v2=%.4f v3=%.4f  N/mg=%.4f' % (ra, v1, v2, v3, math.sqrt(1 + (2 * om * v3 / gg) ** 2)))
v('29 valeurs', abs(ra - 0.0736) < 5e-5 and abs(v1 - 0.314) < 5e-4 and abs(v2 - 0.184) < 5e-4 and abs(v3 - 0.347) < 5e-4)
v('29 v2 autre forme', abs(v2 - om * math.sqrt((L - ra) * (L + 3 * ra))) < 1e-12)


def lancer(vit, dt=2e-5):
    """Simulation avec frottement sec, x de l à -l ; rend ('sortie', x) ou ('capture', x)."""
    y, T0 = [L, -vit], 0.0
    while True:
        s = -1 if y[1] < 0 else 1
        t_, y = rk4(lambda z: [z[1], om ** 2 * z[0] - s * mu * gg], y, 0.0, dt,
                    lambda tt, z: tt > 0 and (z[1] * s <= 0 or abs(z[0]) >= L + 1e-9 or tt > 60))
        if abs(y[0]) >= L:
            return 'sortie', y[0]
        if abs(y[0]) <= ra + 1e-6:
            return 'capture', y[0]
        y = [y[0], math.copysign(1e-9, y[0])]


for vit, attendu in ((0.15, 'sortie'), (0.19, 'capture'), (0.25, 'capture'), (0.34, 'capture'), (0.36, 'sortie'), (0.40, 'sortie')):
    res, xf = lancer(vit)
    print('29 v0=%.2f %s x=%.4f' % (vit, res, xf))
    v('29 v0=%g' % vit, res == attendu)
r1 = -ra + math.sqrt((L + ra) ** 2 - (0.15 / om) ** 2)
print('29 r1(0,15)=%.4f  x1(0,25)=%.4f' % (r1, -ra + math.sqrt(v3 ** 2 - 0.25 ** 2) / om))
v('29 r1', abs(om ** 2 * (L ** 2 - r1 ** 2) + 2 * mu * gg * (L - r1) - 0.15 ** 2) < 1e-12)

# ---------------- M9.32
al_, m1, k = sp.symbols('alpha m1 k', positive=True)
Ep = -2 * (m + m1) * g * l * sp.cos(al_) - m * w ** 2 * l ** 2 * sp.sin(al_) ** 2 + 2 * k * l ** 2 * (1 - sp.cos(al_)) ** 2
dEp = 2 * l * sp.sin(al_) * ((m + m1) * g - m * w ** 2 * l * sp.cos(al_) + 2 * k * l * (1 - sp.cos(al_)))
v('32 derivee', nul(Ep.diff(al_) - dEp))
ce = ((m + m1) * g + 2 * k * l) / (m * w ** 2 * l + 2 * k * l)
v('32 equilibre', nul((m + m1) * g - m * w ** 2 * l * ce + 2 * k * l * (1 - ce)))
d2 = Ep.diff(al_, 2)
v('32 d2 en 0', nul(d2.subs(al_, 0) - 2 * l * ((m + m1) * g - m * w ** 2 * l)))
forme = 2 * l * (sp.cos(al_) * ((m + m1) * g + 2 * k * l - (m * w ** 2 * l + 2 * k * l) * sp.cos(al_))
                 + sp.sin(al_) ** 2 * (m * w ** 2 * l + 2 * k * l))
v('32 d2', nul(d2 - forme))
# vitesses
P = sp.Matrix([l * sp.sin(al_), -l * sp.cos(al_)])
Rr = sp.Matrix([0, -2 * l * sp.cos(al_)])
Ec = 2 * m / 2 * P.diff(al_).dot(P.diff(al_)) + m1 / 2 * Rr.diff(al_).dot(Rr.diff(al_))
v('32 Ec', nul(Ec - (m * l ** 2 + 2 * m1 * l ** 2 * sp.sin(al_) ** 2)))
# à la pulsation critique, le terme en alpha^4 est positif
wc2 = (m + m1) * g / (m * l)
serie = sp.series(Ep.subs(w, sp.sqrt(wc2)), al_, 0, 6).removeO()
c4 = sp.simplify(serie.coeff(al_, 4))
print('32 terme en alpha^4 a wc :', sp.factor(c4))
v('32 alpha4 positif', nul(c4 - ((m + m1) * g * l / 4 + k * l ** 2 / 2)))

print('%d contrôles réussis, %d échec(s)' % (ok, ko))
