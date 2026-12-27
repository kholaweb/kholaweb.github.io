"""Schémas des exercices EM8.1 et EM10.1 à EM10.9 ."""
import io, os

ICI = os.path.dirname(os.path.abspath(__file__))
_source = io.open(os.path.join(ICI, '..', '..', 'mecanique', 'm9', 'figures_M9.py'), encoding='utf-8').read()
exec(_source.split('# M9.1 : ascenseur')[0])
F = os.path.join(ICI, 'figures')
F8 = os.path.join(ICI, '..', 'em8', 'figures')
radians = math.radians


def angle(d, o, r, a0, a1, s, ecart=2.4):
    arc(d, o, r, a0, a1)
    nom(d, add(o, u((a0 + a1) / 2), r + ecart), s)


def ellipse(d, c, rx, ry, a0=0.0, a1=2 * PI, pointille=False, n=90):
    pts = [(c[0] + rx * cos(a0 + (a1 - a0) * k / n), c[1] + ry * sin(a0 + (a1 - a0) * k / n)) for k in range(n + 1)]
    for k, (p, q) in enumerate(zip(pts, pts[1:])):
        if not pointille or k % 4 < 2:
            ligne(d, p, q)


def sens(d, c, rx, ry, a, s=1):
    """Pointe de flèche sur l'ellipse, à l'angle a, dans le sens s."""
    p = lambda t: (c[0] + rx * cos(t), c[1] + ry * sin(t))
    fx(d, p(a - s * .22), p(a + s * .02))


def rond(d, p, r, couleur='#000'):
    d.brut(kc.circle(pt(*p), r, color=couleur, width=.25), pt(p[0] - r, p[1] - r), pt(p[0] + r, p[1] + r))


def sortant(d, p, r=2.2, couleur='#000'):
    """Axe (noir) ou champ (bleu acier) sortant de la figure."""
    rond(d, p, r, couleur); d.brut(kc.point(pt(*p), 1.2, couleur), pt(*p))


def circuit(d, a, b):
    """Conducteur d'un circuit : trait noir épais."""
    d.brut(kc.line(pt(*a), pt(*b), width=.6), pt(*a), pt(*b))


def rect_pts(d, x0, y0, x1, y1, epais=False):
    f = circuit if epais else ligne
    for p, q in (((x0, y0), (x1, y0)), ((x1, y0), (x1, y1)), ((x1, y1), (x0, y1)), ((x0, y1), (x0, y0))):
        f(d, p, q)


def champ(d, x0, y0, x1, y1, pas=6.0):
    """Zone où règne le champ : semis de points et bord supérieur en pointillé."""
    ligne(d, (x0, y1), (x1, y1), True)
    y, k = y1 - 3.0, 0
    while y > y0:
        x = x0 + 2.0 + (k % 2) * pas / 2
        while x < x1:
            d.brut(kc.point(pt(x, y), .5, kc.ACIER), pt(x, y))
            x += pas
        y -= pas * .7
        k += 1


def aimant(d, x, y, l=12.0, h=3.6, vertical=False):
    if vertical:
        rect(d, x - h / 2, y - l / 2, x + h / 2, y + l / 2)
        vect(d, (x, y - l / 2 + 1), (x, y + l / 2 - 1))
    else:
        rect(d, x - l / 2, y - h / 2, x + l / 2, y + h / 2)
        vect(d, (x - l / 2 + 1, y), (x + l / 2 - 1, y))


# ------------------------------------------------------------- EM8.1
d = Dessin()
a, ph = 13.0, radians(55)
O, M = (0.0, 0.0), (48.0, 0.0)
P = (a * cos(ph), a * sin(ph))
ellipse(d, O, a, a)
fx(d, (-a - 8, 0), (M[0] + 12, 0)); nom(d, (M[0] + 12, 0), 'x', 2.4, 0)
fx(d, (0, -a - 6), (0, a + 9)); nom(d, (0, a + 9), 'y', 2.6, -.4)
ligne(d, O, P); ligne(d, P, M, True)
angle(d, O, 5.0, 0, ph, 'φ', 2.6)
sens(d, O, a, a, radians(140))
nom(d, add(O, u(radians(140)), a), 'I', -3.0, 1.6)
nom(d, add(O, u(radians(230)), a), 'C', -3.0, -1.6)
sortant(d, O, 1.6)
for p, s, dx, dy in ((O, 'O', 3.0, -3.0), (P, 'P', 2.0, 2.4), (M, 'M', 0, -3.8)):
    disque(d, p, .7); nom(d, p, s, dx, dy)
