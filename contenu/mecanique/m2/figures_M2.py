"""Schémas des exercices M2.1 à M2.11."""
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


from couleurs import colorer   # noqa: E402
colorer(globals(), trajectoires=True)


# M2.1 : pendule conique
d = Dessin()
L, al = 44.0, .5
rc, H = L * sin(al), L * cos(al)
d.fleche(pt(0, -H - 6), pt(0, 12)); d.texte(1.4, -10, 'z', 'start')
d.fleche(pt(0, 0), pt(26, 0)); d.texte(27, 3, 'y', 'start')
d.fleche(pt(0, 0), pt(-17, -8.5)); d.texte(-18, 11, 'x', 'end')
d.texte(-1.6, -1.2, 'O', 'end')
cercle(d, (0, -H), rc, .3 * rc)
M = (rc * sin(.85), -H - .3 * rc * cos(.85))
ligne(d, (0, 0), M)
ligne(d, (0, -H), M, True)
arc(d, (0, 0), 14, -PI / 2, math.atan2(M[1], M[0]), 'α', 2.2)
disque(d, M)
d.texte(M[0] + 2.4, -M[1] + 2.4, 'M', 'start')
d.save('M2_1_enon_img1', F)

# M2.2 : pendule simple
d = Dessin()
L, th = 34.0, .72
d.fleche(pt(-4, 0), pt(32, 0)); d.texte(33, 3, 'y', 'start')
d.fleche(pt(0, -38), pt(0, 9)); d.texte(1.4, -7, 'z', 'start')
d.texte(-1.4, -1.2, 'O', 'end')
M = (L * sin(th), -L * cos(th))
ligne(d, (0, 0), M); disque(d, M)
d.texte(M[0] + 2.4, -M[1] + 1.4, 'M', 'start')
arc(d, (0, 0), 12, -PI / 2, -PI / 2 + th, 'θ', 2.4)
d.save('M2_2_enon_img1', F)

# M2.3 : sphère dans un bassin
d = Dessin()
a, prof = 5.0, 42.0
ligne(d, (-22, 9), (-22, -prof)); ligne(d, (-22, -prof), (22, -prof)); ligne(d, (22, -prof), (22, 9))
ligne(d, (-22, a), (22, a))
cercle(d, (0, 0), a); d.point(pt(0, 0), 'O', 'g', 1.2)
d.fleche(pt(0, 0), pt(0, -20), 'v_o', 'd')
d.fleche(pt(27, 0), pt(27, -18)); d.texte(28.4, 19, 'z', 'start'); ligne(d, (25.8, 0), (28.2, 0)); d.texte(28.4, 1, '`0`', 'start')
ligne(d, (-27, a), (-27, -prof)); ligne(d, (-28.2, a), (-25.8, a)); ligne(d, (-28.2, -prof), (-25.8, -prof))
d.texte(-29, (prof - a) / 2, 'h', 'end')
d.brut('<circle class="s" cx="0" cy="%.3f" r="%.2f" style="stroke-dasharray:1.2 0.9"/>' % (prof - a, a), (-a, prof - 2 * a), (a, prof))
d.point(pt(0, -(prof - a)), None, 'g', .9) if False else None
ligne(d, (0, -(prof - a)), (13, -(prof - a)), True)
d.fil(pt(11, -(prof - a)), pt(11, -prof)); d.fil(pt(9.8, -(prof - a)), pt(12.2, -(prof - a))); d.texte(13, prof - a / 2 + 1.1, 'a', 'start')
d.fil(pt(-9, a), pt(-9, 0)); d.fil(pt(-10.2, 0), pt(-7.8, 0)); d.fil(pt(-10.2, a), pt(-7.8, a)); d.texte(-11, -a / 2 + 1.1, 'a', 'end')
ligne(d, (0, 0), (-10.2, 0), True)
d.save('M2_3_cor_img1', F)

# M2.4 : point sur une sphère
d = Dessin()
R, eps, th = 22.0, .24, .85
cercle(d, (0, 0), R)
ligne(d, (0, 0), (0, R + 7)); disque(d, (0, R), .7); d.texte(-1.6, -R - 1.2, 'A', 'end')
M0 = (R * sin(eps), R * cos(eps)); M = (R * sin(th), R * cos(th))
ligne(d, (0, 0), M0); ligne(d, (0, 0), M)
disque(d, M0, .9); disque(d, M)
d.texte(M0[0] + 1.4, -M0[1] - 2.2, 'M_o', 'start'); d.texte(M[0] + 2.2, -M[1] - .4, 'M', 'start')
arc(d, (0, 0), 16, PI / 2, PI / 2 - eps, 'ε', 2.4)
arc(d, (0, 0), 8, PI / 2, PI / 2 - th, 'θ', 2.4)
d.texte(-1.8, 1.4, 'O', 'end')
d.save('M2_4_enon_img1', F)

