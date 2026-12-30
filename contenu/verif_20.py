"""Vérification du lot 30-4 : O6.7 à O6.11."""
import math, cmath
import numpy as np
echec = []
lam, p, f = 633e-9, 1e-4, .5
print('x = %.2f mm ; dx mire finie = %.3f mm ; fente dx = %.2f mm ; dtheta = %.3e' % (lam * f / p * 1e3, 2 * lam * f / (20 * p) * 1e3, 2 * lam * f / p * 1e3, 2 * lam / p))
# transformée de la mire finie : intégrale numérique contre la formule
N = 6
L = N * p
x = -L / 2 + (np.arange(20000) + .5) * L / 20000
sinc = lambda v: np.sinc(v / math.pi)
for v in (0, .13, .9, 1.0, 1.2):
    u = v / p
    num = np.sum((1 + np.cos(2 * math.pi * x / p)) / 2 * np.exp(-2j * math.pi * u * x)) * L / 20000
    th = L / 2 * (sinc(math.pi * u * L) + .5 * sinc(math.pi * L * (u - 1 / p)) + .5 * sinc(math.pi * L * (u + 1 / p)))
    if abs(num - th) > 1e-9:
        echec.append('O6.8 %s' % v)
# premier maximum secondaire d'une fente
m = max(sinc(math.pi * v) ** 2 for v in np.linspace(1, 2, 100001))
print('secondaire fente = %.4f' % m)
# trois trous et N fentes
for phi in (.3, 2.0, 2 * math.pi / 3, math.pi):
    s = sum(cmath.exp(1j * k * phi) for k in (1, 0, -1))
    if abs(abs(s) ** 2 - (1 + 4 * math.cos(phi) + 4 * math.cos(phi) ** 2)) > 1e-12:
        echec.append('O6.10')
    s = sum(cmath.exp(-1j * k * phi) for k in range(5))
    if abs(abs(s) ** 2 - math.sin(2.5 * phi) ** 2 / math.sin(phi / 2) ** 2) > 1e-12:
        echec.append('O6.11')
phis = np.linspace(2 * math.pi / 5, 2 * math.pi * 4 / 5, 100001)
m5 = max(np.sin(2.5 * phis) ** 2 / np.sin(phis / 2) ** 2) / 25
print('secondaire N=5 = %.4f' % m5)
print('echec =', len(echec), echec)
