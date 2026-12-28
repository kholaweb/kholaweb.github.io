"""Schémas des exercices M4.1 à M4.7."""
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


def hachures(d, x0, x1, y, sens=1, pas=2.4):
    """Sol (sens = -1) ou plafond (sens = 1) hachuré."""
    ligne(d, (x0, y), (x1, y))
    x = x0
    while x + 1.6 <= x1 + .01:
        ligne(d, (x, y), (x + 1.6, y + 1.8 * sens))
        x += pas


from couleurs import colorer   # noqa: E402
colorer(globals())


# M4.1 : deux ressorts en opposition
d = Dessin()
h = 30.0
hachures(d, -7, 7, h, 1); hachures(d, -7, 7, -h, -1)
ressort(d, (0, h), (0, 0), 10, 1.8); ressort(d, (0, 0), (0, -h), 10, 1.8)
d.fleche(pt(-22, 0), pt(30, 0)); d.texte(31, 3.2, 'x', 'start')
disque(d, (0, 0), 1.6); d.texte(-4.0, -2.0, 'm', 'end'); d.texte(1.8, 4.6, 'O', 'start')
cote(d, (-13, 0), (-13, h), 'a', 'g'); cote(d, (-13, -h), (-13, 0), 'a', 'g')
d.texte(4.4, -h / 2, 'R_1', 'start'); d.texte(4.4, h / 2 + 2, 'R_2', 'start')
d.save('M4_1_enon_img1', F)

# M4.2 : trois ressorts, deux masses
d = Dessin()
L = 22.0
for x, s in ((0, -1), (3 * L, 1)):
    ligne(d, (x, -5), (x, 5))
    for k in range(5):
        ligne(d, (x, -5 + 2.2 * k), (x + 1.8 * s, -3.4 + 2.2 * k))
for i in range(3):
    ressort(d, (i * L, 0), ((i + 1) * L, 0), 10, 1.6)
disque(d, (L, 0), 1.6); disque(d, (2 * L, 0), 1.6)
d.texte(L, -4.4, 'm'); d.texte(2 * L, -4.4, 'm')
d.fleche(pt(-2, -11), pt(3 * L + 9, -11)); d.texte(3 * L + 10, 14.2, 'x', 'start')
for x, nom in ((L, 'O_1'), (2 * L, 'O_2')):
    ligne(d, (x, -9.8), (x, -12.2)); d.texte(x, 17.4, nom)
d.save('M4_2_enon_img1', F)

# M4.3 : sphère suspendue dans un liquide
d = Dessin()
hachures(d, -9, 9, 40, 1)
ressort(d, (0, 40), (0, 4), 12, 2.0)
ligne(d, (0, 4.4), (0, 3))
disque(d, (0, 2), 2.6); d.texte(4.6, -.6, 'm, r', 'start')
ligne(d, (-13, 14), (-13, -10)); ligne(d, (13, 14), (13, -10)); ligne(d, (-13, -10), (13, -10))
ligne(d, (-13, 10), (13, 10))
for y in (6.5, -2.5, -6.5):
    ligne(d, (-11, y), (-7, y)); ligne(d, (6, y), (10, y))
d.texte(15.4, -5.0, 'η', 'start')
pesanteur(d, 24, 30)
d.save('M4_3_enon_img1', F)

# M4.4 : pointe d'un microscope à force atomique (surface en z = 0)
d = Dessin()
hachures(d, -20, 14, 0, -1)
hachures(d, -6, 6, 42, 1)
ressort(d, (0, 42), (0, 14), 9, 1.8)
disque(d, (0, 14), 1.6)
d.texte(3.6, -13.0, 'm', 'start'); d.texte(3.6, -30, 'k', 'start')
ligne(d, (-18, 24), (6, 24), True)
d.texte(7.4, -23.0, '`cote de repos`', 'start')
cote(d, (-9, 0), (-9, 14), 'z', 'g'); cote(d, (-16, 0), (-16, 24), 'd', 'g')
d.fleche(pt(30, 0), pt(30, 36)); d.texte(31.4, -34, 'z', 'start')
d.fleche(pt(30, 4), pt(30, 12), 'u_z', 'd')
d.save('M4_4_enon_img1', F)


def brisee(d, pts, couleur):
    d.brut(kc.poly([pt(*q) for q in pts], color=couleur, width=.35), *[pt(*q) for q in pts])


