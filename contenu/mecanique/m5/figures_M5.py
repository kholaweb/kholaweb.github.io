"""Schémas des exercices M5.1 à M5.5."""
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
    ligne(d, (x0, y), (x1, y))
    x = x0
    while x + 1.6 <= x1 + .01:
        ligne(d, (x, y), (x + 1.6, y + 1.8 * sens))
        x += pas


def amortisseur(d, x, y0, y1, l=2.6):
    """Amortisseur vertical de la cote y0 (bas) à y1 (haut)."""
    m = (y0 + y1) / 2
    ligne(d, (x, y0), (x, m - 4)); ligne(d, (x - l, m - 4), (x + l, m - 4))
    ligne(d, (x - l, m - 4), (x - l, m + 5)); ligne(d, (x + l, m - 4), (x + l, m + 5))
    ligne(d, (x - l + .7, m + 1), (x + l - .7, m + 1)); ligne(d, (x, m + 1), (x, y1))


def bloc_masse(d, x0, x1, y0, y1, nom=None):
    ligne(d, (x0, y0), (x1, y0)); ligne(d, (x1, y0), (x1, y1))
    ligne(d, (x1, y1), (x0, y1)); ligne(d, (x0, y1), (x0, y0))
    if nom:
        d.texte((x0 + x1) / 2, -(y0 + y1) / 2 + 1.1, nom)


from couleurs import colorer   # noqa: E402
colorer(globals())


# M5.1 : machine sur sa suspension
d = Dessin()
hachures(d, -16, 18, 0, -1)
amortisseur(d, -8, 0, 30); ressort(d, (8, 0), (8, 30), 10, 2.0)
bloc_masse(d, -13, 13, 30, 38, 'm')
d.texte(-13, -14, 'α', 'end'); d.texte(12.0, -14, 'k', 'start')
d.fleche(pt(-22, 0), pt(-22, 46)); d.texte(-23.6, -44, 'z', 'end')
d.save('M5_1_enon_img1', F)

# M5.1 : amplitude de la vitesse
d = Dessin()
sx, sy = 16.0, 30.0
axes(d, -3, 66, -3, 40, 'ω', 'V_m', origine=True)
courbe(d, lambda u: (sx * u, sy / sqrt(1 + 9 * (u - 1 / u) ** 2)), .02, 3.9)
ligne(d, (sx, 0), (sx, sy), True); ligne(d, (0, sy), (sx, sy), True)
d.texte(sx, 4.6, 'ω_o'); d.texte(-1.4, -sy + 1.0, 'F_o/α', 'end')
d.save('M5_1_cor_img1', F)

# M5.2 : à l'équilibre et en mouvement
def fleche_cote(d, x, y0, y1, nom):
    """Flèche simple de la référence y0 vers y1."""
    d.fleche(pt(x, y0), pt(x, y1)); d.texte(x + 2.4, -(y0 + y1) / 2 + 1.1, nom, 'start')


d = Dessin()
for x0, ya, ym in ((0, 40, 12), (40, 36, -1)):
    ressort(d, (x0, ya), (x0, ym + 2), 10, 1.8)
    ligne(d, (x0, ym + 3.0), (x0, ym + 1.6))
    disque(d, (x0, ya), .8); disque(d, (x0, ym), 2.0)
    ligne(d, (x0 - 11, 20), (x0 - 11, -10)); ligne(d, (x0 + 11, 20), (x0 + 11, -10))
    ligne(d, (x0 - 11, -10), (x0 + 11, -10)); ligne(d, (x0 - 11, 16), (x0 + 11, 16))
    d.texte(x0 - 3.0, -ya + 1.0, 'A', 'end'); d.texte(x0 - 4.0, -ym + 1.0, 'M', 'end')
ligne(d, (0, 40), (56, 40), True); ligne(d, (42, 36), (56, 36), True); fleche_cote(d, 52, 40, 36, 'x_A')
ligne(d, (2, 12), (56, 12), True); ligne(d, (42, -1), (56, -1), True); fleche_cote(d, 52, 12, -1, 'x')
d.fleche(pt(20, 44), pt(20, -8)); d.texte(21.6, 7, 'x', 'start')
d.texte(0, 16.4, '`équilibre`'); d.texte(40, 16.4, '`mouvement`')
d.save('M5_2_enon_img1', F)