nom(d, (P[0] / 2, P[1] / 2), 'a', -2.6, 1.4)
nom(d, O, 'z', -3.6, -3.0)
d.save('EM8_1_enon_img1', F8)

# ------------------------------------------------------------- EM10.1
d = Dessin()
x, D = 18.0, 24.0
fx(d, (-6, -6), (64, -6)); nom(d, (64, -6), 'x', 2.4, 0)
circuit(d, (0, -16), (0, 30)); fx(d, (0, 26), (0, 38)); nom(d, (0, 38), 'y', 2.8, -.4)
fx(d, (0, 8), (0, 16)); nom(d, (0, 12), 'I', -3.2, 0)
rect_pts(d, x, 0, x + D, D)
ligne(d, (x, 0), (x, -6), True); nom(d, (x, -6), 'x(t)', 0, -3.8)
nom(d, (0, -6), 'O', -3.0, -2.6)
for p, s, dx, dy in (((x, 0), 'P', -3.0, 1.6), ((x, D), 'Q', -3.0, 1.0), ((x + D, D), 'R', 3.0, 1.0), ((x + D, 0), 'S', 3.0, 1.6)):
    nom(d, p, s, dx, dy)
cote(d, (x, D + 5), (x + D, D + 5), 'D', 'h')
vect(d, (x + D, D / 2), (x + D + 14, D / 2), kc.PRUNE); nom_vecteur(d, (x + D + 14, D / 2), 'V', 2.8, .6)
d.save('EM10_1_enon_img1', F)


# ------------------------------------------------------------- EM10.2 et EM10.5 : dipôle sur l'axe
def dipole_axe(d, qualitative):
    P, O, a = (0.0, 0.0), (46.0, 0.0), 15.0
    fx(d, (-16, 0), (66, 0)); nom(d, (66, 0), 'z', 2.4, 0)
    ellipse(d, O, 4.5, a)
    aimant(d, 0, 0)
    nom(d, (0, 1.8), '𝔐', -3.0, 3.4, couleur=kc.VIEUX_ROSE)
    nom(d, P, 'P', 0, -5.0)
    disque(d, O, .7); nom(d, O, 'O', -1.2, -3.8)
    top = (O[0], a)
    ligne(d, P, top, True)
    fx(d, O, top); nom(d, (O[0], a / 2), 'a', 2.4, 0)
    angle(d, P, 17.0, 0, math.atan(a / 46), 'θ', 2.6)
    nom(d, (24, 24 * a / 46), 'r', -.6, 2.8)
    cote(d, (0, -a - 3), (O[0], -a - 3), 'd', 'b')
    if qualitative:
        vect(d, (-14, 11), (-4, 11), kc.PRUNE); nom_vecteur(d, (-9, 11), 'v', 0, 3.2)


d = Dessin(); dipole_axe(d, True); d.save('EM10_2_enon_img1', F)
d = Dessin(); dipole_axe(d, False); d.save('EM10_5_enon_img1', F)

# ------------------------------------------------------------- EM10.3
d = Dessin()
O, a, z = (0.0, 0.0), 21.0, 30.0
ellipse(d, O, a, 6.0)
sens(d, O, a, 6.0, -PI / 2 + .45)
nom(d, (a * cos(-1.1), 6 * sin(-1.1)), 'i', 1.0, -3.6)
aimant(d, 0, z + 7, l=13, vertical=True)
hachures(d, -9, 9, z + 34, 1)
ressort(d, (0, z + 34), (0, z + 13.5), 8, 2.4)
nom(d, (0, z + 24), 'k', 5.0, 0)
nom(d, (0, z + 7), '𝔐, m', 7.2, 0)
ligne(d, (0, z + .5), (0, 0), True)
B = (-a, 0.0)
ligne(d, (0, z), B, True); ligne(d, O, B, True)
disque(d, O, .7); nom(d, O, 'O', 2.6, -2.4)
nom(d, (-a / 2, 0), 'a', 0, 2.6)
nom(d, (-a / 2, z / 2), 'r', -3.0, 1.0)
angle(d, (0, z), 7.0, -PI / 2, -PI / 2 - math.atan(a / z), 'α', 2.6)
cote(d, (a + 4, 0), (a + 4, z), 'z', 'd')

