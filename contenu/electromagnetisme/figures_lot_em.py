"""Figures de EM3.12, EM3.17, EM3.18, EM4.5, EM6.11, EM7.4 et EM7.10.
py contenu/electromagnetisme/figures_lot_em.py
"""
import math, os, sys
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
sys.dont_write_bytecode = True
from outils_em import (Dessin, courbe, ellipse, vec, axe, marque, angle, fond, arc_de, charge,   # noqa: E402
                       nom_vecteur, cos, sin, pi, sqrt, PRUNE, ROSE, ACIER, ORANGE, PALE, COURBES)

GRIS = '#E4E4E4'
ROUGE = COURBES[0]
rad = math.radians


def dossier(ch):
    return os.path.join(ICI, ch, 'figures')


def pol(r, a, c=(0.0, 0.0)):
    """Point à la distance r de c, angle en degrés dans le sens trigonométrique."""
    return (c[0] + r * cos(rad(a)), c[1] - r * sin(rad(a)))


def rond(d, c, r, couleur=PRUNE, epais=.6, pointille=False):
    ellipse(d, c, r, r, couleur=couleur, epais=epais, pointille=pointille)


def sortant(d, p, r=1.5, couleur=None):
    ellipse(d, p, r, r, couleur=couleur)
    d.brut(marque_point(p, couleur), p)


def entrant(d, p, r=1.5, couleur=None):
    ellipse(d, p, r, r, couleur=couleur)
    k = r * .7
    for s in (1, -1):
        courbe(d, [(p[0] - k, p[1] - k * s), (p[0] + k, p[1] + k * s)], couleur)


def marque_point(p, couleur=None):
    from schemas import point
    return point(p, .9, couleur or '#000')


def tirets(d, a, b):
    d.fil(a, b, pointille=True)


# ────────────────────────────────────────────────────────── EM3.12
F = dossier('em3')
d = Dessin()
R1, R2 = 7.0, 21.0
fond(d, arc_de((0, 0), R1, R1))
rond(d, (0, 0), R1)
rond(d, (0, 0), R2)
rond(d, (0, 0), R2 + 1.8)
for a in range(30, 390, 45):
    p = pol(R1 - 1.9, a); d.texte(p[0], p[1] + 1.0, '+', 'middle', ROSE)
    p = pol(R2 - 2.2, a); d.texte(p[0], p[1] + 1.0, '-', 'middle', ACIER)
marque(d, (0, 0), 'O', -.4, -1.8)
for r, a, nom in ((R1, -90, 'R_1'), (R2, 180, 'R_2')):
    d.brut(__import__('outils_em').arrow((0, 0), pol(r, a)), (0, 0), pol(r, a))
d.texte(0.4, 11.4, 'R_1'); d.texte(-13.5, -1.4, 'R_2')
M = pol(11.0, 52)
tirets(d, (0, 0), M)
marque(d, M, 'M', -1.0, -2.0)
vec(d, M, pol(16.0, 52), couleur='#000')
nom_vecteur(d, pol(16.0, 52)[0] + 3.0, pol(16.0, 52)[1] + 2.0, 'u_r', couleur='#000')
d.save('EM3_12_enon_img1', F)

d = Dessin()
x1, x2, k, ht = 12.0, 36.0, 24.0, 24.0
axe(d, (0, 0), (50, 0), 'r', 0, 4)
axe(d, (0, 0), (0, -32), 'E_r', -4.5, 3)
courbe(d, [(x, -ht * x1 / x) for x in [x1 + (x2 - x1) * i / 60 for i in range(61)]], ROUGE, epais=.5)
courbe(d, [(0, 0), (x1, 0)], ROUGE, epais=.5); courbe(d, [(x2, 0), (48, 0)], ROUGE, epais=.5)
tirets(d, (x1, 0), (x1, -ht)); tirets(d, (x2, 0), (x2, -ht * x1 / x2))
d.texte(x1, 4.6, 'R_1'); d.texte(x2, 4.6, 'R_2'); d.texte(-2.4, 4.0, 'O')
d.save('EM3_12_cor_img1', F)

