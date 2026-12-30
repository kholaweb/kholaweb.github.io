"""Schémas des exercices M2.12 et M2.14."""
import io, os

ICI = os.path.dirname(os.path.abspath(__file__))
# Les outils de tracé sont ceux des schémas du chapitre M9.
_source = io.open(os.path.join(ICI, '..', 'm9', 'figures_M9.py'), encoding='utf-8').read()
exec(_source.split('# M9.1 : ascenseur')[0])
F = os.path.join(ICI, 'figures')
colorer(globals(), vecteurs=('P', 'f', 'Π', 'g'), vitesses=('v',), materiels=())
from couleurs import nom_fleche   # noqa: E402


def poly(d, pts, couleur, ep=None, tirets=False):
    c = [pt(*q) for q in pts]
    d.brut(kc.poly(c, color=couleur, width=ep or kc.TC), *c)


# M2.12 : le ballon à deux altitudes
d = Dessin()
hachures(d, -6, 74, 0)
fx(d, (0, 0), (0, 66)); nom(d, (0, 66), 'z', -2.6, -1.0, 'end')
nom(d, (0, 0), 'O', -1.8, 2.8, 'end')
for (cx, cy, r) in ((16, 12, 5), (44, 42, 12)):
    cercle(d, (cx, cy), r, plein=True)
    ligne(d, (cx - r * .45, cy - r * .9), (cx - 1.5, cy - r - 4)); ligne(d, (cx + r * .45, cy - r * .9), (cx + 1.5, cy - r - 4))
    rect(d, cx - 2, cy - r - 7, cx + 2, cy - r - 4)
# forces sur le ballon du haut
vect(d, (44, 42), (44, 62)); nom_vecteur(d, (44, 60), 'Π', 2.0, 0, 'start')
vect(d, (41, 42), (41, 22)); nom_vecteur(d, (41, 24), 'P', -5.5, -1.0, 'end')
vect(d, (48, 42), (48, 31)); nom_vecteur(d, (48, 35), 'f', 2.6, 0, 'start')
disque(d, (44, 42), .6)
vect(d, (62, 36), (62, 50), kc.PRUNE); nom_fleche(d, 64, -43, 'v', kc.PRUNE, 'start')
pesanteur(d, 72, 60, 12)
d.save('M2_12_enon_img1', F)

# M2.12, corrigé : masse d'air déplacée en fonction de l'altitude
d = Dessin()
H, ma, M, z1 = 8.0, 3.6, 3.0, 16.6
ze = z1 + H * math.log(ma / M)
sx, sy = 3.0, 10.0
fx(d, (0, 0), (25 * sx, 0)); nom(d, (25 * sx, 0), 'z', 1.0, 3.4, 'start')
fx(d, (0, 0), (0, 45)); nom(d, (0, 45), '`masse d’air déplacée`', 1.6, 2.2, 'start')
nom(d, (0, 0), 'O', -1.6, -2.6, 'end')
poly(d, [(0, ma * sy), (z1 * sx, ma * sy)], kc.ACIER)
poly(d, [(z * sx, ma * math.exp(-(z - z1) / H) * sy) for z in [z1 + (24 - z1) * i / 60 for i in range(61)]], kc.ACIER)
poly(d, [(0, M * sy), (24 * sx, M * sy)], kc.VIEUX_ROSE)
nom(d, (0, ma * sy), 'm_a', -1.6, .6, 'end'); nom(d, (0, M * sy), 'M', -1.6, -.6, 'end')
ligne(d, (z1 * sx, 0), (z1 * sx, ma * sy), True); ligne(d, (ze * sx, 0), (ze * sx, M * sy), True)
nom(d, (z1 * sx, 0), 'z_1', -1.2, -3.4); nom(d, (ze * sx, 0), 'z_e', 2.2, -3.4)
disque(d, (ze * sx, M * sy), .7)
d.save('M2_12_cor_img1', F)

# M2.14 : palet sur le tapis roulant
d = Dessin()
for x in (6, 74):
    d.brut(kc.circle(pt(x, -6), 6, color='#000', width=.2), pt(x - 6, -12), pt(x + 6, 0))
    disque(d, (x, -6), .6)
ligne(d, (6, 0), (74, 0)); ligne(d, (6, -12), (74, -12))
vect(d, (30, -6), (50, -6), kc.PRUNE); nom_fleche(d, 40, 4.2, 'v', kc.PRUNE, 'middle')
# mur et ressort
ligne(d, (-8, -2), (-8, 14))
for y in (0, 3, 6, 9, 12):
    ligne(d, (-8, y), (-10.4, y - 2))
nom(d, (-8, 14), 'A', -1.8, 0, 'end')
ressort(d, (-8, 4), (46, 4), 10, 2.0)
rect(d, 46, 0, 56, 8); nom(d, (51, 4), 'm', 0, 0)
# axe et abscisse
fx(d, (-2, 17), (78, 17)); nom(d, (78, 17), 'x', 1.8, 0, 'start')
ligne(d, (36, 15.8), (36, 18.2)); nom(d, (36, 17), 'O', 0, 3.4)
ligne(d, (51, 8), (51, 17), True)
vect(d, (36, 13.5), (51, 13.5), kc.ORANGE); d.texte(43.5, -10.0, 'x', 'middle', kc.ORANGE)
d.save('M2_14_enon_img1', F)

# M2.14, corrigé : portrait de phase quand le tapis est lent (v/ω = a/2)
d = Dessin()
a = 30.0; w = 15.0
fx(d, (-6, 0), (58, 0)); nom(d, (58, 0), 'x', 1.6, 2.8, 'start')
fx(d, (0, -20), (0, 24)); nom(d, (0, 24), ('dx/dt', 'ω'), 2.0, 0, 'start')
nom(d, (0, 0), 'O', -1.6, -2.6, 'end')
t1 = math.asin(w / a)
x1 = a * (1 - cos(t1))
arc1 = [(a * (1 - cos(t1 * i / 40)), a * sin(t1 * i / 40)) for i in range(41)]
poly(d, arc1, kc.VIEUX_ROSE)
poly(d, [(x1, w), (a, w)], kc.ORANGE, .5)
cyc = [(a + w * sin(2 * PI * i / 120), w * cos(2 * PI * i / 120)) for i in range(121)]
poly(d, cyc, kc.ACIER)
# sens de parcours
vect(d, arc1[20], arc1[25], kc.VIEUX_ROSE)
vect(d, (x1 + .45 * (a - x1), w), (x1 + .62 * (a - x1), w), kc.ORANGE)
vect(d, (a + w, .5), (a + w, -2.5), kc.ACIER)
vect(d, (a - w, -.5), (a - w, 2.5), kc.ACIER)
ligne(d, (x1, 0), (x1, w), True); ligne(d, (a, -1), (a, w), True); ligne(d, (0, w), (x1, w), True)
disque(d, (a, 0), .5)
nom(d, (x1, 0), 'x_1', 1.0, -3.2, 'start'); nom(d, (a, 0), 'a', 0, -3.2)
nom(d, (0, w), 'v/ω', -1.6, 0, 'end')
disque(d, (0, 0), .7)
d.save('M2_14_cor_img1', F)
print('figures écrites')
