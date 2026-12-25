"""Vérification par le calcul des exercices MF2.1 à MF2.4.
MF2.1 : les constantes notées α et β dans les pages sont A et B ici."""
import math
import sympy as sp

nb = ko = 0


def ctrl(cond, texte):
    global nb, ko
    nb += 1
    if not cond:
        ko += 1
        print('ECHEC', texte)


def nul(e, texte):
    ctrl(sp.simplify(e) == 0, texte)


def proche(a, b, tol=1e-9):
    return abs(a - b) <= tol * max(1.0, abs(b))


# ══ MF2.1 ═══════════════════════════════════════════════════════════════
r, th, R, v0, A, B, C = sp.symbols('r theta R v0 A B C', positive=True)
Phi = A * r * sp.cos(th) + B * sp.cos(th) / r ** 2 + C
lap = (sp.diff(r ** 2 * sp.diff(Phi, r), r) / r ** 2
       + sp.diff(sp.sin(th) * sp.diff(Phi, th), th) / (r ** 2 * sp.sin(th)))
nul(lap, 'la forme proposée vérifie Laplace')
vr, vt = sp.diff(Phi, r), sp.diff(Phi, th) / r
nul(vr - (A * sp.cos(th) - 2 * B * sp.cos(th) / r ** 3), 'v_r')
nul(vt - (-A * sp.sin(th) - B * sp.sin(th) / r ** 3), 'v_theta')
nul(sp.limit(vr, r, sp.oo) - A * sp.cos(th), 'limite v_r')
nul(sp.limit(vt, r, sp.oo) + A * sp.sin(th), 'limite v_theta')
sol = sp.solve((A - v0, (v0 - 2 * B / R ** 3)), (A, B), dict=True)[0]
nul(sol[B] - v0 * R ** 3 / 2, 'B')
vr, vt = vr.subs(sol), vt.subs(sol)
nul(vr - v0 * (1 - R ** 3 / r ** 3) * sp.cos(th), 'v_r final')
nul(vt + v0 * (1 + R ** 3 / (2 * r ** 3)) * sp.sin(th), 'v_theta final')
nul(vr.subs(r, R), 'v_r nulle sur la sphère')
# incompressible et irrotationnel
div = (sp.diff(r ** 2 * vr, r) / r ** 2 + sp.diff(sp.sin(th) * vt, th) / (r * sp.sin(th)))
nul(div, 'div v = 0')
nul((sp.diff(r * vt, r) - sp.diff(vr, th)) / r, 'rot v = 0')
nul((R ** 3 / r ** 3).subs(r, 2 * R) - sp.Rational(1, 8), '1/8 à 2R')
# points d'arrêt et maximum
for t in (0.0, math.pi):
    ctrl(abs(float(vr.subs({r: 2, R: 2, v0: 3, th: t}))) < 1e-12
         and abs(float(vt.subs({r: 2, R: 2, v0: 3, th: t}))) < 1e-12, 'point d’arrêt %g' % t)
fvr = sp.lambdify((r, th, R, v0), vr)
fvt = sp.lambdify((r, th, R, v0), vt)
vmax = 0.0
for i in range(0, 401):
    rr = 1 + 6 * (i / 400) ** 2
    for j in range(0, 721):
        t = math.pi * j / 720
        n = math.hypot(fvr(rr, t, 1, 1), fvt(rr, t, 1, 1))
        vmax = max(vmax, n)
        if rr > 1.0 or 0 < j < 720:
            ctrl(n > 1e-9, 'pas d’autre point d’arrêt')
ctrl(proche(vmax, 1.5, 1e-6), 'vitesse maximale 3/2 v0')
# potentiel, courant et orthogonalité (figure du corrigé)
Phi = v0 * (r + R ** 3 / (2 * r ** 2)) * sp.cos(th)
nul(Phi - (A * r * sp.cos(th) + B * sp.cos(th) / r ** 2).subs(sol), 'potentiel (8)')
psi = v0 / 2 * (r ** 2 - R ** 3 / r) * sp.sin(th) ** 2
nul(sp.diff(psi, th) / (r ** 2 * sp.sin(th)) - vr, 'courant : v_r')
nul(-sp.diff(psi, r) / (r * sp.sin(th)) - vt, 'courant : v_theta')
nul(sp.diff(psi, r) * sp.diff(Phi, r) + sp.diff(psi, th) * sp.diff(Phi, th) / r ** 2,
    'lignes de courant perpendiculaires aux équipotentielles')