def tirets(d, pts, couleur, pas=1.6):
    """Tirets de longueur constante le long de la courbe."""
    fin = [pts[0]]
    for p, q in zip(pts, pts[1:]):
        n = 1 + int(math.hypot(q[0] - p[0], q[1] - p[1]) / .1)
        fin += [(p[0] + (q[0] - p[0]) * k_ / n, p[1] + (q[1] - p[1]) * k_ / n) for k_ in range(1, n + 1)]
    L, seg = 0.0, [fin[0]]
    for p, q in zip(fin, fin[1:]):
        L += math.hypot(q[0] - p[0], q[1] - p[1])
        if int(L / pas) % 2 == 0:
            seg.append(q)
        else:
            if len(seg) > 1:
                brisee(d, seg, couleur)
            seg = [q]
    if len(seg) > 1:
        brisee(d, seg, couleur)


def pointe(d, p, q, couleur):
    d.brut(kc.arrow(pt(*p), pt(*q), color=couleur, width=.35), pt(*p), pt(*q))


# cote de repos en fonction de la cote d'équilibre, en unités de z_c
d = Dessin()
sx, sy = 17.0, 10.0
g = lambda x: (sx * x, sy * (x + .5 / x ** 2))
axes(d, -3, 58, -3, 41, 'z_{.e}', 'd')
brisee(d, [g(1 + 2.1 * k_ / 80) for k_ in range(81)], COURBES[0])
tirets(d, [g(.40 + .60 * k_ / 33) for k_ in range(34)], COURBES[0])
ligne(d, (sx, 0), (sx, 1.5 * sy), True); ligne(d, (0, 1.5 * sy), (sx, 1.5 * sy), True)
disque(d, (sx, 1.5 * sy), .7)
d.texte(sx, 4.4, 'z_{.c}'); d.texte(-1.4, -1.5 * sy + 1.0, 'd_{.c}', 'end')
d.texte(9.6, -31, '`instable`', 'start', COURBES[0]); d.texte(40, -20, '`stable`', 'start', COURBES[0])
d.save('M4_4_cor_img1', F)

# énergie potentielle, z en unités de z_c, énergie en unités de k z_c²
d = Dessin()
sx, sy, a_ = 24.0, 26.0, .36
E = lambda x, dd: (sx * x, sy * (.5 * (x - dd) ** 2 - .5 / x))
axes(d, -3, 66, -30, 22, 'z', 'E_{.p}', origine=False)
brisee(d, [E(a_ + (2.5 - a_) * k_ / 150, 1.8) for k_ in range(151)], COURBES[0])
brisee(d, [E(a_ + (2.35 - a_) * k_ / 150, 1.2) for k_ in range(151)], COURBES[1])
ligne(d, (sx * a_, -29), (sx * a_, 4), True)
d.texte(sx * a_, -5.6, 'a')
ligne(d, (sx, -.8), (sx, .8)); d.texte(sx, -2.2, 'z_{.c}')
for x in (.664, 1.612):
    disque(d, E(x, 1.8), .7)
d.texte(sx * 2.2, 9.4, 'd > d_{.c}', 'middle', COURBES[0])
q = E(2.35, 1.2); d.texte(q[0] + 1.4, -q[1] + 1.0, 'd < d_{.c}', 'start', COURBES[1])
d.save('M4_4_cor_img2', F)

