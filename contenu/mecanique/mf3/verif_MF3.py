"""Vérifications des exercices MF3.1 à MF3.4 (dynamique des fluides parfaits).
Usage : py verif_MF3.py ; termine sur le nombre de contrôles et d'échecs."""
import math
import sympy as sp

total = echecs = 0


def ok(cond, nom):
    global total, echecs
    total += 1
    if not cond:
        echecs += 1
        print('ÉCHEC :', nom)


def nul(expr, nom):
    ok(sp.simplify(expr) == 0, nom)


def proche(a, b, nom, tol=5e-3):
    ok(abs(a - b) <= tol * max(abs(b), 1e-12), '%s : %r au lieu de %r' % (nom, a, b))


r, z, a, R, W, mu, g, p0, t = sp.symbols('r z a R Omega mu g p_0 t', positive=True)

# ═══ MF3.1 : œil du cyclone ═════════════════════════════════════════════
vi, ve = W * r, W * R**2 / r
rot = lambda v: sp.diff(r * v, r) / r
nul(rot(vi) - 2 * W, 'MF3.1 rot intérieur = 2 Omega')
nul(rot(ve), 'MF3.1 rot extérieur nul')
nul(vi.subs(r, R) - ve.subs(r, R), 'MF3.1 continuité de v')
nul(2 * sp.pi * r * vi - 2 * W * sp.pi * r**2, 'MF3.1 circulation intérieure')
nul(2 * sp.pi * r * ve - 2 * W * sp.pi * R**2, 'MF3.1 circulation extérieure')
pe = p0 - mu * W**2 * R**4 / (2 * r**2)
pi_ = p0 - mu * W**2 * R**2 + mu * W**2 * r**2 / 2
for p, v, n in ((pi_, vi, 'int'), (pe, ve, 'ext')):
    nul(sp.diff(p, r) - mu * v**2 / r, 'MF3.1 Euler radial ' + n)
nul(pi_.subs(r, R) - pe.subs(r, R), 'MF3.1 continuité de p')
ok(sp.limit(pe, r, sp.oo) == p0, 'MF3.1 pression à l’infini')
nul(pi_.subs(r, 0) - (p0 - mu * W**2 * R**2), 'MF3.1 pression au centre')
nul(pe + mu * ve**2 / 2 - p0, 'MF3.1 Bernoulli à l’extérieur')
nul(pi_ + mu * vi**2 / 2 - (p0 - mu * W**2 * (R**2 - r**2)), 'MF3.1 constante de ligne à l’intérieur')
# application numérique
R_n, vm, mu_n = 30e3, 180 / 3.6, 1.2
proche(vm / R_n, 1.7e-3, 'MF3.1 Omega', 2e-2)
proche(mu_n * vm**2, 3.0e3, 'MF3.1 dépression au centre')
proche(mu_n * vm**2 / 2, 1.5e3, 'MF3.1 dépression au bord')

# ═══ MF3.2 : tourbillon de Rankine ══════════════════════════════════════
w0, h, b = sp.symbols('omega_0 h b', positive=True)
P0 = sp.symbols('P_0', positive=True)
Pi = P0 - mu * g * (z + h) + mu * w0**2 * r**2 / 2
Pe = P0 - mu * g * z - mu * w0**2 * a**4 / (2 * r**2)
for P, v, n in ((Pi, w0 * r, 'int'), (Pe, w0 * a**2 / r, 'ext')):
    nul(sp.diff(P, r) - mu * v**2 / r, 'MF3.2 Euler radial ' + n)
    nul(sp.diff(P, z) + mu * g, 'MF3.2 Euler vertical ' + n)
