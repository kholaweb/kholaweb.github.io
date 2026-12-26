"""Schémas des exercices MF5.4, MF5.9, MF5.10 et MF5.11 (écoulements visqueux, aérodynamique)."""
import math, os, sys
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, '..', '..', '..', 'scripts'))
import schemas             # noqa: E402,F401  (chemin de kholor_svg)
from couleurs import colorer  # noqa: E402

F = os.path.join(ICI, 'figures')
os.makedirs(F, exist_ok=True)
colorer(globals())
ACIER, PRUNE, ROSE, ORANGE = kc.ACIER, kc.PRUNE, kc.VIEUX_ROSE, kc.ORANGE
EAU = '#D5E3F0'
pi = math.pi


def pt(x, y):
    return (x, -y)


def courbe(d, pts, couleur='#000', largeur=.26, tirets=False):
    c = [pt(*q) for q in pts]
    d.brut(kc.poly(c, color=couleur, width=largeur, dots=tirets), *c)


def trait(d, a, b, couleur='#000', largeur=.2):
    d.brut(kc.line(pt(*a), pt(*b), color=couleur, width=largeur), pt(*a), pt(*b))


def fond(d, couleur, *pts):
    c = [pt(*q) for q in pts]
    d.brut(kc.poly(c + [c[0]], color=couleur, width=.01, fill=couleur), *c)


def rappel(d, a, b):
    d.fil(pt(*a), pt(*b), pointille=True)


def axe(d, a, b):
    d.fleche(pt(*a), pt(*b))


def cote(d, a, b, couleur=ORANGE):
    m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    vect(d, m, b, couleur)
    vect(d, m, a, couleur)


def arc(d, o, r, a0, a1, couleur=ORANGE):
    pts = [(o[0] + r * math.cos(a), o[1] + r * math.sin(a)) for a in [a0 + (a1 - a0) * i / 60 for i in range(61)]]
    courbe(d, pts[:-3], couleur, .25)
    vect(d, pts[-8], pts[-1], couleur)


def rond(d, o, r, fc='#fff'):
    d.brut(kc.ellipse(pt(*o), r, r, color='#000', width=.25, fill=fc), pt(o[0] - r, o[1] - r), pt(o[0] + r, o[1] + r))


# ══ MF5.4 : château d'eau ═══════════════════════════════════════════════
d = Dessin()
cuve = [(-12, 40), (12, 40), (12, 34), (3, 28), (-3, 28), (-12, 34)]
fond(d, EAU, *cuve)
fond(d, EAU, (-3, 0), (3, 0), (3, 28), (-3, 28))
fond(d, EAU, (3, 0), (62, 0), (62, 2.4), (3, 2.4))
courbe(d, [(-12, 43), (-12, 34), (-3, 28), (-3, 0), (62, 0)], '#000', .35)
courbe(d, [(12, 43), (12, 34), (3, 28), (3, 2.4), (62, 2.4)], '#000', .35)
trait(d, (-12, 40), (12, 40), ACIER, .3)
trait(d, (-16, 0), (-3, 0), '#000', .3)
for k in range(5):
    trait(d, (-16 + 2.6 * k, -2), (-14 + 2.6 * k, 0))
vect(d, (38, 7), (47, 7), '#000')
nom_vecteur(d, (43, 7), 'u_z', 0, 3.4)
rappel(d, (12, 40), (22, 40))
cote(d, (17, 1), (17, 40))
nom(d, (17, 20), 'h', -1.6, 0, 'end', ORANGE)
cote(d, (3, -5), (62, -5))
rappel(d, (3, 0), (3, -7))
rappel(d, (62, 0), (62, -7))
nom(d, (32, -5), 'L', 0, -3.0, 'middle', ORANGE)
vect(d, (-22, 24), (-22, 12), PRUNE)
nom_vecteur(d, (-22, 18), 'g', -1.8, 0, 'end', PRUNE)
vect(d, (50, 1.2), (60, 1.2), ACIER)
nom(d, (7.5, 6), 'P_{e}', 0, 0)
disque(d, (5, 1.2), .5)
nom(d, (66, 3.6), 'P_0', 0, 0, 'start')
d.save('MF5_4_enon_img1', F)