# ────────────────────────────────────────────────────────── EM3.17
d = Dessin()
RT, R = 9.0, 23.0
for cx, repere in ((0.0, '(a)'), (60.0, '(b)')):
    c = (cx, 0.0)
    if repere == '(b)':
        fond(d, arc_de(c, R, R))
        d.corps.insert(len(d.fonds), __import__('outils_em').poly(arc_de(c, 18.0, 18.0), color='none', closed=True, fill='#fff'))
        d.fonds.append(1)
        rond(d, c, 18.0)
    fond(d, arc_de(c, RT, RT), GRIS)
    rond(d, c, RT, couleur='#000', epais=.25)
    rond(d, c, R)
    marque(d, c, 'O', -2.2, 3.4)
    d.texte(c[0] + 2.4, c[1] + 6.0, '-Q', 'middle', ACIER)
    d.texte(c[0] + R * .80, c[1] + R * .80, '+Q', 'start', ROSE)
    fleche = __import__('outils_em').arrow
    d.brut(fleche(c, pol(RT, 35, c)), c, pol(RT, 35, c))
    d.texte(c[0] + 1.2, c[1] - 4.6, 'R_T')
    if repere == '(a)':
        d.brut(fleche(c, pol(R, 20, c)), c, pol(R, 20, c))
        d.texte(c[0] + 16.0, c[1] - 7.6, 'R')
        vec(d, (c[0], -17.0), (c[0], -9.6))
        nom_vecteur(d, c[0] - 5.0, -12.4, 'E_{.s}', couleur=ACIER)
    else:
        d.brut(fleche(c, pol(18.0, 150, c)), c, pol(18.0, 150, c))
        d.brut(fleche(c, pol(R, -150, c)), c, pol(R, -150, c))
        d.texte(c[0] - 11.0, -9.4, 'R_1'); d.texte(c[0] - 12.6, 10.6, 'R_2')
    d.texte(c[0], R + 7.0, '`%s`' % repere)
d.save('EM3_17_enon_img1', F)

# graphes du second modèle
eps0, Re, h1, h2, Es = 8.854e-12, 6370e3, 60e3, 70e3, 100.0
Q = 4 * pi * eps0 * Re * Re * Es
R1, R2 = Re + h1, Re + h2
K = Q / (4 * pi * eps0)


def champ(r):
    return -K / r ** 2 * (1 if r <= R1 else (R2 ** 3 - r ** 3) / (R2 ** 3 - R1 ** 3))


def pot(r):
    def v(r):
        return -K / (R2 ** 3 - R1 ** 3) * (R2 ** 3 * (1 / r - 1 / R2) - (R2 ** 2 - r ** 2) / 2)
    return v(r) if r >= R1 else v(R1) - K * (1 / r - 1 / R1)


d = Dessin()
L = 52.0
X = lambda r: (r - Re) / h2 * L
# E(r)
axe(d, (0, 0), (L + 8, 0), 'r', 0, -1.6)
axe(d, (0, 34), (0, -8), 'E', -3.4, 3)
courbe(d, [(X(Re + h2 * i / 200), -champ(Re + h2 * i / 200) * .28) for i in range(201)], ROUGE, epais=.5)
tirets(d, (X(R1), 0), (X(R1), -champ(R1) * .28))
d.texte(X(Re) + 1.2, -2.0, 'R_T', 'start'); d.texte(X(R1), -2.0, 'R_1'); d.texte(X(R2), -2.0, 'R_2')
d.texte(-1.6, -champ(Re) * .28 + 1.0, '-E_{.s}', 'end')
# V(r)
ox = L + 34.0
axe(d, (ox, 0), (ox + L + 8, 0), 'r', 0, -1.6)
axe(d, (ox, 34), (ox, -8), 'V', -3.4, 3)
ech = 28.0 / -pot(Re)
courbe(d, [(ox + X(Re + h2 * i / 200), -pot(Re + h2 * i / 200) * ech) for i in range(201)], ROUGE, epais=.5)
tirets(d, (ox + X(R1), 0), (ox + X(R1), -pot(R1) * ech))
d.texte(ox + X(Re) + 1.2, -2.0, 'R_T', 'start'); d.texte(ox + X(R1), -2.0, 'R_1'); d.texte(ox + X(R2) + .8, -2.0, 'R_2')
d.texte(ox - 1.6, 29.0, '-U', 'end')
d.save('EM3_17_cor_img1', F)