# M5.2 : analogie électrique
d = Dessin()
d.fil((0, 0), (0, 4)); d.tension((0, 24), (0, 4), 'e(t)', 'g')
d.fil((0, 24), (0, 28), (50, 28), (50, 22))
d.fil((0, 0), (6, 0)); d.bob((6, 0), (24, 0), 'L', 'h'); d.res((24, 0), (44, 0), 'R', 'h'); d.fil((44, 0), (50, 0), (50, 8))
d.cond((50, 8), (50, 22), 'C', 'd')
d.fleche((45.5, 0), (49, 0)); d.texte(47.5, 4.4, 'i'); d.texte(44.5, 12.4, 'q', 'end')
d.save('M5_2_cor_img1', F)

# M5.3 : sol en mouvement
d = Dessin()
d.fleche(pt(-4, 0), pt(52, 0)); d.fleche(pt(0, -3), pt(0, 46))
d.texte(1.6, -44, 'z', 'start')
ligne(d, (0, 13), (44, 13)); d.texte(45, -13 + 1.0, '`sol en mouvement`', 'start')
d.texte(45, 4.6, '`sol au repos`', 'start')
disque(d, (16, 38), 1.6); d.texte(19.4, -38 + 1.0, 'M', 'start')
d.fleche(pt(16, 0), pt(16, 13)); d.texte(18.4, -5.4, 'z_S', 'start')
d.fleche(pt(16, 13), pt(16, 36.4)); d.texte(18.4, -23.6, 'Z', 'start')
d.fleche(pt(32, 0), pt(32, 38)); d.texte(34.4, -20, 'z', 'start')
ligne(d, (23, 38), (34, 38), True)
d.texte(-1.6, 3.6, 'O', 'end')
d.save('M5_3_enon_img1', F)

# M5.4 : véhicule au repos et en mouvement
d = Dessin()
for x0, zo, z, repos in ((0, 0, 0, True), (48, 5, 7, False)):
    yo = 9 + zo
    cercle(d, (x0, yo), 4.0); disque(d, (x0, yo), .7)
    ligne(d, (x0, yo), (x0, yo + 8)); ligne(d, (x0 - 7, yo + 8), (x0 + 7, yo + 8))
    haut = 46 + z
    ressort(d, (x0 - 7, yo + 8), (x0 - 7, haut), 10, 1.6); amortisseur(d, x0 + 7, yo + 8, haut)
    ligne(d, (x0 - 7, haut), (x0 + 7, haut)); disque(d, (x0, haut), 1.6)
    d.texte(x0, -haut - 2.8, 'M'); d.texte(x0 - 5.2, -yo + 1.0, 'O', 'end')
    d.texte(x0 - 10.0, -(yo + haut) / 2 - 3, 'k', 'end'); d.texte(x0 + 11.0, -(yo + haut) / 2 - 3, 'h', 'start')
hachures(d, -14, 14, 5, -1)
courbe(d, lambda u: (u, 5 + 5 * cos((u - 48) / 14 * PI)), 34, 62, couleur=1)
ligne(d, (0, 9), (44, 9), True); ligne(d, (0, 46), (48, 46), True)
d.fleche(pt(24, 9), pt(24, 14)); d.texte(26.4, -10.4, 'z_O', 'start'); d.fleche(pt(24, 46), pt(24, 53)); d.texte(26.4, -48.4, 'z', 'start'); ligne(d, (24, 53), (48, 53), True); ligne(d, (24, 14), (39, 14), True)
d.texte(0, 3.6, '`repos`'); d.texte(48, 7.6, '`mouvement`')
d.save('M5_4_enon_img1', F)

# M5.4 : amplitude réduite
d = Dessin()
sx, sy, Q = 18.0, 9.0, 4.0
axes(d, -3, 70, -3, 46, 'u', 'z_m/a', origine=True)
H = lambda u: sqrt((1 + (u / Q) ** 2) / ((1 - u * u) ** 2 + (u / Q) ** 2))
courbe(d, lambda u: (sx * u, sy * H(u)), 0, 3.6)
ligne(d, (0, sy), (sx * sqrt(2), sy), True); ligne(d, (sx * sqrt(2), 0), (sx * sqrt(2), sy), True)
ligne(d, (sx, 0), (sx, sy * H(1)), True)
d.texte(sx, 4.6, '`1`'); d.texte(sx * sqrt(2) + 1.0, 4.8, '√2'); d.texte(-1.4, -sy + 1.0, '`1`', 'end')
d.save('M5_4_cor_img1', F)

