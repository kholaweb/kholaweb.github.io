"""Schémas des exercices M11.1 à M11.9."""
import io, os

ICI = os.path.dirname(os.path.abspath(__file__))
# Les outils de tracé sont ceux des schémas du chapitre M9.
_source = io.open(os.path.join(ICI, '..', 'm9', 'figures_M9.py'), encoding='utf-8').read()
exec(_source.split('# M9.1 : ascenseur')[0])
F = os.path.join(ICI, 'figures')


def arc_fleche(d, o, r, a0, a1):
    """Arc de a0 à a1 terminé par une flèche (sens de parcours)."""
    arc_pts(d, o, r, a0, a1)
    s = 1.0 if a1 > a0 else -1.0
    p = (o[0] + r * cos(a1), o[1] + r * sin(a1))
    fx(d, p, (p[0] - s * 2.2 * sin(a1), p[1] + s * 2.2 * cos(a1)))


# M11.1 : pendule à point d'attache mobile
d = Dessin()
fx(d, (-4, 0), (62, 0)); nom(d, (62, 0), 'x', 2.0, 0)
fx(d, (0, 4), (0, -40)); nom(d, (0, -40), 'z', -2.6, 1.0, 'end')
nom(d, (0, 0), 'O', -1.6, 2.6, 'end')
M1, th, l = (18, 0), .72, 34
M2 = (M1[0] + l * sin(th), -l * cos(th))
ligne(d, M1, M2); disque(d, M1, 1.3); disque(d, M2, 1.7)
ligne(d, M1, (M1[0], -l), True)
arc(d, M1, 11, -PI / 2, -PI / 2 + th, 'θ', 3.0)
nom(d, M1, 'M_1', 0, 3.6); nom(d, M2, 'M_2', 3.0, -.4, 'start')
nom(d, ((M1[0] + M2[0]) / 2, (M1[1] + M2[1]) / 2), 'l', 2.4, 1.0, 'start')
pesanteur(d, 58, -8, 12)
d.save('M11_1_enon_img1', F)

# M11.2 : ressort, poulie mobile et fil
d = Dessin()
hachures(d, -9, 9, 50, 1); nom(d, (0, 50), 'O', 3.6, -3.4)
ressort(d, (0, 50), (0, 30), 8, 2.0); nom(d, (0, 40), 'k', 4.4, 0, 'start')
ligne(d, (0, 30), (0, 21))
cercle(d, (0, 21), 8); disque(d, (0, 21), 1.3); nom(d, (0, 21), 'M_1', 4.2, -3.0)
ligne(d, (-8, 21), (-8, -8)); disque(d, (-8, -8), 1.7); nom(d, (-8, -8), 'M_2', 4.6, -.6)
ligne(d, (8, 21), (8, -4)); hachures(d, 3, 13, -4, -1)
fx(d, (-24, -14), (-24, 56)); nom(d, (-24, 56), 'z', -2.4, -1.0, 'end')
ligne(d, (-24, 21), (-1.6, 21), True); nom(d, (-24, 21), 'z_1', -1.8, 0, 'end')
ligne(d, (-24, -8), (-10, -8), True); nom(d, (-24, -8), 'z_2', -1.8, 0, 'end')
pesanteur(d, 22, 36, 12)
d.save('M11_2_enon_img1', F)

# M11.3 : carré tournant autour du sommet A
d = Dessin()
h = 18.0
A, B, C, D, G = (10, 34), (10 - h, 34 - h), (10, 34 - 2 * h), (10 + h, 34 - h), (10, 34 - h)
for p, q in ((A, B), (B, C), (C, D), (D, A)):
    barre(d, p, q)
ligne(d, A, C, True); ligne(d, B, D, True)
for p in (A, B, C, D):
    disque(d, p, 1.7)
disque(d, G, .9)
nom(d, A, 'A', 0, 3.8); nom(d, B, 'B', -3.8, -.4, 'end'); nom(d, C, 'C', 0, -5.0); nom(d, D, 'D', 3.8, -.4, 'start')
nom(d, G, 'G', 2.8, 2.0); nom(d, ((A[0] + B[0]) / 2, (A[1] + B[1]) / 2), 'l', -2.6, 1.0, 'end')
rotation(d, A, 9, PI * 1.30, PI * 1.66); nom(d, (A[0] + 9, A[1] - 7), 'ω', 1.6, 0, 'start', kc.ORIENT)
fx(d, (-24, -8), (-10, -8)); fx(d, (-24, -8), (-24, 6)); nom(d, (-10, -8), 'x', 1.6, 0); nom(d, (-24, 6), 'y', -2.2, 0, 'end')
nom(d, (-24, -8), 'O', -1.6, -3.0, 'end')
d.save('M11_3_enon_img1', F)

# M11.4 : altitude du barycentre du sable
d = Dessin()
fx(d, (-4, 0), (70, 0)); fx(d, (0, -3), (0, 40)); nom(d, (70, 0), 't', 1.8, 0); nom(d, (0, 40), 'z_G', 2.4, 0, 'start')
nom(d, (0, 0), 'O', -1.8, -3.2, 'end')


