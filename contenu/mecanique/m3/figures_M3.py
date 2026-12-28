"""Schémas des exercices M3.1 à M3.16."""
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


from couleurs import colorer   # noqa: E402
colorer(globals())


# M3.1 : charge sur un plan incliné
d = Dessin()
al = .32
A, B = (0, 0), (42 * cos(al), 42 * sin(al))
guide(d, A, (56 * cos(al), 56 * sin(al))); ligne(d, A, (54, 0))
disque(d, A, 1.1); disque(d, B, 1.1)
d.texte(-2.2, 1.0, 'A', 'end'); d.texte(B[0] + 1.2, -B[1] + 4.0, 'B', 'start')
d.texte(-1.0, -3.2, 'q'); d.texte(B[0] - 1.8, -B[1] - 2.6, 'q')
arc(d, A, 11, 0, al, 'α', 2.2)
ligne(d, B, (B[0], 0), True); cote(d, (B[0] + 5, 0), (B[0] + 5, B[1]), 'h', 'd')
pesanteur(d, 4, 26)
d.save('M3_1_enon_img1', F)

# M3.2 : guide hémicylindrique
d = Dessin()
R = 24.0
arc_pts(d, (0, 0), R, PI, 2 * PI, 'guide')
ligne(d, (-R, 0), (R, 0), True)
disque(d, (R, 0)); d.texte(R + 2.4, -1.0, 'A', 'start')
disque(d, (0, -R)); d.texte(0, R + 5.4, 'B')
d.point(pt(0, 0), 'O', 'hg', 1.2)
ligne(d, (0, 0), (R * cos(-.8), R * sin(-.8)), True); d.texte(.55 * R * cos(-.8) + 2, -.55 * R * sin(-.8) - .5, 'R')
pesanteur(d, R + 10, 0)
d.save('M3_2_enon_img1', F)

# M3.3 : les deux chemins
d = Dessin()
m, n = 26.0, 38.0
axes(d, -4, n + 10, -4, m + 9)
ligne(d, (0, m), (n, 0))
d.fleche(pt(0, m), pt(n * .55, m * .45)); d.fleche(pt(0, m), pt(0, m * .4)); d.fleche(pt(0, 0), pt(n * .55, 0))
disque(d, (0, m), .9); disque(d, (n, 0), .9)
d.texte(-2.0, -m + 1, 'M', 'end'); d.texte(n, 4.4, 'N')
d.save('M3_3_enon_img1', F)

# M3.4 : anneau et ressort
d = Dessin()
dd, x = 26.0, 32.0
axes(d, -18, 46, -6, dd + 10)
ressort(d, (0, dd), (x, 0), 12, 1.6)
disque(d, (0, dd), .8); d.texte(1.8, -dd - 1.8, 'A', 'start')
disque(d, (x, 0), 1.6); d.texte(x, 5.0, 'M')
cote(d, (-8, 0), (-8, dd), 'd', 'g'); ligne(d, (-9.5, dd), (0, dd), True)
d.save('M3_4_enon_img1', F)

# M3.4 : énergie potentielle dans les deux cas
for nom, dist in (('M3_4_cor_img1', 1.35), ('M3_4_cor_img2', .6)):
    d = Dessin()
    sx, sy = 13.0, (16.0 if dist > 1 else 34.0)
    axes(d, -30, 30, -3, 30, 'x', 'E_p', origine=False)
    courbe(d, lambda u: (sx * u, sy * (sqrt(dist * dist + u * u) - 1) ** 2), -1.9, 1.9)
    if dist < 1:
        u0 = sqrt(1 - dist * dist)
        for s in (-1, 1):
            d.fil((s * sx * u0, -.8), (s * sx * u0, .8))
        d.texte(sx * u0, 4.6, 'x_e'); d.texte(-sx * u0, 4.6, '−x_e')
    d.texte(-1.6, 3.6, 'O', 'end')
    d.save(nom, F)

# M3.5 : trajectoire elliptique
d = Dessin()
a, b = 30.0, 17.0
axes(d, -38, 40, -23, 26)
cercle(d, (0, 0), a, b)
M = (a * cos(.75), b * sin(.75))
vecteur(d, (0, 0), M); disque(d, M); d.texte(M[0] + 2.2, -M[1] - 1.0, 'M', 'start')
disque(d, (a, 0), .8); disque(d, (0, b), .8)
d.texte(a + 1.2, 3.8, 'A', 'start'); d.texte(-1.6, -b - 1.4, 'B', 'end')
d.save('M3_5_enon_img1', F)