# ────────────────────────────────────────────────────────── EM3.18
def plaques(d, champ_dedans):
    h = 22.0
    for x, s, coul in ((-16.0, '+', ROSE), (16.0, '-', ACIER)):
        courbe(d, [(x, -h), (x, h)], PRUNE, epais=.8)
        for y in range(-18, 20, 6):
            d.texte(x + (2.4 if x < 0 else -2.4), y + 1.0, s, 'middle', coul)
    d.texte(-16.0, -h - 2.6, 'A'); d.texte(16.0, -h - 2.6, 'B')
    d.texte(-20.4, h + 3.0, 'Q'); d.texte(20.8, h + 3.0, '-Q')
    axe(d, (-30.0, 0), (31.0, 0), 'x', 0, 4)
    marque(d, (0, 0), 'O', -2.4, 4.4)
    if champ_dedans:
        for y in (-13.0, -5.0, 9.0, 17.0):
            vec(d, (-9.0, y), (9.0, y))
        nom_vecteur(d, 0, -15.6, 'E', couleur=ACIER)
        for x in (-25.0, 25.0):
            nom_vecteur(d, x - 2.6, -8.0, 'E', couleur=ACIER); d.texte(x + 2.2, -8.0, '`=`', 'middle', ACIER)
            nom_vecteur(d, x + 6.2, -8.0, '`0`', couleur=ACIER)
    else:
        axe(d, (0, 0), (0, -28.0), 'y', 3.0, 2.0)
        sortant(d, (0, 0), 1.4)
        d.texte(2.8, -2.4, 'z')
        fl = __import__('outils_em').arrow
        d.brut(fl((14.0, h + 9.0), (-14.0, h + 9.0)), (14.0, h + 9.0), (-14.0, h + 9.0))
        d.texte(0, h + 13.6, 'U')
        courbe(d, [(-16.0, h), (-16.0, h + 3.0)]); courbe(d, [(16.0, h), (16.0, h + 3.0)])


d = Dessin(); plaques(d, False); d.save('EM3_18_enon_img1', F)
d = Dessin(); plaques(d, True); d.save('EM3_18_cor_img1', F)

# ────────────────────────────────────────────────────────── EM4.5
F = dossier('em4')
a_om, alpha = 18.0, 50.0
for nom_fig in ('EM4_5_enon_img1', 'EM4_5_cor_img1'):
    d = Dessin()
    O = (0.0, 0.0)
    M = pol(40.0, a_om)
    tirets(d, O, pol(62.0, a_om))
    charge(d, O, 'q', -.6, 5.0)
    d.texte(-2.6, -.6, 'O', 'end')
    charge(d, M, None)
    d.texte(M[0] + 1.0, M[1] + 5.2, 'M')
    U0 = pol(6.0, a_om - 90, pol(14.0, a_om))
    vec(d, U0, pol(9.0, a_om, U0), couleur='#000')
    u = pol(9.0, a_om, U0); nom_vecteur(d, u[0] + 3.0, u[1] + 1.6, 'u_r', couleur='#000')
    if 'enon' in nom_fig:
        P = pol(15.0, a_om + alpha, M)
        vec(d, M, P, couleur=ROSE)
        nom_vecteur(d, P[0] - 3.0, P[1] + 1.0, 'p', couleur=ROSE)
        angle(d, M, 8.0, a_om, a_om + alpha, 'α', 11.0)
    else:
        P = pol(13.0, a_om, M)
        vec(d, M, P, couleur=ACIER)
        nom_vecteur(d, P[0], P[1] - 2.4, 'p', couleur=ACIER)
        F1 = pol(12.0, a_om + 180, M)
        vec(d, M, F1, couleur=ROSE)
        nom_vecteur(d, F1[0] - .5, F1[1] - 2.6, 'F', couleur=ROSE)
        F2 = pol(12.0, a_om, O)
        vec(d, O, F2, couleur=ROSE)
        nom_vecteur(d, F2[0] - 1.0, F2[1] - 2.8, "F'", couleur=ROSE)
    d.save(nom_fig, F)

# ────────────────────────────────────────────────────────── EM6.11
F = dossier('em6')
C = sqrt(.6 ** 2 + .07636) * (1.4 ** 2 + .07636)
E = 27.0                                                        # mm par mètre


def lvl(x, y):
    return math.hypot(x + 1, y) * ((x - 1) ** 2 + y ** 2)


def bord(t):
    """Point de la ligne de champ dans la direction t, vu du point (0,3 ; 0)."""
    a, b = 0.0, 3.0
    for _ in range(60):
        m = (a + b) / 2
        if lvl(.3 + m * cos(t), m * sin(t)) < C:
            a = m
        else:
            b = m
    return .3 + a * cos(t), a * sin(t)


def y_de(x):
    a, b = 0.0, 3.0
    for _ in range(60):
        m = (a + b) / 2
        a, b = (m, b) if lvl(x, m) < C else (a, m)
    return a


def x_de(a, b):
    fa = lvl(a, 0) - C
    for _ in range(60):
        m = (a + b) / 2
        if (lvl(m, 0) - C) * fa > 0:
            a = m
        else:
            b = m
    return a