# déflexion en fonction de la cote de repos, à l'aller et au retour (sans échelle)
d = Dessin()
sx, sy, a_ = 12.0, 8.0, .35
dr = a_ + .5 / a_ ** 2
libre = lambda x: (sx * (x + .5 / x ** 2), sy * .5 / x ** 2)
axes(d, -3, 68, -3, 40, 'd', 'δ')
aller, retour = COURBES[0], COURBES[1]
brisee(d, [libre(1 + 4.4 * k_ / 100) for k_ in range(101)], aller)
brisee(d, [(sx * a_, 0), (sx * 1.5, sy * (1.5 - a_))], aller)
brisee(d, [(sx * 1.5, sy * (1.5 - a_)), (sx * dr, sy * (dr - a_))], retour)
tirets(d, [(sx * 1.5, sy * (.5 + (1.5 - a_ - .5) * k_ / 5)) for k_ in range(6)], aller)
tirets(d, [(sx * dr, sy * (.02 + (dr - a_ - .02) * k_ / 27)) for k_ in range(28)], retour)
p, q = libre(2.6), libre(2.0)
pointe(d, (p[0] + 1, p[1] + 1.6), (q[0] + 2, q[1] + 1.9), aller)
pointe(d, (sx * 2.2, sy * (2.2 - a_) + 2.4), (sx * 2.8, sy * (2.8 - a_) + 2.4), retour)
ligne(d, (sx * 1.5, 0), (sx * 1.5, sy * .5), True); ligne(d, (sx * dr, -.8), (sx * dr, .8))
d.texte(sx * 1.5, 4.4, 'd_{.c}'); d.texte(sx * dr, 4.4, 'd_{.r}'); d.texte(sx * a_, 4.4, 'a')
q = libre(2.3); d.texte(q[0] + 2, -q[1] - 5.2, '`aller`', 'start', aller)
d.texte(sx * 2.3 - 2, -sy * (2.3 - a_) - 4.6, '`retour`', 'end', retour)
d.save('M4_4_cor_img3', F)

# M4.5 : gravimètre
d = Dessin()
a, b, th = 30.0, 44.0, .30
O, A, B = (0, 0), (0, a), (b * cos(th), b * sin(th))
d.fleche(pt(-6, 0), pt(56, 0)); d.texte(57, 3.2, 'y', 'start')
d.fleche(pt(0, -6), pt(0, a + 12)); d.texte(1.6, -a - 10, 'z', 'start')
ligne(d, O, B); ressort(d, A, B, 14, 1.6)
d.point(pt(0, 0), None); disque(d, A, .9); disque(d, B, 1.6)
d.texte(-1.8, -a + 1.0, 'A', 'end'); d.texte(-1.8, 4.6, 'O', 'end'); d.texte(B[0] + 2.6, -B[1] - .6, 'B', 'start')
d.texte(B[0] / 2 + 1, -B[1] / 2 + 4.6, 'b'); d.texte(-1.8, -a / 2, 'a', 'end')
d.texte((A[0] + B[0]) / 2 + 3, -(A[1] + B[1]) / 2 - 3.0, 'l', 'start')
arc(d, O, 14, 0, th, 'θ', 2.4)
pesanteur(d, B[0] + 12, B[1] + 6)
vecteur(d, (0, 0), (9, 0), 'e_y', 'b'); vecteur(d, (0, 0), (0, 9), 'e_z', 'g')
d.brut('<circle class="s" cx="0" cy="0" r="1.6"/>', (-1.6, -1.6), (1.6, 1.6)); nom_vecteur(d, (-4.6, 2.0), 'e_x', ancre='end')
d.save('M4_5_enon_img1', F)

# M4.6 : même dispositif que M3.9
open(os.path.join(F, 'M4_6_enon_img1.svg'), 'w', encoding='utf-8', newline='\n').write(
    open(os.path.join(ICI, '..', 'm3', 'figures', 'M3_9_enon_img1.svg'), encoding='utf-8').read())

# ── figures des corrigés détaillés (27/12)
def arc_interieur(d, o, r, a0, a1, nom, ecart=2.4):
    """Angle géométrique d'un triangle : arc sans pointe (a0 < a1)."""
    p, q = (o[0] + r * cos(a0), o[1] + r * sin(a0)), (o[0] + r * cos(a1), o[1] + r * sin(a1))
    d.brut('<path d="M %.3f %.3f A %.3f %.3f 0 0 0 %.3f %.3f" fill="none" stroke="#000" stroke-width="0.2"/>'
           % (p[0], -p[1], r, r, q[0], -q[1]), pt(*p), pt(*q))
    m = (a0 + a1) / 2
    d.texte(o[0] + (r + ecart) * cos(m), -(o[1] + (r + ecart) * sin(m)) + 1.1, nom)


def force(d, p, u, L, nom, dx, dy):
    q = (p[0] + u[0] * L, p[1] + u[1] * L)
    d.brut(kc.arrow(pt(*p), pt(*q), color=kc.VIEUX_ROSE, width=.25), pt(*p), pt(*q))
    nom_vecteur(d, (q[0] + dx, q[1] + dy), nom)


def unitaire(u):
    n = math.hypot(*u)
    return (u[0] / n, u[1] / n)