def fvec(d, p, u, s_, nom_=None, dx=0.0, dy=0.0, couleur='#000'):
    q = (p[0] + u[0] * s_, p[1] + u[1] * s_)
    d.brut(kc.arrow(pt(*p), pt(*q), color=couleur, width=.25), pt(*p), pt(*q))
    if nom_:
        nom_vecteur(d, (q[0] + dx, q[1] + dy), nom_)


# M2.1 (corrigé) : forces dans le plan vertical du fil
d = Dessin()
L, al = 34.0, .55
M = (L * sin(al), -L * cos(al))
ligne(d, (0, 4), (0, M[1] - 6), True)
ligne(d, (0, 0), M)
arc(d, (0, 0), 10, -PI / 2, -PI / 2 + al, 'α', 2.4)
fvec(d, M, (-sin(al), cos(al)), 13, 'T', 3.6, 0, kc.VIEUX_ROSE)
fvec(d, M, (0, -1), 11, 'P', -3.0, 1.0, kc.VIEUX_ROSE)
fvec(d, M, (1, 0), 9, 'u_r', .6, 2.0)
fvec(d, (-12, -16), (0, 1), 9, 'u_z', -3.6, -2.0)
disque(d, M); d.texte(M[0] + 2.2, -M[1] + 4.2, 'M', 'start')
disque(d, (0, 0), .7); d.texte(-1.4, -1.2, 'O', 'end')
d.save('M2_1_cor_img1', F)

# M2.2 (corrigé)
d = Dessin()
L, th = 34.0, .6
er, et = (sin(th), -cos(th)), (cos(th), sin(th))
M = (L * er[0], L * er[1])
ligne(d, (0, 4), (0, -L - 4), True)
ligne(d, (0, 0), M)
arc(d, (0, 0), 11, -PI / 2, -PI / 2 + th, 'θ', 2.4)
fvec(d, M, (-er[0], -er[1]), 13, 'T', 3.6, 0, kc.VIEUX_ROSE)
fvec(d, M, (0, -1), 11, 'P', -3.0, 1.0, kc.VIEUX_ROSE)
fvec(d, M, et, 10, 'u_θ', 3.0, .6)
fvec(d, M, er, 9, 'u_r', 3.4, 1.0)
disque(d, M); d.texte(M[0] + 2.2, -M[1] + 4.2, 'M', 'start')
disque(d, (0, 0), .7); d.texte(-1.4, -1.2, 'O', 'end')
d.save('M2_2_cor_img1', F)

# M2.4 (corrigé)
d = Dessin()
Ra, th = 24.0, .75
er, et = (sin(th), cos(th)), (cos(th), -sin(th))
M = (Ra * er[0], Ra * er[1])
cercle(d, (0, 0), Ra)
ligne(d, (0, 0), (0, Ra + 9), True); disque(d, (0, Ra), .7); d.texte(-1.6, -Ra - 1.2, 'A', 'end')
ligne(d, (0, 0), M, True)
arc(d, (0, 0), 13, PI / 2, PI / 2 - th, 'θ', 2.4)
fvec(d, (0, 0), er, 8.5, 'u_r', 3.2, 1.6)
fvec(d, M, er, 10, 'R', -3.6, 0, kc.VIEUX_ROSE)
fvec(d, M, (0, -1), 12, 'P', -3.0, 1.0, kc.VIEUX_ROSE)
fvec(d, M, et, 10, 'u_θ', 3.2, .4)
disque(d, M); d.texte(M[0] + 2.6, -M[1] + .4, 'M', 'start')
disque(d, (0, 0), .7); d.texte(-1.8, 1.4, 'O', 'end')
d.save('M2_4_cor_img1', F)