# M3.6 : puits gaussien
d = Dessin()
sx, E0 = 16.0, 24.0
axes(d, -42, 42, -E0 - 5, 9, 'x', 'E_p', origine=False)
courbe(d, lambda u: (sx * u, -E0 * exp(-u * u)), -2.5, 2.5)
d.texte(1.8, E0 + 3.0, '−E_o', 'start')
xm = sqrt(math.log(2))
ligne(d, (-sx * xm, -E0 / 2), (sx * xm, -E0 / 2), True)
ligne(d, (sx * xm, -E0 / 2), (sx * xm, 0), True); d.texte(sx * xm, -1.6, 'x_m')
d.texte(-sx * xm - 1.5, E0 / 2 + 1.1, '−E_o/2', 'end')
d.texte(-1.6, -1.4, 'O', 'end')
d.save('M3_6_cor_img1', F)

# M3.7 : perle sur un demi-cercle avec ressort (x vertical descendant)
d = Dessin()
d.vitesses = ('V',); d.unitaires = tuple(d.unitaires) + ('v',)   # v est ici un vecteur de base
a, th = 25.0, .8
O, W, P = (0, 0), (0, a), (a * sin(th), -a * cos(th))
arc_pts(d, O, a, PI, 2 * PI, 'guide')
d.fleche(pt(-a - 6, 0), pt(a + 12, 0)); d.texte(a + 13, 3, 'y', 'start')
d.fleche(pt(0, a), pt(0, -a - 11)); d.texte(-1.6, a + 11, 'x', 'end')
ressort(d, W, P, 10, 1.6)
ligne(d, O, P, True)
ligne(d, (-5, a), (5, a))
for k in range(5):
    ligne(d, (-5 + 2.4 * k, a), (-3.4 + 2.4 * k, a + 1.8))
disque(d, P); d.texte(P[0] + 2.6, -P[1] + .6, 'P', 'start')
d.texte(-2.4, -a + 3.6, 'Ω', 'end'); d.texte(-1.6, -1.4, 'O', 'end')
arc(d, O, 8, -PI / 2, -PI / 2 + th, 'θ', 2.4)
vecteur(d, P, (9 * sin(th), -9 * cos(th)), 'u', 'd')
vecteur(d, P, (9 * cos(th), 9 * sin(th)), 'v', 'h')
pesanteur(d, a + 10, 22)
d.save('M3_7_enon_img1', F)

# M3.7 (corrigé) : forces sur la perle
d = Dessin()
d.vitesses = ('V',); d.unitaires = tuple(d.unitaires) + ('v',)   # v est ici un vecteur de base
a, th = 25.0, .8
O, W, P = (0, 0), (0, a), (a * sin(th), -a * cos(th))
arc_pts(d, O, a, PI, 2 * PI, 'guide')
d.fleche(pt(-a - 6, 0), pt(a + 12, 0)); d.texte(a + 13, 3, 'y', 'start')
d.fleche(pt(0, a), pt(0, -a - 11)); d.texte(-1.6, a + 11, 'x', 'end')
ligne(d, W, P, True); ligne(d, O, P, True)
ur, vr = (sin(th), -cos(th)), (cos(th), sin(th))
uw = (W[0] - P[0], W[1] - P[1]); n_ = sqrt(uw[0] ** 2 + uw[1] ** 2); uw = (uw[0] / n_, uw[1] / n_)
for u_, L_, nom, dx, dy, c in ((uw, 13.0, 'T', 3.4, 1.0, kc.VIEUX_ROSE), ((-ur[0], -ur[1]), 9.0, 'N', -3.4, -1.0, kc.VIEUX_ROSE),
                               ((0, -1), 11.0, 'g', -2.6, 0.0, kc.VIEUX_ROSE), (ur, 9.0, 'u', 3.0, .4, '#000'), (vr, 9.0, 'v', 2.6, 1.2, '#000')):
    q = (P[0] + u_[0] * L_, P[1] + u_[1] * L_)
    d.brut(kc.arrow(pt(*P), pt(*q), color=c, width=.25), pt(*P), pt(*q))
    nom_vecteur(d, (q[0] + dx, q[1] + dy), nom)