# M4.1 : bilan des forces
d = Dessin()
h, x = 30.0, 26.0
M = (x, 0)
d.fleche(pt(-8, 0), pt(52, 0)); d.texte(53, 3.2, 'x', 'start')
ligne(d, (-5, h), (5, h)); ligne(d, (-5, -h), (5, -h))
ligne(d, (0, h), (0, -h), True)
ligne(d, (0, h), M); ligne(d, (0, -h), M)
u1, u2 = unitaire((-x, h)), unitaire((-x, -h))
force(d, M, u1, 14, 'T_1', 3.6, 1.4)
force(d, M, u2, 14, 'T_2', 3.6, -1.4)
force(d, M, (0, 1), 12, 'R', 3.0, 0)
force(d, M, (0, -1), 12, 'P', 3.0, 0)
al = math.atan(h / x)
arc(d, M, 7, PI, PI - al, 'α', 2.4)
disque(d, M, 1.6); d.texte(x + 3.4, -2.0, 'M', 'start'); d.texte(x + 1.4, 4.6, 'x', 'start') if False else None
d.texte(x, 5.0, 'M', 'middle') if False else None
d.texte(-1.8, -h / 2, 'a', 'end'); d.texte(-1.8, h / 2, 'a', 'end'); d.texte(-1.8, 4.6, 'O', 'end')
d.texte(7.0, -h + 7.0, 'l', 'start'); d.texte(7.0, h - 5.0, 'l', 'start')
cote(d, (0, -h - 6), (x, -h - 6), 'x', 'b')
d.save('M4_1_cor_img1', F)

# M4.3 : forces sur la sphère, en mouvement vers le bas
d = Dessin()
disque(d, (0, 0), 2.6); d.texte(3.6, 1.4, 'M', 'start')
force(d, (0, 0), (0, -1), 18, 'P', 3.4, 0)
force(d, (-1.6, 0), (0, 1), 11, 'Π', -3.0, 0)
force(d, (0, 0), (0, 1), 18, 'T', 3.0, 0)
force(d, (1.6, 0), (0, 1), 7, 'F', 3.2, 0)
d.fleche(pt(-20, 14), pt(-20, -18)); d.texte(-18.6, 18, 'z', 'start')
d.save('M4_3_cor_img1', F)

# M4.5 : équilibre
d = Dessin()
a, b = 30.0, 44.0
O, A, B = (0, 0), (0, a), (b, 0)
d.fleche(pt(-6, 0), pt(70, 0)); d.texte(71, 3.2, 'y', 'start')
d.fleche(pt(0, -6), pt(0, a + 10)); d.texte(1.6, -a - 8, 'z', 'start')
ligne(d, A, B)
u = unitaire((-b, a))
force(d, B, u, 22, 'T', 3.0, 1.6)
force(d, B, (0, -1), 12.4, 'P', 3.2, 0)
force(d, B, (1, 0), 18.2, 'R', -1.0, 3.6)
arc_interieur(d, B, 8, PI - math.atan(a / b), PI, 'α')
disque(d, A, .9); disque(d, B, 1.6); disque(d, O, .7)
d.texte(-1.8, -a + 1.0, 'A', 'end'); d.texte(-1.8, 4.6, 'O', 'end'); d.texte(B[0] + 1.6, 5.0, 'B', 'start')
d.save('M4_5_cor_img1', F)