# M2.5 (réécrit) : gouttelette lancée horizontalement, puis plan des vitesses
d = Dessin()
H8 = 34.0
d.fleche(pt(-6, 0), pt(52, 0)); d.texte(53, 3, 'x', 'start')
d.fleche(pt(0, 0), pt(0, H8 + 12)); d.texte(1.6, -H8 - 9, 'z', 'start')
d.texte(-1.6, 3.6, 'O', 'end')
courbe(d, lambda t: (13 * (1 - exp(-t)), H8 - 3.9 * (t - (1 - exp(-t)))), 0, 9.6)
disque(d, (0, H8), 1.3); d.texte(-2.2, -H8 + 1.0, 'A', 'end')
vect(d, (0, H8), (18, H8), kc.PRUNE)
nom_vecteur(d, (16, H8 + 3.0), 'v_o', ancre='start')
d.fleche(pt(-8, H8 / 2), pt(-8, H8)); d.fleche(pt(-8, H8 / 2), pt(-8, 0)); d.texte(-10, -H8 / 2 + 1, 'H', 'end')
pesanteur(d, 40, H8)
d.save('M2_5_enon_img1', F)

d = Dessin()
v0x, vl = 40.0, 22.0
ligne(d, (v0x, 0), (0, -vl), True)
vect(d, (0, 0), (v0x, 0), kc.PRUNE); nom_vecteur(d, (v0x / 2, 2.6), 'v_o')
vect(d, (0, 0), (0, -vl), kc.PRUNE); nom_vecteur(d, (-4.4, -vl / 2), 'g'); d.texte(-1.2, vl / 2 + 1.1, 'τ', 'end')
lam = .45
vect(d, (0, 0), (v0x * lam, -vl * (1 - lam)), kc.VIEUX_ROSE); nom_vecteur(d, (v0x * lam / 2 + 1.0, -vl * (1 - lam) / 2 - 3.6), 'v')
u5 = (-v0x / sqrt(v0x**2 + vl**2), -vl / sqrt(v0x**2 + vl**2))
m5 = (v0x * .76, -vl * .24)
d.fleche(pt(m5[0] - 3.5 * u5[0], m5[1] - 3.5 * u5[1]), pt(m5[0] + 3.5 * u5[0], m5[1] + 3.5 * u5[1]))
disque(d, (0, 0), .7)
d.save('M2_5_cor_img1', F)


# M2.6 (réécrit) : dispositif, puis trajectoire et traversées de l'axe Oy
d = Dessin()
axes(d, -34, 30, -8, 34, 'x', 'y')
disque(d, (0, 24)); d.texte(2.0, -26.4, 'P_o', 'start')
vect(d, (0, 24), (-17, 24), kc.PRUNE); nom_vecteur(d, (-13, 27.2), 'v_o')
P = (-21.0, 10.0)
ligne(d, (0, 0), P, True)
disque(d, P); d.texte(P[0] - 1.6, -P[1] - 1.8, 'P', 'end')
vect(d, P, (P[0] + 9.0, P[1] - 4.3)); nom_vecteur(d, (P[0] + 11.6, P[1] - 1.6), 'F')
vect(d, P, (P[0] - 3.0, P[1] - 7.5), kc.PRUNE); nom_vecteur(d, (P[0] - 5.4, P[1] - 7.0), 'v')
vect(d, P, (P[0] + 2.0, P[1] + 5.0)); nom_vecteur(d, (P[0] + 3.8, P[1] + 6.6), "F'")
d.save('M2_6_enon_img1', F)

d = Dessin()
a6, A6, tau6 = 34.0, 24.0, 2.6
tr = lambda t: (-A6 * exp(-t / (2 * tau6)) * sin(t), a6 * exp(-t / (2 * tau6)) * (cos(t) + sin(t) / (2 * tau6)))
axes(d, -26, 24, -26, 42, 'x', 'y')
courbe(d, tr, 0, 16, 900)
vect(d, (0, a6), (-13, a6), kc.PRUNE); nom_vecteur(d, (-12, a6 + 3.2), 'v_o')
for n, nom in ((0, 'P_o'), (1, 'y_1'), (2, 'y_2')):
    q = tr(n * PI)
    disque(d, q, 1.2 if n == 0 else .9)
    d.texte(2.0, -q[1] - .4 if n != 1 else -q[1] + 3.2, nom, 'start')
d.save('M2_6_cor_img1', F)