sol = sp.solve((Pi - Pe).subs(r, a), h)
ok(len(sol) == 1, 'MF3.2 h unique')
nul(sol[0] - w0**2 * a**2 / g, 'MF3.2 h')
hh = w0**2 * a**2 / g
zi = -hh + w0**2 * r**2 / (2 * g)
ze = -w0**2 * a**4 / (2 * g * r**2)
nul(Pi.subs(h, hh).subs(z, zi) - P0, 'MF3.2 surface libre intérieure')
nul(Pe.subs(z, ze) - P0, 'MF3.2 surface libre extérieure')
nul(zi - hh * (r**2 / (2 * a**2) - 1), 'MF3.2 forme réduite intérieure')
nul(ze + hh * a**2 / (2 * r**2), 'MF3.2 forme réduite extérieure')
nul(zi.subs(r, a) + hh / 2, 'MF3.2 z(a) = -h/2')
nul(sp.diff(zi - ze, r).subs(r, a), 'MF3.2 pentes égales en r = a')
# à la surface libre et au-dessous, pas de dépression : P - P0 = mu g (z_surface - z)
nul(Pi.subs(h, hh) - P0 - mu * g * (zi - z), 'MF3.2 P - P0 = poids de la colonne (int)')
nul(Pe - P0 - mu * g * (ze - z), 'MF3.2 P - P0 = poids de la colonne (ext)')
# fluide sans surface libre : pression sur l'axe, loin de la paroi
Paxe = (Pi - Pe.subs(r, sp.oo)).subs(r, 0)
nul((P0 - mu * w0**2 * a**2) - (Pe.subs(r, a).subs(z, 0) - mu * w0**2 * a**2 / 2), 'MF3.2 pression sur l’axe')
proche(math.sqrt((2.0e5 - 2.3e3) / 1.0e3), 14.0, 'MF3.2 vitesse de cavitation')
# toit
F = sp.integrate(mu * w0**2 * (a**2 - r**2 / 2) * 2 * sp.pi * r, (r, 0, b))
nul(F - sp.pi * mu * w0**2 * b**2 * (a**2 - b**2 / 4), 'MF3.2 force sur le toit')
a_n, b_n, vm = 30.0, 10.0, 100 / 3.6
w_n = vm / a_n
F_n = math.pi * 1.2 * w_n**2 * b_n**2 * (a_n**2 - b_n**2 / 4)
proche(w_n, 0.93, 'MF3.2 omega_0', 1e-2)
proche(F_n, 2.8e5, 'MF3.2 F', 2e-2)
proche(F_n / (math.pi * b_n**2), 9.0e2, 'MF3.2 dépression moyenne', 2e-2)
proche(math.pi / 4 * 1.0 * w_n**2 * b_n**4, 6.7e3, 'MF3.2 valeur de la source (écart à l’axe, mu = 1)', 1e-2)

# ═══ MF3.3 : vidange ════════════════════════════════════════════════════
S, s, h0, L, tau, vinf = sp.symbols('S s h_0 L tau v_inf', positive=True)
tv = S / s * sp.sqrt(2 * h0 / g)
ht = h0 * (1 - t / tv)**2
x = sp.symbols('x', positive=True)          # x = 1 - t/tv > 0
nul(sp.diff(ht, t).subs(t, (1 - x) * tv) + s / S * sp.sqrt(2 * g * h0 * x**2), 'MF3.3 dh/dt')
nul(-S / s * sp.diff(ht, t) - (sp.sqrt(2 * g * h0) - s / S * g * t), 'MF3.3 v(t)')
nul(ht.subs(t, tv), 'MF3.3 h(tv) = 0')
# tuyau
V = sp.sqrt(2 * g * h0)
v = V * sp.tanh(t / (2 * L / V))
nul((L * sp.diff(v, t) + v**2 / 2 - g * h0).rewrite(sp.exp), 'MF3.3 v = vinf tanh')
proche(math.tanh(2), 0.96, 'MF3.3 tanh 2', 5e-3)
vinf_n = math.sqrt(2 * 6e5 / 1e3)
proche(vinf_n, 35, 'MF3.3 vinf robinet', 2e-2)
proche(2 * 10 / vinf_n, 0.58, 'MF3.3 tau robinet', 1e-2)
# équation en h
hf = sp.Function('h')(t)
vf = -S / s * hf.diff(t)
eq = L * vf.diff(t) + vf**2 / 2 - g * hf
nul(-s / (S * L) * eq - (hf.diff(t, 2) - S / (2 * s * L) * hf.diff(t)**2 + s * g / (S * L) * hf), 'MF3.3 équation en h')


