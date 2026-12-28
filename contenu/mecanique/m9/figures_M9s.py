"""Schémas des exercices M9.26 et M9.30."""
import io, os

ICI = os.path.dirname(os.path.abspath(__file__))
# Les outils de tracé sont ceux des schémas du chapitre M9.
_source = io.open(os.path.join(ICI, 'figures_M9.py'), encoding='utf-8').read()
exec(_source.split('# M9.1 : ascenseur')[0])
F = os.path.join(ICI, 'figures')
colorer(globals(), vecteurs=('P', 'N', 'T', 'g', 'F_{ie}'), vitesses=(), materiels=('M',))


def poly(d, pts, couleur, ep=None):
    c = [pt(*q) for q in pts]
    d.brut(kc.poly(c, color=couleur, width=ep or kc.TC), *c)


# M9.26 : sphère sur le plan incliné
d = Dessin()
al = .42
ux = (cos(al), -sin(al)); uy = (-sin(al), -cos(al))
L, R = 70.0, 9.0
A = (0.0, L * sin(al)); B = (L * cos(al), 0.0)
solide(d, A, B, (0, 0))
ligne(d, (-6, 0), (L * cos(al) + 6, 0))
arc(d, B, 15, PI, PI - al, 'α', 3.0)
I = (A[0] + 24 * ux[0], A[1] + 24 * ux[1])
G = (I[0] - R * uy[0], I[1] - R * uy[1])
cercle(d, G, R, plein=False)
disque(d, G, .6); nom(d, G, 'G', 2.4, 2.2, 'start'); disque(d, I, .6); nom(d, I, 'I', -.6, -3.2)
O = (G[0] - 17 * ux[0], G[1] - 17 * ux[1])
disque(d, O, .6); nom(d, O, 'O', -2.4, 1.6, 'end')
X = (G[0] + 30 * ux[0], G[1] + 30 * ux[1])
fx(d, O, X); nom(d, X, 'x', 1.4, -1.4, 'start')
Y = (O[0] + 13 * uy[0], O[1] + 13 * uy[1])
fx(d, O, Y); nom(d, Y, 'y', -2.0, -1.0, 'end')
Z = (66, 40)
cercle(d, Z, 2.0); ligne(d, (Z[0] - 1.4, Z[1] - 1.4), (Z[0] + 1.4, Z[1] + 1.4)); ligne(d, (Z[0] - 1.4, Z[1] + 1.4), (Z[0] + 1.4, Z[1] - 1.4))
nom(d, Z, 'z', 3.8, 0, 'start')
pesanteur(d, 54, 42, 13)
d.save('M9_26_enon_img1', F)

# M9.30, énoncé : coupe du rotor
d = Dessin()
a, H = 26.0, 40.0
solide(d, (a, 0), (a + 2.4, 0), (a + 2.4, H), (a, H))
solide(d, (-a, 0), (-a - 2.4, 0), (-a - 2.4, H), (-a, H))
ligne(d, (-a, -8), (a, -8), True); nom(d, (0, -8), '`plancher retiré`', 0, -3.2)
ligne(d, (0, -12 + 4), (0, H + 10), True)
rotation(d, (0, H + 5), 4.0, -2.6, .9)
d.texte(6.8, -(H + 5) + 1.0, 'Ω', 'start', kc.ORIENT)
M = (a - 1.35, H * .5)
disque(d, M, 1.7); nom(d, M, 'M', -3.4, 0, 'end')
cote(d, (0, H * .5 - 8), (a, H * .5 - 8), 'a', 'b')
pesanteur(d, a + 12, H - 6, 13)
d.save('M9_30_enon_img1', F)

# M9.30, corrigé : forces dans le référentiel tournant
d = Dessin()
solide(d, (0, -22), (2.4, -22), (2.4, 24), (0, 24))
M = (-1.35, 0)
ligne(d, (-44, -22), (-44, 24), True)
vect(d, M, (-28, 0)); nom_vecteur(d, (-24, 0), 'N', 0, 3.0)
vect(d, M, (25.3, 0)); nom_vecteur(d, (20, 0), 'F_{ie}', 0, 3.2, couleur=kc.VIEUX_ROSE)
vect(d, M, (M[0], 15)); nom_vecteur(d, (M[0], 14), 'T', -3.4, 0, 'end')
vect(d, M, (M[0], -15)); nom_vecteur(d, (M[0], -14), 'P', -3.4, 0, 'end')
disque(d, M, 1.7); nom(d, M, 'M', -2.8, -3.4, 'end')
fx(d, (-44, -22), (-34, -22)); nom_vecteur(d, (-34, -22), 'u_r', 1.6, 0, 'start', couleur='#000')
fx(d, (-44, -22), (-44, -12)); nom_vecteur(d, (-44, -12), 'u_z', -1.8, 0, 'end', couleur='#000')
d.save('M9_30_cor_img1', F)

# M9.30, corrigé : la balle vue de dessus (écart des angles agrandi)
d = Dessin()
a = 30.0
th0 = math.acos(.70)          # angle de rotation de la balle, agrandi pour la lisibilité
r0 = a * .70
thP = th0 + .22
orbite(d, (0, 0), a)
poly(d, [(r0 * cos(t), r0 * sin(t)) for t in [thP * i / 60 for i in range(61)]], kc.VIEUX_ROSE, .3)
disque(d, (0, 0), .7); nom(d, (0, 0), 'O', -2.4, -2.0, 'end')
B0 = (r0, 0); B1 = (r0, r0 * math.tan(th0))
ligne(d, (0, 0), (a, 0), True); ligne(d, (0, 0), B1, True)
vect(d, B0, B1, kc.ACIER)
disque(d, B0, 1.0); disque(d, B1, 1.0)
nom(d, B0, '`balle lâchée`', 1.0, -3.4)
nom(d, B1, '`impact`', 2.4, 2.2, 'start')
P1 = (a * cos(thP), a * sin(thP))
ligne(d, (0, 0), P1, True)
disque(d, P1, 1.7); nom(d, P1, 'M', 0, 4.2)
disque(d, (a, 0), .7); nom(d, (a, 0), 'M `au lâcher`', 2.4, 0, 'start')
arc(d, (0, 0), 8, 0, th0, 'φ', 2.8)
nom(d, (.72 * r0, 0), 'r_o', 0, 2.4)
nom(d, (.55 * P1[0], .55 * P1[1]), 'a', -2.4, 1.2)
d.save('M9_30_cor_img2', F)
print('figures écrites')