d.save('EM10_3_enon_img1', F)

# ------------------------------------------------------------- EM10.4
d = Dessin()
x1, x2, a = 24.0, 70.0, 11.0
fx(d, (0, 0), (90, 0)); nom(d, (90, 0), 'x', 2.4, 0)
disque(d, (0, 0), .7); nom(d, (0, 0), 'O', -2.8, 1.0)
for xc, s, courant in ((x1, 'S_1', 'I'), (x2, 'S_2', 'i')):
    ellipse(d, (xc, 0), 4.0, a)
    sens(d, (xc, 0), 4.0, a, PI + .6, 1)
    nom(d, (xc, a), s, 0, 3.6)
    nom(d, (xc - 4.0, -a * .55), courant, -2.8, -1.0)
for xc in (0, x1, x2):
    ligne(d, (xc, -2 if xc == 0 else -a), (xc, -a - 8), True)
cote(d, (0, -a - 7), (x1, -a - 7), 'x(t)', 'b')
cote(d, (x1, -a - 7), (x2, -a - 7), 'z(t)', 'b')
d.save('EM10_4_enon_img1', F)

# ------------------------------------------------------------- EM10.6
d = Dessin()
a, b, Z = 20.0, 42.0, 24.0
champ(d, -18, -12, 18, Z, 7.0)
rect_pts(d, -a / 2, 0, a / 2, b, True)
fx(d, (a / 2, b * .62), (a / 2, b * .62 + 7)); nom(d, (a / 2, b * .65), 'i', -3.0, 0)
cote(d, (-a / 2, b + 4), (a / 2, b + 4), 'a', 'h')
cote(d, (a / 2 + 5, 0), (a / 2 + 5, b), 'b', 'd')
ligne(d, (-a / 2, 0), (-22, 0), True); ligne(d, (-18, Z), (-22, Z), True)
cote(d, (-20, 0), (-20, Z), 'Z', 'g')
sortant(d, (0, -6), 2.6, kc.ACIER); nom_vecteur(d, (0, -6), 'B', 5.6, 0)
fx(d, (28, -12), (28, b + 10)); nom(d, (28, b + 10), 'z', 2.8, -.4)
pesanteur(d, 36, b)
d.save('EM10_6_enon_img1', F)

d = Dessin()
fx(d, (0, 0), (58, 0)); fx(d, (0, 0), (0, 30))
nom(d, (58, 0), 't', 2.4, 0); nom(d, (0, 30), 'B', -3.2, 0)
tau, B0 = 12.0, 20.0
courbe(d, lambda t: (t, B0 * (1 - cos(PI * t / tau)) / 2), 0, tau, couleur=0)
transformation(d, (tau, B0), (52, B0))
ligne(d, (0, B0), (tau, B0), True); ligne(d, (tau, 0), (tau, B0), True)
nom(d, (0, B0), 'B_0', -4.0, 0); nom(d, (tau, 0), 'τ', 0, -3.8)
d.save('EM10_6_enon_img2', F)