disque(d, P); d.texte(P[0] + 2.8, -P[1] - .4, 'P', 'start')
d.texte(P[0] - 4.4, -(P[1] - 11.0) + 1.0, 'M', 'end')
d.texte(-2.4, -a + 1.0, 'Ω', 'end'); d.texte(-1.6, -1.4, 'O', 'end'); disque(d, W, .7); disque(d, O, .6)
arc(d, O, 8, -PI / 2, -PI / 2 + th, 'θ', 2.4)
d.save('M3_7_cor_img1', F)

# M3.8 (corrigé) : forces sur la droite OA
d = Dessin()
u_ = (cos(.5), sin(.5))
ligne(d, (0, 0), (52 * u_[0], 52 * u_[1]), True)
A_ = (30 * u_[0], 30 * u_[1])
for p0, L_, sens, nom, dx, dy, c in (((0, 0), 9.0, 1, 'I', 1.0, -3.2, '#000'), (A_, 12.0, -1, 'F_1', -.6, 3.4, kc.VIEUX_ROSE),
                                     (A_, 12.0, 1, 'F_2', -1.2, 3.4, kc.VIEUX_ROSE)):
    q = (p0[0] + sens * u_[0] * L_, p0[1] + sens * u_[1] * L_)
    d.brut(kc.arrow(pt(*p0), pt(*q), color=c, width=.25), pt(*p0), pt(*q))
    nom_vecteur(d, (q[0] + dx, q[1] + dy), nom)
disque(d, A_); d.texte(A_[0] + 1.0, -A_[1] + 4.6, 'A', 'start')
disque(d, (0, 0), .7); d.texte(-1.6, 1.4, 'O', 'end')
d.save('M3_8_cor_img1', F)

# M3.9 : élastique et quart de cercle
d = Dessin()
a, th, l0 = 30.0, .95, 20.0
O, B, A, M = (0, 0), (a, 0), (a + l0, 0), (a * cos(th), -a * sin(th))
arc_pts(d, O, a, -PI / 2, 0, 'guide')
ligne(d, O, (a, 0), True); ligne(d, O, (0, -a - 4), True); ligne(d, O, M, True)
ligne(d, B, A); ligne(d, B, M)
ligne(d, (A[0], 4), (A[0], -4))
disque(d, B, .8); disque(d, M)
d.texte(-1.8, -1.0, 'O', 'end'); d.texte(a, -2.6, 'B'); d.texte(A[0] + 1.6, -1.6, 'A', 'start')
d.texte(M[0] + 1.6, -M[1] + 4.6, 'M', 'start'); d.texte(a / 2, -1.8, 'a')
arc(d, O, 9, 0, -th, 'θ', 2.4)
cote(d, (a, 6), (A[0], 6), 'l_o', 'h')
pesanteur(d, -6, -12)
d.save('M3_9_enon_img1', F)

# M3.9 (corrigé) : élastique vertical, trois états
d = Dessin()
for x, L, nom, masse, titre in ((0, 24.0, 'l_o', False, '`à vide`'), (26, 34.0, 'l_e', True, '`à l’équilibre`'), (52, 44.0, 'l', True, '`à la date `t')):
    ligne(d, (x - 4, 0), (x + 4, 0))
    ligne(d, (x, 0), (x, -L))
    if masse:
        disque(d, (x, -L)); d.texte(x + 2.6, L + 1.2, 'M', 'start')
    cote(d, (x - 6, 0), (x - 6, -L), nom, 'g')
    d.texte(x, -4.0, titre)
ligne(d, (-2, -24), (30, -24), True); ligne(d, (3, -34), (26, -34), True)
cote(d, (9, -24), (9, -34), 'a', 'd')
d.fleche(pt(66, 0), pt(66, -40)); d.texte(67.6, 40, 'x', 'start')
vecteur(d, (66, 0), (0, -9), 'u_x', 'd')
disque(d, (66, 0), .6); 
d.save('M3_9_cor_img1', F)