# M5.5 : au repos et en mouvement
d = Dessin()
for x0, yp, ym, nomp, nomm, L in ((0, 44, 12, 'P_o', 'M', 'l_e'), (34, 50, 17, 'P', 'M', 'l')):
    ressort(d, (x0, yp), (x0, ym + 3), 10, 1.8)
    ligne(d, (x0, ym + 4.0), (x0, ym + 2.0))
    disque(d, (x0, yp), .8); disque(d, (x0, ym), 2.4)
    d.texte(x0 - 3.6, -yp + 1.0, nomp, 'end'); d.texte(x0 - 3.6, -ym + 1.0, nomm, 'end')
    d.texte(x0 - 3.6, -(yp + ym) / 2, L, 'end')
ligne(d, (0, 44), (58, 44), True); ligne(d, (34, 50), (58, 50), True)
ligne(d, (0, 12), (58, 12), True); ligne(d, (34, 17), (58, 17), True)
for x, y0, y1, nom in ((54, 44, 50, 'a'), (54, 12, 17, 'δ')):
    d.fleche(pt(x, y0), pt(x, y1)); d.texte(x + 2.4, -(y0 + y1) / 2 + 1.1, nom, 'start')
d.fleche(pt(-14, 4), pt(-14, 58)); d.texte(-12.6, -56, 'z', 'start')
d.save('M5_5_cor_img3', F)

# M5.5 : oscillateur suspendu à un point mobile
d = Dessin()
ligne(d, (-9, 40), (9, 40)); disque(d, (0, 40), .9); d.texte(0, -43, 'P')
ressort(d, (0, 40), (0, 12), 14, 3.0)
bloc_masse(d, -6, 6, 4, 12); d.texte(8, -7, 'm', 'start'); disque(d, (0, 4), .9); d.texte(0, .2, 'M')
d.texte(5.0, -27, 'k', 'start')
d.fleche(pt(-22, -2), pt(-22, 50)); d.texte(-23.6, -48, 'z', 'end')
for y, nom in ((40, 'z_P'), (4, 'z_M')):
    ligne(d, (-23.2, y), (-20.8, y)); d.texte(-24.4, -y + 1.2, nom, 'end')
vecteur(d, (-22, 18), (0, 8), 'e_z', 'g')
d.save('M5_5_enon_img1', F)

# M5.5 : module et argument de H
for nom, fn, sy, y0, y1, lab in (('M5_5_cor_img1', lambda u: 1 / sqrt(1 + 64 * (u - 1 / u) ** 2), 30.0, -3, 40, '|H|'),
                                 ('M5_5_cor_img2', lambda u: -math.atan(8 * (u - 1 / u)), 14.0, -28, 30, 'φ')):
    d = Dessin()
    sx = 24.0
    axes(d, -3, 66, y0, y1, 'ω', lab, origine=nom.endswith('1'))
    courbe(d, lambda u: (sx * u, sy * fn(u)), .01, 2.6, n=2000)
    ligne(d, (sx, 0), (sx, sy * fn(1)), True)
    if nom.endswith('1'):
        ligne(d, (0, sy), (sx, sy), True); d.texte(-1.4, -sy + 1.0, '`1`', 'end'); d.texte(sx, 4.6, 'ω_o')
    else:
        d.texte(sx + 1.4, 4.4, 'ω_o', 'start'); d.texte(-1.4, 3.4, 'O', 'end')
        for v, t in ((PI / 2, '+π/2'), (-PI / 2, '−π/2')):
            ligne(d, (-.8, sy * v), (50, sy * v), True); d.texte(-1.6, -sy * v + 1.0, t, 'end')
    d.save(nom, F)

planche(F, os.path.join(os.environ.get('TEMP', ICI), 'planche_M5.png'))
print('figures écrites')