# ------------------------------------------------------------- EM10.8
d = Dessin()
a, zt = 24.0, 9.0
champ(d, -24, -24, 24, 0, 6.0)
rect_pts(d, -a / 2, zt - a, a / 2, zt, True)
hachures(d, -10, 10, zt + 32, 1)
ressort(d, (0, zt + 32), (0, zt), 10, 3.0)
nom(d, (0, zt + 17), 'k', -6.0, 0)
cote(d, (-a / 2 - 5, zt - a), (-a / 2 - 5, zt), 'a', 'g')
sortant(d, (18, -19), 2.6, kc.ACIER); nom_vecteur(d, (18, -19), 'B', 5.6, 0)
nom(d, (24, 0), 'z = 0', 6.4, 0)
Or = (33.0, 14.0)
fx(d, Or, (Or[0] + 14, Or[1])); nom(d, (Or[0] + 14, Or[1]), 'y', 2.4, 0)
fx(d, Or, (Or[0], Or[1] + 14)); nom(d, (Or[0], Or[1] + 14), 'z', 2.8, -.4)
sortant(d, Or, 1.8); nom(d, Or, 'x', -.4, -4.2)
pesanteur(d, 24, zt + 30)
d.save('EM10_8_enon_img1', F)

# ------------------------------------------------------------- EM10.9
d = Dessin()
L, r = 58.0, 8.0
ligne(d, (0, -16), (0, 13))
y = -16.0
while y <= 11:
    ligne(d, (0, y), (-2.2, y + 2.2)); y += 3.2
n = 14
pas = (L - 8) / n
ressort_pts = [(4 + pas * t / (2 * PI) + 3.2 * (1 - cos(t)) - 1.6, r * sin(t)) for t in (2 * PI * n * k / 700 for k in range(701))]
for p, q in zip(ressort_pts, ressort_pts[1:]):
    ligne(d, p, q)
ligne(d, (0, 0), (4 - 1.6, 0)); ligne(d, (L - 4 - 1.6, 0), (L, 0))
disque(d, (L, 0), .8)
vect(d, (L, 0), (L + 13, 0)); nom_vecteur(d, (L + 13, 0), 'F', 2.6, .6)
fx(d, (0, 21), (L + 16, 21)); nom(d, (L + 16, 21), 'x', 2.4, 0)
cote(d, (0, 12), (L, 12), 'l', 'h')
ligne(d, (0, -13), (6, -13)); ligne(d, (6, -13), (6, -21)); ligne(d, (6, -21), (19, -21))
rect_pts(d, 19, -25, 43, -17)
nom(d, (31, -21), 'générateur', 0, 0)
ligne(d, (43, -21), (L, -21)); ligne(d, (L, -21), (L, 0))
fx(d, (14, -21), (9, -21)); nom(d, (12, -21), 'i', 0, -3.6)
d.save('EM10_9_enon_img1', F)

# EM10.7 : spire carrée dans un champ à symétrie de révolution (vue de dessus)
d = Dessin()
fx(d, (-6, 0), (50, 0)); nom(d, (50, 0), 'x', 0, -3.6)
fx(d, (0, -6), (0, 40)); nom(d, (0, 40), 'y', -2.6, -.6)
nom(d, (0, 0), 'O', -2.4, -3.4)
for R_ in (11.0, 20.0, 27.0):
    ellipse(d, (0, 0), R_, R_, -.12, PI / 2 + .12, True)
th, rM = .62, 34.0
M = (rM * cos(th), rM * sin(th))
ligne(d, (0, 0), M); disque(d, M, .9); nom(d, M, 'M', 2.6, -2.2)
nom(d, (M[0] * .43, M[1] * .43), 'r', -.6, 2.6)
for (xa, ya), (xb, yb) in (((-4.5, -4.5), (4.5, -4.5)), ((4.5, -4.5), (4.5, 4.5)),
                           ((4.5, 4.5), (-4.5, 4.5)), ((-4.5, 4.5), (-4.5, -4.5))):
    composant(d, (M[0] + xa, M[1] + ya), (M[0] + xb, M[1] + yb))
arc(d, (0, 0), 7.5, 0, th)
nom(d, (10.2 * cos(th / 2), 10.2 * sin(th / 2)), 'θ', couleur=kc.ORANGE)
d.save('EM10_7_enon_img1', F)

planche(F, os.path.join(os.environ.get('TEMP', ICI), 'planche_EM10.png'))
planche(F8, os.path.join(os.environ.get('TEMP', ICI), 'planche_EM8.png'))
print('figures écrites')
