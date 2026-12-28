"""Schémas des exercices M8.1 à M8.11."""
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


from couleurs import colorer   # noqa: E402
colorer(globals(), trajectoires=True,
        vecteurs=('a', 'g', 'F', 'R', 'T', 'N', 'P', 'ω', 'Ω'),
        unitaires=('u', 'e', 'I', 'J', 'i', 'j'))


# M8.1 : spirale dans le repère du plateau
d = Dessin()
courbe(d, lambda t: (3.2 * t * sin(t), 3.2 * t * cos(t)), 0, 2.4 * PI)
d.fleche(pt(-28, 0), pt(30, 0)); d.fleche(pt(0, -20), pt(0, 30))
nom(d, (30, 0), "x'", 0, -3.6); nom(d, (0, 30), "y'", 2.4, 0, 'start')
nom(d, (0, 0), 'O', -2.0, -3.4, 'end'); disque(d, (0, 0), .7)
t = 2.1
M = (3.2 * t * sin(t), 3.2 * t * cos(t)); disque(d, M, 1.2); nom(d, M, 'M', 2.4, .4, 'start')
d.save('M8_1_cor_img1', F)

# M8.2 : deux barres
d = Dessin()
al, be = .42, .95
B = add((0, 0), u(al), 44); A = add((0, 0), u(al), 22); M = add(A, u(al + be), 22)
d.fleche(pt(0, 0), pt(46, 0)); d.fleche(pt(0, 0), pt(0, 42)); nom(d, (46, 0), 'x', 0, -3.6); nom(d, (0, 42), 'y', -2.4, 0, 'end')
d.fleche(pt(*B), pt(*add((0, 0), u(al), 55))); nom(d, add((0, 0), u(al), 55), "x'", 3.0, 0, 'start')
d.fleche(pt(0, 0), pt(*add((0, 0), u(al + PI / 2), 26))); nom(d, add((0, 0), u(al + PI / 2), 26), "y'", -2.4, 0, 'end')
barre(d, (0, 0), B); barre(d, A, M)
disque(d, A, 1.0); disque(d, M, 1.2); disque(d, (0, 0), .8)
nom(d, (0, 0), 'O', -2.0, -3.2, 'end'); nom(d, A, 'A', -1.0, 3.4, 'end'); nom(d, B, 'B', 1.0, -3.6, 'start'); nom(d, M, 'M', 2.6, .6, 'start')
arc(d, (0, 0), 11, 0, al, '`ω`t' if False else 'ωt', 4.0)
arc(d, A, 8, al, al + be, "ω't", 4.2)
d.save('M8_2_enon_img1', F)

# M8.3 : droite tournante et trajectoire circulaire
d = Dessin()
r0 = 16.0
C = (r0 / 2, r0 / 2)
d.fleche(pt(-12, 0), pt(38, 0)); d.fleche(pt(0, -12), pt(0, 34)); nom(d, (38, 0), 'x', 0, -3.6); nom(d, (0, 34), 'y', 2.4, 0, 'start')
courbe(d, lambda t: (C[0] + r0 / sqrt(2) * cos(t), C[1] + r0 / sqrt(2) * sin(t)), 0, 2 * PI)
a = 1.15
r = r0 * (cos(a) + sin(a)); M = add((0, 0), u(a), r)
d.fleche(pt(0, 0), pt(*add((0, 0), u(a), 34))); nom(d, add((0, 0), u(a), 34), "x'", 2.6, .6, 'start')
disque(d, M, 1.2); nom(d, M, 'M', -2.0, 2.2, 'end'); nom(d, (0, 0), 'O', -2.0, -3.2, 'end'); 
vecteur(d, (0, 0), (13 * cos(a), 13 * sin(a)))
nom_vecteur(d, (13 * cos(a), 13 * sin(a)), "e'_x", dx=-1.8, dy=.8, ancre='end')
vecteur(d, (0, 0), (-11 * sin(a), 11 * cos(a)))
nom_vecteur(d, (-11 * sin(a), 11 * cos(a)), "e'_y", dx=-1.4, dy=.6, ancre='end')
arc(d, (0, 0), 11, 0, a, 'ωt', 3.4)
d.save('M8_3_cor_img1', F)

