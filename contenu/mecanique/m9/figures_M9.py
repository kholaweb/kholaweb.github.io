"""Schémas des exercices M9.1 à M9.22."""
import math, os, sys
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, '..', '..', '..', 'scripts'))
from schemas import Dessin, planche, COURBES   # noqa: E402

F = os.path.join(ICI, 'figures')
PI, cos, sin, exp, sqrt = math.pi, math.cos, math.sin, math.exp, math.sqrt


def trace(d, pts, couleur=0):
    """Ligne continue colorée passant par les points (en mm, ordonnées vers le bas)."""
    ch = 'M ' + ' L '.join('%.3f %.3f' % p for p in pts)
    d.brut('<path d="%s" fill="none" stroke="%s" stroke-width="0.3"/>' % (ch, COURBES[couleur]), *pts)


def courbe(d, f, t0, t1, n=600, couleur=0):
    """Courbe paramétrée f(t) = (x, y) en mm, y compté vers le haut."""
    pts = [f(t0 + (t1 - t0) * k / n) for k in range(n + 1)]
    trace(d, [(x, -y) for x, y in pts], couleur)


def pt(x, y):
    return (x, -y)


def axes(d, x0, x1, y0, y1, nx='x', ny='y', origine=True):
    d.fleche(pt(x0, 0), pt(x1, 0)); d.fleche(pt(0, y0), pt(0, y1))
    d.texte(x1 + 1.0, 3.2, nx, 'start'); d.texte(1.4, -y1 + 1.0, ny, 'start')
    if origine:
        d.texte(-1.4, 3.4, 'O', 'end')


def vecteur(d, p, v, nom=None, cote='h'):
    d.fleche(pt(*p), pt(p[0] + v[0], p[1] + v[1]), nom, cote)


def arc(d, o, r, a0, a1, nom=None, ecart=1.8):
    """Arc de centre o (y vers le haut) entre les angles polaires a0 et a1."""
    p, q = (o[0] + r * cos(a0), o[1] + r * sin(a0)), (o[0] + r * cos(a1), o[1] + r * sin(a1))
    d.brut('<path class="s" d="M %.3f %.3f A %.3f %.3f 0 %d 0 %.3f %.3f"/>'
           % (p[0], -p[1], r, r, 1 if a1 - a0 > PI else 0, q[0], -q[1]), pt(*p), pt(*q))
    if nom:
        m = (a0 + a1) / 2
        d.texte(o[0] + (r + ecart) * cos(m), -(o[1] + (r + ecart) * sin(m)) + 1.1, nom)


def polaire(d, r, th, L=9.0, ortho=True):
    """Point M(r, th), rayon vecteur, angle et base polaire. Rend M."""
    M = (r * cos(th), r * sin(th))
    d.fil((0, 0), pt(*M), pointille=True)
    vecteur(d, M, (L * cos(th), L * sin(th)), 'u_r', 'd')
    if ortho:
        vecteur(d, M, (-L * sin(th), L * cos(th)), 'u_θ', 'h')
    d.point(pt(*M), 'M', 'bd', 1.4)
    return M




def disque(d, p, r=1.3):
    d.brut('<circle cx="%.3f" cy="%.3f" r="%.2f" fill="#000"/>' % (p[0], -p[1], r), pt(p[0] - r, p[1] - r), pt(p[0] + r, p[1] + r))


def cercle(d, o, r, ry=None):
    ry = r if ry is None else ry
    d.brut('<ellipse class="s" cx="%.3f" cy="%.3f" rx="%.3f" ry="%.3f"/>' % (o[0], -o[1], r, ry),
           pt(o[0] - r, o[1] - ry), pt(o[0] + r, o[1] + ry))


def ligne(d, a, b, pointille=False):
    d.fil(pt(*a), pt(*b), pointille=pointille)


