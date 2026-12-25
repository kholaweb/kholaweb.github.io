"""Schémas des exercices MF7.1 à MF7.5 (MF5 n'a pas de schéma, comme l'original)."""
import io, os

ICI = os.path.dirname(os.path.abspath(__file__))
_source = io.open(os.path.join(ICI, '..', 'm9', 'figures_M9.py'), encoding='utf-8').read()
exec(_source.split('# M9.1 : ascenseur')[0])
F = os.path.join(ICI, 'figures')
radians = math.radians


def angle(d, o, r, a0, a1, s, ecart=2.4):
    arc(d, o, r, a0, a1)
    nom(d, add(o, u((a0 + a1) / 2), r + ecart), s)


def poche(d, pts):
    """Zone de liquide, hachurée en pointillés obliques."""
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    def dedans(x, y):
        c = False
        for i in range(len(pts)):
            (x1, y1), (x2, y2) = pts[i], pts[(i + 1) % len(pts)]
            if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1:
                c = not c
        return c
    y = min(ys) + 2.0
    k = 0
    while y < max(ys):
        x = min(xs) + 2.0 + (k % 2) * 3.0
        while x < max(xs):
            if dedans(x - .8, y - .8) and dedans(x + .8, y + .8):
                ligne(d, (x - .8, y - .8), (x + .8, y + .8))
            x += 6.0
        y += 4.0
        k += 1


# ------------------------------------------------------------- MF7.1 : entonnoir
d = Dessin()
H, h = 12.0, 3.2
for s in (1, -1):
    ligne(d, (0, s * H), (40, s * H))
    ligne(d, (36, s * (H + 4)), (40, s * H))           # lèvre de l'entonnoir
    ligne(d, (40, s * H), (52, s * h))
    ligne(d, (52, s * h), (62, s * h))
ligne(d, (-4, 0), (68, 0), True)
vect(d, (6, 4.5), (22, 4.5), kc.PRUNE); nom_vecteur(d, (14, 4.5), 'v_0', dy=3.6)
cote(d, (4, -H), (4, H), '', 'g'); nom(d, (4, -5), 'S', 3.0, 0)
cote(d, (66, -h), (66, h), 's', 'd')
fx(d, (26, -H - 6), (38, -H - 6)); nom(d, (38, -H - 6), 'x', 2.6, .4)
d.save('MF7_1_enon_img1', F)

# ------------------------------------------------------------- MF7.2 : réservoir
d = Dessin()
haut, S2, s2 = 34.0, 9.0, 3.6
poche(d, [(-34, 0), (-34, haut), (0, haut), (0, S2), (22, s2), (22, 0)])
ligne(d, (-34, 0), (22, 0)); ligne(d, (-34, 0), (-34, haut + 8)); ligne(d, (0, S2), (0, haut + 8))
ligne(d, (-34, haut), (0, haut)); ligne(d, (0, S2), (22, s2))
ligne(d, (22, s2), (32, s2), True); ligne(d, (22, 0), (32, 0), True)
cote(d, (-26, 0), (-26, haut), 'h', 'd')
nom(d, (0, 0), 'S', 0, -4.0); nom(d, (22, 0), 's', 0, -4.0)
ligne(d, (0, 0), (0, S2), True); ligne(d, (22, 0), (22, s2), True)
nom(d, (16, 18), 'P_0', 0, 0)
d.save('MF7_2_enon_img1', F)

# ------------------------------------------------------------- MF7.3 : chariot
d = Dessin()
R, th, ep = 30.0, radians(48), 5.0
x0, y0 = 26.0, 22.0
O = (x0, y0 + R)
def arc_r(r):
    arc_pts(d, O, r, -PI / 2, -PI / 2 + th)
arc_r(R + ep / 2); arc_r(R - ep / 2)
sortie = (x0 + R * sin(th), y0 + R * (1 - cos(th)))
xd = sortie[0] + 6
ligne(d, (x0, y0 - ep / 2), (x0, 4)); ligne(d, (x0, 4), (xd, 4)); ligne(d, (xd, 4), (xd, sortie[1]))
cercle(d, (x0 + 7, 2), 2.0); cercle(d, (xd - 7, 2), 2.0)
ligne(d, O, (x0, y0), True)
ligne(d, O, sortie, True)
angle(d, O, 9, -PI / 2, -PI / 2 + th, 'θ', 3.0)
nom(d, ((O[0] + sortie[0]) / 2, (O[1] + sortie[1]) / 2), 'r', 2.6, 1.4)
vect(d, (-4, y0), (x0 - 4, y0), kc.PRUNE); nom_vecteur(d, (8, y0), 'V', dy=3.6)
vect(d, (xd, 14), (xd + 14, 14), kc.PRUNE); nom_vecteur(d, (xd + 14, 14), 'v', dx=2.6, dy=.6)
fx(d, (-6, 0), (xd + 20, 0)); nom(d, (xd + 20, 0), 'x', 2.4, 0)
d.save('MF7_3_enon_img1', F)