# M8.4 : roue (vue de dessus, puis vue suivant l'axe)
d = Dessin()
th = .5
O1 = add((0, 0), u(th), 30)
d.fleche(pt(-4, 0), pt(34, 0)); d.fleche(pt(0, -4), pt(0, 30)); nom(d, (34, 0), 'x', 0, -3.6); nom(d, (0, 30), 'y', -2.4, 0, 'end')
ligne(d, (0, 0), O1); barre(d, add(O1, u(th + PI / 2), 9), add(O1, u(th - PI / 2), 9))
disque(d, (0, 0), 1.0); disque(d, O1, .9)
nom(d, (0, 0), 'O', -2.0, -3.2, 'end'); nom(d, O1, 'O_1', 2.2, .4, 'start'); nom(d, add((0, 0), u(th), 16), 'R', -1.0, 2.6, 'end')
arc(d, (0, 0), 10, 0, th, 'θ', 2.4)
d.texte(14, 12, '`vue de dessus`')
C = (70.0, 8.0); a = 13.0
cercle(d, C, a); disque(d, C, .8); hachures(d, 50, 92, C[1] - a)
M = (C[0], C[1] + a); I = (C[0], C[1] - a); P = add(C, u(-PI / 2 - .9), a)
ligne(d, (C[0], C[1] - a), (C[0], C[1] + a), True); ligne(d, C, P)
for q in (M, I, P):
    disque(d, q, 1.0)
nom(d, C, 'O_1', 2.0, 0, 'start'); nom(d, M, 'M', -1.6, 2.6, 'end'); nom(d, I, 'I', 2.2, -4.2, 'start'); nom(d, P, 'P', -2.0, -.4, 'end')
arc(d, C, 6, -PI / 2, -PI / 2 - .9, 'φ', 2.6)
vecteur(d, M, (11, 0), 'e_θ', 'h')
d.texte(70, 17, "`vue suivant l'axe`")
d.save('M8_4_enon_img1', F)

# M8.5 : cerceau
d = Dessin()
R = 22.0
cercle(d, (0, 0), R)
d.fleche(pt(0, 0), pt(34, 0)); d.fleche(pt(0, -R - 4), pt(0, R + 12)); nom(d, (34, 0), "y'", 0, -3.6); nom(d, (0, R + 12), 'z', -2.4, -1.0, 'end')
a = 1.05
A = add((0, 0), u(a), R); ligne(d, (0, 0), A, True)
disque(d, A, 1.4); nom(d, A, 'A', -4.2, -1.4, 'end'); nom(d, (0, 0), 'O', -2.0, -3.2, 'end')
vecteur(d, A, (10 * cos(a), 10 * sin(a)), 'u_r', 'd')
vecteur(d, A, (-10 * sin(a), 10 * cos(a)))
nom_vecteur(d, add(A, (-10 * sin(a), 10 * cos(a))), 'u_Φ', dx=-1.0, dy=3.4, ancre='end')
arc(d, (0, 0), 9, 0, a, 'Φ', 2.8)
d.save('M8_5_enon_img1', F)

# M8.6 : triangle tournant (perspective)
d = Dessin()
O = (0, 0); A = (0, 34); B = (34, -12)
d.fleche(pt(0, 0), pt(-22, -18)); nom(d, (-22, -18), 'x', -1.6, -2.4, 'end')
d.fleche(pt(0, 0), pt(44, 0)); nom(d, (44, 0), 'y', 0, -3.6)
d.fleche(pt(0, 0), pt(0, 44)); nom(d, (0, 44), 'z', -2.4, -1.0, 'end')
d.fleche(pt(*B), pt(*add((0, 0), B, 1.35))); nom(d, add((0, 0), B, 1.35), "x'", 1.4, -2.6, 'start')
ligne(d, A, B); ligne(d, (0, 0), B)
Cm = add(A, (B[0] - A[0], B[1] - A[1]), .5); M = add(A, (B[0] - A[0], B[1] - A[1]), .70)
disque(d, Cm, .7); disque(d, M, 1.3)
nom(d, A, 'A', -2.0, 0, 'end'); nom(d, B, 'B', .6, -4.0); nom(d, Cm, 'C', 2.0, 1.4, 'start'); nom(d, M, 'M', 2.0, 1.4, 'start'); nom(d, O, 'O', -2.2, 1.0, 'end')
ang = math.atan2(B[1], B[0])
arc(d, (0, 0), 9, -2.455, ang, 'Ψ', 3.0)
arc(d, B, 9, math.atan2(A[1] - B[1], A[0] - B[0]), PI + ang, 'θ', 2.6)
eb = (B[0] / math.hypot(*B), B[1] / math.hypot(*B))
vecteur(d, (0, 0), (15 * eb[0], 15 * eb[1])); nom_vecteur(d, (15 * eb[0], 15 * eb[1]), "e'_x", dx=-1.0, dy=-3.4, ancre='end')
vecteur(d, (0, 0), (8.5, 3.6)); nom_vecteur(d, (8.5, 3.6), "e'_y", dx=-1.0, dy=2.6, ancre='end')
vecteur(d, (0, 0), (0, 13)); nom_vecteur(d, (0, 13), 'e_z', dx=-2.0, ancre='end')
d.fleche(pt(8.5, 3.6), pt(15, 6.35)); nom(d, (15, 6.35), "y'", 2.0, -1.4, 'start')
d.save('M8_6_enon_img1', F)