# M2.7 : bille dans une gouttière circulaire, lancée depuis le bas
d = Dessin()
R, th = 34.0, .62
a0, a1 = -PI / 2 - 1.05, -PI / 2 + 1.05
courbe(d, lambda u: (R * cos(u), R * sin(u)), a0, a1)
ligne(d, (0, 4), (0, -R - 5), True)
M = (R * sin(th), -R * cos(th))
ligne(d, (0, 0), M); disque(d, (0, 0), .7); d.texte(-1.8, -1.0, 'O', 'end')
disque(d, (0, -R + 1.5), 1.5); disque(d, (M[0] - 1.5 * sin(th), M[1] + 1.5 * cos(th)), 1.5)
d.texte(M[0] + 2.6, -M[1] - .4, 'M', 'start')
d.fleche(pt(2.2, -R + 1.5), pt(15, -R + 1.5)); d.texte(12, R - 4.6, 'v_{.o}')
d.texte(-2.4, R - 2.8, 'A', 'end')
arc(d, (0, 0), 11, -PI / 2, -PI / 2 + th, 'θ', 2.4)
d.texte(.55 * M[0] + 1.6, -.55 * M[1] - .8, 'R', 'start')
pesanteur(d, R + 3, -8)
d.save('M2_7_enon_img1', F)

# arc parcouru pour trois rayons : R_c/2, R_c et 4 R_c (temps en 1/b, arc en v_o/b)
d = Dessin()
g_ = d.graphe(0, 40, 5.6, 36)
d.axes(g_, 12.6, -.28, 1.16, 'b t', 's', x0=0)
d.courbe(g_, lambda x: 2 * math.exp(-x / 2) * sin(x / 2), 0, 12, couleur=1, n=600)
d.courbe(g_, lambda x: x * math.exp(-x / 2), 0, 12, couleur=0, n=600)
d.courbe(g_, lambda x: 4 / math.sqrt(3) * math.exp(-x / 2) * math.sinh(math.sqrt(3) * x / 4), 0, 12, couleur=2, n=600)
d.rappel(g_, (2, 0), (2, 2 / math.e)); d.repere(g_, x=2, nom='2')
d.repere(g_, x=2 * PI, nom='2π')
d.texte(g_.X(7.4), g_.Y(1.12), 'R = `4` R_{.c}', 'start', COURBES[2])
d.texte(g_.X(7.4), g_.Y(.97), 'R = R_{.c}', 'start', COURBES[0])
d.texte(g_.X(7.4), g_.Y(.82), 'R = R_{.c}` / 2`', 'start', COURBES[1])
d.save('M2_7_cor_img1', F)

# M2.8 : tir
d = Dessin()
axes(d, -3, 46, -3, 32, 'y', 'z')
vecteur(d, (0, 0), (14 * cos(.8), 14 * sin(.8)), 'v_o', 'h')
arc(d, (0, 0), 6, 0, .8, 'α', 2.0)
pesanteur(d, 36, 28)
d.save('M2_8_enon_img1', F)

# M2.8 : parabole de sûreté et deux tirs
d = Dessin()
p = 44.0                      # portée maximale v0²/g
axes(d, -4, p + 9, -3, 32, 'y', 'z')
for i in range(-6, 14):
    k = 3.4 * i
    y1 = -p + sqrt(2 * p * p + 2 * p * k)
    y0 = max(k, 0.0)
    if y1 > y0 + .4:
        d.brut('<path d="M %.3f %.3f L %.3f %.3f" fill="none" stroke="#b9b9b9" stroke-width="0.12"/>' % (y0, -(y0 - k), y1, -(y1 - k)), pt(y0, y0 - k), pt(y1, y1 - k))
courbe(d, lambda y: (y, p / 2 - y * y / (2 * p)), 0, p, couleur=1)
ym, zm = .55 * p, .2 * p
D = sqrt(p * p - 2 * p * zm - ym * ym)
for u, c in (((p - D) / ym, 0), ((p + D) / ym, 0)):
    z = lambda y, u=u: y * u - y * y * (1 + u * u) / (2 * p)
    fin = 2 * p * u / (1 + u * u)
    courbe(d, lambda y, z=z: (y, z(y)), 0, fin, couleur=c)
d.point(pt(ym, zm), 'M', 'hd', 1.4)
d.texte(1.6, -p / 2 - 1.4, 'v_o²/2g' if False else '`sommet`', 'start') if False else None
d.fil((-.9, -p / 2), (.9, -p / 2)); d.texte(-1.6, -p / 2 + 1.1, 'H', 'end')
d.fil((p, -.9), (p, .9)); d.texte(p, 3.8, '`2`H')
d.texte(11.2, -15.0, '`tir en cloche`')
d.texte(28.5, -16.0, '`parabole de sûreté`', 'start')
d.texte(23.0, -3.4, '`tir tendu`')
d.save('M2_8_cor_img1', F)