# M3.9 (corrigé) : forces sur le cercle
d = Dessin()
a, th, l0 = 30.0, .95, 20.0
O, B, A, M = (0, 0), (a, 0), (a + l0, 0), (a * cos(th), -a * sin(th))
arc_pts(d, O, a, -PI / 2, 0, 'guide')
ligne(d, O, (a, 0), True); ligne(d, O, (0, -a - 4), True); ligne(d, O, M, True)
ligne(d, B, A); ligne(d, B, M)
ligne(d, (A[0], 4), (A[0], -4))
disque(d, B, .8)
d.texte(-1.8, -1.0, 'O', 'end'); d.texte(a, -2.6, 'B'); d.texte(A[0] + 1.6, -1.6, 'A', 'start')
arc(d, O, 9, 0, -th, 'θ', 2.4)
ub = ((B[0] - M[0]), (B[1] - M[1])); n_ = sqrt(ub[0] ** 2 + ub[1] ** 2); ub = (ub[0] / n_, ub[1] / n_)
ur = (cos(th), -sin(th))
for u, L, nom, dx, dy in ((ub, 12.0, 'T', -3.6, -.4), ((-ur[0], -ur[1]), 11.0, 'R', -3.6, -.6), ((0, -1), 12.0, 'P', 3.2, 0.0)):
    q = (M[0] + u[0] * L, M[1] + u[1] * L)
    d.brut(kc.arrow(pt(*M), pt(*q), color=kc.VIEUX_ROSE, width=.25), pt(*M), pt(*q))
    nom_vecteur(d, (q[0] + dx, q[1] + dy), nom)
disque(d, M); d.texte(M[0] + 2.6, -M[1] + 1.6, 'M', 'start')
d.save('M3_9_cor_img2', F)

# M3.10 (réécrit) : pendule électrostatique, puis énergie potentielle
d = Dessin()
a3, th3 = 38.0, .62
Pm, A3 = (a3 * sin(th3), -a3 * cos(th3)), (0, -a3)
ligne(d, (-6, 0), (6, 0))
ligne(d, (0, 0), (0, -a3 - 8), True)
ligne(d, (0, 0), Pm)
ligne(d, A3, Pm, True)
disque(d, Pm, 1.4); disque(d, A3, 1.4); disque(d, (0, 0), .6)
d.texte(-1.6, -1.4, 'O', 'end'); d.texte(A3[0] - 2.4, -A3[1] + 1.0, 'A', 'end')
d.texte(Pm[0] - .4, -Pm[1] - 2.8, 'P', 'start')
u = (Pm[0] - A3[0], Pm[1] - A3[1]); n = sqrt(u[0]**2 + u[1]**2)
vect(d, Pm, (Pm[0] + 12 * u[0] / n, Pm[1] + 12 * u[1] / n))
nom_vecteur(d, (Pm[0] + 12 * u[0] / n + 2.2, Pm[1] + 12 * u[1] / n + 1.6), 'F')
d.texte((Pm[0] + A3[0]) / 2 + .6, -(Pm[1] + A3[1]) / 2 + 4.2, 'r')
d.texte(Pm[0] / 2 + 1.6, -Pm[1] / 2 - .4, 'a', 'start'); d.texte(-1.6, a3 / 2, 'a', 'end')
arc(d, (0, 0), 11, -PI / 2, -PI / 2 + th3, 'θ', 2.4)
pesanteur(d, 36, -8)
d.save('M3_10_enon_img1', F)

d = Dessin()
K3 = (2 * sin(PI / 12))**3
f3 = lambda t: -cos(t) + K3 / (2 * sin(t / 2))
g = d.graphe(0, 26, 24, 20)
d.axes(g, 2.9, -.85, 1.2, 'θ', 'E_p')
d.courbe(g, f3, .12, 2.55, n=900)
d.rappel(g, (PI / 6, 0), (PI / 6, f3(PI / 6))); d.rappel(g, (0, f3(PI / 6)), (PI / 6, f3(PI / 6)))
d.repere(g, x=PI / 6, nom='θ_e', cote='h')
d.save('M3_10_cor_img1', F)


# M3.11 (réécrit) : anneau et ressort, puis pesanteur apparente
d = Dessin()
R3, th = 24.0, .85
cercle(d, (0, 0), R3)
A, M = (-R3, 0), (R3 * cos(th), R3 * sin(th))
ligne(d, (-R3, 0), (R3, 0), True)
ressort(d, A, M)
ligne(d, (0, 0), M, True)
disque(d, A, .9); disque(d, (0, 0), .6); disque(d, M)
d.texte(-R3 - 2.0, 1.0, 'A', 'end'); d.texte(1.0, 4.4, 'O', 'start')
d.texte(M[0] + 2.2, -M[1] - .4, 'M', 'start')
d.texte(M[0] / 2 + 1.8, -M[1] / 2 + 2.0, 'r', 'start')
pesanteur(d, R3 + 10, R3)
d.save('M3_11_enon_img1', F)

