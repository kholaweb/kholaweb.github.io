"""Contrôle par calcul des résultats et des valeurs des exercices OM1.1 à OM1.4."""
import math
import sympy as sp

nb = [0, 0]


def ok(nom, cond):
    nb[0] += 1
    if not cond:
        nb[1] += 1
        print('ÉCHEC', nom)


def pres(a, b, tol=.01):
    return abs(a - b) <= tol * max(abs(b), 1e-30)


x, t, c, w, L, b, k = sp.symbols('x t c omega L b k', positive=True)

# ── OM1.1 : corde de Melde ──────────────────────────────────────────────
y = b * sp.sin(w * x / c) / sp.sin(w * L / c) * sp.cos(w * t)
ok('d’Alembert 1.1', sp.simplify(sp.diff(y, x, 2) - sp.diff(y, t, 2) / c**2) == 0)
ok('y(0)', y.subs(x, 0) == 0)
ok('y(L)', sp.simplify(y.subs(x, L) - b * sp.cos(w * t)) == 0)
for n in range(1, 4):
    wn = n * sp.pi * c / L
    ok('résonance', sp.sin(wn * L / c) == 0)
Lc, mu, g, m, f = 1.20, 1.0e-3, 9.81, .100, 50.0
T = m * g
cel = math.sqrt(T / mu)
ok('T', pres(T, .981))
ok('c', pres(cel, 31.3, .003))
ok('f1', pres(cel / (2 * Lc), 13.1, .005))
c3 = 2 * Lc * f / 3
m3 = mu * c3**2 / g
ok('c pour 3 fuseaux', pres(c3, 40))
ok('masse pour 3 fuseaux', pres(m3, .163, .003))
bv = 1.0e-3
w_ = 2 * math.pi * f
# amplitude aux ventres avec la masse initiale
amp = bv / abs(math.sin(w_ * Lc / cel))
print('c=%.2f f1=%.2f m3=%.1f g amp=%.2f mm kL/pi=%.3f' % (cel, cel / (2 * Lc), 1e3 * m3, 1e3 * amp, w_ * Lc / cel / math.pi))

# ── OM1.2 : anneau absorbant ────────────────────────────────────────────
T0, fr, M, K, r = sp.symbols('T0 f M K r')
x_ = sp.symbols('x_')
yi = sp.exp(sp.I * w * (t + x_ / c))
yr = r * sp.exp(sp.I * w * (t - x_ / c))
Y = (yi + yr).subs(x_, 0)
force = T0 * sp.diff(yi + yr, x_).subs(x_, 0)
sol = sp.solve(sp.simplify(force - fr * sp.diff(Y, t)), r)[0]
ok('r sans masse', sp.simplify(sol - (T0 - fr * c) / (T0 + fr * c)) == 0)
sol2 = sp.solve(sp.simplify(M * sp.diff(Y, t, 2) - force + fr * sp.diff(Y, t) + K * Y), r)[0]
ref = (sp.I * w * T0 / c - (K - M * w**2 + sp.I * w * fr)) / (sp.I * w * T0 / c + (K - M * w**2 + sp.I * w * fr))
ok('r avec masse', sp.simplify(sol2 - ref) == 0)
ok('r nul', sp.simplify(sol2.subs({fr: T0 / c, w: sp.sqrt(K / M)})) == 0)
# bilan de puissance : part absorbée 1 − r²
for rap in (.2, 1.0, 3.0):
    rv = (1 - rap) / (1 + rap)          # rap = f c / T0
    ok('bilan', pres(1 - rv**2, 4 * rap / (1 + rap)**2))

# ── OM1.3 : corde conductrice ───────────────────────────────────────────
i0, B0, mu_ = sp.symbols('i0 B0 mu', positive=True)
z0 = i0 * B0 / (mu_ * ((sp.pi * c / L)**2 - w**2))
z = z0 * sp.sin(sp.pi * x / L) * sp.cos(w * t)
ok('équation forcée', sp.simplify(sp.diff(z, t, 2) - c**2 * sp.diff(z, x, 2)
                                  - i0 * B0 / mu_ * sp.cos(w * t) * sp.sin(sp.pi * x / L)) == 0)

# ── OM1.4 : instruments à cordes ────────────────────────────────────────
Lg, mg, Tg = .63, 1.9e-3, 103.0
v = math.sqrt(Tg * Lg / mg)
ok('v', pres(v, 184.8, .001))
ok('f1', pres(v / (2 * Lg), 146.7, .001))
ok('ré3 tempéré', pres(440 * 2**(-19 / 12), v / (2 * Lg), .003))
print('v=%.1f f1=%.2f' % (v, v / (2 * Lg)))
for n in (1, 2, 3):
    yn = sp.sin(n * sp.pi * x / L) * sp.cos(n * sp.pi * c * t / L)
    ok('mode', sp.simplify(sp.diff(yn, x, 2) - sp.diff(yn, t, 2) / c**2) == 0 and yn.subs(x, L) == 0)
    zeros = [p for p in range(1, 10 * n) if 0 < p / n < 1]
    ok('nœuds intérieurs', len(zeros) == n - 1)


def consonant(n):
    q = sp.Rational(n)
    while q >= 2:
        q /= 2
    return q in (1, sp.Rational(5, 4), sp.Rational(3, 2))


ok('harmoniques', [consonant(n) for n in range(1, 9)] == [True] * 6 + [False, True])

print('%d contrôles, %d échec(s)' % tuple(nb))

# ── ajouts après vérification adverse ───────────────────────────────────
import math as _m
_M, _K, _Z, _w = .05, 20.0, .4, 7.0                        # anneau massique et ressort
_r = (_M * _w**2 - _K) / (_K - _M * _w**2 + 2j * _w * _Z)
assert abs((_K - _M * _w**2 + 1j * _w * _Z) * (1 + _r) - 1j * _w * _Z * (1 - _r)) < 1e-9
assert abs(4 * 1.0e-3 * 1.20**2 * 50**2 / (9 * 9.81) - .163) < .001                      # masse, trois fuseaux
assert abs(.5 * _m.sqrt(103 / (1.9e-3 * .63)) - 146.7) < .1                              # fondamental
print('contrôles ajoutés : 3, sans échec')