# M2.9 (réécrit) : anneau sur un cercle, fil passant au sommet et contrepoids
d = Dessin()
R, th = 22.0, 1.15
cercle(d, (0, 0), R)
A9, B9 = (0, -R), (0, R)
M = (R * sin(th), -R * cos(th))
ligne(d, (0, 0), A9, True); ligne(d, (0, 0), M, True)
ligne(d, M, B9); ligne(d, B9, (0, 8.5))
rect(d, -2.6, 3.5, 2.6, 8.5)
disque(d, B9, 1.0)
d.texte(0, -R - 2.6, 'B')
d.texte(0, R + 4.6, 'A')
d.texte(-1.8, 1.4, 'O', 'end')
d.texte(-4.0, -4.6, "m'", 'end')
disque(d, M); d.texte(M[0] + 2.4, -M[1] + 1.4, 'M', 'start')
arc(d, (0, 0), 8, -PI / 2, -PI / 2 + th, 'θ', 2.6)
pesanteur(d, R + 8, 14)
d.save('M2_9_enon_img1', F)

d = Dessin()
R, th = 26.0, 1.25
cercle(d, (0, 0), R)
B9 = (0, R)
M = (R * sin(th), -R * cos(th))
ligne(d, (0, 0), B9, True); ligne(d, (0, 0), M, True); ligne(d, M, B9, True)
d.point(pt(0, 0), 'O', 'g', 1.2)
disque(d, B9, 1.0); d.texte(0, -R - 2.6, 'B')
ur = (sin(th), -cos(th)); et = (cos(th), sin(th))
dB = (B9[0] - M[0], B9[1] - M[1]); nB = sqrt(dB[0]**2 + dB[1]**2)
vecteur(d, M, (15 * dB[0] / nB, 15 * dB[1] / nB), 'T', 'h')
vecteur(d, M, (0, -18), 'P', 'g')
vecteur(d, M, (11 * ur[0], 11 * ur[1]), 'N', 'b')
vecteur(d, M, (9 * et[0], 9 * et[1]), 'u_θ', 'd')
aMO, aMB = math.atan2(-M[1], -M[0]), math.atan2(dB[1], dB[0])
if aMB - aMO > PI: aMB -= 2 * PI
if aMO - aMB > PI: aMB += 2 * PI
arc(d, M, 7.5, aMO, aMB, None, pointe=False)
am = (aMO + aMB) / 2
d.texte(M[0] + 12.0 * cos(am), -(M[1] + 12.0 * sin(am)) + 1.1, 'θ/2', 'middle', kc.ORANGE)
disque(d, M); d.texte(M[0] - 1.8, -M[1] + 4.6, 'M', 'end')
d.save('M2_9_cor_img1', F)

d = Dessin()
R = 24.0
cercle(d, (0, 0), R)
ligne(d, (0, -R - 3), (0, R + 3), True)
t1, t2, t3, te = 5.86, 88.02, 123.56, 106.26
for a0, a1 in ((-t1, t1), (t2, t3), (-t3, -t2)):
    pts = [pt(R * sin(math.radians(a0 + (a1 - a0) * k / 60)), -R * cos(math.radians(a0 + (a1 - a0) * k / 60)))
           for k in range(61)]
    d.brut(kc.poly(pts, color=kc.ACIER, width=1.3), *pts)
for s_, nom_, ancre in ((1, 'θ_e', 'start'), (-1, '−θ_e', 'end')):
    E = (s_ * R * sin(math.radians(te)), -R * cos(math.radians(te)))
    ligne(d, (0, 0), E, True)
    disque(d, E, .8)
    d.texte(E[0] + 3.0 * s_, -E[1] + .4, nom_, ancre)
disque(d, (0, -R), .8)
d.point(pt(0, 0), 'O', 'g', 1.2)
d.texte(1.6, R + 4.4, 'A', 'start'); d.texte(1.6, -R - 2.0, 'B', 'start')
d.save('M2_9_cor_img2', F)

# M2.11 : bille dans un tube tournant
d = Dessin()
u, n = (cos(-.42), sin(-.42)), (-sin(-.42), cos(-.42))
L = 30.0
for e in (.9, -.9):
    ligne(d, (-L * u[0] + e * n[0], -L * u[1] + e * n[1]), (L * u[0] + e * n[0], L * u[1] + e * n[1]))
