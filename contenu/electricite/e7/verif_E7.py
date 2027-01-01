"""Vérification de E7.1 à E7.6, indépendante du corrigé.
    py contenu/electricite/e7/verif_E7.py"""
import cmath, math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'scripts'))
from verif_reseau import vrai, bilan   # noqa: E402

PI, J = math.pi, 1j


def proche(nom, a, b, tol=1e-6):
    vrai(nom, abs(a - b) <= tol * max(1, abs(b)), '%r au lieu de %r' % (a, b))


def puissance(u, i):
    """Puissance moyenne sur une période de u(t)·i(t), u et i en valeurs efficaces complexes."""
    n = 1000
    r = math.sqrt(2)
    return sum((r * u * cmath.exp(2j * PI * k / n)).real * (r * i * cmath.exp(2j * PI * k / n)).real
               for k in range(n)) / n


# E7.1
U, w = 12.0, 2 * PI * 120e3
C1, L1, R2, C2, R = 1e-6, 40e-6, .1, 4e-6, 4.0
Y1 = 1 / (J * L1 * w + 1 / (J * C1 * w))
Y2 = 1 / (R2 + 1 / (J * C2 * w))
Y3 = 1 / R
Y = Y1 + Y2 + Y3
print('E7.1 : Y = %.4f %+.4fj, |Y| = %.3f, I1 %.3f I2 %.2f I3 %.2f I %.2f P %.1f phase %.1f' %
      (Y.real, Y.imag, abs(Y), abs(Y1) * U, abs(Y2) * U, abs(Y3) * U, abs(Y) * U, Y.real * U * U,
       math.degrees(cmath.phase(Y))))
vrai('E7.1 Y', round(Y.real, 2) == 1.08 and round(Y.imag, 2) == 2.73 and round(abs(Y), 2) == 2.94)
vrai('E7.1 I', round(abs(Y1) * U, 2) == .42 and round(abs(Y2) * U) == 35 and round(abs(Y) * U) == 35)
proche('E7.1 P', puissance(U, Y * U), Y.real * U * U)
vrai('E7.1 156 W', round(Y.real * U * U) == 156)
proche('E7.1 bilan', R * abs(Y3 * U) ** 2 + R2 * abs(Y2 * U) ** 2, Y.real * U * U)

# E7.2
U, f, P, cp = 220.0, 50.0, 4400.0, .6
w = 2 * PI * f
I = P / (U * cp)
R = P / I ** 2
L = R * math.tan(math.acos(cp)) / w
IM = U / (R + J * L * w)
proche('E7.2 I', abs(IM), I)
proche('E7.2 P', puissance(U, IM), P)
C = P * (math.tan(math.acos(cp)) - math.tan(math.acos(.9))) / (U * U * w)
It = IM + J * C * w * U
proche('E7.2 cos', math.cos(cmath.phase(It)), .9)
proche('E7.2 ligne', abs(It), P / (U * .9))
vrai('E7.2 en retard', cmath.phase(It) < 0)
print('E7.2 : I %.2f A, R %.3f, L %.2f mH, C %.1f uF, I\' %.2f A, IC %.2f' %
      (I, R, L * 1e3, C * 1e6, abs(It), C * w * U))
vrai('E7.2 valeurs', round(I, 1) == 33.3 and round(R, 2) == 3.96 and round(L * 1e3, 1) == 16.8
     and round(C * 1e6) == 246 and round(abs(It), 1) == 22.2)

# E7.3
P1, P2, c2 = 1000.0, 2000.0, .5
i1 = P1 / U
i2 = P2 / (U * c2) * cmath.exp(-J * math.acos(c2))
i = i1 + i2
proche('E7.3 P', puissance(U, i), P1 + P2)
C = -i.imag / (U * w)
proche('E7.3 compensé', cmath.phase(i + J * C * w * U), 0)
print('E7.3 : I1 %.2f I2 %.2f I %.2f cos %.3f C %.0f uF I\' %.2f' %
      (i1, abs(i2), abs(i), math.cos(cmath.phase(i)), C * 1e6, abs(i + J * C * w * U)))
vrai('E7.3 valeurs', round(i1, 2) == 4.55 and round(abs(i2), 1) == 18.2 and round(abs(i), 1) == 20.8
     and round(math.cos(cmath.phase(i)), 3) == .655 and round(C * 1e6) == 228)