def simuler(tfin, dt=1e-4, g_=9.81, L_=0.2, h0_=0.2, k=1 / 400):
    """RK4 sur (h, v) : h' = -k v, v' = (g h - v²/2)/L."""
    f = lambda h_, v_: (-k * v_, (g_ * h_ - v_**2 / 2) / L_)
    T, H, U = [0.0], [h0_], [0.0]
    h_, v_, tt = h0_, 0.0, 0.0
    while tt < tfin - 1e-12 and h_ > 0:
        k1 = f(h_, v_)
        k2 = f(h_ + dt / 2 * k1[0], v_ + dt / 2 * k1[1])
        k3 = f(h_ + dt / 2 * k2[0], v_ + dt / 2 * k2[1])
        k4 = f(h_ + dt * k3[0], v_ + dt * k3[1])
        h_ += dt / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0])
        v_ += dt / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1])
        tt += dt
        T.append(tt), H.append(h_), U.append(v_)
    return T, H, U


T, H, U = simuler(100)
vmax = max(U)
tmax = T[U.index(vmax)]
h1 = H[int(round(1 / 1e-4))]
h70 = H[int(round(70 / 1e-4))]
v70 = U[int(round(70 / 1e-4))]
print('vmax %.3f à t = %.2f s ; h(1 s) = %.2f cm ; h(70 s) = %.2f cm ; v(70 s) = %.3f ; vidange à %.1f s'
      % (vmax, tmax, h1 * 100, h70 * 100, v70, T[-1]))
vinf_n = math.sqrt(2 * 9.81 * 0.2)
proche(vinf_n, 2.0, 'MF3.3 vinf maquette', 1e-2)
proche(2 * 0.2 / vinf_n, 0.20, 'MF3.3 tau maquette', 1.5e-2)
proche(400 * math.sqrt(2 * 0.2 / 9.81), 81, 'MF3.3 tv', 5e-3)
proche(vmax, 1.97, 'MF3.3 vitesse maximale', 1e-2)
ok(0.5 < tmax < 1.0, 'MF3.3 date du maximum')
proche(h1, 0.1958, 'MF3.3 h(1 s)', 2e-3)
proche(h70, 0.0032, 'MF3.3 h(70 s)', 2e-2)
proche(T[-1], 77.0, 'MF3.3 durée de vidange numérique', 3e-3)
# estimation : h + L s/S suit la loi quasi permanente
d_ = 0.2 / 400
proche(400 * math.sqrt(2 * 0.2 / 9.81) * (math.sqrt(1 + d_ / 0.2) - math.sqrt(d_ / 0.2)), T[-1], 'MF3.3 estimation', 5e-3)
proche(v70, vinf_n - 9.81 / 400 * 70, 'MF3.3 loi linéaire à 70 s', 3e-2)
proche((0.2 - h1) / 0.2, 0.021, 'MF3.3 baisse relative à 1 s', 2e-2)
proche(0.2 / 400, 5e-4, 'MF3.3 L s/S')

