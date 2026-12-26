"""Contrôle des résultats des exercices EM9."""
import sympy as sp

n = e = 0


def ok(cond, quoi):
    global n, e
    n += 1
    if not cond:
        e += 1
        print('ÉCHEC :', quoi)


def nul(x):
    return sp.simplify(x) == 0


r, t, R, a, b, L, h, e0, mu0, g, tau, Q0, c, w = sp.symbols('r t R a b L h epsilon0 mu0 gamma tau Q0 c omega', positive=True)

# ── EM9.2 ──
Q = Q0 * sp.exp(-t * g / e0)
E = Q / (4 * sp.pi * e0 * r**2)
ok(nul(g * E + e0 * sp.diff(E, t)), 'Maxwell-Ampère sphère')
ok(nul(sp.diff(r**2 * E, r)), 'neutralité')
Qt = sp.Function('Q')(t)
Ez = Qt / (sp.pi * e0 * a**2)
B = mu0 * r * sp.diff(Qt, t) / (2 * sp.pi * a**2)
ok(nul(2 * sp.pi * r * B - mu0 * e0 * sp.pi * r**2 * sp.diff(Ez, t)), 'Ampère condensateur')
Ezr = sp.Function('E0')(t) - mu0 * w**2 * r**2 * Q0 * sp.cos(w * t) / (4 * sp.pi * a**2)
ok(nul(sp.diff(Ezr, r) - sp.diff(B.subs(Qt, Q0 * sp.cos(w * t)).doit(), t)), 'correction par Faraday')
rel = (mu0 * w**2 * r**2 / (4 * sp.pi * a**2)) / (1 / (sp.pi * e0 * a**2))
ok(nul(rel.subs(mu0, 1 / (e0 * c**2)) - w**2 * r**2 / (4 * c**2)), 'correction relative')

# ── EM9.3 ──
I = sp.symbols('I', positive=True)
V = I / (4 * sp.pi * g * r)
ok(nul(-sp.diff(V, r) - I / (4 * sp.pi * g * r**2)), 'potentiel')
ok(nul(sp.integrate(1 / (4 * sp.pi * g * r**2), (r, a, sp.oo)) - 1 / (4 * sp.pi * g * a)), 'résistance')
ok(nul(sp.integrate(1 / (4 * sp.pi * g * r**2), (r, a, 2 * a)) - 1 / (8 * sp.pi * g * a)), 'moitié entre a et 2a')

# ── EM9.4 ──
R1, R2 = sp.symbols('R1 R2', positive=True)
Ui = sp.integrate(e0 / 2 * (Q0 / (4 * sp.pi * e0 * r**2))**2 * 4 * sp.pi * r**2, (r, R1, sp.oo))
Uf = Ui.subs(R1, R2)
ok(nul(Ui - Q0**2 / (8 * sp.pi * e0 * R1)), 'énergie initiale')
P = sp.integrate(g * E**2 * 4 * sp.pi * r**2, (r, R1, R2))
ok(nul(P - g * Q**2 / (4 * sp.pi * e0**2) * (1 / R1 - 1 / R2)), 'puissance Joule')
ok(nul(sp.integrate(P, (t, 0, sp.oo)) - (Ui - Uf)), 'bilan d’énergie')
ok(nul(e0 * sp.diff(Q, t) + g * Q), 'équation de Q')

# ── EM9.5 ──
Rc = sp.integrate(1 / (2 * sp.pi * g * L * r), (r, a, b))
ok(nul(sp.expand_log(Rc - sp.log(b / a) / (2 * sp.pi * g * L), force=True)), 'résistance du tube')
ok(sp.limit(sp.log(1 + h / a) / (h / a), h, 0) == 1, 'tube mince')

# ── EM9.6 ──
m, q, E0, I0 = sp.symbols('m q E0 I', positive=True)           # q : charge élémentaire
I6 = 8 * sp.pi * e0 * h / (9 * R) * sp.sqrt(2 * q / m) * E0**sp.Rational(3, 2)
V = E0 * (r / R)**sp.Rational(2, 3)
gauche = sp.diff(r * sp.diff(V, r), r)
droite = I6 / (2 * sp.pi * e0 * h) * sp.sqrt(m / (2 * q * V))
ok(nul(sp.powsimp(gauche - droite, force=True)), 'équation du potentiel')
V0 = E0 * R**sp.Rational(-2, 3)
ok(nul(sp.powsimp(V0**sp.Rational(3, 2) - 9 * I6 / (8 * sp.pi * e0 * h) * sp.sqrt(m / (2 * q)), force=True)), 'V0')
ok(sp.limit(r * sp.diff(V, r), r, 0) == 0, 'fil non chargé')

# ── EM9.8 ──
q0, v0 = sp.symbols('q0 v0', positive=True)
qq = q0 * (sp.exp(-(t - r / v0) / tau) - 1)
E = qq / (4 * sp.pi * e0 * r**2)
rho = q0 * sp.exp(-(t - r / v0) / tau) / (4 * sp.pi * r**2 * v0 * tau)
j = rho * v0
ok(nul(sp.diff(r**2 * E, r) / r**2 - rho / e0), 'Maxwell-Gauss')
ok(nul(sp.diff(rho, t) + sp.diff(r**2 * j, r) / r**2), 'conservation de la charge')
ok(nul(j + e0 * sp.diff(E, t)), 'Maxwell-Ampère')

# ── EM9.10 ──
al, z = sp.symbols('alpha z', positive=True)
f = E0 * sp.cosh(al * z / c)
gz = E0 / c * sp.sinh(al * z / c)
ok(nul(sp.diff(f, z) - al * gz), 'Faraday')
ok(nul(sp.diff(gz, z) - al / c**2 * f), 'Ampère')
ok(f.subs(z, 0) == E0 and nul(f - f.subs(z, -z)), 'parité')
ok(nul((f * sp.exp(-al * t) - E0 / 2 * (sp.exp(-al * (t - z / c)) + sp.exp(-al * (t + z / c)))).rewrite(sp.exp)), 'deux ondes')

# ── EM9.11 ──
V0, Rr, C, ee = sp.symbols('V0 R C e', positive=True)
Cc = e0 * sp.pi * a**2 / ee
Vt = V0 * (1 - sp.exp(-t / (Rr * C)))
ok(nul(Rr * C * sp.diff(Vt, t) + Vt - V0) and Vt.subs(t, 0) == 0, 'circuit RC')
Et = Vt / ee
Bt = r / (2 * c**2) * sp.diff(Et, t)
P = Et * Bt.subs(r, a) / (1 / (e0 * c**2)) * 2 * sp.pi * a * ee
ok(nul(P - sp.diff(Cc * Vt**2 / 2, t)), 'flux de Poynting')
ok(
   nul(sp.limit(Cc * Vt**2 / 2, t, sp.oo) - Cc * V0**2 / 2), 'énergie emmagasinée')
dE = sp.symbols('dE', positive=True)
mu = 1 / (e0 * c**2)
Um = sp.integrate((mu * e0 * r * dE / 2)**2 / (2 * mu) * 2 * sp.pi * r * ee, (r, 0, a))
ok(nul(Um - mu * e0**2 * sp.pi * ee * a**4 * dE**2 / 16), 'énergie magnétique')
ok(
   nul(Um.subs(dE, V0 / (ee * Rr * C)) / (e0 * sp.pi * a**2 / ee * V0**2 / 2) - a**2 / (8 * c**2 * Rr**2 * C**2)), 'rapport des énergies')

print('%d contrôles, %d échec(s)' % (n, e))
