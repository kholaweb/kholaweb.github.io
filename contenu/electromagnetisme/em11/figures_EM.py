"""Schémas des exercices EM11 (11.6 et 11.7 n'en ont pas, comme les originaux)."""
import io, os

ICI = os.path.dirname(os.path.abspath(__file__))
_source = io.open(os.path.join(ICI, '..', '..', 'mecanique', 'm9', 'figures_M9.py'), encoding='utf-8').read()
exec(_source.split('# M9.1 : ascenseur')[0])
F = os.path.join(ICI, 'figures')


def metal(d, x0, y0, x1, y1, face):
    """Bloc conducteur hachuré ; face : côté ('g', 'd', 'h', 'b') tracé en trait épais."""
    y = y0
    pas = 3.2
    k = y0 - (x1 - x0)
    while k < y1:
        a = max(k, y0); b = min(k + (x1 - x0), y1)
        if b > a:
            ligne(d, (x0 + a - k, a), (x0 + b - k, b))
        k += pas
    bords = {'g': ((x0, y0), (x0, y1)), 'd': ((x1, y0), (x1, y1)), 'h': ((x0, y1), (x1, y1)), 'b': ((x0, y0), (x1, y0))}
    barre(d, *bords[face])


def rentrant(d, p, r=2.0):
    d.brut(kc.circle(pt(*p), r, width=.25), pt(p[0] - r, p[1] - r), pt(p[0] + r, p[1] + r))
    k = r * .7
    ligne(d, (p[0] - k, p[1] - k), (p[0] + k, p[1] + k)); ligne(d, (p[0] - k, p[1] + k), (p[0] + k, p[1] - k))


def sortant(d, p, r=2.0):
    d.brut(kc.circle(pt(*p), r, width=.25), pt(p[0] - r, p[1] - r), pt(p[0] + r, p[1] + r))
    d.brut(kc.point(pt(*p), 1.2), pt(*p))


# ------------------------------------------------------------- EM11.1
d = Dessin()
metal(d, -8, -5, 56, 0, 'h'); metal(d, -8, 26, 56, 31, 'b')
fx(d, (-8, 0), (64, 0)); nom(d, (64, 0), 'x', 2.4, 0)
fx(d, (0, -10), (0, 40)); nom(d, (0, 40), 'z', 2.8, -.4)
rentrant(d, (0, 0)); nom(d, (0, 0), 'y', -4.0, 3.6); nom(d, (0, 0), 'O', 3.4, 3.6)
nom(d, (0, 26), 'a', -3.0, -3.4)
vect(d, (20, 13), (38, 13)); nom_vecteur(d, (38, 13), 'k', 2.8, .6, couleur=kc.VIEUX_ROSE)
nom(d, (46, 26), 'conducteur parfait', 0, 8.0)
d.save('EM11_1_enon_img1', F)

# ------------------------------------------------------------- EM11.2
d = Dessin()
metal(d, -8, -10, 0, 28, 'd'); metal(d, 40, -10, 48, 28, 'g')
fx(d, (-12, 0), (58, 0)); nom(d, (58, 0), 'x', 2.4, 0)
fx(d, (0, -12), (0, 36)); nom(d, (0, 36), 'y', 2.8, -.4)
sortant(d, (0, 0)); nom(d, (0, 0), 'z', 3.0, 3.8); nom(d, (0, 0), 'O', 3.4, -4.0)
nom(d, (40, 0), 'a', -2.6, -4.0)
nom(d, (20, 22), 'vide', 0, 0)
d.save('EM11_2_enon_img1', F)

# ------------------------------------------------------------- EM11.3 : champs à une date donnée
d = Dessin()
lam, A = 40.0, 13.0
wt = PI / 4
metal(d, 0, -20, 7, 22, 'g')
fx(d, (-66, 0), (14, 0)); nom(d, (14, 0), 'x', 2.4, 0)
fx(d, (0, -22), (0, 28))
k = 2 * PI / lam
courbe(d, lambda x: (x, A * sin(k * x) * sin(wt) * 1.3), -60, 0, couleur=0)
courbe(d, lambda x: (x, -A * cos(k * x) * cos(wt) * 1.3), -60, 0, couleur=1)
nom(d, (-lam * .75, A * .92), 'E', 0, 3.2)
nom(d, (-lam, -A * .92), 'cB', 6.0, -3.4)
for p, s in ((-lam / 2, '−λ/2'), (-lam, '−λ')):
    ligne(d, (p, -19.0), (p, 1.0), True); nom(d, (p, -19.0), s, 0, -3.6)
d.save('EM11_3_cor_img1', F)