d = Dessin()
al = math.atan(.75 / .981)
g0 = -PI / 2 - al
phi = 1.15
cercle(d, (0, 0), R3)
ligne(d, (0, 0), (0, -R3 - 7), True)
ligne(d, (R3 * cos(g0 + PI), R3 * sin(g0 + PI)), (R3 * cos(g0), R3 * sin(g0)), True)
vect(d, (0, 0), (17 * cos(g0), 17 * sin(g0)))
nom_vecteur(d, (19 * cos(g0) - 3.6, 19 * sin(g0) + 1.0), "g'")
M = (R3 * cos(g0 + phi), R3 * sin(g0 + phi))
ligne(d, (0, 0), M)
disque(d, M); d.texte(M[0] + 1.6, -M[1] + 4.4, 'M', 'start')
for s_ in (1, -1):
    q = (R3 * cos(g0 + s_ * 2.054), R3 * sin(g0 + s_ * 2.054))
    disque(d, q, .8)
    d.texte(q[0] * 1.1, -q[1] * 1.1 + 1.0, 'N = `0`', 'start' if q[0] > 0 else 'end')
disque(d, (-R3, 0), .9); d.texte(-R3 - 2.0, 1.0, 'A', 'end')
disque(d, (0, 0), .6); d.texte(-1.2, -1.6, 'O', 'end')
arc(d, (0, 0), 7, -PI / 2, g0, 'α', 2.2)
arc(d, (0, 0), 11, g0, g0 + phi, 'φ', 2.4)
d.save('M3_11_cor_img1', F)


# M3.12 : r(t) dans l'état lié et dans l'état libre
d = Dessin()
r0, T = 18.0, 30.0
axes(d, -4, 54, -4, 44, 't', 'r')
courbe(d, lambda t: (t, r0 * sqrt(max(0.0, 1 - (t / T) ** 2))), 0, T)
courbe(d, lambda t: (t, sqrt(r0 ** 2 + (t * .72) ** 2)), 0, 48, couleur=1)
ligne(d, (0, 0), (48, .72 * 48), True)
d.texte(-1.6, -r0 + 1.0, 'r_o', 'end'); d.texte(T, 4.4, 't_1')
d.texte(40, -20.0, '`asymptote`', 'start'); d.texte(38, -9.0, 'E_m < `0`', 'middle'); d.texte(30, -31.0, 'E_m > `0`', 'middle')
d.save('M3_12_cor_img1', F)

# M3.13 : zones interdites
d = Dessin()
axes(d, -30, 32, -26, 28)
c2 = 90.0
# hachures de la zone interdite, entre les deux branches
def libre(x_, y_):
    return all(((x_ - x0) / 9.0) ** 2 + ((y_ - y0) / 3.6) ** 2 > 1 for x0, y0 in ((16, 14), (-16, -17)))
for k_ in range(-8, 9):
    seg = []
    for i_ in range(0, 525):
        x_ = -26 + i_ * .1
        y_ = x_ + 6.0 * k_
        dedans = -22 <= y_ <= 22 and x_ * y_ > -c2 and libre(x_, y_) and abs(x_) > .6 and abs(y_) > .6
        if dedans:
            seg.append((x_, y_))
        else:
            if len(seg) > 8:
                d.fil((seg[0][0], -seg[0][1]), (seg[-1][0], -seg[-1][1]))
            seg = []
    if len(seg) > 8:
        d.fil((seg[0][0], -seg[0][1]), (seg[-1][0], -seg[-1][1]))
d.texte(5.5, 24, 'xy = E_m/k', 'start')
courbe(d, lambda u: (u, -c2 / u), -26, -3.8)
courbe(d, lambda u: (u, -c2 / u), 3.8, 26)
d.texte(16, -14, '`interdit`', 'middle'); d.texte(-16, 17, '`interdit`', 'middle')
d.texte(21, 18, '`permis`', 'middle'); d.texte(-21, -16, '`permis`', 'middle')
d.save('M3_13_cor_img1', F)

