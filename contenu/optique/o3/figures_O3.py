"""Schémas des exercices O3.1, O3.3 et O3.4."""
import io, os

ICI = os.path.dirname(os.path.abspath(__file__))
# Les outils de tracé sont ceux des schémas du chapitre M9.
_source = io.open(os.path.join(ICI, '..', '..', 'mecanique', 'm9', 'figures_M9.py'), encoding='utf-8').read()
exec(_source.split('# M9.1 : ascenseur')[0])
F = os.path.join(ICI, 'figures')


def rayon(d, p, q, t=.55, pointille=False):
    m = (p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1]))
    if pointille:
        ligne(d, p, q, True)
    else:
        fx(d, p, m)
        ligne(d, m, q)


def miroir(d, x, h, cote, trou=0.0):
    """Miroir plan représentatif en x, demi-hauteur h ; cote = -1 si le centre est à gauche."""
    if trou:
        ligne(d, (x, trou), (x, h)); ligne(d, (x, -h), (x, -trou))
    else:
        ligne(d, (x, -h), (x, h))
    ligne(d, (x, h), (x + 2.6 * cote, h + 2.6)); ligne(d, (x, -h), (x + 2.6 * cote, -h - 2.6))


# ------------------------------------------------------------- O3.1 : télescope Cassegrain
d = Dessin()
a, f1, H = 46.0, 55.2, 18.0
S1, S2, F1 = a, 0.0, a - f1
ligne(d, (-30, 0), (a + 10, 0), True)
miroir(d, S1, 22, -1, trou=8.5)
miroir(d, S2, 8, -1)
y2 = H * (S2 - F1) / f1
for s in (1, -1):
    rayon(d, (-28, s * H), (S1, s * H), .3)
    rayon(d, (S1, s * H), (S2, s * y2), .45)
    ligne(d, (S2, s * y2), (F1, 0), True)
    rayon(d, (S2, s * y2), (S1, 0), .5)
disque(d, (F1, 0), .6)
nom(d, (F1, 0), 'F_1', -1.0, -3.4)
nom(d, (S1, 0), 'S_1', 3.4, 2.6); nom(d, (S2, 0), 'S_2', -3.2, -3.8)
nom(d, (S1, 24.6), 'M_1', 3.6, 0); nom(d, (S2, 10.6), 'M_2', 3.0, 0)
cote(d, (S2, -27), (S1, -27), 'a', 'b')
d.save('O3_1_cor_img1', F)

# ------------------------------------------------------------- O3.3 : miroirs concentriques
d = Dessin()
k = 5.6
R1, R2 = 8.7 * k, 4.7 * k
O, S2, S1 = (0, 0), (R2, 0), (R1, 0)
ligne(d, (-14, 0), (R1 + 10, 0), True)
for R, amin, amax in ((R1, .11, .34), (R2, 0.0, .30)):
    if amin:
        arc_pts(d, O, R, amin, amax); arc_pts(d, O, R, -amax, -amin)
    else:
        arc_pts(d, O, R, -amax, amax)
for s in (1, -1):
    ligne(d, O, (R1 * cos(.34), s * R1 * sin(.34)), True)
disque(d, O, .7)
nom(d, O, 'O', 0, -3.2); nom(d, S2, 'S_2', 2.8, -3.0); nom(d, S1, 'S_1', 3.0, -3.0)
nom(d, (R1 * cos(.34), R1 * sin(.34)), 'M_1', 4.0, 1.4); nom(d, (R2 * cos(.30), R2 * sin(.30)), 'M_2', -1.0, 3.6)
fx(d, (R1 - 8, R1 * sin(.34) + 4), (R1 + 4, R1 * sin(.34) + 4)); nom(d, (R1 - 2, R1 * sin(.34) + 4), 'x', 0, 2.6)
d.save('O3_3_enon_img1', F)


# ------------------------------------------------------------- O3.4 : points d'un rayon incident
K, X2, R = .24, -58.0, 40.0


def inc(x):
    return (x, K * (x - X2))


def figure(nom_fig, concave, images):
    d = Dessin()
    C = -R if concave else R
    Fo = C / 2
    q = 1 / (2 / R - 1 / -X2) if concave else 1 / (-2 / R - 1 / -X2)
    x2p = -q
    p5 = inc(0.0)

    def refl(x):
        return (x, p5[1] * (x - x2p) / (-x2p))

    g = -68.0
    dr = 16.0 if concave else 48.0
    ligne(d, (g, 0), (dr + 2, 0))
    fx(d, (dr - 4, 0), (dr + 4, 0))
    nom(d, (dr + 4, 0), 'x', 2.2, 0)
    ht = 26.0 if (images and not concave) else 22.0
    miroir(d, 0.0, ht, -1 if concave else 1)
    for x in (C, Fo):
        ligne(d, (x, -ht), (x, ht), True)
    rayon(d, inc(g), p5, .2)
    ligne(d, p5, inc(dr), True)
    disque(d, p5, .7)
    pts = {'2': (X2, 0), '3': inc(C), '4': inc(Fo), '5': p5}
    nom(d, inc(g), '1', -2.2, -1.0)
    nom(d, inc(dr), '6', 2.2, 1.0)
    for n, p in pts.items():
        disque(d, p, .7)
        dy = 2.8 if n in '24' else 2.8
        dx = -1.6
        if n == '5':
            dx, dy = (2.4, -2.4) if concave else (-.4, 3.2)
        nom(d, p, n, dx, dy)
    nom(d, (0, 0), 'S', 2.4, -2.8); nom(d, (C, 0), 'C', -2.4 if concave else 2.4, -2.8); nom(d, (Fo, 0), 'F', 2.4, -2.8 if concave else 2.8)
    if images:
        # axe secondaire parallèle au rayon incident
        ligne(d, (C - 16 if concave else -12, K * ((C - 16 if concave else -12) - C)),
              (C + 30 if concave else C + 4, K * ((C + 30 if concave else C + 4) - C)), True)
        if concave:
            rayon(d, p5, refl(-66), .8)
            ligne(d, p5, refl(12), True)
            e = [("1′", (Fo, K * (Fo - C)), -3.4, 1.6), ("2′", (x2p, 0), 2.6, -2.8), ("3′", refl(C), -2.4, -2.6)]
        else:
            rayon(d, p5, refl(-34), .6)
            ligne(d, p5, refl(C), True)
            e = [("1′", (Fo, K * (Fo - C)), 2.6, -2.8), ("2′", (x2p, 0), 2.4, 2.8), ("3′", refl(C), 2.8, -.6)]
        for n, p, dx, dy in e:
            disque(d, p, .9)
            nom(d, p, n, dx, dy)
    d.save(nom_fig, F)


figure('O3_4_enon_img1', True, False)
figure('O3_4_cor_img1', True, True)
figure('O3_4_cor_img2', False, True)

planche(F, os.path.join(os.environ.get('TEMP', ICI), 'planche_O3.png'))
print('figures écrites')
