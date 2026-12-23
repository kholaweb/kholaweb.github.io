"""Recalcul indépendant des résultats écrits dans les pages E1.5 à E1.9.

    py contenu/electricite/e1/verif_E1.py

Les réseaux sont résolus par la méthode des potentiels aux nœuds, sans reprendre les
mailles des corrigés. Aucun contrôle ne doit échouer.
"""
import sys
from sympy import symbols, Eq, solve, simplify, Rational, exp, diff, series, sqrt, limit, oo, N

sys.stdout.reconfigure(encoding='utf-8')
echecs = 0


def controle(nom, ecart):
    global echecs
    ok = simplify(ecart) == 0
    echecs += not ok
    print(('  ok    ' if ok else '  ÉCHEC ') + nom)


def vrai(nom, condition):
    global echecs
    echecs += not bool(condition)
    print(('  ok    ' if condition else '  ÉCHEC ') + nom)


# ------------------------------------------------------------ E1.5
print('E1.5')
E1, E2, r1, r2, R1, R2, R = symbols('E1 E2 r1 r2 R1 R2 R', positive=True)
Va, Vb = symbols('Va Vb')
s = solve([Eq((E1 - Va) / r1, Va / R1 + (Va - Vb) / R),
           Eq((E2 - Vb) / r2, Vb / R2 + (Vb - Va) / R)], [Va, Vb], dict=True)[0]
I = simplify((s[Va] - s[Vb]) / R)
forme_sym = (E1 * R1 / (r1 + R1) - E2 * R2 / (r2 + R2)) / (R + r1 * R1 / (r1 + R1) + r2 * R2 / (r2 + R2))
forme_dev = ((E1 * R1 * (r2 + R2) - E2 * R2 * (r1 + R1)) /
             (R * (r1 + R1) * (r2 + R2) + r1 * R1 * (r2 + R2) + r2 * R2 * (r1 + R1)))
controle('I, forme en deux quotients', I - forme_sym)
controle('I, forme développée', I - forme_dev)
I1, I2 = (E1 + R1 * I) / (r1 + R1), (E2 - R2 * I) / (r2 + R2)
controle('(1) I1', I1 - (E1 - s[Va]) / r1)
controle('(2) I2', I2 - (E2 - s[Vb]) / r2)
controle('I1 - I = (E1 - r1 I)/(r1+R1)', (I1 - I) - (E1 - r1 * I) / (r1 + R1))
controle('I2 + I = (E2 + r2 I)/(r2+R2)', (I2 + I) - (E2 + r2 * I) / (r2 + R2))
controle('antisymétrie 1 <-> 2', I + I.xreplace({E1: E2, E2: E1, r1: r2, r2: r1, R1: R2, R2: R1}))

# ------------------------------------------------------------ E1.6
print('E1.6')
E, r = symbols('E r', positive=True)


def reseau(bc):
    """bc : 'r' (branche BC = r), 'ouverte'. Potentiels, VB = 0."""
    va, vm, vn, vc = symbols('va vm vn vc')
    iab = (E - va) / r          # courant de B vers A à travers la source et r : V_A = V_B + E - r I
    eqs = [Eq(iab, (va - vm) / r + (va - vn) / r)]
    gbc = 1 / r if bc == 'r' else 0
    eqs.append(Eq((va - vm) / r, vm / r + (vm - vc) / r))
    eqs.append(Eq((va - vn) / r, vn / r + (vn - vc) / r))
    eqs.append(Eq((vm - vc) / r + (vn - vc) / r, vc * gbc))
    sol = solve(eqs, [va, vm, vn, vc], dict=True)[0]
    return (simplify(iab.subs(sol)), simplify(sol[vc] * gbc), sol)


I, i, sol = reseau('r')
controle('I = 8E/15r', I - 8 * E / (15 * r))
controle('i = 2E/15r', i - 2 * E / (15 * r))
controle('I = 4i', I - 4 * i)
io, _, solo = reseau('ouverte')
controle('diode bloquée : I = E/2r', io - E / (2 * r))
va, vm, vn, vc = symbols('va vm vn vc')
vrai('diode bloquée : V_C - V_B = E/4 > 0', simplify(solo[vc] - E / 4) == 0)
# variante « diode en parallèle sur r » (signalée à l'auteur) : B et C au même potentiel
va, vm = symbols('va vm')
sp = solve([Eq((E - va) / r, 2 * (va - vm) / r), Eq((va - vm) / r, vm / r + vm / r)], [va, vm], dict=True)[0]
controle('variante parallèle, diode passante : I = 4E/7r', (E - sp[va]) / r - 4 * E / (7 * r))