# ══ MF2.2 ═══════════════════════════════════════════════════════════════
x, y, k, t, x0, y0 = sp.symbols('x y k t x0 y0')
vx, vy = -k * x, k * y
nul(sp.diff(vx, x) + sp.diff(vy, y), 'div')
nul(sp.diff(vy, x) - sp.diff(vx, y), 'rot')
Phi = k / 2 * (y ** 2 - x ** 2)
nul(sp.diff(Phi, x) - vx, 'Phi_x'); nul(sp.diff(Phi, y) - vy, 'Phi_y')
ctrl(Phi.subs({x: 0, y: 0}) == 0, 'Phi(0,0)')
nul(vx * sp.diff(x * y, x) + vy * sp.diff(x * y, y), 'xy constant le long du courant')
nul(sp.diff(Phi, x) * y + sp.diff(Phi, y) * x, 'familles orthogonales')
X, Y = x0 * sp.exp(-k * t), y0 * sp.exp(k * t)
nul(sp.diff(X, t) - vx.subs(x, X), 'dx/dt'); nul(sp.diff(Y, t) - vy.subs(y, Y), 'dy/dt')
nul(X * Y - x0 * y0, 'trajectoire')
nul(sp.diff(X, t, 2) - k ** 2 * X, 'a_x'); nul(sp.diff(Y, t, 2) - k ** 2 * Y, 'a_y')
nul(vx * sp.diff(vx, x) + vy * sp.diff(vx, y) - k ** 2 * x, 'convectif x')
nul(vx * sp.diff(vy, x) + vy * sp.diff(vy, y) - k ** 2 * y, 'convectif y')
nul(vx.subs(x, 0), 'paroi x = 0'); nul(vy.subs(y, 0), 'paroi y = 0')

# ══ MF2.3 ═══════════════════════════════════════════════════════════════
z, W, u, b = sp.symbols('z Omega v0 b', positive=True)
V = sp.Matrix([-W * y, W * x, u])
q = (x, y, z)
nul(sum(sp.diff(V[i], q[i]) for i in range(3)), 'div')
rot = sp.Matrix([sp.diff(V[2], y) - sp.diff(V[1], z), sp.diff(V[0], z) - sp.diff(V[2], x),
                 sp.diff(V[1], x) - sp.diff(V[0], y)])
ctrl(rot == sp.Matrix([0, 0, 2 * W]), 'rot = 2 Omega u_z')
a = sp.Matrix([sum(V[j] * sp.diff(V[i], q[j]) for j in range(3)) for i in range(3)])
ctrl(sp.simplify(a - sp.Matrix([-W ** 2 * x, -W ** 2 * y, 0])) == sp.zeros(3, 1), 'accélération')
P = sp.Matrix([b * sp.cos(W * t), b * sp.sin(W * t), u * t])
ctrl(sp.simplify(sp.diff(P, t) - V.subs({x: P[0], y: P[1]}, simultaneous=True)) == sp.zeros(3, 1),
     'trajectoire hélicoïdale')
ctrl(P.subs(t, 0) == sp.Matrix([b, 0, 0]), 'position initiale')
nul(P[2].subs(t, 2 * sp.pi / W) - 2 * sp.pi * u / W, 'pas')

# ══ MF2.4 ═══════════════════════════════════════════════════════════════
d, d2, rho, rho2, m, dt = 2.0e-2, 5.0e-2, 7.5, 6.0, 0.510, 1800.0
S, S2 = math.pi * d ** 2 / 4, math.pi * d2 ** 2 / 4
Dm = m / dt
v = Dm / (rho * S)
ctrl(proche(v, 4 * m / (math.pi * rho * d ** 2 * dt)), 'formule de v')
v1 = v * (d / d2) ** 2
v2 = v * (rho / rho2) * (d / d2) ** 2
ctrl(proche(rho * S2 * v1, Dm), 'débit partie large')
ctrl(proche(rho2 * S2 * v2, Dm), 'débit gaz chauffé')


def arrondi(val, texte):
    ctrl('%.1e' % val == texte, '%s : %.3e' % (texte, val))


arrondi(Dm, '2.8e-04')
arrondi(v, '1.2e-01')
arrondi(v1, '1.9e-02')
arrondi(Dm / rho, '3.8e-05')
arrondi(Dm / rho2, '4.7e-05')
arrondi(v2, '2.4e-02')

print('%d contrôles, %d échecs' % (nb, ko))
