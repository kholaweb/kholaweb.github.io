"""Vérification du lot 30-2 : EM8.5, EM8.6, EM8.7."""
import math
echec = []
# EM8.5 : surface en regard (deux secteurs d'angle theta) et couple
def aire(t, R=1.0, n=1400):
    fixe = lambda a: (a % (2 * math.pi)) % math.pi < math.pi / 2
    mobile = lambda a: ((a - t + math.pi / 2) % (2 * math.pi)) % math.pi < math.pi / 2
    k = 200000
    return sum(fixe((i + .5) * 2 * math.pi / k) and mobile((i + .5) * 2 * math.pi / k) for i in range(k)) * (2 * math.pi / k) * R * R / 2
for t in (0.3, 1.1, -0.4):
    if abs(aire(t) - abs(t)) > 1e-3:
        echec.append('EM8.5 aire %s %s' % (t, aire(t)))
Ep = lambda x: x * x / 2 - abs(x)
if not (Ep(1) < Ep(1.01) and Ep(1) < Ep(0.99) and abs(Ep(1) + .5) < 1e-12):
    echec.append('EM8.5 minimum')
# EM8.6 : periode numerique
M, B, J = 2.0, 3.0, 5.0
def periode(B):
    th, w, t, dt = 1e-3, 0.0, 0.0, 1e-4
    while True:
        w -= M * B / J * math.sin(th) * dt
        th += w * dt
        t += dt
        if th <= 0:
            return 4 * t
r = periode(B) / periode(25 * B)
if abs(r - 5) > 1e-2 or abs(periode(B) - 2 * math.pi / math.sqrt(M * B / J)) > 1e-2:
    echec.append('EM8.6 %s' % r)
# EM8.7 : seuil de 1 % et ecart a 5R
x = 1 / math.sqrt(1.01 ** (2 / 3) - 1)
e5 = (1 + 1 / 25) ** 1.5 - 1
print('EM8.7 : z/R = %.2f ; ecart a 5R = %.3f' % (x, e5))
if abs((1 + 1 / x ** 2) ** 1.5 - 1.01) > 1e-12:
    echec.append('EM8.7')
print('echec =', len(echec), echec)
