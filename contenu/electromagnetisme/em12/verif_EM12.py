"""Contrôle des résultats des exercices EM12."""
import math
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


mu0 = 4 * math.pi * 1e-7

# ── EM12.2 ──
N, I, L, ee, mur = 1000, 2.0, 0.50, 5.0e-3, 5000
B = mu0 * N * I / (ee + (L - ee) / mur)
ok(round(B, 2) == 0.49, 'champ dans l’entrefer')
ok(round(mu0 * N * I / ee, 2) == 0.50, 'champ approché')
ok(abs((mu0 * N * I / ee - B) / B - 0.02) < 0.003, 'écart de 2 %')
He, Hf = B / mu0, B / mu0 / mur
ok(abs(He - 3.9e5) < 3e3 and round(Hf) == 78, 'excitations')
ok(abs(Hf * (L - ee) + He * ee - N * I) < 1e-9, 'théorème d’Ampère')
ok(abs(ee / L - 0.01) < 1e-12, 'entrefer au centième de la longueur')

# ── EM12.3 ──
a, ep, S, Hg, m0 = sp.symbols('a e S H_e mu0', positive=True)
Ha = -Hg * ep / a
Ba = -m0 * a / ep * Ha
ok(nul(Ha * a + Hg * ep), 'Ampère')
ok(nul(Ba - m0 * Hg), 'continuité du champ')
ok(nul(a * S - m0 * Hg**2 * ep * S / (-Ba * Ha)), 'volume de l’aimant, section commune')
# section propre S_a : conservation du flux B_a S_a = mu0 H_e S
Bs, Hs = sp.symbols('B_a H_a')
ai, Sa = -ep * Hg / Hs, m0 * Hg * S / Bs
ok(nul(ai * Sa - m0 * Hg**2 * ep * S / (-Bs * Hs)), 'volume de l’aimant, section S_a')

# ── EM12.4 ──
R, f, C, R0 = 100e3, 50.0, 1e-6, 5.0
L, S, n1 = 0.50, 20e-4, 250
ok(abs(10 / (2 * math.pi * f * R) * 1e6 - 0.32) < 0.005, 'capacité minimale')
ok(abs(n1 / (L * R0) - 100) < 1e-9, 'H = 100 v_x')
kB = R * C / (n1 * S)
ok(abs(kB - 0.20) < 1e-12, 'B = 0,20 v_y')
Br, Hc = kB * 1.3 * 2, 100 * 0.5 * 1
ok(abs(Br - 0.52) < 1e-12 and Hc == 50, 'rémanent et coercitif')
ok(abs(Br / mu0 - 4.1e5) < 5e3, 'aimantation rémanente')
carreau = (100 * 1) * (kB * 2)
ok(abs(carreau - 40) < 1e-9, 'énergie d’un carreau')
P = f * 6 * carreau * S * L
ok(abs(P - 12) < 1e-9, 'puissance')


def branche(x, s):
    """Cycle tracé sur la figure, en carreaux (mêmes fonctions que figures_EM12.py)."""
    return 3 * math.tanh(x / 1.25) + s * 1.3 * (math.exp(-(x / 1.3)**2) - math.exp(-(4 / 1.3)**2))


h = 8 / 4000
aire = sum((branche(-4 + (k + .5) * h, 1) - branche(-4 + (k + .5) * h, -1)) * h for k in range(4000))
ok(abs(aire - 6) < 0.05, 'aire du cycle tracé')
ok(abs(branche(0, 1) - 1.3) < 0.01, 'rémanent lu sur la figure')
ok(abs(branche(-0.5, 1)) < 0.05, 'coercitif lu sur la figure')

# ── EM12.6 ──
r, a, b, N, mu, Is, i, Rr, t, w = sp.symbols('r a b N mu I i R t omega', positive=True)
K = sp.integrate(mu * a / (2 * sp.pi * r), (r, b, a + b))
ok(nul(sp.expand_log(K - mu * a / (2 * sp.pi) * sp.log(1 + a / b), force=True)) or
   abs(float((K - mu * a / (2 * sp.pi) * sp.log(1 + a / b)).subs({mu: 2, a: 3, b: 5}))) < 1e-12, 'flux par spire')
tau = sp.symbols('tau', positive=True)
u = sp.symbols('u')
T = Rr / N * sp.I * w * tau / (1 + sp.I * w * tau)
ok(nul((1 + sp.I * w * tau) * T - Rr * tau / N * sp.I * w), 'équation différentielle')
ok(sp.limit(sp.Abs(T), w, sp.oo) == Rr / N, 'limite haute fréquence')
# équation de maille : R i = -d(phi_i + phi_I)/dt avec phi_I = -N K I, phi_i = N² K i
Kk = sp.symbols('K', positive=True)
it, It = sp.Function('i')(t), sp.Function('J')(t)
maille = Rr * it + sp.diff(Kk * N**2 * it - Kk * N * It, t)
ode = Kk * N**2 / Rr * sp.diff(Rr * it, t) + Rr * it - Rr * (Kk * N**2 / Rr) / N * sp.diff(It, t)
ok(nul(maille - ode), 'maille')

print('%d contrôles, %d échec(s)' % (n, e))