d = Dessin()
R = 12.0
fond(d, EAU, (0, -R), (60, -R), (60, R), (0, R))
for y in (-R, R):
    trait(d, (0, y), (60, y), '#000', .45)
courbe(d, [(10, -7), (44, -7), (44, 7), (10, 7), (10, -7)], PRUNE, .3, True)
axe(d, (-6, 0), (72, 0))
nom(d, (72, 0), 'z', 1.4, -.2, 'start')
X0, V = 48.0, 13.0
courbe(d, [(X0 + V * (1 - (y / R) ** 2), y) for y in [-R + 2 * R * i / 60 for i in range(61)]], ROSE, .3)
for y in (-8, -4, 4, 8):
    vect(d, (X0, y), (X0 + V * (1 - (y / R) ** 2), y), ROSE)
trait(d, (X0, -R), (X0, R), '#000', .2)
nom(d, (60, 8), 'v(r)', 2.4, 0, 'start', ROSE)
cote(d, (27, 0), (27, 7))
nom(d, (27, 3.5), 'r', -1.6, 0, 'end', ORANGE)
cote(d, (3, 0), (3, R))
nom(d, (3, 6), 'R', -1.6, 0, 'end', ORANGE)
rappel(d, (10, -R), (10, -19))
rappel(d, (44, -R), (44, -19))
cote(d, (10, -17), (44, -17))
nom(d, (27, -17), 'L', 0, -3.0, 'middle', ORANGE)
d.save('MF5_4_cor_img1', F)

# ══ MF5.9 : bille dans la glycérine ═════════════════════════════════════
d = Dessin()
fond(d, '#F3E7C9', (-14, 0), (14, 0), (14, 44), (-14, 44))
courbe(d, [(-14, 50), (-14, 0), (14, 0), (14, 50)], '#000', .4)
trait(d, (-14, 44), (14, 44), ACIER, .3)
disque(d, (0, 27), 3.0)
nom(d, (0, 27), 'r', 5.0, 0, 'start')
vect(d, (0, 24), (0, 12), ROSE)
nom_vecteur(d, (0, 15), 'v', -2.0, 0, 'end', ROSE)
vect(d, (22, 34), (22, 20), PRUNE)
nom_vecteur(d, (22, 27), 'g', 2.0, 0, 'start', PRUNE)
nom(d, (6, 8), 'ρ_0, η', 0, 0)
d.save('MF5_9_enon_img1', F)

d = Dessin()
kx, ky = 9.0, .9                       # 1 mm2 -> kx mm ; 1 cm/s -> 9 mm
axe(d, (0, 0), (56, 0))
nom(d, (56, 0), 'r^2 `(mm`^2`)`', 0, -8.0, 'end')
axe(d, (0, 0), (0, 52))
nom(d, (0, 52), 'v_1 `(cm s`^{.−1}`)`', 2.0, 0, 'start')
for r2 in range(1, 6):
    trait(d, (r2 * kx, 0), (r2 * kx, -.9))
    nom(d, (r2 * kx, 0), '`%d`' % r2, 0, -3.4)
for v in range(1, 6):
    trait(d, (0, v * kx), (-.9, v * kx))
    nom(d, (0, v * kx), '`%d`' % v, -2.4, 0, 'end')
trait(d, (0, 0), (5.3 * kx, 5.3 * kx * 1.0), ROSE, .25)
for r2, v in ((1.2, 1.18), (1.9, 1.93), (2.7, 2.66), (3.5, 3.55), (4.9, 4.88)):
    disque(d, (r2 * kx, v * kx), .65)
