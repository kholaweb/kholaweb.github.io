"""Vérification des six exercices du 29 décembre 2026 (premier lot des trente).

T9.2 (archive T9.1), E7.6 (E7.7), EM4.5 (EM4.4), EM2.5, EM1.8, EM6.10.
"""
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq

echec = []


def controle(nom, cond):
    if not cond:
        echec.append(nom)


def proche(a, b, tol=1e-9):
    return abs(a - b) <= tol * max(1.0, abs(b))


# T9.2 : particule dans un puits infini
h, kB, m, L, T = 6.626e-34, 1.381e-23, 1.67e-27, 0.100, 300.0
n1 = 2 * L * np.sqrt(2 * m * kB * T) / h
n2 = np.sqrt(1.01) * n1
print('T9.2 : n1 = %.3g ; n2 = %.3g ; n2 - n1 = %.2g' % (n1, n2, n2 - n1))
lam = h / np.sqrt(3 * m * kB * T)
print('T9.2 : lambda_th = %.3g m ; h/(2 sqrt(2mkT)) / lambda = %.3f' % (lam, h / (2 * np.sqrt(2 * m * kB * T)) / lam))
controle('T9.2 rapport', proche(h / (2 * np.sqrt(2 * m * kB * T)) / lam, np.sqrt(3 / 8)))
# moyennes, avec x = E/kT et x = u^2
dens = lambda u: 2 * np.exp(-u * u) / np.sqrt(np.pi)
I0 = quad(dens, 0, np.inf)[0]
I1 = quad(lambda u: u ** 2 * dens(u), 0, np.inf)[0]
I2 = quad(lambda u: u ** 4 * dens(u), 0, np.inf)[0]
controle('T9.2 normalisation', proche(I0, 1))
controle('T9.2 <E>', proche(I1, 0.5))
controle('T9.2 <E2>', proche(I2, 0.75))
print('T9.2 : <E>/kT = %.3f ; Var/(kT)^2 = %.3f ; ecart relatif = %.4f' % (I1, I2 - I1 ** 2, np.sqrt(I2 - I1 ** 2) / I1))
x_m = quad(dens, 0, np.sqrt(0.5))[0]
print('T9.2 : probabilite que E < <E> = %.2f' % x_m)

# E7.6 : installation
U, f = 230.0, 50.0
P = [2000.0, 3000.0, 2000.0]
cosf = [0.6, 0.7, 1.0]
Q = [p * np.sqrt(1 - c * c) / c for p, c in zip(P, cosf)]
Pt, Qt = sum(P), sum(Q)
S = np.hypot(Pt, Qt)
w = 2 * np.pi * f
C = Qt / (w * U * U)
print('E7.6 : Q1 = %.0f ; Q2 = %.0f ; Q = %.0f var ; S = %.0f VA' % (Q[0], Q[1], Qt, S))
print('E7.6 : I = %.1f A ; cos = %.3f ; C = %.3g F ; I\' = %.1f A ; rapport = %.3f'
      % (S / U, Pt / S, C, Pt / U, (Pt / S) ** 2))
for i, (p, c) in enumerate(zip(P, cosf)):
    print('E7.6 : I%d = %.2f A' % (i + 1, p / (U * c)))

# EM4.5 : deux boules
eps0, rho, R, a = 8.854e-12, 1e-6, 0.1, 1e-4


def champ_boule(M, C0, q):
    d = M - C0
    r = np.linalg.norm(d)
    return q * d / (3 * eps0) if r < R else q * R ** 3 * d / (3 * eps0 * r ** 3)


O1, O2 = np.array([0, 0, -a / 2]), np.array([0, 0, a / 2])
champ = lambda M: champ_boule(M, O1, -rho) + champ_boule(M, O2, rho)
Ei = champ(np.array([0.03, 0.0, 0.02]))
controle('EM4.5 interieur', np.allclose(Ei, [0, 0, -rho * a / (3 * eps0)], rtol=1e-9, atol=1e-12))
p = 4 / 3 * np.pi * R ** 3 * rho * a
th, r = 0.7, 0.25
ur, uth = np.array([np.sin(th), 0, np.cos(th)]), np.array([np.cos(th), 0, -np.sin(th)])
Ee = champ(r * ur)
controle('EM4.5 E_r', proche(Ee @ ur, 2 * p * np.cos(th) / (4 * np.pi * eps0 * r ** 3), 1e-3))
controle('EM4.5 E_th', proche(Ee @ uth, p * np.sin(th) / (4 * np.pi * eps0 * r ** 3), 1e-3))
saut = 2 * p * np.cos(th) / (4 * np.pi * eps0 * R ** 3) - Ei @ ur
controle('EM4.5 saut', proche(saut, rho * a * np.cos(th) / eps0))

# EM2.5 : trois charges ; unites q/(4 pi eps0) = 1, a = 1
S3 = [np.array([np.cos(t), np.sin(t)]) / np.sqrt(3) for t in np.radians([90, 210, 330])]
V = lambda M: sum(1 / np.linalg.norm(M - s) for s in S3)
E = lambda M: sum((M - s) / np.linalg.norm(M - s) ** 3 for s in S3)
H = np.zeros(2)
controle('EM2.5 centre', np.linalg.norm(E(H)) < 1e-12 and proche(V(H), 3 * np.sqrt(3)))
d0 = brentq(lambda d: E(np.array([0.0, -d]))[1], 0.05, 0.28)
K = np.array([0.0, -d0])
controle('EM2.5 K', np.linalg.norm(E(K)) < 1e-9)
print('EM2.5 : V(H) = %.4f ; HK = %.4f a ; V(K) = %.4f ; milieu du cote a %.4f a'
      % (V(H), d0, V(K), 1 / (2 * np.sqrt(3))))

# EM1.8 : deux fils ; lambda1 lambda2 / (2 pi eps0) = 1
d, ha = 0.7, 2.3
Fy = quad(lambda x: d / (x * x + d * d), -ha / 2, ha / 2)[0]
controle('EM1.8 F(h)', proche(Fy, 2 * np.arctan(ha / (2 * d))))
Fx = quad(lambda x: x / (x * x + d * d), -ha / 2, ha / 2)[0]
controle('EM1.8 Fx', abs(Fx) < 1e-9)
controle('EM1.8 moitie', proche(np.arctan(2 * d / (2 * d)) / (np.pi / 2), 0.5))

# EM6.10 : bobinage conique
al, r1, r2, ad, I, mu0, res = 0.45, 0.02, 0.05, 5e-4, 1.3, 4e-7 * np.pi, 1.7e-8
N = (r2 - r1) / (ad * np.sin(al))
z1, z2 = r1 / np.tan(al), r2 / np.tan(al)
controle('EM6.10 N', proche(quad(lambda z: 1 / (ad * np.cos(al)), z1, z2)[0], N))
lg = quad(lambda z: 2 * np.pi * z * np.tan(al) / (ad * np.cos(al)), z1, z2)[0]
controle('EM6.10 R', proche(res * lg / (np.pi * ad ** 2 / 4), 4 * res * (r2 ** 2 - r1 ** 2) / (ad ** 3 * np.sin(al))))


def spire(z):
    r_ = z * np.tan(al)
    return mu0 * I * r_ ** 2 / (2 * (r_ ** 2 + z ** 2) ** 1.5) / (ad * np.cos(al))


controle('EM6.10 B', proche(quad(spire, z1, z2)[0], mu0 * I * np.sin(al) ** 2 * np.log(r2 / r1) / (2 * ad), 1e-8))

print('echec =', len(echec), echec)