# ------------------------------------------------------------- EM11.4 : géométrie
d = Dessin()
metal(d, -26, -20, -19, 22, 'd'); metal(d, 19, -20, 26, 22, 'g')
fx(d, (-32, 0), (36, 0)); nom(d, (36, 0), 'x', 2.4, 0)
fx(d, (0, -24), (0, 30)); nom(d, (0, 30), 'y', 2.8, -.4)
sortant(d, (0, 0)); nom(d, (0, 0), 'z', -3.6, 3.8); nom(d, (0, 0), 'O', 3.4, 3.8)
nom(d, (-19, 0), '−d/2', 5.6, -4.0); nom(d, (19, 0), 'd/2', -4.4, -4.0)
d.save('EM11_4_enon_img1', F)

# ------------------------------------------------------------- EM11.4 : graphes
d = Dessin()
e = 14.0
def axes_g(x0, ny):
    fx(d, (x0, 0), (x0 + 4 * e, 0)); nom(d, (x0 + 4 * e, 0), 'ω', 2.6, 0)
    fx(d, (x0, 0), (x0, 3.6 * e)); nom(d, (x0, 3.6 * e), ny, 2.0, 2.4)
    ligne(d, (x0 + e, 0), (x0 + e, -1.0)); nom(d, (x0 + e, 0), 'ω_n', 0, -4.0)
axes_g(0, 'k')
courbe(d, lambda w: (w * e, sqrt(max(w * w - 1, 0)) * e), 1.0, 3.5, couleur=0)
ligne(d, (0, 0), (3.4 * e, 3.4 * e), True); nom(d, (3.4 * e, 3.4 * e), 'ω/c', -5.0, 1.0)
x0 = 76.0
axes_g(x0, 'v')
courbe(d, lambda w: (x0 + w * e, min(w / sqrt(w * w - 1), 3.4) * e), 1.046, 3.7, couleur=0)
courbe(d, lambda w: (x0 + w * e, sqrt(max(1 - 1 / (w * w), 0)) * e), 1.0, 3.7, couleur=1)
ligne(d, (x0, e), (x0 + 3.8 * e, e), True); nom(d, (x0, e), 'c', -3.0, 0)
ligne(d, (x0 + e, 0), (x0 + e, 3.4 * e), True)
nom(d, (x0 + 1.6 * e, 1.6 * e), 'v_φ', 1.0, 1.6)
nom(d, (x0 + 2.2 * e, .6 * e), 'v_g', 1.0, -.6)
d.save('EM11_4_cor_img1', F)

# ------------------------------------------------------------- EM11.5 : zigzag
d = Dessin()
a, pas = 28.0, 24.0
metal(d, -4, -6, 108, 0, 'h'); metal(d, -4, a, 108, a + 6, 'b')
fx(d, (-4, 0), (118, 0)); nom(d, (118, 0), 'z', 2.4, 0)
fx(d, (-10, -8), (-10, a + 12)); nom(d, (-10, a + 12), 'x', 2.8, -.4)
ligne(d, (-11, 0), (-9, 0)); nom(d, (-10, 0), '0', -3.2, 0)
ligne(d, (-11, a), (-9, a)); nom(d, (-10, a), 'a', -3.2, 0)
pts = [(0, 0), (pas, a), (2 * pas, 0), (3 * pas, a), (4 * pas, 0)]
for p, q in zip(pts, pts[1:]):
    rayon(d, p, q, .62)
nom_vecteur(d, (.62 * pas, .62 * a), 'k', -3.0, 1.6, couleur=kc.VIEUX_ROSE)
th = math.atan2(a, pas)
ligne(d, (0, 0), (18, 0))
arc(d, (0, 0), 9.0, 0, th); nom(d, add((0, 0), u(th / 2), 12.0), 'θ')
# champ magnétique de chacune des deux ondes, perpendiculaire à k, et sa composante suivant z
for base, sens in (((2 * pas + .35 * pas, .35 * a), 1), ((3 * pas + .45 * pas, .55 * a), -1)):
    bout = (base[0] - 11.0 * sin(th), base[1] + sens * 11.0 * cos(th))
    pied = (bout[0], base[1])
    vect(d, base, bout, kc.ACIER); nom_vecteur(d, bout, 'B', -2.0, sens * 2.2)
    vect(d, base, pied, kc.ACIER); ligne(d, pied, bout, True); nom(d, pied, 'B_z', -3.4, -sens * .8, couleur=kc.ACIER)
d.save('EM11_5_cor_img1', F)

planche(F, os.path.join(os.environ.get('TEMP', ICI), 'planche_EM11.png'))
print('figures écrites')
