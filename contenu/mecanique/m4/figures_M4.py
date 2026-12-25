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
disque(d, (0, 2), 2.6); d.texte(4.6, -.6, 'm, r', 'start')
ligne(d, (-13, 14), (-13, -10)); ligne(d, (13, 14), (13, -10)); ligne(d, (-13, -10), (13, -10))
ligne(d, (-13, 10), (13, 10))
for y in (6.5, -2.5, -6.5):
    ligne(d, (-11, y), (-7, y)); ligne(d, (6, y), (10, y))
d.texte(15.4, -5.0, 'η', 'start')
pesanteur(d, 24, 30)
d.save('M4_3_enon_img1', F)

# M4.4 : microscope et sa modélisation
d = Dessin()
hachures(d, 0, 34, 0, -1); hachures(d, 58, 86, 0, -1)
pts = [(3 + 24 * k / 40, 34 - 8 * (k / 40) ** 2) for k in range(41)]
for p, q in zip(pts, pts[1:]):
    ligne(d, p, q)
ligne(d, (3, 31), (3, 37))
ligne(d, (27, 26), (24.6, 25.6)); ligne(d, (24.6, 25.6), (26, 20)); ligne(d, (26, 20), (27, 26))
d.texte(17, -38.5, '`levier`', 'middle'); d.texte(31, -22, '`pointe`', 'start')
d.fleche(pt(26, 0), pt(26, 20)); d.texte(28, -9, 'z', 'start')
hachures(d, 70, 82, 36, 1)
ressort(d, (76, 36), (76, 20), 8, 1.6); disque(d, (76, 20), 1.4)
d.texte(79, -29, 'k', 'start'); d.texte(79, -19, 'm', 'start')
d.fleche(pt(76, 0), pt(76, 18.6)); d.texte(78, -9, 'z', 'start')
d.fleche(pt(64, 0), pt(64, 36)); d.texte(62, -18, 'd', 'end'); ligne(d, (63, 36), (70, 36), True)
d.fleche(pt(40, 18), pt(52, 18))
d.save('M4_4_enon_img1', F)

# M4.4 : U(z) et F(z), z en 1e-10 m
u = lambda z: 100 / z ** 7 - 10 / z
f = lambda z: 700 / z ** 8 - 10 / z ** 2
sx = 10.0
for nom, fn, sy, ym, yM, lab in (('M4_4_cor_img1', u, 5.0, -27, 32, 'U'), ('M4_4_cor_img2', f, 14.0, -23, 34, 'F')):
    d = Dessin()
    axes(d, -3, 78, ym, yM, 'z', lab, origine=False)
    z0 = 1.3
    while fn(z0) * sy > yM - 3:
        z0 += .001
    courbe(d, lambda z: (sx * z, sy * fn(z)), z0, 7.5)
    d.texte(-1.6, -1.4, 'O', 'end')
    for z in (1, 2, 3, 4, 5, 6, 7):
        ligne(d, (sx * z, -.7), (sx * z, .7))
    for z in (4, 6):
        d.texte(sx * z, -2.0, '`%d`' % z)
    zm, vm = (2.03, -4.22) if fn is u else (2.56, -1.146)
    ligne(d, (sx * zm, 0), (sx * zm, sy * vm), True); ligne(d, (0, sy * vm), (sx * zm, sy * vm), True)
    d.texte(sx * zm, -2.0, 'z_m' if fn is u else 'z_1')
    d.texte(-1.6, -sy * vm + 1.0, '`−4,2`' if fn is u else '`−1,15`', 'end')
    d.save(nom, F)

# M4.4 : détermination graphique, droite k(z - d)
d = Dessin()
sy, dd, k = 14.0, .8, 1.0
axes(d, -3, 58, -23, 48, 'z', 'F', origine=True)
z0 = 1.6
while f(z0) * sy > 45:
    z0 += .001
courbe(d, lambda z: (sx * z, sy * f(z)), z0, 5.4)
courbe(d, lambda z: (sx * z, sy * k * (z - dd)), .2, 4.0, couleur=1)
lo, hi = 1.6, 2.5
for _ in range(60):
    mi = (lo + hi) / 2
    lo, hi = (mi, hi) if f(mi) > k * (mi - dd) else (lo, mi)
ligne(d, (sx * lo, 0), (sx * lo, sy * f(lo)), True); d.point(pt(sx * lo, sy * f(lo)), None)
d.texte(sx * lo, 4.6, 'z_o'); d.texte(sx * dd, 4.6, 'd')
d.texte(sx * 4.0 + 1.5, -sy * k * (4.0 - dd) + 1.0, 'k(z − d)', 'start')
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

planche(F, os.path.join(os.environ.get('TEMP', ICI), 'planche_M4.png'))
print('figures écrites')