d.fleche(pt(0, -3), pt(0, 24)); d.texte(1.4, -22, 'z', 'start')
d.fleche(pt(0, 0), pt(34, 0)); d.texte(35, 3, 'y', 'start')
d.fleche(pt(0, 0), pt(-16, -13)); d.texte(-17, 15, 'x', 'end')
d.brut('<path class="s" style="stroke:%s" d="M -5 -15.6 A 5 1.8 0 1 0 5 -15.6"/>' % kc.ORIENT, (-5, -17.4), (5, -13.8))
d.brut(kc.head((5, -15.8), (.55, -.83), kc.ORIENT), (4.4, -15.8), (5.6, -14.9)); d.texte(7.4, -14.6, 'ω', 'start', kc.ORIENT)
B = (17 * u[0], 17 * u[1])
for p0 in ((0, 0), B):
    ligne(d, p0, (p0[0] - 7 * n[0], p0[1] - 7 * n[1]), True)
m0 = (B[0] / 2 - 6 * n[0], B[1] / 2 - 6 * n[1])
d.fleche(pt(*m0), pt(-6 * n[0], -6 * n[1])); d.fleche(pt(*m0), pt(B[0] - 6 * n[0], B[1] - 6 * n[1]))
d.texte(m0[0] - 1.0, -m0[1] + 3.8, 'r')
disque(d, B, 1.2); d.texte(B[0] + 1.2, -B[1] - 2.6, 'B')
d.texte(-1.6, -1.6, 'O', 'end')
d.texte(-L * u[0] - 1.0, L * u[1] - 2.6, 'T')
pesanteur(d, 26, 20)
d.save('M2_11_enon_img1', F)

# M2.11 (corrigé) : vue de dessus
d = Dessin()
th = .55
u, n = (cos(th), sin(th)), (-sin(th), cos(th))
L = 30.0
for e in (1.0, -1.0):
    ligne(d, (-L * u[0] + e * n[0], -L * u[1] + e * n[1]), (L * u[0] + e * n[0], L * u[1] + e * n[1]))
d.fleche(pt(0, 0), pt(34, 0)); d.texte(35, 3, 'x', 'start')
d.fleche(pt(0, 0), pt(0, 25)); d.texte(1.4, -24, 'y', 'start')
arc(d, (0, 0), 11, 0, th, 'θ', 2.4)
B = (17 * u[0], 17 * u[1])
fvec(d, B, u, 9, 'u_r', 3.0, -2.6)
fvec(d, B, n, 9, 'u_θ', -3.4, .4)
disque(d, B, 1.2); d.texte(B[0] + 1.0, -B[1] + 4.4, 'B', 'start')
disque(d, (0, 0), .7); d.texte(-1.6, 3.4, 'O', 'end')
d.texte(-L * u[0] - 1.6, L * u[1] + 1.0, 'T', 'end')
d.save('M2_11_cor_img1', F)

# M2.10 (réécrit) : centre tournant, puis courbe de résonance
d = Dessin()
a10, th_c, th_p, rp = 14.0, 1.25, .12, 33.0
axes(d, -20, 42, -18, 26, 'x', 'y')
cercle(d, (0, 0), a10)
C10, P10 = (a10 * cos(th_c), a10 * sin(th_c)), (rp * cos(th_p), rp * sin(th_p))
ligne(d, (0, 0), C10, True); ligne(d, (0, 0), P10, True)
ressort(d, C10, P10, 9, 1.4)
disque(d, C10, .9); d.texte(C10[0] - .6, -C10[1] - 2.4, 'C', 'middle')
disque(d, P10); d.texte(P10[0] + 2.0, -P10[1] - 1.0, 'P', 'start')
arc(d, (0, 0), 6, 0, th_c, 'ωt', 3.4)
d.brut(kc.arc(pt(0, 0), a10, 100, 165, color=kc.ORIENT, width=.3, fleche=True), pt(-a10, 0), pt(0, a10))
d.texte(-a10 * .84, -a10 * .84 - .2, 'ω', 'end', kc.ORIENT)
d.save('M2_10_enon_img1', F)

d = Dessin()
g = d.graphe(0, 36, 24, 6)
d.axes(g, 2.6, -.5, 5.9, 'ω/ω_{.o}', 'r/a')
d.courbe(g, lambda x: 1 / sqrt((1 - x * x)**2 + x * x / 25), 0, 2.4, n=900)
d.rappel(g, (0, 5), (1, 5)); d.rappel(g, (1, 5), (1, 0))
d.repere(g, x=1, nom='1'); d.repere(g, y=5, nom='Q'); d.repere(g, y=1, nom='1')
d.save('M2_10_cor_img1', F)


planche(F, os.path.join(os.environ.get('TEMP', ICI), 'planche_M2.png'))
print('figures écrites')