disque(d, (0, 0), .5)
nom(d, (0, 0), 'O', -2.2, -2.6)
d.save('MF5_9_enon_graphe1', F)

# ══ MF5.10 : planeur ════════════════════════════════════════════════════
d = Dessin()
al = math.radians(18)
u = (math.cos(al), -math.sin(al))          # vers l'avant, en descendant
w = (math.sin(al), math.cos(al))           # perpendiculaire, vers le haut
G = (0, 0)
P = lambda a, b: (a * u[0] + b * w[0], a * u[1] + b * w[1])
co = math.radians(8)
Q = lambda a, b: (a * math.cos(co) + b * math.sin(co), -a * math.sin(co) + b * math.cos(co))
profil = [Q(*q) for q in ((8, 0), (6, 1.5), (2, 2.3), (-5, 1.5), (-11, 0), (-4, -.6), (3, -.9), (7, -.6), (8, 0))]
fond(d, kc.FOND_SOLIDE, *profil)
courbe(d, profil, '#000', .3)
rappel(d, G, (34, 0))
rappel(d, G, P(34, 0))
rappel(d, Q(-11, 0), Q(-24, 0))
nom(d, Q(-24, 0), '`corde`', -1.4, -1.6, 'end')
arc(d, G, 27, 0, -al)
nom(d, (27, -3.4), 'α', 2.6, 0, 'start', ORANGE)
vect(d, G, P(19, 0), ROSE)
nom_vecteur(d, P(19, 0), 'v', -1.0, -4.6, 'middle', ROSE)
vect(d, G, P(0, 40), ACIER)
nom_vecteur(d, P(0, 40), 'F_p', 2.0, .6, 'start', ACIER)
vect(d, G, P(-40 * math.tan(al), 0), ACIER)
nom_vecteur(d, P(-40 * math.tan(al), 0), 'F_t', -1.6, 1.2, 'end', ACIER)
vect(d, G, (0, -40 / math.cos(al)), PRUNE)
nom_vecteur(d, (0, -40 / math.cos(al)), 'P', 2.2, 0, 'start', PRUNE)
disque(d, G, .6)
nom(d, G, 'G', -3.0, -4.2)
d.save('MF5_10_enon_img1', F)


def coef(d, p, pieces, dx, dy, ancre):
    """Étiquette dont l'indice z reste en italique, comme dans le texte."""
    x, y = p[0] + dx, -(p[1] + dy) + 1.1
    svg, w = schemas.rich(x, y, pieces, ancre, '#000')
    x0 = x - (w / 2 if ancre == 'middle' else w if ancre == 'end' else 0)
    d.brut(svg, (x0, y - 2.8), (x0 + w, y + 1.2))