# M8.7 : bielle et biellette
d = Dessin()
a = .45
O1 = add((0, 0), u(a), 30); B = add(O1, u(3 * a), 15)
d.fleche(pt(0, 0), pt(48, 0)); d.fleche(pt(0, 0), pt(0, 38)); nom(d, (48, 0), 'x', 0, -3.6); nom(d, (0, 38), 'y', 2.4, 0, 'start')
d.fleche(pt(*O1), pt(*add((0, 0), u(a), 52))); nom(d, add((0, 0), u(a), 52), "x'", 2.6, 0, 'start')
d.fleche(pt(0, 0), pt(*add((0, 0), u(a + PI / 2), 30))); nom(d, add((0, 0), u(a + PI / 2), 30), "y'", -2.4, 0, 'end')
barre(d, (0, 0), O1); barre(d, O1, B)
for q in ((0, 0), O1, B):
    disque(d, q, 1.0)
nom(d, (0, 0), 'O', -2.0, -3.2, 'end'); nom(d, O1, 'O_1', 1.0, -4.0, 'start'); nom(d, B, 'B', -1.0, 3.2, 'end')
arc(d, (0, 0), 11, 0, a, 'ωt', 4.0)
arc(d, O1, 7, a, 3 * a, '2ωt', 4.4)
d.save('M8_7_enon_img1', F)

# M8.8 : tourniquet (vue de dessus)
d = Dessin()
a = .52; al = 1.0
er = u(a); et = (-sin(a), cos(a)); n = (-et[0], -et[1])
for s in (1, -1):
    E = (s * 30 * er[0], s * 30 * er[1])
    barre(d, (0, 0), E)
    nn = (s * n[0], s * n[1]); v = (s * (cos(al) * n[0] + sin(al) * er[0]), s * (cos(al) * n[1] + sin(al) * er[1]))
    ligne(d, E, add(E, nn, 15), True)
    vecteur(d, E, (15 * v[0], 15 * v[1]))
    nom_vecteur(d, add(E, v, 15), 'u', dx=1.4 * s, dy=2.4, ancre='start' if s > 0 else 'end')
    a0, a1 = math.atan2(nn[1], nn[0]), math.atan2(v[1], v[0])
    arc(d, E, 7, a0, a0 + al, 'α', 2.4)
disque(d, (0, 0), 1.8); nom(d, (0, 0), 'O', -1.0, 4.0, 'end')
nom(d, add((0, 0), er, 15), 'b', -1.0, 2.6, 'end')
arc_pts(d, (0, 0), 9, -1.5, -.1)
d.fleche(pt(9 * cos(-.4), 9 * sin(-.4)), pt(9 * cos(-.1), 9 * sin(-.1)))
nom(d, add((0, 0), u(-.9), 12), 'ω', 1.0, -1.0)
d.save('M8_8_enon_img1', F)

# M8.9 : tige entre l'axe Ox et la droite D
d = Dessin()
h, l, th = 34.0, 28.0, .72
B = (h - l * sin(th), 0); C = (h, -l * cos(th)); A = add(B, (C[0] - B[0], C[1] - B[1]), .62)
d.fleche(pt(-6, 0), pt(48, 0)); d.fleche(pt(0, -26), pt(0, 18)); nom(d, (48, 0), 'x', 0, -3.6); nom(d, (0, 18), 'y', -2.4, -1.0, 'end')
ligne(d, (h, -28), (h, 16)); nom(d, (h, 16), 'D', 2.2, -1.0, 'start')
ligne(d, B, (B[0], -24), True)
barre(d, B, C)
for q in (B, C, A):
    disque(d, q, 1.1)