# M4.5 : forces pendant le mouvement
d = Dessin()
a, b, th = 30.0, 44.0, .36
O, A, B = (0, 0), (0, a), (b * cos(th), b * sin(th))
d.fleche(pt(-6, 0), pt(66, 0)); d.texte(67, 3.2, 'y', 'start')
d.fleche(pt(0, -6), pt(0, a + 14)); d.texte(1.6, -a - 12, 'z', 'start')
ligne(d, O, B); ligne(d, A, B)
u, ur, ut = unitaire((A[0] - B[0], A[1] - B[1])), (cos(th), sin(th)), (-sin(th), cos(th))
force(d, B, u, 17, 'T', -.6, -3.8)
force(d, B, (0, -1), 11, 'P', -3.4, 1.0)
force(d, B, ur, 17, 'R', 1.6, 3.0)
vecteur(d, B, (9 * ur[0], 9 * ur[1]))
vecteur(d, B, (10 * ut[0], 10 * ut[1]))
nom_vecteur(d, (B[0] + 9 * ur[0] + 1.0, B[1] + 9 * ur[1] - 3.6), 'u_r')
nom_vecteur(d, (B[0] + 10 * ut[0] - 3.4, B[1] + 10 * ut[1] - .4), 'u_θ')
arc(d, O, 14, 0, th, 'θ', 2.4)
aBO, aBA = math.atan2(-B[1], -B[0]), math.atan2(A[1] - B[1], A[0] - B[0])
arc_interieur(d, B, 8, aBA if aBA > 0 else aBA + 2 * PI, aBO + 2 * PI, 'γ')
disque(d, A, .9); disque(d, B, 1.6); disque(d, O, .7)
d.texte(-1.8, -a + 1.0, 'A', 'end'); d.texte(-1.8, 4.6, 'O', 'end'); d.texte(B[0] + 2.0, -B[1] + 4.8, 'B', 'start')
d.texte((A[0] + B[0]) / 2, -(A[1] + B[1]) / 2 - 2.2, 'l', 'start'); d.texte(B[0] / 2 + 3, -B[1] / 2 + 3.4, 'b')
d.texte(-1.8, -a / 2, 'a', 'end')
d.save('M4_5_cor_img2', F)

# M4.6 : élastique vertical (même figure qu'en M3.9), puis forces dans la base polaire
open(os.path.join(F, 'M4_6_cor_img1.svg'), 'w', encoding='utf-8', newline='\n').write(
    open(os.path.join(ICI, '..', 'm3', 'figures', 'M3_9_cor_img1.svg'), encoding='utf-8').read())
d = Dessin()
a, th, l0 = 34.0, .95, 20.0
O, B, A, M = (0, 0), (a, 0), (a + l0, 0), (a * cos(th), -a * sin(th))
pts = [pt(a * cos(-k * PI / 120), a * sin(-k * PI / 120)) for k in range(61)]
d.brut('<path d="M %s" fill="none" stroke="#000" stroke-width="0.25"/>' % ' L '.join('%.3f %.3f' % q for q in pts), *pts)
ligne(d, O, (a, 0), True); ligne(d, O, (0, -a - 4), True); ligne(d, O, M, True)
ligne(d, B, A); ligne(d, B, M)
ligne(d, (A[0], 4), (A[0], -4))
ur, ut = (cos(th), -sin(th)), (-sin(th), -cos(th))
ligne(d, (M[0] - 12 * ut[0], M[1] - 12 * ut[1]), (M[0] + 12 * ut[0], M[1] + 12 * ut[1]), True)
ub = unitaire((B[0] - M[0], B[1] - M[1]))
force(d, M, ub, 13, 'T', -3.4, .6)
force(d, M, (-ur[0], -ur[1]), 12, 'R', -3.4, -1.0)
force(d, M, (0, -1), 13, 'P', 3.2, 0)
vecteur(d, M, (11 * ur[0], 11 * ur[1]), 'u_r', 'd')
vecteur(d, M, (11 * ut[0], 11 * ut[1]))
nom_vecteur(d, (M[0] + 11 * ut[0] + .4, M[1] + 11 * ut[1] - 3.4), 'u_θ')
arc(d, O, 9, 0, -th, 'θ', 2.4)
a_bm, a_bo = math.atan2(M[1] - B[1], M[0] - B[0]) + 2 * PI, PI
arc_interieur(d, B, 7, a_bo, a_bm, 'β')
a_mb, a_t = math.atan2(B[1] - M[1], B[0] - M[0]), math.atan2(-ut[1], -ut[0])
arc_interieur(d, M, 8, min(a_mb, a_t), max(a_mb, a_t), 'δ')
disque(d, B, .8); disque(d, M); d.texte(M[0] + 5.0, -M[1] + 1.4, 'M', 'start')
d.texte(-1.8, -1.0, 'O', 'end'); d.texte(a, -2.6, 'B'); d.texte(A[0] + 1.6, -1.6, 'A', 'start')
arc(d, M, 7, -PI / 2, -PI / 2 - th, 'θ', 2.4)
d.save('M4_6_cor_img2', F)

planche(F, os.path.join(os.environ.get('TEMP', ICI), 'planche_M4.png'))
print('figures écrites')