def zg(t):
    if t <= 0:
        return 32.0
    if t <= 12:
        return 32.0 - .025 * t * t
    if t <= 46:
        return 28.4 - .6 * (t - 12)
    if t <= 58:
        return 8.0 - .6 * (t - 46) + .025 * (t - 46) ** 2
    return 4.4


courbe(d, lambda t: (t, zg(t)), 0, 68)
for t in (12, 46, 58):
    ligne(d, (t, 0), (t, zg(t)), True)
nom(d, (6, 0), '`début`', 0, -4.0); nom(d, (29, 0), '`régime établi`', 0, -4.0); nom(d, (52, 0), '`fin`', 0, -4.0)
d.save('M11_4_cor_img1', F)


# M11.6 et M11.9 : hyperboles de diffusion
def hyperbole(dev, b):
    """Branche répulsive : particule venue de la droite à la distance b de l'axe, déviée de dev."""
    phi = (PI - dev) / 2
    e = 1 / sin(dev / 2)
    p = b / (sin(dev / 2) / cos(dev / 2))
    def r(th):
        return p / (e * cos(th - phi) - 1)
    pts = []
    for k in range(1, 3000):
        th = (PI - dev) * k / 3000
        x, y = r(th) * cos(th), r(th) * sin(th)
        pts.append((x, y))
    return pts, r, phi, e, p


def diffusion(nom_fichier, avec_axe):
    d = Dessin()
    dev, b = .72, 13.0
    pts, r, phi, e, p = hyperbole(dev, b)
    vis = [(x, y) for x, y in pts if -46 <= x <= 50 and y <= 46]
    trace(d, [(x, -y) for x, y in vis], 'acier')
    fx(d, (-48, 0), (58, 0)); fx(d, (0, -8), (0, 48)); nom(d, (58, 0), 'X', 0, -3.6); nom(d, (0, 48), 'Y', 2.6, -1.0, 'start')
    nom(d, (0, 0), 'O', 1.8, -3.6, 'start'); disque(d, (0, 0), 1.2)
    ligne(d, (0, b), (52, b), True)
    S = (50 * cos(PI - dev), 50 * sin(PI - dev))
    ligne(d, (0, 0), S, True)
    arc(d, (0, 0), 17, PI, PI - dev, 'D', 2.8)
    cote(d, (46, 0), (46, b), 'b', 'd')
    vect(d, (38, b), (28, b), kc.PRUNE); nom_vecteur(d, (32, b), 'v_o', dy=3.6)
    if avec_axe:
        rm = r(phi)
        T = (rm * cos(phi), rm * sin(phi))
        Q = (34 * cos(phi), 34 * sin(phi))
        I = (b * cos(phi) / sin(phi), b)
        ligne(d, I, (I[0] + 46 * cos(PI - dev), I[1] + 46 * sin(PI - dev)), True)
        ligne(d, (0, 0), Q, True); disque(d, T, 1.0); nom(d, T, 'S', 2.2, 1.6, 'start')
        arc(d, (0, 0), 9, 0, phi, 'φ', 2.6)
    d.save(nom_fichier, F)


diffusion('M11_6_enon_img1', False)
diffusion('M11_6_cor_img1', True)

# M11.9 : la loi de Rutherford (particule venue de la gauche, repartant à l'angle φ)
dev, b = 1.15, 10.0
pts, r, phi, e, p = hyperbole(dev, b)
vis = [(-x, y) for x, y in pts if -46 <= -x <= 40 and y <= 44]


def fond(d):
    trace(d, [(x, -y) for x, y in vis], 'acier')
    fx(d, (-48, 0), (48, 0)); nom(d, (48, 0), 'x', 0, -3.6)
    disque(d, (0, 0), 1.2); nom(d, (0, 0), 'O', 1.2, -3.8, 'start')
    ligne(d, (-48, b), (6, b), True)
    vect(d, (-36, b), (-25, b), kc.PRUNE); nom_vecteur(d, (-31, b), 'v_o', dy=3.6)


d = Dessin()
fond(d)
cote(d, (-41, 0), (-41, b), 'b', 'd')
ligne(d, (0, 0), (44 * cos(dev), 44 * sin(dev)), True)
arc(d, (0, 0), 13, 0, dev, 'φ', 2.6)
d.save('M11_9_enon_img1', F)

d = Dessin()
fond(d)
axe_ = (PI + dev) / 2
ligne(d, (0, 0), (40 * cos(axe_), 40 * sin(axe_)), True)
nom(d, (40 * cos(axe_), 40 * sin(axe_)), 'Δ', -1.6, 2.2)
# point M de la branche, avant le point le plus proche
M = min(vis, key=lambda q: abs(math.atan2(q[1], q[0]) - (axe_ + .42)))
psiM = math.atan2(M[1], M[0])
fx(d, (0, 0), M); disque(d, M, 1.2); nom(d, M, 'M', -2.6, 1.8)
nom(d, (M[0] * .66, M[1] * .66), 'r', -2.4, -.8)
arc(d, (0, 0), 14, axe_, psiM, 'ψ', 2.8)
d.save('M11_9_cor_img1', F)

planche(F, os.path.join(os.environ.get('TEMP', ICI), 'planche_M11.png'))
print('figures écrites')