# E7.4
I1, I2, I3 = 40.0, 30.0, 12.0
c = (I1 ** 2 - I2 ** 2 - I3 ** 2) / (2 * I2 * I3)
iz = I2 * cmath.exp(-J * math.acos(c))
proche('E7.4 I1', abs(I3 + iz), I1)
cinst = math.cos(cmath.phase(I3 + iz))
print('E7.4 : cos moteur %.3f, cos installation %.3f' % (c, cinst))
vrai('E7.4 valeurs', round(c, 3) == .772 and round(cinst, 3) == .879)
proche('E7.4 formule', cinst, (I1 ** 2 + I3 ** 2 - I2 ** 2) / (2 * I1 * I3))
R = 220 / I3
proche('E7.4 P', puissance(220, iz), R * (I1 ** 2 - I2 ** 2 - I3 ** 2) / 2)

# E7.5
E, w, L0, R0 = 220.0, 100 * PI, 1.0, 12.0
L1 = R0 / w
P = lambda r: r * abs(E / (r + J * L1 * w)) ** 2
vrai('E7.5 maximum', P(R0) > P(R0 * .99) and P(R0) > P(R0 * 1.01))
proche('E7.5 PM', P(R0), E * E / (2 * R0))
proche('E7.5 P1', P(16), 1936)
C = 1 / (L0 * w * w) + R0 / (w * (16 ** 2 + R0 ** 2))
It = E * (1 / (J * L0 * w) + J * C * w + 1 / (16 + J * L1 * w))
proche('E7.5 phase', cmath.phase(It), 0)
proche('E7.5 puissance source', puissance(E, It), 1936)
print('E7.5 : L1 %.1f mH, PM %.0f W, C %.1f uF, I %.2f A' % (L1 * 1e3, P(R0), C * 1e6, abs(It)))
vrai('E7.5 valeurs', round(L1 * 1e3) == 38 and round(P(R0)) == 2017 and round(C * 1e6) == 106)
# contrôles des valeurs ajoutées à la reprise du 1er janvier 2027
vrai('E7.1 pulsation et produits', round(2 * PI * 120e3 / 1e5, 2) == 7.54 and round(1e-6 * 40e-6 * (2 * PI * 120e3) ** 2, 1) == 22.7
     and round(.1 * 4e-6 * 2 * PI * 120e3, 3) == .302 and round(1 / (2 * PI * math.sqrt(40e-12)) / 1e3) == 25)
vrai('E7.1 Y2 et puissances', abs(1 / (.1 - J / (4e-6 * 2 * PI * 120e3)) - (.834 + 2.76j)) < .01
     and round(4 * 3.0 ** 2) == 36 and round(.1 * 34.65 ** 2) == 120 and round(34.65 / 3) == 12)
w = 2 * PI * 50
Il = lambda c: math.hypot(20.0, 80 / 3 - c * w * 220)
vrai('E7.2 courbe', round(Il(0), 1) == 33.3 and round((80 / 3) / (w * 220) * 1e6) == 386 and round(Il(246e-6), 1) == 22.2
     and round(Il(526e-6), 1) == 22.2 and round(4400 * (4 / 3 + math.tan(math.acos(.9))) / (220 ** 2 * w) * 1e6) == 526)
vrai('E7.2 module', round(math.hypot(3.96, 3.96 * 4 / 3), 1) == 6.6)
Q = 2000 * math.tan(PI / 3)
vrai('E7.3 Boucherot', round(Q) == 3464 and round(3000 / math.hypot(3000, Q), 3) == .655 and round((13.636 / 20.83) ** 2, 2) == .43)
vrai('E7.4 puissances', round(220 * 12) == 2640 and round(220 * 30 * .7722 / 10) == 510 and round(220 * 40 * .8792 / 10) == 774)
vrai('E7.5 sans condensateur', round(220 * abs(1 / (J * w) + 1 / (16 + 12j)), 1) == 11.4 and 9 * 16 == 12 ** 2)
Q6 = 2000 * math.tan(math.acos(.6)) + 3000 * math.tan(math.acos(.7))
S6 = math.hypot(7000, Q6)
vrai('E7.6', round(Q6) == 5727 and round(S6 / 230, 1) == 39.3 and round(7000 / S6, 3) == .774 and round(Q6 / (w * 230 ** 2) * 1e6) == 345
     and round(7000 / 230, 1) == 30.4 and round((7000 / S6) ** 2, 2) == .6)

# points ajoutés après vérification
vrai('E7.4 triangle', round((40 ** 2 + 12 ** 2 - 30 ** 2) / (2 * 40 * 12), 3) == .879 and 40 ** 2 + 12 ** 2 - 30 ** 2 == 844)
vrai('E7.5 au maximum', round(220 / math.sqrt(2)) == 156 and round(220 / (12 * math.sqrt(2)), 1) == 13.0)
vrai('E7.6 capacités', round(S6 / 7000, 2) == 1.29 and round(2 * Q6 / (w * 230 ** 2) * 1e6) == 689
     and round(Q6 / 230, 1) == 24.9 and round(math.hypot(7000, Q6 - 689.2e-6 * w * 230 ** 2) / 230, 1) == 39.3)
bilan()