# ------------------------------------------------------------ E1.7
print('E1.7')
T, To, a, Ro, eps = symbols('T To a Ro eps', positive=True)
RT = Ro * exp(a * (1 / T - 1 / To))
k = simplify(diff(RT, T) / RT)
controle('k(T) = -a/T^2', k + a / T**2)
val = {a: 4000, To: 300, Ro: 1000}
vrai('k(To) = -4,44e-2', abs(N(k.subs(T, To).subs(val)) + 0.04444) < 1e-5)
vrai('ΔT = 2,3e-2 K', abs(N(Rational(1, 1000) * To**2 / a).subs(val) - 0.0225) < 1e-6)
affine = series(RT, T, To, 2).removeO()
A, B = Ro * (1 + a / To), -a * Ro / To**2
controle('développement limité = A + B T', affine - (A + B * T))
vrai('A = 14,33 kΩ', abs(N(A.subs(val)) - 14333.3) < 0.5)
vrai('B = -44,4 Ω/K', abs(N(B.subs(val)) + 44.444) < 0.01)
ecart = lambda dT: float(abs((A + B * (To + dT)) - RT.subs(T, To + dT)).subs(val) / RT.subs(T, To + dT).subs(val))
print('        écart relatif de la forme affine à +2 K : %.2f %% ; à +5 K : %.2f %%' % (100 * ecart(2), 100 * ecart(5)))
vrai('écart à 5 K voisin de 3 %', 0.025 < ecart(5) < 0.035)

# ------------------------------------------------------------ E1.8
print('E1.8')
E, Ep, R, r, x = symbols('E Ep R r x', positive=True)
v = symbols('v')                      # potentiel du curseur, borne gauche à 0, borne droite à -E
cur = solve(Eq((-E - v) / (R - x) + (-v) / x, (v - (-Ep)) / r), v)[0]   # voltamètre passant : de curseur vers la gauche
# en convention du corrigé : tension aux bornes de x = x(I - i) = E' + r i
I_, i_ = symbols('I_ i_')
s = solve([Eq(E - x * (I_ - i_) - (R - x) * I_, 0), Eq(x * (I_ - i_) - Ep - r * i_, 0)], [I_, i_], dict=True)[0]
ires = (x * E - R * Ep) / (R * (x + r) - x**2)
controle('(3) i', s[i_] - ires)
controle('(1) I', s[I_] - (E + x * s[i_]) / R)
num = {E: 10, Ep: 4, R: 10, r: 2}
controle('application : i = (10x-40)/(20+10x-x^2)', ires.subs(num) - (10 * x - 40) / (20 + 10 * x - x**2))
vrai('i(4) = 0', ires.subs(num).subs(x, 4) == 0)
vrai('i(10) = 3 A', ires.subs(num).subs(x, 10) == 3)
vrai('tension à vide aux bornes de x inférieure à E\' pour x < 4', all(10 * t / 10 < 4 for t in (0, 1, 2, 3.9)))
vrai('i croissante sur [4, 10]', all(diff(ires.subs(num), x).subs(x, 4 + 0.1 * k) > 0 for k in range(61)))

# ------------------------------------------------------------ E1.9
print('E1.9')
e, ep, r, rp = symbols('e ep r rp', positive=True)
PJ = rp * e**2 / (r + rp)**2
controle('dPJ/dr\'', diff(PJ, rp) - (r - rp) * e**2 / (r + rp)**3)
controle('PJ max = e^2/4r', PJ.subs(rp, r) - e**2 / (4 * r))
eta = rp / (r + rp)
controle('eta(r) = 1/2', eta.subs(rp, r) - Rational(1, 2))
vrai('eta -> 1 quand r\' grand', limit(eta, rp, oo) == 1)
i = (e - ep) / (r + rp)
P, Pp = e * i, ep * i
controle('rendement P\'/P = e\'/e', Pp / P - ep / e)
controle('dP\'/de\'', diff(Pp, ep) - (e - 2 * ep) / (r + rp))
controle('P\' max = e^2/4(r+r\')', Pp.subs(ep, e / 2) - e**2 / (4 * (r + rp)))

print('\n%d échec(s)' % echecs)
sys.exit(1 if echecs else 0)
