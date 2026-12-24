"""Vérification de E7.1 à E7.5, indépendante du corrigé.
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
bilan()