# ═══ MF3.4 : effet Magnus ═══════════════════════════════════════════════
U_, ga, x_, z_ = sp.symbols('U gamma x z', real=True)
r2 = x_**2 + z_**2
psi = U_ * z_ * (1 - R**2 / r2) + ga * R * U_ * sp.log(sp.sqrt(r2) / R)
nul(sp.diff(psi, x_, 2) + sp.diff(psi, z_, 2), 'MF3.4 laplacien de psi')
vx, vz = sp.diff(psi, z_), -sp.diff(psi, x_)
nul(psi.subs(x_, sp.sqrt(R**2 - z_**2)).diff(z_), 'MF3.4 le cylindre est une ligne de courant')
nul(psi - psi.subs(x_, -x_), 'MF3.4 symétrie x -> -x')
nA = vx.subs({x_: 0, z_: sp.Rational(3, 2) * R, ga: sp.Rational(4, 5)}) / U_
nB = vx.subs({x_: 0, z_: -sp.Rational(3, 2) * R, ga: sp.Rational(4, 5)}) / U_
proche(float(sp.simplify(nA)), 2.0, 'MF3.4 v_A / U', 2e-2)
proche(float(sp.simplify(nB)), 1.0, 'MF3.4 v_B / U', 1e-1)
print('v_A/U = %.2f ; v_B/U = %.2f' % (float(sp.simplify(nA)), float(sp.simplify(nB))))
# produit vectoriel
uy = sp.Matrix([0, 1, 0]); ux = sp.Matrix([1, 0, 0]); uz = sp.Matrix([0, 0, 1])
ok(uy.cross(-ux) == uz, 'MF3.4 Omega ∧ v suivant +uz')
vxs, vys, Om = sp.symbols('v_x v_y Omega_', real=True)
ok((Om * uz).cross(sp.Matrix([vxs, vys, 0])) == sp.Matrix([-Om * vys, Om * vxs, 0]), 'MF3.4 Omega uz ∧ v')
# mouvement du ballon
k_, v0, sp_ = sp.symbols('k v_0 Sp', positive=True)
vt = v0 / (1 + k_ * v0 * t)
phi = k_ * sp_ * v0 * t               # k R Omega t, avec R Omega = Sp v0
wx, wy = vt * sp.cos(phi), vt * sp.sin(phi)
nul(sp.diff(wx, t) + k_ * (vt * wx + sp_ * v0 * wy), 'MF3.4 équation en x')
nul(sp.diff(wy, t) + k_ * (vt * wy - sp_ * v0 * wx), 'MF3.4 équation en y')
sa = sp.log(1 + k_ * v0 * t) / k_
nul(sp.diff(sa, t) - vt, 'MF3.4 abscisse curviligne')
nul(sp_ * (sp.exp(k_ * sa) - 1) - phi, 'MF3.4 phi(s)')
nul(vt / sp.diff(phi, t) - vt / (k_ * sp_ * v0), 'MF3.4 rayon de courbure')
R_n, mub, mu_n, Cx, v0n = 0.11, 77.0, 1.2, 0.4, 30.0
k_n = 3 * Cx * mu_n / (8 * mub * R_n)
proche(1 / k_n, 47, 'MF3.4 1/k')
proche(0.1 * v0n / R_n, 27, 'MF3.4 Omega', 2e-2)
proche(1 / (k_n * 0.1), 4.7e2, 'MF3.4 rayon initial', 1e-2)
proche(0.43 / (4 / 3 * math.pi * R_n**3), 77, 'MF3.4 masse volumique du ballon', 1e-2)

print('\n%d contrôles, %d échec(s)' % (total, echecs))

# ── ajouts après la lecture des énoncés ─────────────────────────────────
import math as _m
_v, _a, _b = 100 / 3.6, 30.0, 10.0
_F1 = _m.pi * 1.2 * _v**2 * _b**2 * (1 - _b**2 / (4 * _a**2))
_F2 = _m.pi * 1.2 * (_v / _a)**2 * _b**2 * (_a**2 - _b**2 / 4)
assert abs(_F1 - _F2) < 1e-6 * _F1 and abs(_F1 - 2.83e5) < 2e3, _F1
_h, _d = 1.0, 1e-6
_int = lambda s: _h * (s * s / 2 - 1)
_ext = lambda s: -_h / (2 * s * s)
assert abs((_int(1) - _int(1 - _d)) / _d - (_ext(1 + _d) - _ext(1)) / _d) < 1e-4      # même pente en r = a
_v0 = _m.sqrt(2 * 9.81 * .20)
assert abs(_v0 / (9.81 / 400) - 81) < 1                                             # droite de (b) prolongée
print('contrôles ajoutés : 3, sans échec')

# ── ajouts après vérification adverse ───────────────────────────────────
_k = 3 * .4 * 1.2 / (8 * 77 * .11)
assert abs(.1 * ((_m.exp(_k * 25) - 1) / _k - 25) - .8) < .02                      # écart après 25 m
assert abs(8 * 77 * .11 / (3 * .4 * 1.2 * .1) - 471) < 1                            # rayon initial
_tv = 400 * _m.sqrt(2 * .20 / 9.81)
assert abs(_tv - 81) < .5 and abs(_tv * (1 - _m.sqrt(.20 / 400 / .20)) - 77) < .5   # vidange complète
assert abs(_m.tanh(.5 / (2 * .20 / _m.sqrt(2 * 9.81 * .20))) - .99) < .005          # 99 % à 0,5 s
assert abs(_F1 / (_m.pi * _b**2) - 900) < 5 and abs(_F1 / 9.81 / 1000 - 29) < .5    # dépression moyenne, tonnes
print('contrôles ajoutés : 6, sans échec')
