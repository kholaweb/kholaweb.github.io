"""Schémas des exercices M7.1 à M7.8."""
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


def conique(d, p, e, t0, t1, couleur=None, sens=1):
    """Arc de la conique r = p / (1 + sens e cos t), foyer en O."""
    f = lambda t: (p * cos(t) / (1 + sens * e * cos(t)), p * sin(t) / (1 + sens * e * cos(t)))
    if couleur is None:
        pts = [f(t0 + (t1 - t0) * k / 300) for k in range(301)]
        d.brut('<path class="s" d="M %s"/>' % ' L '.join('%.3f %.3f' % (x, -y) for x, y in pts), *[pt(*q) for q in pts])
    else:
        courbe(d, f, t0, t1, couleur=couleur)
    return f


def terre(d, r):
    astre(d, (0, 0), r); disque(d, (0, 0), .7); d.texte(-1.4, 3.6, 'O', 'end')


from couleurs import colorer   # noqa: E402
colorer(globals(), trajectoires=True)


# M7.1 : ellipse (excentricité exagérée)
d = Dessin()
p, e = 20.0, .45
f = conique(d, p, e, 0, 2 * PI, 0)
terre(d, 7)
rP, rA = p / (1 + e), p / (1 - e)
ligne(d, (-rA, 0), (rP, 0), True)
disque(d, (rP, 0), 1.0); disque(d, (-rA, 0), 1.0)
d.texte(rP + 2.0, 1.0, 'P', 'start'); d.texte(-rA - 2.0, 1.0, 'A', 'end')
M = f(1.1); ligne(d, (0, 0), M, True); disque(d, M, 1.1); d.texte(M[0] + 2.0, -M[1] - .6, 'M', 'start')
arc(d, (0, 0), 10, 0, 1.1, 'θ', 2.4)
d.save('M7_1_cor_img1', F)

# M7.2 : orbite circulaire et hyperbole de départ
d = Dessin()
r0, e = 12.0, 2.21
p = r0 * (1 + e)
orbite(d, (0, 0), r0)
lim = math.acos(-1 / e) - .55
f = conique(d, p, e, -0.001, lim, 0)
disque(d, (0, 0), .9); d.texte(-1.6, 3.6, 'O', 'end')
disque(d, (r0, 0), 1.1); d.texte(r0 + 2.0, 3.8, 'M', 'start')
ligne(d, (0, 0), (r0, 0), True)
vecteur(d, (r0, 0), (0, 14), 'v_1', 'd')
M = f(1.3); ligne(d, (0, 0), M, True); d.texte(M[0] / 2 - 1.0, -M[1] / 2 - 1.4, 'r', 'end')
arc(d, (0, 0), 6, 0, 1.3, 'θ', 2.2)
d.save('M7_2_cor_img1', F)

# M7.3 : météorite
d = Dessin()
RT, dd = 10.0, 15.0
b = 26.0
e = sqrt(1 + 0)  # tracé : hyperbole d'asymptote à la distance b et de périgée d
# pour une hyperbole de périgée d et de paramètre d'impact b : e = (b² + d²)/(b² - d²)
e = (b * b + dd * dd) / (b * b - dd * dd)
p = dd * (1 + e)
lim = math.acos(-1 / e)
axe = PI - lim      # direction du point A : l'asymptote incidente est horizontale
f = lambda t: (p * cos(t) / (1 + e * cos(t - axe)), p * sin(t) / (1 + e * cos(t - axe)))
t0, t1 = axe - .35, axe + lim - .36
courbe(d, f, t0, t1)
terre(d, RT)
A = f(axe)
ligne(d, (0, 0), A, True); disque(d, A, 1.0); d.texte(A[0] + 2.2, -A[1] - .4, 'A', 'start'); d.texte(A[0] * .72 + 2.6, -A[1] * .72 + 1.6, 'd', 'start')
# asymptote parallèle à la vitesse initiale
ta = axe + lim
u = (-cos(ta), -sin(ta))
n = (-u[1], u[0])
if n[1] < 0:
    n = (-n[0], -n[1])
H = (b * n[0], b * n[1])
a0, a1 = (H[0] - 62 * u[0], H[1] - 62 * u[1]), (H[0] + 34 * u[0], H[1] + 34 * u[1])
ligne(d, a0, a1, True); ligne(d, (0, 0), H, True)
d.texte(H[0] / 2 - 2.0, -H[1] / 2, 'b', 'end')
vecteur(d, a0, (12 * u[0], 12 * u[1]), 'v_o', 'h')
d.texte(a1[0] + 1.6, -a1[1] + 1.0, 'Δ', 'start')
d.save('M7_3_enon_img1', F)