nom(d, (0, 0), 'O', -2.0, -3.2, 'end'); nom(d, B, 'B', -1.0, 2.8, 'end'); nom(d, C, 'C', 2.4, -.6, 'start'); nom(d, A, 'A', 2.2, .8, 'start'); nom(d, (h, 0), 'H', 2.0, 2.6, 'start')
arc(d, B, 10, -PI / 2, -PI / 2 + th, 'θ', 3.0)
d.fleche(pt(h / 2, 10), pt(0, 10)); d.fleche(pt(h / 2, 10), pt(h, 10)); nom(d, (h / 2, 10), 'h', 0, 2.2)
d.save('M8_9_enon_img1', F)

# M8.10 : plateaux
d = Dessin()
cercle(d, (0, 0), 34)
a1, a2 = .85, 2.1
C = add((0, 0), u(a1), 23); M = add(C, u(a2), 10)
d.fleche(pt(-40, 0), pt(44, 0)); d.fleche(pt(0, -40), pt(0, 44)); nom(d, (44, 0), 'x', 0, -3.6); nom(d, (0, 44), 'y', -2.4, -1.0, 'end')
cercle(d, C, 10); ligne(d, (0, 0), C, True); ligne(d, C, M)
for q in ((0, 0), C, M):
    disque(d, q, .9)
vecteur(d, (0, 0), (9 * cos(a1), 9 * sin(a1)), 'I', 'd'); vecteur(d, (0, 0), (-9 * sin(a1), 9 * cos(a1)), 'J', 'h')
vecteur(d, C, (17 * cos(a2), 17 * sin(a2))); vecteur(d, C, (-12 * sin(a2), 12 * cos(a2)))
nom_vecteur(d, add(C, u(a2), 17), 'i', dx=-2.2, dy=.6, ancre='end'); nom_vecteur(d, add(C, u(a2 + PI / 2), 12), 'j', dx=-1.8, dy=1.0, ancre='end')
nom(d, (0, 0), 'O', -2.0, -3.2, 'end'); nom(d, C, 'C', 2.2, -2.4, 'start'); nom(d, M, 'M', 2.6, 2.0, 'start')
nom(d, add((0, 0), u(-2.3), 27), 'P_1'); nom(d, add(C, u(.6), 14), 'P_2', 0, 0, 'start')
d.save('M8_10_enon_img1', F)

# M8.11 : cercle parcouru, puis cardioïde
d = Dessin()
R = 30.0
d.fleche(pt(-6, 0), pt(40, 0)); d.fleche(pt(0, -20), pt(0, 26)); nom(d, (40, 0), 'x', 0, -3.6); nom(d, (0, 26), 'y', -2.4, -1.0, 'end')
cercle(d, (R / 2, 0), R / 2)
a = .6
M = add((0, 0), u(a), R * cos(a))
d.fleche(pt(0, 0), pt(*add((0, 0), u(a), R + 8))); nom(d, add((0, 0), u(a), R + 8), 'X', 2.4, .6, 'start')
disque(d, M, 1.2); nom(d, M, 'M', -1.0, 3.0, 'end'); disque(d, (R / 2, 0), .8); nom(d, (R / 2, 0), 'Ω', .4, -3.8)
vecteur(d, M, (.55 * (R / 2 - M[0]), .55 * (-M[1])), 'a', 'd')
nom(d, (0, 0), 'O', -2.0, -3.2, 'end')
d.save('M8_11_cor_img1', F)

d = Dessin()
courbe(d, lambda t: (R / 2 * (1 + cos(t)) * cos(t), R / 2 * (1 + cos(t)) * sin(t)), 0, 2 * PI)
d.fleche(pt(-14, 0), pt(40, 0)); d.fleche(pt(0, -24), pt(0, 28)); nom(d, (40, 0), 'x', 0, -3.6); nom(d, (0, 28), 'y', -2.4, -1.0, 'end')
a = .9
M = add((0, 0), u(a), R / 2 * (1 + cos(a))); ligne(d, (0, 0), M, True); disque(d, M, 1.2); nom(d, M, 'M', 2.0, 1.4, 'start')
arc(d, (0, 0), 8, 0, a, 'ωt', 4.0)
nom(d, (0, 0), 'O', -1.6, -3.6, 'end'); nom(d, (R, 0), 'R', 1.6, -3.6, 'start')
d.save('M8_11_cor_img2', F)

planche(F, os.path.join(os.environ.get('TEMP', ICI), 'planche_M8.png'))
print('figures écrites')