def P_(x, y):
    return (x * E, -y * E)


PTS = {'P': (x_de(-1.6, -1.001), 0.0), 'M': (-.4, y_de(-.4)), 'N': (1.43, y_de(1.43)), 'Q': (x_de(1.001, 2.4), 0.0)}


def champ_b(x, y):
    bx = by = 0.0
    for xa, i in ((-1, 1.0), (1, 2.0)):
        r2 = (x - xa) ** 2 + y ** 2
        bx += 2e-7 * i * (-y) / r2
        by += 2e-7 * i * (x - xa) / r2
    return bx, by


for nom_fig in ('EM6_11_enon_img1', 'EM6_11_cor_img1'):
    d = Dessin()
    axe(d, P_(-1.75, 0), P_(2.15, 0), 'x', 0, 4.2)
    axe(d, P_(0, -1.15), P_(0, 1.2), 'y', 3, 2)
    for g in (-1.0, -.5, .5, 1.0, 1.5):
        courbe(d, [(g * E, -.8), (g * E, .8)])
    for g in (-1.0, -.5, .5, 1.0):
        courbe(d, [(-.8, -g * E), (.8, -g * E)])
    d.texte(-.5 * E, 4.2, '`−0,5`'); d.texte(.5 * E, 4.2, '`0,5`'); d.texte(1.5 * E, 4.2, '`1,5`')
    d.texte(-1.6, -.5 * E + 1.0, '`0,5`', 'end'); d.texte(-1.6, -1.0 * E + 1.0, '`1`', 'end')
    pts = [P_(*bord(2 * pi * i / 960)) for i in range(961)]
    courbe(d, pts, ROUGE if 'enon' in nom_fig else ROUGE, epais=.5)
    for xa, nom in ((-1, 'A'), (1, 'B')):
        sortant(d, P_(xa, 0), 1.8)
        d.texte(xa * E, -3.4, nom)
        d.texte(xa * E, 4.6, '`−1`' if xa < 0 else '`1`')
    decal = {'P': (-3.0, -1.6), 'M': (0.0, -2.6), 'N': (2.8, -1.4), 'Q': (3.0, -1.6)}
    for nom, (x, y) in PTS.items():
        p = P_(x, y)
        marque(d, p, nom, *decal[nom]) if 'enon' in nom_fig else marque(d, p)
        if 'cor' in nom_fig:
            bx, by = champ_b(x, y)
            q = (p[0] + bx * 1.4e7, p[1] - by * 1.4e7)
            vec(d, p, q, couleur=ACIER)
    if 'cor' in nom_fig:
        for nom, dx, dy in (('P', -5.0, 1.0), ('M', 0, -3.2), ('N', 4.6, -1.0), ('Q', 5.0, 0)):
            p = P_(*PTS[nom])
            d.texte(p[0] + dx, p[1] + dy, nom)
    d.save(nom_fig, F)

# ────────────────────────────────────────────────────────── EM7.4
F = dossier('em7')
h = 14.0


def bobine(d):
    axe(d, (-42.0, 0), (45.0, 0), 'z', 0, 4)
    for i in range(16):
        x = -37.5 + 5.0 * i
        sortant(d, (x, -h), 1.7, PRUNE)
        entrant(d, (x, h), 1.7, PRUNE)
    for x in (-43.0, 43.0):
        d.texte(x, -h + 1.0, '`…`'); d.texte(x, h + 1.0, '`…`')


d = Dessin()
bobine(d)
marque(d, (0, 0), 'O', 0, 4.6)
d.brut(__import__('outils_em').arrow((-22.0, 0), (-22.0, -h)), (-22.0, 0), (-22.0, -h))
d.texte(-24.4, -5.6, 'a')
d.texte(37.5, -h - 4.0, 'I'); d.texte(37.5, h + 6.4, 'I')
d.save('EM7_4_enon_img1', F)

d = Dessin()
bobine(d)


def rect(d, x0, x1, ya, yb, noms):
    pts = [(x0, ya), (x1, ya), (x1, yb), (x0, yb), (x0, ya)]
    courbe(d, pts, ORANGE, epais=.4)
    fl = __import__('outils_em').arrow
    m = (x0 + x1) / 2
    d.brut(fl((m - 2, ya), (m + 2, ya), color=ORANGE), (m - 2, ya), (m + 2, ya))
    d.brut(fl((m + 2, yb), (m - 2, yb), color=ORANGE), (m + 2, yb), (m - 2, yb))
    for t, x, y in zip(noms or (), (x0 - 1.8, x1 + 1.8, x1 + 1.8, x0 - 1.8), (ya + 2.2, ya + 2.2, yb, yb)):
        d.texte(x, y, t)