# M7.5 : les deux stations
d = Dessin()
R = 24.0
orbite(d, (0, 0), R); disque(d, (0, 0), .8); d.texte(-1.4, 3.6, 'O', 'end')
for t, nom in ((0.0, 'B'), (0.30, 'A')):
    q = (R * cos(t), R * sin(t)); disque(d, q, 1.2); d.texte(q[0] + 2.4, -q[1] + 1.0, nom, 'start')
ligne(d, (0, 0), (R, 0), True)
disque(d, (-R, 0), .8); d.texte(-R - 2.0, 1.2, 'P', 'end')
rotation(d, (0, 0), R + 8, .55, 1.15)
d.save('M7_5_enon_img1', F)

# M7.7 : orbite terrestre et comète parabolique
d = Dessin()
R = 20.0
orbite(d, (0, 0), R)
f = conique(d, R, 1.0, -2.25, 2.25, 0)
disque(d, (0, 0), 1.6); d.texte(-2.4, 3.8, 'S', 'end')
d.fleche(pt(-28, 0), pt(30, 0)); d.fleche(pt(0, -34), pt(0, 34))
for y, nom in ((R, 'A'), (-R, 'B')):
    disque(d, (0, y), 1.0); d.texte(2.0, -y + (-1.6 if y > 0 else 4.0), nom, 'start')
M = f(.9); ligne(d, (0, 0), M, True); disque(d, M, 1.1); d.texte(M[0] + 2.0, -M[1] - .6, 'C', 'start')
arc(d, (0, 0), 6.5, 0, .9, 'θ', 2.2)
d.fleche(pt(*f(1.55)), pt(*f(1.85)))
d.save('M7_7_cor_img1', F)

# M7.7 : comète de Halley (à l'échelle)
d = Dessin()
R = 3.2
e, p = .9666, 1.18 * R
f = conique(d, p, e, 0, 2 * PI, 0)
orbite(d, (0, 0), R)
disque(d, (0, 0), .9); d.texte(-4.4, 4.6, 'S', 'end')
rP, rA = p / (1 + e), p / (1 - e)
ligne(d, (-rA, 0), (rP, 0), True)
disque(d, (rP, 0), .7); d.texte(rP + 2.6, 1.2, 'P', 'start')
ligne(d, (rP, 0), (rP + 12, 0), True)
M = f(2.6); ligne(d, (0, 0), M, True); disque(d, M, .9); d.texte(M[0] - 1.6, -M[1] - 1.6, 'C', 'end')
arc(d, (0, 0), 7.5, 0, 2.6, 'θ', 2.0)
d.save('M7_7_cor_img2', F)

# M7.8 (réécrit) : vitesses aux extrémités, puis aire balayée du côté de l'apogée
k = 1.0 / 1000
e = .7201
a8 = 24650 * k
p8 = a8 * (1 - e * e)
rP, rA, c8, b8 = a8 * (1 - e), a8 * (1 + e), a8 * e, a8 * sqrt(1 - e * e)

d = Dessin()
conique(d, p8, e, 0, 2 * PI, 0, sens=-1)
terre(d, 6400 * k)
ligne(d, (-rP, 0), (rA, 0), True)
disque(d, (rA, 0), .9); d.texte(rA - 2.6, -1.8, 'A')
disque(d, (-rP, 0), .9); d.texte(-rP - 2.6, -1.4, 'P')
vecteur(d, (rA, 0), (0, 8), 'v_A', 'd')
vecteur(d, (-rP, 0), (0, -22), 'v_P', 'g')
d.save('M7_8_enon_img1', F)

d = Dessin()
arc_loin = [(c8 + a8 * cos(u), b8 * sin(u)) for u in [-PI / 2 + PI * i / 90 for i in range(91)]]
fond(d, kc.poly([pt(0, 0)] + [pt(*q) for q in arc_loin], color='none', closed=True, fill=kc.FOND_REGION))
conique(d, p8, e, 0, 2 * PI, 0, sens=-1)
terre(d, 6400 * k)
ligne(d, (-rP, 0), (rA, 0), True)
ligne(d, (c8, -b8), (c8, b8), True)
ligne(d, (0, 0), (c8, b8)); ligne(d, (0, 0), (c8, -b8))
for q in ((c8, b8), (c8, -b8), (rA, 0), (-rP, 0), (c8, 0)):
    disque(d, q, .8)
d.texte(c8, -b8 - 2.2, 'B'); d.texte(c8, b8 + 4.6, "B'")
d.texte(rA + 2.4, 1.2, 'A'); d.texte(-rP - 2.6, 1.2, 'P')
d.texte(c8 / 2 - 1.2, -b8 / 2 - 1.6, 'a', 'end')
d.texte(c8 + 1.4, -b8 / 2 + 1.0, 'b', 'start')
d.texte(c8 / 2 + 2.0, 4.2, 'ae')
d.save('M7_8_cor_img1', F)


planche(F, os.path.join(os.environ.get('TEMP', ICI), 'planche_M7.png'))
print('figures écrites')