def polaires(nomfig, tangentes):
    d = Dessin()
    X = lambda cx: cx * 1000 * 1.5             # 1000 Cx : 1,5 mm
    Y = lambda cz: cz * 30
    axe(d, (0, 0), (X(.048), 0))
    nom(d, (X(.048), 0), '`1000 `C_x', 0, -7.2, 'end')
    axe(d, (0, 0), (0, Y(1.62)))
    coef(d, (0, Y(1.62)), [('C', 'i', False), ('z', 'i', True)], 2.0, 0, 'start')
    for cx in range(10, 41, 10):
        trait(d, (cx * 1.5, 0), (cx * 1.5, -.9))
        nom(d, (cx * 1.5, 0), '`%d`' % cx, 0, -3.4)
    for k in range(1, 8):
        cz = .2 * k
        trait(d, (0, Y(cz)), (-.9, Y(cz)))
        nom(d, (0, Y(cz)), '`%s`' % ('%.1f' % cz).replace('.', ','), -2.2, 0, 'end')
    for k in range(1, 5):
        trait(d, (k * 15, 0), (k * 15, Y(1.4)), '#C4C4C4', .1)
    for k in range(1, 8):
        trait(d, (0, Y(.2 * k)), (X(.045), Y(.2 * k)), '#C4C4C4', .1)
    for cx, cz, c0, haut, coul, lab in ((.022, 1.02, .45, 1.18, ROSE, '`Re = 2,5×10`^5'),
                                        (.007, .83, .35, 1.42, ACIER, '`Re = 3×10`^6')):
        b = cx / (2 * cz * (cz - c0)); a = cx - b * (cz - c0) ** 2
        zs = [.1 + (haut - .1) * i / 120 for i in range(121)]
        courbe(d, [(X(a + b * (z - c0) ** 2), Y(z)) for z in zs], coul, .4)
        nom(d, (X(a + b * (haut - c0) ** 2), Y(haut)), lab, 2.0, -1.0, 'start', coul)
        if tangentes:
            zm = 1.12 if cx > .01 else 1.55
            trait(d, (0, 0), (X(cx * zm / cz), Y(zm)), coul, .2)
            rappel(d, (X(cx), 0), (X(cx), Y(cz)))
            rappel(d, (0, Y(cz)), (X(cx), Y(cz)))
            disque(d, (X(cx), Y(cz)), .7)
    disque(d, (0, 0), .5)
    nom(d, (0, 0), 'O', -2.2, -2.6)
    d.save(nomfig, F)


polaires('MF5_10_enon_graphe1', False)
polaires('MF5_10_cor_graphe1', True)


# ══ MF5.11 : Couette plan ═══════════════════════════════════════════════
def plaques(d):
    fond(d, EAU, (10, 0), (64, 0), (64, 28), (10, 28))
    fond(d, kc.FOND_SOLIDE, (10, -5), (64, -5), (64, 0), (10, 0))
    fond(d, kc.FOND_SOLIDE, (10, 28), (64, 28), (64, 33), (10, 33))
    for y in (0, 28):
        trait(d, (10, y), (64, y), '#000', .4)
    for k in range(20):
        trait(d, (11 + 2.7 * k, -3), (13 + 2.7 * k, -.4))
    vect(d, (64, 30.5), (76, 30.5), ROSE)
    nom_vecteur(d, (76, 30.5), 'v_0', 1.6, -.4, 'start', ROSE)
    axe(d, (0, 0), (80, 0))
    nom(d, (80, 0), 'z', 1.4, -.2, 'start')
    axe(d, (0, 0), (0, 42))
    nom(d, (0, 42), 'x', 2.0, 0, 'start')
    rappel(d, (0, 28), (10, 28))
    nom(d, (0, 28), 'a', -2.2, 0, 'end')
    rond(d, (0, 0), 2.0)
    disque(d, (0, 0), .45)
    nom(d, (0, 0), 'O', -3.8, 1.2, 'end')
    nom(d, (0, 0), 'y', 0, -4.6)


d = Dessin()
plaques(d)
courbe(d, [(34, 12), (41, 12), (41, 18), (34, 18), (34, 12)], '#000', .3)
nom(d, (34, 15), '`d`x', -1.4, 0, 'end')
nom(d, (37.5, 12), '`d`z', 0, -3.0)
vect(d, (56, 22), (56, 9), PRUNE)
nom_vecteur(d, (56, 15.5), 'g', 1.8, 0, 'start', PRUNE)
nom(d, (22, 22), 'ρ, η', 0, 0)
d.save('MF5_11_enon_img1', F)

d = Dessin()
plaques(d)
X0, V = 24.0, 30.0
trait(d, (X0, 0), (X0, 28), '#000', .2)
trait(d, (X0, 0), (X0 + V, 28), ROSE, .35)
for k in range(1, 8):
    y = 3.5 * k
    vect(d, (X0, y), (X0 + V * y / 28, y), ROSE)
nom(d, (X0 + V * .5, 14), 'v(x)', 3.6, -1.6, 'start', ROSE)
d.save('MF5_11_cor_img1', F)
print('figures MF5 écrites')