rect(d, -32.0, -10.0, -3.0, -9.0, '')       # intérieur
rect(d, 5.0, 30.0, -6.0, -24.0, 'CDEF')         # à travers les spires
rect(d, -32.0, -10.0, -20.0, -28.0, '')     # extérieur
d.texte(18.0, -1.8, '`côté à` r_1'); d.texte(18.0, -26.0, '`côté à` r_2')
d.save('EM7_4_cor_img1', F)

# ────────────────────────────────────────────────────────── EM7.10
fl = __import__('outils_em').arrow


def sol(d):
    fond(d, [(-36, 0), (36, 0), (33, 26), (20, 33), (-22, 32), (-33, 24), (-36, 0)], GRIS)


def commun(d):
    sol(d)
    courbe(d, [(-36, 0), (36, 0)])
    axe(d, (0, 30), (0, -36), 'z', -3.0, 2.0)
    d.brut(fl((0, -28), (0, -12), width=.6), (0, -28), (0, -12))
    courbe(d, [(0, -30), (0, 0)], ACIER if False else '#000', epais=.6)
    d.texte(3.2, -20, 'I')
    for a in (180, 212, 245, 295, 328, 0):
        d.brut(fl((0, 0), pol(27, a)), (0, 0), pol(27, a))
    marque(d, (0, 0), 'O', 3.0, -1.6)


d = Dessin()
commun(d)
M = pol(19, 212)
marque(d, M, 'M', -1.0, 5.2)
d.texte(-11.8, 5.0, 'r')
d.brut(fl((0, 0), (0, 27)), (0, 0), (0, 27))
angle(d, (0, 0), 8.0, 90, 212, 'θ', 10.6)
d.save('EM7_10_enon_img1', F)

d = Dessin()
commun(d)
M = pol(19, 212)
rho = -M[0]
ellipse(d, (0, M[1]), rho, 3.6, couleur=ORANGE, epais=.4)
arc = [pol(19, a) for a in range(212, 329, 3)]
courbe(d, arc + [pol(19, 328)], PRUNE, epais=.6)
entrant(d, M, 2.0, ACIER)
sortant(d, pol(19, 328), 2.0, ACIER)
nom_vecteur(d, M[0] - 4.4, M[1] - 1.6, 'B', couleur=ACIER)
nom_vecteur(d, -M[0] + 4.6, M[1] - 1.6, 'B', couleur=ACIER)
d.texte(M[0] - 1.0, M[1] + 5.6, 'M')
angle(d, (0, 0), 8.0, 90, 212, 'θ', 10.6)
d.texte(-16.0, 23.0, '`calotte`', 'middle', PRUNE)
d.save('EM7_10_cor_img1', F)

if __name__ == '__main__':
    from PIL import Image
    noms = ['em3/figures/EM3_12_enon_img1', 'em3/figures/EM3_12_cor_img1', 'em3/figures/EM3_17_enon_img1',
            'em3/figures/EM3_17_cor_img1', 'em3/figures/EM3_18_enon_img1', 'em3/figures/EM3_18_cor_img1',
            'em4/figures/EM4_5_enon_img1', 'em4/figures/EM4_5_cor_img1', 'em6/figures/EM6_11_enon_img1',
            'em6/figures/EM6_11_cor_img1', 'em7/figures/EM7_4_enon_img1', 'em7/figures/EM7_4_cor_img1',
            'em7/figures/EM7_10_enon_img1', 'em7/figures/EM7_10_cor_img1']
    k = 7.0 / (600 / 25.4)
    ims = []
    for n in noms:
        im = Image.open(os.path.join(ICI, n + '.png')).convert('RGBA')
        f = Image.new('RGBA', im.size, 'white'); f.alpha_composite(im)
        ims.append(f.convert('RGB').resize((max(1, int(im.width * k)), max(1, int(im.height * k)))))
    W = 1500
    x = y = hl = 0
    pos = []
    for im in ims:
        if x + im.width > W and x:
            x, y, hl = 0, y + hl + 20, 0
        pos.append((x, y, im)); x += im.width + 30; hl = max(hl, im.height)
    S = Image.new('RGB', (W, y + hl), '#fff')
    for x, y, im in pos:
        S.paste(im, (x, y))
    S.save(os.path.join(os.environ['TEMP'], 'planche_lot_em.png'))
    print({k_: tuple(round(v, 3) for v in p) for k_, p in PTS.items()}, C)
