"""Schémas des exercices M6.1 à M6.7."""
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


def copie(nom, source):
    io = open(os.path.join(ICI, '..', source), encoding='utf-8').read()
    open(os.path.join(F, nom), 'w', encoding='utf-8', newline='\n').write(io)


from couleurs import colorer   # noqa: E402
colorer(globals())


# M6.1 : pendule conique
d = Dessin()
H, R = 34.0, 20.0
d.fleche(pt(0, 0), pt(38, 0)); d.fleche(pt(0, -H - 8), pt(0, 12)); d.fleche(pt(0, 0), pt(-24, -13))
d.texte(39, 3, 'y', 'start'); d.texte(1.6, -11, 'z', 'start'); d.texte(-25, 16, 'x', 'end')
cercle(d, (0, -H), R, .28 * R)
M = (R * cos(-.9), -H + .28 * R * sin(-.9))
ligne(d, (0, 0), M); ligne(d, (0, -H), M, True); disque(d, M, 1.7)
d.texte(M[0] + 2.8, -M[1] + 1.0, 'M', 'start'); d.texte(-1.6, -1.6, 'O', 'end')
al = math.atan2(M[0], -M[1])
arc(d, (0, 0), 12, -PI / 2, -PI / 2 + al, 'α', 2.6)
d.texte((M[0]) / 2 + 2.6, -M[1] / 2, 'l', 'start')
pesanteur(d, 30, -16)
d.save('M6_1_enon_img1', F)

# M6.2 : cerceau et ressort (x vers le bas)
d = Dessin()
R, th = 24.0, .55
O, A, M = (0, 0), (R, 0), (R * sin(th), -R * cos(th))
cercle(d, O, R)
d.fleche(pt(-R - 6, 0), pt(R + 14, 0)); d.texte(R + 15, 3, 'y', 'start')
d.fleche(pt(0, R + 5), pt(0, -R - 11)); d.texte(-1.6, R + 11, 'x', 'end')
ressort(d, A, M, 9, 1.6); ligne(d, O, M, True)
disque(d, A, .9); disque(d, M, 1.7)
d.texte(R + 2.0, -2.0, 'A', 'start'); d.texte(-1.6, -1.4, 'O', 'end'); d.texte(M[0] - 2.4, -M[1] + 4.6, 'M', 'end')
arc(d, O, 10, -PI / 2, -PI / 2 + th, 'θ', 2.4)
vecteur(d, M, (8 * sin(th), -8 * cos(th)), 'e_r', 'd'); vecteur(d, M, (8 * cos(th), 8 * sin(th)), 'e_θ', 'd')
pesanteur(d, R + 9, 20)
d.save('M6_2_enon_img1', F)

# M6.3 : même dispositif que M4.5
copie('M6_3_enon_img1.svg', 'm4/figures/M4_5_enon_img1.svg')

# M6.4 : trajectoire circulaire passant par le centre de force
d = Dessin()
R, th = 17.0, .50
axes(d, -5, 44, -22, 24, origine=False)
cercle(d, (R, 0), R)
M = (2 * R * cos(th) * cos(th), 2 * R * cos(th) * sin(th))
vecteur(d, (0, 0), M); disque(d, M, 1.4); d.texte(M[0] + 2.2, -M[1] - 1.0, 'P', 'start')
disque(d, (2 * R, 0), .9); d.texte(2 * R + 1.4, 4.0, 'A', 'start')
d.texte(-1.6, 3.6, 'O', 'end'); d.texte(M[0] / 2 - 1.0, -M[1] / 2 - 2.0, 'r', 'end')
arc(d, (0, 0), 10, 0, th, 'θ', 2.4)
cote(d, (0, -10), (2 * R, -10), '2R', 'b')
d.save('M6_4_enon_img1', F)

# M6.6 : hyperbole et foyer
d = Dessin()
p, e = 14.0, 1.6
axes(d, -26, 30, -30, 32, origine=False)
lim = math.acos(-1 / e) - .42
courbe(d, lambda t: (p * cos(t) / (1 + e * cos(t)), p * sin(t) / (1 + e * cos(t))), -lim, lim, couleur='acier')
t = 1.25
M = (p * cos(t) / (1 + e * cos(t)), p * sin(t) / (1 + e * cos(t)))
ligne(d, (0, 0), M, True); disque(d, M, 1.2); d.texte(M[0] + 2.2, -M[1] - .6, 'M', 'start')
disque(d, (0, 0), 1.0); d.texte(-1.8, 4.0, 'O', 'end')
arc(d, (0, 0), 3.2, 0, t, 'θ', 1.4)
d.save('M6_6_cor_img1', F)

# M6.7 : sismographe de La Coste
d = Dessin()
al, th = 1.25, .30
b, l, a = 40.0, 46.0, 30.0
B, C, A = (b * cos(al), b * sin(al)), (l * cos(th), l * sin(th)), (a * cos(th), a * sin(th))
axes(d, -5, 58, -5, 48, origine=False)
ligne(d, (0, 0), B); ligne(d, (0, 0), C)
ressort(d, C, B, 14, 1.6)
disque(d, B, .9); disque(d, C, .9); disque(d, A, 1.6)
d.texte(B[0] + 2.0, -B[1] - .6, 'B', 'start'); d.texte(C[0] + 2.2, -C[1] + .6, 'C', 'start')
d.texte(A[0] - .4, -A[1] - 3.0, 'A'); d.texte(-1.6, 3.6, 'O', 'end')
arc(d, (0, 0), 9, 0, th, 'θ', 2.4); arc(d, (0, 0), 17, 0, al, 'α', 3.0)
pesanteur(d, 54, 40)
d.save('M6_7_enon_img1', F)

# M6.2 : positions d'équilibre, intersections de tan θ avec kR/mg
d = Dessin()
sx, sy, lim = 9.0, 4.5, math.atan(4.5)
axes(d, -4, 2 * PI * sx + 6, -22, 24, 'θ', 'y')
for t0, t1 in ((0, lim), (PI - lim, PI + lim), (2 * PI - lim, 2 * PI)):
    courbe(d, lambda t: (sx * t, sy * math.tan(t)), t0, t1, couleur='acier')
for t in (PI / 2, 3 * PI / 2):
    ligne(d, (sx * t, -21), (sx * t, 21), pointille=True)
trace(d, [pt(0, 2 * sy), pt(2 * PI * sx, 2 * sy)], 1)
d.texte(-1.4, -2 * sy + 1.0, 'kR/mg', 'end')
for i, t in enumerate((math.atan(2), math.atan(2) + PI)):
    ligne(d, (sx * t, 0), (sx * t, 2 * sy), pointille=True)
    disque(d, (sx * t, 2 * sy), .7)
    d.texte(sx * t - .4, 3.6, 'θ_%d' % (i + 1), 'middle')
for t, n in ((PI / 2, 'π/2'), (PI, 'π'), (3 * PI / 2, '3π/2'), (2 * PI, '2π')):
    d.texte(sx * t + (4.8 if n == '3π/2' else 3.6 if n == 'π/2' else 0), 3.6, n, 'middle')
d.save('M6_2_cor_graphe1', F)

planche(F, os.path.join(os.environ.get('TEMP', ICI), 'planche_M6.png'))
print('figures écrites')