# M3.15 : perle sur un cercle vertical, rappelée vers le sommet par un ressort
d = Dessin()
a, th = 24.0, 1.15
O, A, M = (0, 0), (0, a), (a * sin(th), -a * cos(th))
cercle(d, O, a)
ligne(d, (0, -a - 8), (0, a + 8), True)
ressort(d, A, M, 9, 1.8); ligne(d, O, M)
disque(d, A, .9); disque(d, M, 1.5); disque(d, O, .7)
d.texte(2.0, -a - 3.0, 'A', 'start'); d.texte(-1.8, -.4, 'O', 'end')
d.texte(M[0] + 3.0, -M[1] + 1.4, 'M', 'start')
arc(d, O, 10, -PI / 2, -PI / 2 + th, 'θ', 2.6)
d.fleche(pt(-a - 9, 8), pt(-a - 9, -10), 'g', 'd')
d.save('M3_15_enon_img1', F)

# positions d'équilibre en fonction de la masse : cos(θ/2) = 1/(2 - m/m_c)
d = Dessin()
sx, sy = 30.0, 11.0
axes(d, -3, 68, -29, 31, 'm', 'θ', origine=False)
br = lambda x: 2 * math.acos(1 / (2 - x))
courbe(d, lambda x: (sx * x, sy * br(x)), 0, 1.0, couleur=0)
courbe(d, lambda x: (sx * x, -sy * br(x)), 0, 1.0, couleur=0)
courbe(d, lambda x: (sx * x, 0), 1.0, 2.0, couleur=0)
ligne(d, (2 * sx, -1), (2 * sx, 1)); d.texte(2 * sx, 4.6, '`2`m_{.c}', 'middle')
for k_ in range(10):
    trace(d, [(sx * (.1 * k_), 0), (sx * (.1 * k_ + .06), 0)], couleur=1)
ligne(d, (sx, -1), (sx, 1)); d.texte(sx + 1.0, 4.6, 'm_{.c}', 'start')
d.texte(-1.4, -sy * br(0) + 1.0, '2π/3', 'end'); d.texte(-1.4, sy * br(0) + 1.0, '−2π/3', 'end')
d.texte(14, -24, '`stable`', 'start', COURBES[0]); d.texte(38, -2.4, '`stable`', 'start', COURBES[0])
d.texte(6, 5.6, '`instable`', 'start', COURBES[1])
d.save('M3_15_cor_img1', F)

# M3.16 : cône
d = Dessin()
H, al = 40.0, .55
R = H * math.tan(al)
cercle(d, (0, H), R, .28 * R)
ligne(d, (0, 0), (-R, H)); ligne(d, (0, 0), (R, H))
d.fleche(pt(0, 0), pt(0, H + 13)); d.texte(1.6, -H - 11, 'z', 'start')
z = .62 * H; r = z * math.tan(al)
M = (r, z)
disque(d, M); d.texte(M[0] + 2.4, -M[1] + 2.0, 'M', 'start')
ligne(d, (0, z), M, True)
vecteur(d, M, (-11 * cos(al), 11 * sin(al)), 'N', 'h')
vecteur(d, M, (0, -12), 'P', 'd')
arc(d, (0, 0), 12, PI / 2, PI / 2 - al, 'α', 2.4)
d.texte(-1.8, 1.4, 'O', 'end')
d.save('M3_16_enon_img1', F)

# M3.16 : énergie potentielle effective
d = Dessin()
sx, sy = 16.0, 14.0
axes(d, -3, 62, -3, 56, 'r', 'E_{p,eff}', origine=True)
courbe(d, lambda u: (sx * u, sy * (1.0 / (2 * u * u) * 1.6 + u)), .52, 2.9)
rm = 1.6 ** (1 / 3)
E = sy * (.8 / 1.0 + 1.0) * 1.12
f = lambda u: sy * (.8 / (u * u) + u)
def racine(lo, hi):
    for _ in range(60):
        mi = (lo + hi) / 2
        lo, hi = (mi, hi) if (f(mi) - E) * (f(lo) - E) > 0 else (lo, mi)
    return lo
r1, r2 = racine(.3, rm), racine(rm, 3)
ligne(d, (0, E), (50, E), True)
for u, nom in ((r1, 'r_1'), (r2, 'r_2')):
    ligne(d, (sx * u, 0), (sx * u, E), True); d.texte(sx * u, 4.6, nom)
ligne(d, (0, 0), (40, sy * 2.5), True)
d.texte(40, -sy * 2.5 + 4.6, '`asymptote`', 'start')
d.texte(-1.6, -E + 1.0, 'E_m', 'end')
d.save('M3_16_cor_img1', F)

planche(F, os.path.join(os.environ.get('TEMP', ICI), 'planche_M3.png'))
print('figures écrites')