def ressort(d, a, b, n=8, l=1.6):
    """Ressort en dents de scie de a à b."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    L = sqrt(dx * dx + dy * dy); ux, uy = dx / L, dy / L; nx, ny = -uy, ux
    debut, fin = .2 * L, .8 * L
    pts = [a, (a[0] + debut * ux, a[1] + debut * uy)]
    for k in range(n):
        s = debut + (fin - debut) * (k + .5) / n
        e = l if k % 2 == 0 else -l
        pts.append((a[0] + s * ux + e * nx, a[1] + s * uy + e * ny))
    pts += [(a[0] + fin * ux, a[1] + fin * uy), b]
    for p, q in zip(pts, pts[1:]):
        ligne(d, p, q)


def pesanteur(d, x, y, h=10):
    d.fleche(pt(x, y), pt(x, y - h)); d.texte(x + 1.4, -y + h / 2, 'g', 'start')




def cote(d, a, b, nom, s='h'):
    """Cote entre deux points : double flèche et nom."""
    m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    d.fleche(pt(*m), pt(*a)); d.fleche(pt(*m), pt(*b))
    dx, dy = {'h': (0, 3.0), 'b': (0, -4.6), 'g': (-2.4, -1.0), 'd': (2.4, -1.0)}[s]
    d.texte(m[0] + dx, -(m[1] + dy) , nom)


def arc_pts(d, o, r, a0, a1, couleur=None):
    pts = [(o[0] + r * cos(a0 + (a1 - a0) * k / 90), o[1] + r * sin(a0 + (a1 - a0) * k / 90)) for k in range(91)]
    if couleur is None:
        for p, q in zip(pts, pts[1:]):
            ligne(d, p, q)
    else:
        trace(d, [(x, -y) for x, y in pts], couleur)


def u(a):
    return (cos(a), sin(a))


def add(p, q, k=1.0):
    return (p[0] + k * q[0], p[1] + k * q[1])


def nom(d, p, s, dx=0.0, dy=0.0, ancre='middle'):
    d.texte(p[0] + dx, -(p[1] + dy) + 1.1, s, ancre)


def barre(d, p, q):
    d.brut('<path d="M %.3f %.3f L %.3f %.3f" fill="none" stroke="#000" stroke-width="0.9" stroke-linecap="round"/>'
           % (p[0], -p[1], q[0], -q[1]), pt(*p), pt(*q))


def hachures(d, x0, x1, y, sens=-1, pas=2.4):
    ligne(d, (x0, y), (x1, y))
    x = x0
    while x + 1.6 <= x1 + .01:
        ligne(d, (x, y), (x + 1.6, y + 1.8 * sens))
        x += pas


def amortisseur(d, x, y0, y1):
    m = (y0 + y1) / 2
    ligne(d, (x, y0), (x, m - 2.5)); ligne(d, (x - 3, m - 2.5), (x + 3, m - 2.5))
    ligne(d, (x - 3, m - 2.5), (x - 3, m + 3.5)); ligne(d, (x + 3, m - 2.5), (x + 3, m + 3.5))
    ligne(d, (x, y1), (x, m + 1)); ligne(d, (x - 2.2, m + 1), (x + 2.2, m + 1))


def fx(d, p, q):
    d.fleche(pt(*p), pt(*q))


def rect(d, x0, y0, x1, y1):
    ligne(d, (x0, y0), (x1, y0)); ligne(d, (x1, y0), (x1, y1)); ligne(d, (x1, y1), (x0, y1)); ligne(d, (x0, y1), (x0, y0))


def pendule(d, O, th, l, nomM='M', r=1.6, fil=False):
    M = (O[0] + l * sin(th), O[1] - l * cos(th))
    (ligne if fil else barre)(d, O, M); disque(d, M, r); disque(d, O, .8)
    nom(d, M, nomM, 2.8, -.4, 'start')
    ligne(d, O, (O[0], O[1] - l - 3), True)
    arc(d, O, 10, -PI / 2, -PI / 2 + th, 'θ', 3.0)
    return M


from couleurs import colorer   # noqa: E402
colorer(globals())


# M9.1 : ascenseur
d = Dessin()
rect(d, -16, -4, 20, 40)
pendule(d, (0, 40), .5, 26)
nom(d, (0, 40), 'A', -1.6, 2.6, 'end')
fx(d, (-30, -10), (32, -10)); fx(d, (-30, -10), (-30, 48)); nom(d, (-30, -10), 'O', -1.6, -3.2, 'end')
nom(d, (32, -10), 'x', 0, -3.6); nom(d, (-30, 48), 'z', -2.2, -1.0, 'end')
pesanteur(d, 28, 34, 10)
vect(d, (28, 8), (28, 22)); nom_vecteur(d, (28, 16), 'a', dx=2.4, ancre='start')
d.save('M9_1_enon_img1', F)

# M9.2 : sismographe, puis amplitude
d = Dessin()
fx(d, (-18, -14), (52, -14)); fx(d, (-18, -14), (-18, 52)); nom(d, (-18, -14), 'G', -1.6, -3.2, 'end')
nom(d, (52, -14), 'X', 0, -3.6); nom(d, (-18, 52), 'Y', -2.2, -1.0, 'end')
barre(d, (0, 0), (0, 46)); barre(d, (0, 46), (18, 46)); hachures(d, -4, 34, 0)
ressort(d, (18, 46), (18, 24), 10, 1.8)
rect(d, 13, 18, 23, 24)
amortisseur(d, 18, 0, 18)
fx(d, (23, 21), (34, 21)); d.texte(35.2, -20.2, '`index`', 'start')
ligne(d, (8, 21), (13, 21), True); longueur(d, (9, 0), (9, 21)); nom(d, (9, 10), 'y', -1.6, 0, 'end', kc.ORANGE)
longueur(d, (30, -14), (30, 0)); nom(d, (30, -7), 'S(t)', 1.8, 0, 'start', kc.ORANGE)
nom(d, (0, 0), 'O', -2.0, 1.6, 'end'); nom(d, (18, 46), 'A', 2.4, .6, 'start'); nom(d, (18, 0), 'B', 3.0, 2.2, 'start')
d.save('M9_2_enon_img1', F)

d = Dessin()
kx, ky = 14.0, 30.0
fx(d, (-4, 0), (62, 0)); fx(d, (0, -4), (0, 44)); nom(d, (62, 0), 'u', 0, -3.6); nom(d, (0, 44), 'E_m', 2.4, 0, 'start')
courbe(d, lambda t: (kx * t, ky * t * t / sqrt((1 - t * t) ** 2 + t * t)), 0, 4.2)
um, em = sqrt(2.0), 2 / sqrt(3)
ligne(d, (0, ky), (60, ky), True); ligne(d, (kx, 0), (kx, ky), True)
ligne(d, (kx * um, 0), (kx * um, ky * em), True); ligne(d, (0, ky * em), (kx * um, ky * em), True)
nom(d, (0, ky), 'S_o', -1.6, -.8, 'end'); nom(d, (0, ky * em), '1,15 S_o', -1.6, 1.4, 'end')
nom(d, (kx, 0), '1', -.6, -3.6); nom(d, (kx * um, 0), '√2', 1.4, -3.6); nom(d, (0, 0), 'O', -1.8, -3.2, 'end')
d.save('M9_2_cor_img1', F)

# M9.5 : tige inclinée tournant autour de la verticale
d = Dessin()
al = .66
fx(d, (0, 0), (0, 40)); guide(d, (0, 0), (34 * sin(al), 34 * cos(al))); fx(d, (34 * sin(al), 34 * cos(al)), (40 * sin(al), 40 * cos(al)))
nom(d, (0, 40), 'D', -2.2, -1.0, 'end'); nom(d, (40 * sin(al), 40 * cos(al)), 'x', 2.2, -.6, 'start')
M = (24 * sin(al), 24 * cos(al)); disque(d, M, 1.4); nom(d, M, 'M', 2.6, -1.2, 'start')
arc(d, (0, 0), 10, PI / 2, PI / 2 - al, 'α', 3.0)
nom(d, (0, 0), 'O', -2.0, -1.0, 'end')
vect(d, (0, 2), (0, 14)); nom_vecteur(d, (0, 10), 'ω', dx=-2.4, ancre='end')
pesanteur(d, 28, 14, 10)
d.save('M9_5_enon_img1', F)

# M9.7 : glaçon
d = Dessin()
R, r0 = 30.0, 16.0
cercle(d, (0, 0), R, plein=True)
disque(d, (0, 0), .8); disque(d, (r0, 0), 1.2)
T = sqrt(R * R - r0 * r0)
ligne(d, (0, 0), (r0, 0), True); d.brut(kc.line(pt(r0, 0), pt(r0, T), color=kc.ACIER, width=kc.TC), pt(r0, 0), pt(r0, T))
vect(d, (r0, 0), (r0, 12), kc.PRUNE)
disque(d, (r0, T), 1.2); ligne(d, (0, 0), (r0, T), True)
nom(d, (0, 0), 'O', -2.0, -3.2, 'end'); nom(d, (r0, 0), 'G_o', 1.0, -4.0, 'start'); nom(d, (r0, T), 'S', 1.6, 2.6, 'start')
nom_vecteur(d, (r0, 6), 'v_o', dx=1.8, ancre='start'); nom(d, (r0 / 2, 0), 'r_o', 0, -3.6)
rotation(d, (0, 0), R + 5, 1.9, 2.5)
nom(d, ((R + 9) * cos(2.2), (R + 9) * sin(2.2)), 'ω', couleur=kc.ORIENT)
d.save('M9_7_cor_img1', F)

# M9.8 : tube tournant
d = Dessin()
a = .35
er, n = u(a), (-sin(a), cos(a))
coins = [pt(*add(add((0, 0), er, s), n, h)) for s, h in ((-26, 1.8), (26, 1.8), (26, -1.8), (-26, -1.8))]
fond(d, kc.poly(coins, color='none', closed=True, fill=kc.FOND_SOLIDE))
for e in (1.8, -1.8):
    guide(d, add(add((0, 0), er, -26), n, e), add(add((0, 0), er, 26), n, e))
fx(d, (-30, 0), (34, 0)); nom(d, (34, 0), 'x', 0, -3.6)
M = add((0, 0), er, 14); disque(d, M, 1.5); disque(d, (0, 0), .45)
d.brut(kc.ellipse(pt(0, 0), 1.3, 1.3, color='#000', width=.25), pt(-1.3, -1.3), pt(1.3, 1.3))
nom(d, (0, 0), 'z', -1.6, 3.2, 'end')
nom(d, M, 'M', -1.0, 4.4); nom(d, (0, 0), 'O', -.6, -4.4, 'end')
arc(d, (0, 0), 20, 0, a, 'θ', 2.8)
p, q = add(add((0, 0), er, -26), n, -6), add(add((0, 0), er, 26), n, -6)
m = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
fx(d, m, p); fx(d, m, q); nom(d, add(m, er, 13), '2a', 3.0, -2.6, 'start')
d.save('M9_8_enon_img1', F)

# M9.9 : point d'attache mobile
d = Dessin()
fx(d, (-18, 0), (34, 0)); fx(d, (-12, 4), (-12, -38)); nom(d, (34, 0), 'x', 0, -3.6); nom(d, (-12, -38), 'z', -2.4, 1.0, 'end')
nom(d, (-12, 0), 'O', -1.8, 2.6, 'end')
pendule(d, (6, 0), .65, 28)
nom(d, (6, 0), "O'", .6, 3.4)
d.save('M9_9_enon_img1', F)

# M9.10 : tige et ressort dans le plan horizontal
d = Dessin()
th, al = .45, .65
P = add((0, 0), u(th), 26); M = add(P, u(th + al), 22)
fx(d, (0, 0), (50, 0)); fx(d, (0, 0), (0, 40)); nom(d, (50, 0), 'x_o', 0, -3.6); nom(d, (0, 40), 'y_o', -2.4, -1.0, 'end')
barre(d, (0, 0), P)
fx(d, P, add((0, 0), u(th), 46)); nom(d, add((0, 0), u(th), 46), 'x_1', 2.6, .4, 'start')
ressort(d, P, M, 9, 1.6); fx(d, M, add(P, u(th + al), 34)); disque(d, M, 1.5); disque(d, P, .9); disque(d, (0, 0), .9)
nom(d, add(P, u(th + al), 34), 'x_2', 2.4, .4, 'start')
nom(d, (0, 0), 'O', -2.0, -3.2, 'end'); nom(d, P, 'P', 1.0, -4.0, 'start'); nom(d, M, 'M', -2.6, .6, 'end')
arc(d, (0, 0), 12, 0, th, 'θ', 3.0); arc(d, P, 9, th, th + al, 'α', 3.0)
fx(d, (0, 0), add((0, 0), u(th + PI / 2), 22)); nom(d, add((0, 0), u(th + PI / 2), 22), 'y_1', -2.0, 1.0, 'end')
fx(d, P, add(P, u(th + al + PI / 2), 18)); nom(d, add(P, u(th + al + PI / 2), 18), 'y_2', -2.0, .6, 'end')
d.save('M9_10_enon_img1', F)

# M9.11 : cerceau horizontal, vue de dessus
d = Dessin()
R = 18.0
C = (R, 0); cercle(d, C, R)
th = 1.15
M = add(C, u(th), R)
fx(d, (0, 0), (2 * R + 10, 0)); fx(d, (0, 0), (0, 24)); nom(d, (2 * R + 10, 0), 'x', 0, -3.6); nom(d, (0, 24), 'y', -2.4, -1.0, 'end')
ligne(d, C, M, True); ligne(d, (0, 0), M, True)
disque(d, C, .8); disque(d, (0, 0), 1.0); disque(d, M, 1.4)
nom(d, (0, 0), 'O', -2.0, -3.2, 'end'); nom(d, C, 'C', 0, -3.8); nom(d, M, 'M', 1.8, 2.6, 'start')
arc(d, C, 7, 0, th, 'θ', 2.8)
rotation(d, (0, 0), 9, -2.6, -.9)
nom(d, (0, -13), 'ω', couleur=kc.ORIENT)
d.save('M9_11_enon_img1', F)

# M9.12 : cerceau vertical tournant
d = Dessin()
R = 22.0
cercle(d, (0, 0), R)
fx(d, (0, 0), (R + 12, 0)); fx(d, (0, -R - 4), (0, R + 12)); nom(d, (R + 12, 0), "y'", 0, -3.6); nom(d, (0, R + 12), "z'", -2.4, -1.0, 'end')
a = 1.0
A = (R * cos(a), R * sin(a)); ligne(d, (0, 0), A, True); disque(d, A, 1.4)
nom(d, A, 'A', 2.6, 1.8, 'start'); nom(d, (0, 0), 'O', -2.0, -3.2, 'end')
disque(d, (0, 0), .45); d.brut(kc.ellipse(pt(0, 0), 1.3, 1.3, color='#000', width=.25), pt(-1.3, -1.3), pt(1.3, 1.3))
nom(d, (0, 0), "x'", -2.6, 2.8, 'end')
arc(d, (0, 0), 9, 0, a, 'Φ', 2.8)
vect(d, (0, 3), (0, 14)); nom_vecteur(d, (0, 10), 'ω', dx=-2.4, ancre='end')
pesanteur(d, R + 12, R, 10)
d.save('M9_12_enon_img1', F)

# M9.14 : guide circulaire vertical tournant
d = Dessin()
R = 20.0
cercle(d, (0, 0), R)
fx(d, (0, -R - 6), (0, R + 12)); fx(d, (0, 0), (R + 12, 0)); nom(d, (0, R + 12), 'z', -2.4, -1.0, 'end'); nom(d, (R + 12, 0), "y'", 0, -3.6)
th = .8
A = (R * sin(th), -R * cos(th)); ligne(d, (0, 0), A, True); disque(d, A, 1.5); disque(d, (0, 0), .8)
nom(d, A, 'A', 2.2, -2.0, 'start'); nom(d, (0, 0), 'O', -2.0, 2.0, 'end'); nom(d, (0, -R), 'B', -2.0, -3.0, 'end'); nom(d, (0, R), 'H', -2.0, 2.6, 'end')
d.brut(kc.ellipse(pt(0, 0), 1.3, 1.3, color='#000', width=.25), pt(-1.3, -1.3), pt(1.3, 1.3))
nom(d, (0, 0), "x'", -2.6, -3.0, 'end'); nom(d, (-R * cos(.6), R * sin(.6)), 'C', -2.6, 1.0, 'end')
arc(d, (0, 0), 9, -PI / 2, -PI / 2 + th, 'θ', 3.0)
vect(d, (0, 3), (0, 13)); nom_vecteur(d, (0, 9), 'Ω', dx=2.6, ancre='start')
pesanteur(d, 30, 20, 10)
d.save('M9_14_enon_img1', F)

d = Dessin()
kx, ky = 14.0, 22.0
fx(d, (-4, 0), (64, 0)); fx(d, (0, -4), (0, 44)); nom(d, (64, 0), 'Ω', 0, -3.8); nom(d, (0, 44), 'θ_e', 2.4, 0, 'start')
ligne(d, (0, ky * PI / 2), (62, ky * PI / 2), True); nom(d, (0, ky * PI / 2), 'π/2', -1.6, -.8, 'end')
courbe(d, lambda t: (kx * t, ky * math.acos(min(1.0, 1 / (t * t)))), 1.0, 4.4)
nom(d, (kx, 0), 'Ω_c', 0, -4.0); nom(d, (0, 0), 'O', -1.8, -3.2, 'end')
d.save('M9_14_cor_img1', F)

# M9.16 : tige inclinée avec ressort
d = Dessin()
th = .6
A = (30 * sin(th), 30 * cos(th))
fx(d, (0, -4), (0, 40)); nom(d, (0, 40), 'z', -2.4, -1.0, 'end')
fx(d, (0, 0), (30, 0)); nom(d, (30, 0), "x'", 0, -3.6)
ressort(d, (0, 0), A, 11, 1.8); fx(d, A, (42 * sin(th), 42 * cos(th)))
nom(d, (42 * sin(th), 42 * cos(th)), 'r', 2.2, -.6, 'start')
disque(d, A, 1.6); nom(d, A, 'A', 3.0, -1.0, 'start'); nom(d, (0, 0), 'O', -2.0, -2.6, 'end')
arc(d, (0, 0), 11, PI / 2, PI / 2 - th, 'θ_o', 3.2)
vect(d, (0, 14), (0, 26)); nom_vecteur(d, (0, 22), 'Ω', dx=-2.4, ancre='end')
pesanteur(d, 36, 16, 10)
d.save('M9_16_enon_img1', F)

# M9.17 : droite mobile (perspective)
d = Dessin()
fx(d, (0, 0), (0, 42)); fx(d, (0, 0), (44, 0)); fx(d, (0, 0), (-26, -14.2))
nom(d, (0, 42), 'z', -2.4, -1.0, 'end'); nom(d, (44, 0), 'y', 0, -3.6); nom(d, (-26, -14.2), 'x', -1.6, -2.0, 'end')
A = (26, 0); e = (-.45, .89)
guide(d, add(A, e, -8), add(A, e, 38))
P = add(A, e, 26); disque(d, A, .9); disque(d, P, 1.5)
fx(d, A, add(A, e, 11)); nom_vecteur(d, add(A, e, 11), 'u', dx=2.0, dy=-.2, ancre='start', couleur='#000')
# P' projeté de P sur xOy, H projeté de P sur Oz
Pp = (14.3, -6.4)
ligne(d, A, Pp, True); ligne(d, P, Pp, True); ligne(d, Pp, (-11.7, -6.4), True)
ligne(d, (0, 0), Pp, True); ligne(d, (0, 29.5), P, True)
disque(d, (0, 29.5), .7); nom(d, (0, 29.5), 'H', -2.4, 0, 'end'); nom(d, Pp, "P'", 1.2, -3.0, 'start')
nom(d, add(A, e, 14), 'r', -2.8, -.6)
arc(d, A, 7, math.atan2(-.479, -.878) + 2 * PI, math.atan2(e[1], e[0]), '', 3.0)
nom(d, A, 'φ', -9.8, 3.0)
nom(d, A, 'A', 4.0, 1.8, 'start'); nom(d, P, 'P', 2.4, .6, 'start'); nom(d, (0, 0), 'O', -1.8, 1.8, 'end')
nom(d, add(A, e, 38), '`(D)`', 2.0, 0, 'start'); nom(d, (9, 0), 'a', 0, 2.2)
vect(d, (0, 14), (0, 24)); nom_vecteur(d, (0, 20), 'ω', dx=-2.4, ancre='end')
d.save('M9_17_enon_img1', F)

# M9.18 : wagon
d = Dessin()
rect(d, -26, 0, 26, 32)
for x in (-18, 18):
    cercle(d, (x, -5), 5, plein=True)
fx(d, (-36, -10), (42, -10)); nom(d, (42, -10), 'R_o', 0, -3.8)
pendule(d, (0, 32), .7, 22, fil=True)
nom(d, (0, 32), 'O', -1.6, 2.4, 'end')
pesanteur(d, -34, 30, 12)
vect(d, (30, 18), (42, 18)); nom_vecteur(d, (36, 18), 'a', dy=3.0)
d.save('M9_18_enon_img1', F)

# M9.19 : demi-sphère
d = Dessin()
R = 26.0
cercle(d, (0, 0), R, 7.0, plein=True)
pts = [(R * cos(PI + PI * k / 90), R * sin(PI + PI * k / 90)) for k in range(91)]
fond(d, kc.poly([pt(*p) for p in pts], color='none', closed=True, fill=kc.FOND_SOLIDE))
for p_, q_ in zip(pts, pts[1:]):
    guide(d, p_, q_)
fx(d, (0, 0), (0, 24)); fx(d, (0, 0), (38, 0)); fx(d, (0, 0), (-26, -18))
nom(d, (0, 24), 'z_o', -2.6, -1.0, 'end'); nom(d, (38, 0), 'y_o', 0, -3.6); nom(d, (-26, -18), 'x_o', -1.6, -2.0, 'end')
fx(d, (0, 0), (36, 13)); nom(d, (36, 13), 'y', 2.2, 0, 'start')
fx(d, (0, 0), (-15, -24)); nom(d, (-15, -24), 'x', -1.6, -2.0, 'end')
A = (R * cos(-.8), R * sin(-.8)); ligne(d, (0, 0), A, True); disque(d, A, 1.5)
nom(d, A, 'A', 2.6, -1.2, 'start'); nom(d, (0, 0), 'O', -1.8, 2.2, 'end')
vect(d, (0, 8), (0, 17)); nom_vecteur(d, (0, 14), 'Ω', dx=2.6, ancre='start')
pesanteur(d, 30, 22, 10)
d.save('M9_19_enon_img1', F)

d = Dessin()
kx, ky = 44.0, 64.0
fx(d, (-kx - 6, 0), (17, 0)); fx(d, (0, -12), (0, 20)); nom(d, (17, 0), 'u', 0, 2.8); nom(d, (0, 20), 'f(u)', -2.0, 0, 'end')
courbe(d, lambda t: (kx * t, ky * (t * t + .8 * t)), -1.0, 0.0)
ligne(d, (-kx, 0), (-kx, .2 * ky), True); ligne(d, (-kx, .2 * ky), (0, .2 * ky), True)
ligne(d, (-.4 * kx, 0), (-.4 * kx, -.16 * ky), True); ligne(d, (-.4 * kx, -.16 * ky), (0, -.16 * ky), True)
nom(d, (-kx, 0), '−1', 0, -3.8); nom(d, (-.8 * kx, 0), '−0,8', 1.2, 2.6, 'start'); nom(d, (-.4 * kx, 0), '−0,4', 0, 2.4)
nom(d, (0, .2 * ky), '0,2', 1.8, 0, 'start'); nom(d, (0, -.16 * ky), '−0,16', 1.8, 0, 'start'); nom(d, (0, 0), 'O', -1.8, 2.8, 'end')
disque(d, (-.8 * kx, 0), .7)
for k in range(0, 12, 2):
    t0, t1 = .025 * k, .025 * (k + 1)
    ligne(d, (kx * t0, ky * (t0 * t0 + .8 * t0)), (kx * t1, ky * (t1 * t1 + .8 * t1)))
d.save('M9_19_cor_img1', F)

# M9.20 : point de suspension oscillant
d = Dessin()
fx(d, (0, 4), (0, -46)); nom(d, (0, -46), 'x', -2.4, 1.0, 'end')
disque(d, (0, 0), .8); nom(d, (0, 0), 'O', -2.0, .6, 'end')
pendule(d, (0, -9), .5, 28, 'm')
nom(d, (0, -9), "O'", -2.0, 0, 'end')
nom(d, (9.2, -20.4), 'l', 0, 0, 'start')
longueur(d, (5, 0), (5, -9)); nom(d, (5, -4.5), 'D_m `cos` ω_e t', 2.0, 0, 'start', kc.ORANGE)
pesanteur(d, 30, -18, 10)
d.save('M9_20_enon_img1', F)

# M9.21 : cercle tangent à l'axe
d = Dessin()
a = 18.0
C = (a, 0); cercle(d, C, a)
fx(d, (0, -a - 4), (0, a + 10)); fx(d, (0, 0), (2 * a + 12, 0)); nom(d, (0, a + 10), 'z', -2.4, -1.0, 'end'); nom(d, (2 * a + 12, 0), 'y', 0, -3.6)
th = .75
M = (a + a * sin(th), -a * cos(th)); ligne(d, C, M, True); ligne(d, C, (a, -a - 3), True); disque(d, M, 1.5); disque(d, C, .8)
nom(d, M, 'M', 2.4, -1.6, 'start'); nom(d, C, 'C', 0, 3.0); nom(d, (0, 0), 'O', -2.0, 0, 'end')
arc(d, C, 8, -PI / 2, -PI / 2 + th, 'θ', 3.0)
vect(d, (0, 8), (0, 18)); nom_vecteur(d, (0, 14), 'ω', dx=-2.4, ancre='end')
pesanteur(d, 2 * a + 8, a, 10)
d.save('M9_21_enon_img1', F)

d = Dessin()
kx, ky = 12.0, 7.0
fx(d, (-PI * kx - 4, 0), (PI * kx + 8, 0)); fx(d, (0, -31), (0, 36)); nom(d, (PI * kx + 8, 0), 'θ', 0, -3.8)
eta = 1.0
courbe(d, lambda t: (kx * t, ky * eta * (1 + sin(t))), -PI, PI)
for t0, t1 in ((-PI, -PI + 1.33), (-1.33, 1.33), (PI - 1.33, PI)):
    courbe(d, lambda t: (kx * t, ky * math.tan(t)), t0, t1, couleur=1)
for x, s in ((-PI, '−π'), (-PI / 2, '−π/2'), (PI / 2, 'π/2'), (PI, 'π')):
    ligne(d, (kx * x, -1), (kx * x, 1))
    nom(d, (kx * x, 0), s, 2.6 if x > 0 else -2.6, -3.8)
for y in (1, 2):
    ligne(d, (-.8, ky * y), (.8, ky * y)); nom(d, (0, ky * y), str(y), -2.4, 0, 'end')
for x in (-PI / 2, PI / 2):
    ligne(d, (kx * x, -29), (kx * x, 29), True)
for lo, hi in ((0.0, 1.5), (-PI, -PI / 2 - .05)):
    for _ in range(60):
        mi = (lo + hi) / 2
        if math.tan(mi) - eta * (1 + sin(mi)) > 0:
            hi = mi
        else:
            lo = mi
    disque(d, (kx * lo, ky * math.tan(lo)), 1.0)
nom(d, (kx * 1.75, ky * 2.5), 'η(1+`sin` θ)', 0, 0, 'start', kc.COURBES[0])
nom(d, (kx * 1.33, ky * math.tan(1.33)), '`tan` θ', -2.0, .4, 'end', kc.COURBES[1])
nom(d, (kx * 1.75, -ky * 2.5), 'η = 1', 0, 0, 'start')
d.save('M9_21_cor_img1', F)

# M9.22 : point d'attache en translation
d = Dessin()
fx(d, (-18, 0), (40, 0)); fx(d, (-12, -34), (-12, 14)); nom(d, (40, 0), "x, x'", 0, -3.6); nom(d, (-12, 14), 'y', -2.4, -1.0, 'end')
nom(d, (-12, 0), 'O', -1.8, -3.0, 'end')
fx(d, (8, 0), (8, 13)); nom(d, (8, 13), "y'", -2.6, -1.0, 'end')
vect(d, (-12, 0), (-4, 0), '#000'); nom_vecteur(d, (-5, 0), 'e_x', dy=-4.4, couleur='#000')
vect(d, (-12, 0), (-12, 8), '#000'); nom_vecteur(d, (-12, 7), 'e_y', dx=3.6, couleur='#000')
d.brut(kc.ellipse(pt(-12, 0), 1.3, 1.3, color='#000', width=.25), pt(-13.4, -1.4), pt(-10.6, 1.4)); disque(d, (-12, 0), .4)
nom_vecteur(d, (-17.5, 0), 'e_z', dy=2.4, couleur='#000')
nom(d, (17.8, -11), 'l')
pendule(d, (8, 0), .55, 28, 'P', fil=True)
nom(d, (8, 0), "O'", -.4, 3.4)
vect(d, (18, 7), (30, 7)); nom_vecteur(d, (24, 7), 'a', dy=3.0)
pesanteur(d, 34, -10, 10)
d.save('M9_22_enon_img1', F)

planche(F, os.path.join(os.environ.get('TEMP', ICI), 'planche_M9.png'))
print('figures écrites')