# ------------------------------------------------------------- MF7.4 : plaque courbe
d = Dessin()
al = radians(128)
Rc, e = 9.0, 2.2
x1 = 0.0
# jet : partie droite, virage circulaire, sortie
def branche(r_off):
    ligne(d, (-38, r_off), (x1, r_off))
    c = (x1, Rc)
    arc_pts(d, c, Rc - r_off, -PI / 2, al - PI / 2)
    p = (c[0] + (Rc - r_off) * cos(al - PI / 2), c[1] + (Rc - r_off) * sin(al - PI / 2))
    ligne(d, p, add(p, u(al), 26))
    return p
branche(e / 2); ps = branche(-e / 2)
c = (x1, Rc)
a0, a1 = -PI / 2 - .25, al - PI / 2 + .25
for k in range(40):                               # la plaque, en trait épais
    barre(d, add(c, u(a0 + (a1 - a0) * k / 40), Rc + e), add(c, u(a0 + (a1 - a0) * (k + 1) / 40), Rc + e))
vect(d, (-36, 0), (-24, 0), kc.PRUNE); nom_vecteur(d, (-30, 0), 'v', dy=4.0)
pm = (c[0] + Rc * cos(al - PI / 2), c[1] + Rc * sin(al - PI / 2))
q = add(pm, u(al), 14)
vect(d, q, add(q, u(al), 10), kc.PRUNE); nom_vecteur(d, add(q, u(al), 6), "v'", dx=-4.6, dy=-.4)
# axes et angle : la direction de sortie coupe l'axe x
xi = pm[0] - pm[1] / math.tan(al)
ligne(d, (xi, 0), pm, True)
fx(d, (x1, 0), (32, 0)); nom(d, (32, 0), 'x', 2.4, 0)
fx(d, (xi, -8), (xi, 24)); nom(d, (xi, 24), 'y', 2.8, -.6)
angle(d, (xi, 0), 7.0, 0, al, 'α', 2.8)
d.save('MF7_4_enon_img1', F)

# ------------------------------------------------------------- MF7.5 : tuyau en T
d = Dessin()
al = radians(24)
O = (0.0, 0.0)
es = (-sin(al), -cos(al))            # le long de la tige
eb = (cos(al), -sin(al))             # le long de la barre, vers la sortie
a, b, c, w = 44.0, 22.0, 30.0, 2.0
J = add(O, es, a)
def P(s, t):
    return add(add(O, es, s), eb, t)
cercle(d, O, 3.4); disque(d, O, .7)
nom(d, O, 'Δ', 6.4, 1.8); nom(d, O, 'T_1', 0, 6.4)
for t in (w, -w):
    ligne(d, P(3.2, t), P(a - w, t))
ligne(d, P(a - w, w), P(a - w, b)); ligne(d, P(a - w, -w), P(a - w, -b))
ligne(d, P(a + w, -b), P(a + w, b))
ligne(d, P(a - w, -b), P(a + w, -b))
for k in range(8):                                # bouchon plein
    barre(d, P(a - w + k * 2 * w / 8, -b - .8), P(a - w + (k + 1) * 2 * w / 8, -b - .8))
    barre(d, P(a - w + k * 2 * w / 8, -b), P(a - w + (k + 1) * 2 * w / 8, -b))
nom(d, P(a + w, -b + 4), 'T_2', -.5, -4.4)
vect(d, P(a, b + 1.5), P(a, b + 12), kc.PRUNE); nom_vecteur(d, P(a, b + 12), 'v', dx=2.4, dy=.8)
ligne(d, O, (0, -a - 10), True)
angle(d, O, 17, -PI / 2, -PI / 2 - al, 'α', 3.0)
G = P(c, 0)
disque(d, G, .9); nom(d, G, 'G', 4.6, -.4)
cote(d, P(0, -9), P(c, -9), 'c', 'g')
cote(d, P(0, -17), P(a, -17), 'a', 'g')
cote(d, P(a + 9, -b), P(a + 9, b), '2b', 'b')
pesanteur(d, 18, -8)
d.save('MF7_5_enon_img1', F)

planche(F, os.path.join(os.environ.get('TEMP', ICI), 'planche_MF7.png'))
print('figures écrites')
