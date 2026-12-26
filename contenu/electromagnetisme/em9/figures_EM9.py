"""Schémas des exercices EM9 (équations de Maxwell)."""
import math, os, sys
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, '..', '..', '..', 'scripts'))
import schemas             # noqa: E402,F401  (chemin de kholor_svg)
from couleurs import colorer  # noqa: E402

F = os.path.join(ICI, 'figures')
os.makedirs(F, exist_ok=True)
colorer(globals())
NOIR = '#000'
ACIER, PRUNE, ROSE, ORANGE = kc.ACIER, kc.PRUNE, kc.VIEUX_ROSE, kc.ORANGE
pi = math.pi
cos, sin = math.cos, math.sin


def pt(x, y):
    return (x, -y)


def courbe(d, pts, couleur=NOIR, largeur=.26, tirets=False):
    c = [pt(*q) for q in pts]
    d.brut(kc.poly(c, color=couleur, width=largeur, dots=tirets), *c)


def trait(d, a, b, couleur=NOIR, largeur=.2):
    d.brut(kc.line(pt(*a), pt(*b), color=couleur, width=largeur), pt(*a), pt(*b))


def rappel(d, a, b):
    d.fil(pt(*a), pt(*b), pointille=True)


def axe(d, a, b):
    d.fleche(pt(*a), pt(*b))


def cote(d, a, b, couleur=ORANGE):
    m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    vect(d, m, b, couleur)
    vect(d, m, a, couleur)


def suite(a, b, n=200):
    return [a + (b - a) * i / n for i in range(n + 1)]


def mot(d, x, y, texte, couleur=NOIR, ancre='middle'):
    nom(d, (x, y), '`' + texte + '`', ancre=ancre, couleur=couleur)


def pol(r, a, o=(0, 0)):
    return (o[0] + r * cos(a), o[1] + r * sin(a))


def rond(d, r, tirets=True, couleur=NOIR, o=(0, 0)):
    courbe(d, [pol(r, a, o) for a in suite(0, 2 * pi, 240)], couleur, .22, tirets)


def boule(d, r, o=(0, 0)):
    """Conducteur sphérique vu en coupe."""
    pts = [pol(r, a, o) for a in suite(0, 2 * pi, 120)]
    fond(d, kc.poly([pt(*q) for q in pts], color='none', closed=True, fill=kc.FOND_SOLIDE))
    courbe(d, pts, PRUNE, .5)


def rayon_oriente(d, r, a, nom_, o=(0, 0), dx=0.0, dy=0.0, t=.62):
    """Rayon coté, de O vers le cercle de rayon r, dans la direction a."""
    vect(d, o, pol(r, a, o), ORANGE)
    nom(d, pol(r * t, a, o), nom_, dx, dy, couleur=ORANGE)


def anneau(d, z, a, k=.28, avant=NOIR, couleur=NOIR, largeur=.22, tirets_arriere=True):
    """Cercle horizontal de rayon a à la cote z, vu en perspective."""
    courbe(d, [(a * cos(t), z + k * a * sin(t)) for t in suite(pi, 2 * pi, 100)], couleur, largeur)
    courbe(d, [(a * cos(t), z + k * a * sin(t)) for t in suite(0, pi, 100)], couleur, largeur, tirets_arriere)


def disque_plan(d, z, a, k=.28):
    """Armature circulaire horizontale."""
    pts = [(a * cos(t), z + k * a * sin(t)) for t in suite(0, 2 * pi, 160)]
    fond(d, kc.poly([pt(*q) for q in pts], color='none', closed=True, fill=kc.FOND_SOLIDE))
    courbe(d, pts, PRUNE, .45)


# ══ EM9.2 : sphère, solénoïde, condensateur ═════════════════════════════
def sphere(nom_fichier, gauss=False):
    d = Dessin()
    boule(d, 11)
    disque(d, (0, 0), .5)
    nom(d, (0, 0), 'O', 2.6, -2.2)
    rayon_oriente(d, 11, 2.5, 'R', dx=-.4, dy=2.6)
    a = .55
    if gauss:
        rond(d, 24)
        rayon_oriente(d, 24, -2.3, 'r', dx=-2.4, dy=0, t=.75)
    M = pol(24, a)
    rappel(d, pol(11, a), M)
    disque(d, M, .5)
    nom(d, M, 'M', -3.8, 2.2)
    vect(d, M, pol(38, a), ACIER)
    nom_vecteur(d, pol(38, a), 'E', 1.8, .6, 'start', ACIER)
    vect(d, M, pol(31, a), NOIR)
    ux, uy = pol(31, a)                     # indice variable : en italique
    d.brut(kc.vlabel(ux + .6, -uy + 4.6, 'u', 'r', sub_it=True, anchor='start'), (ux + .6, -uy + 1), (ux + 5, -uy + 6))
    if gauss:
        nom(d, pol(24, 1.75), '(Σ)', 0, 3.0)
    else:
        nom(d, (0, -20), '`milieu de conductivité ` γ')
    d.save(nom_fichier, F)


sphere('EM9_2_enon_img1')
sphere('EM9_2_cor_img1', gauss=True)


def solenoide(nom_fichier, contour=False):
    d = Dessin()
    a = 17.0
    trait(d, (-a, -22), (-a, 22), PRUNE, .3)
    trait(d, (a, -22), (a, 22), PRUNE, .3)
    for i in range(7):
        anneau(d, -21 + 7 * i, a, .2, couleur=PRUNE, largeur=.35)
    rappel(d, (0, -28), (0, 27))
    axe(d, (0, 26), (0, 36))
    nom(d, (0, 36), 'z', 2.0, -.5, 'start')
    t = -1.15                          # le courant parcourt la spire suivant u_θ
    p = (a * cos(t), -14 + .2 * a * sin(t))
    u = (-sin(t), .2 * cos(t))
    vect(d, p, (p[0] + 7 * u[0], p[1] + 7 * u[1]), NOIR)
    nom(d, (a + 2.6, -15.5), 'I(t)', 0, 0, 'start')
    rayon_oriente(d, a, 0, 'a', o=(0, -25), dx=0, dy=-2.8, t=.5)
    rappel(d, (a, -22), (a, -25))
    if contour:
        r = 10.0
        anneau(d, 3.5, r, .28, couleur=NOIR, largeur=.35)
        vect(d, (0, 3.5), (-r, 3.5), ORANGE)
        nom(d, (-r - 1.8, 3.5), 'r', 0, 0, 'end', ORANGE)
        t = -.9
        p = (r * cos(t), 3.5 + .28 * r * sin(t))
        u = (-sin(t), .28 * cos(t))
        vect(d, p, (p[0] - 8 * u[0], p[1] - 8 * u[1]), ACIER)
        nom_vecteur(d, (p[0] - 8 * u[0], p[1] - 8 * u[1]), 'E', -1.4, -1.8, 'end', ACIER)
        vect(d, (-8, -10.5), (-8, -2.5), ACIER)
        nom_vecteur(d, (-8, -6.5), 'B', -1.6, 0, 'end', ACIER)
    d.save(nom_fichier, F)


solenoide('EM9_2_enon_img2')
solenoide('EM9_2_cor_img2', contour=True)


def condensateur(nom_fichier, champs=False):
    d = Dessin()
    a, e = 24.0, 18.0
    rappel(d, (0, -e / 2 - 9), (0, e / 2 + 7))
    disque_plan(d, -e / 2, a)
    if champs:
        for x in (-18.5, -6.5):
            vect(d, (x, -e / 2 + 1), (x, e / 2 - 3), ACIER)
        nom_vecteur(d, (-18.5, 0), 'E', -1.4, 0, 'end', ACIER)
        r = 13.0
        anneau(d, 0, r, .28, couleur=NOIR, largeur=.35)
        vect(d, (0, 0), (r, 0), ORANGE)
        nom(d, (r + 1.8, 0), 'r', 0, 0, 'start', ORANGE)
        t = -1.7
        p = (r * cos(t), .28 * r * sin(t))
        u = (-sin(t), .28 * cos(t))
        vect(d, p, (p[0] + 8 * u[0], p[1] + 8 * u[1]), ACIER)
        nom_vecteur(d, (p[0] + 8 * u[0], p[1] + 8 * u[1]), 'B', 1.4, -1.6, 'start', ACIER)
    disque_plan(d, e / 2, a)
    axe(d, (0, e / 2 + 6), (0, e / 2 + 17))
    nom(d, (0, e / 2 + 17), 'z', 2.0, -.5, 'start')
    nom(d, (-a - 2.5, -e / 2), 'Q(t)', 0, 0, 'end')
    nom(d, (-a - 2.5, e / 2), '−Q(t)', 0, 0, 'end')
    for z in (-e / 2, e / 2):
        rappel(d, (a, z), (a + 7, z))
    cote(d, (a + 6, -e / 2), (a + 6, e / 2))
    nom(d, (a + 8, 0), 'e', 0, 0, 'start', ORANGE)
    rayon_oriente(d, a, pi, 'a', o=(0, -e / 2 - 11), dx=0, dy=-2.8, t=.5)
    rappel(d, (-a, -e / 2), (-a, -e / 2 - 11))
    d.save(nom_fichier, F)


condensateur('EM9_2_enon_img3')
condensateur('EM9_2_cor_img3', champs=True)


# ══ EM9.3 : électrode sphérique ═════════════════════════════════════════
d = Dessin()
boule(d, 9)
disque(d, (0, 0), .5)
nom(d, (0, 0), 'O', 2.4, -2.2)
rayon_oriente(d, 9, 2.4, 'a', dx=1.4, dy=2.0)
rond(d, 24)
rayon_oriente(d, 24, -2.25, 'r', dx=-2.4, dy=0, t=.72)
for k in range(8):
    an = pi / 8 + k * pi / 4
    vect(d, pol(16, an), pol(30, an), ROSE)
nom_vecteur(d, pol(33, pi / 8), 'j', 0, 0, 'middle', ROSE)
nom(d, (16, -32), '`milieu de conductivité ` γ', ancre='start')
d.save('EM9_3_enon_img1', F)

d = Dessin()
boule(d, 9)
disque(d, (0, 0), .5)
nom(d, (0, 0), 'O', 2.6, 2.2)
ext = [pol(24, a) for a in suite(0, 2 * pi, 200)]
inte = [pol(19, a) for a in suite(2 * pi, 0, 200)]
fond(d, kc.poly([pt(*q) for q in ext + inte], color='none', closed=True, fill='#F0EFEA'))
rond(d, 19, tirets=False, couleur=ACIER)
rond(d, 24, tirets=False, couleur=ACIER)
rayon_oriente(d, 19, -1.85, 'r', dx=-2.2, dy=0, t=.8)
vect(d, (0, 0), pol(24, -1.2), ORANGE)
nom(d, pol(28.5, -1.2), 'r+`d`r', 0, 0, couleur=ORANGE)
for k in range(4):
    an = pi / 4 + k * pi / 2
    vect(d, pol(12, an), pol(30, an), ROSE)
nom_vecteur(d, pol(33, pi / 4), 'j', 0, 0, 'middle', ROSE)
d.save('EM9_3_cor_img1', F)


# ══ EM9.4 : deux sphères ════════════════════════════════════════════════
def deux_spheres(nom_fichier, champ=False):
    d = Dessin()
    R1, R2 = 10.0, 28.0
    boule(d, R1)
    courbe(d, [pol(R2, a) for a in suite(0, 2 * pi, 240)], PRUNE, .8)
    disque(d, (0, 0), .5)
    nom(d, (0, 0), 'O', 2.6 if champ else -2.4, 2.4 if champ else -2.0)
    rayon_oriente(d, R1, 2.5, 'R_1', dx=.8, dy=2.6)
    rayon_oriente(d, R2, -.6, 'R_2', dx=1.2, dy=3.0, t=.85 if champ else .72)
    if champ:
        rond(d, 19)
        rayon_oriente(d, 19, -2.3, 'r', dx=-2.4, dy=0, t=.8)
        for k in range(5):
            an = pi / 2 + k * 2 * pi / 5
            vect(d, pol(19, an), pol(25.5, an), ACIER)
        nom_vecteur(d, pol(22, pi / 2), 'E', 3.0, 0, 'start', ACIER)
    else:
        nom(d, (0, 15.5), '`gaz`')
        nom(d, pol(R1, .7), 'Q_0', 2.8, 1.6, 'start')
    d.save(nom_fichier, F)


deux_spheres('EM9_4_enon_img1')
deux_spheres('EM9_4_cor_img1', champ=True)

d = Dessin()
X = lambda x: 16.0 * x
Y = lambda y: 30.0 * y
axe(d, (0, 0), (X(4.6), 0))
nom(d, (X(4.6), 0), 't/τ', 1.4, -.1, 'start')
axe(d, (0, -2), (0, Y(1.3)))
trait(d, (-.8, Y(1)), (.8, Y(1)))
nom(d, (0, Y(1)), '`1`', -1.8, 0, 'end')
nom(d, (0, 0), '`0`', -2.0, -2.4)
for k in range(1, 5):
    trait(d, (X(k), -.8), (X(k), .8))
    nom(d, (X(k), 0), '`%d`' % k, 0, -3.2)
rappel(d, (0, Y(1)), (X(4.3), Y(1)))
courbe(d, [(X(u), Y(math.exp(-u))) for u in suite(0, 4.3, 300)], ACIER, .45)
courbe(d, [(X(u), Y(1 - math.exp(-u))) for u in suite(0, 4.3, 300)], PRUNE, .45)
nom(d, (X(3.3), Y(math.exp(-3.3))), 'Q/Q_0', 0, 3.6, couleur=ACIER)
nom(d, (X(3.3), Y(1 - math.exp(-3.3))), 'Q_2/Q_0', 0, -4.2, couleur=PRUNE)
d.save('EM9_4_cor_graphe1', F)


# ══ EM9.5 : tube en coupe ═══════════════════════════════════════════════
def tube(nom_fichier, couche=False):
    d = Dessin()
    a, b = 8.0, 28.0
    ext = [pol(b, t) for t in suite(0, 2 * pi, 200)]
    inte = [pol(a, t) for t in suite(2 * pi, 0, 200)]
    fond(d, kc.poly([pt(*q) for q in ext + inte], color='none', closed=True, fill=kc.FOND_SOLIDE))
    courbe(d, ext, PRUNE, .9)
    courbe(d, inte, PRUNE, .9)
    disque(d, (0, 0), .5)
    nom(d, (0, 0), 'O', 2.4, 2.2 if couche else -2.2)
    rayon_oriente(d, a, 2.6, 'a', dx=-.6, dy=2.6, t=.6)
    rayon_oriente(d, b, -2.2, 'b', dx=-2.4, dy=.6, t=.72)
    if couche:
        rond(d, 14, tirets=True)
        rond(d, 18, tirets=True)
        rayon_oriente(d, 14, -.7, 'r', dx=2.0, dy=1.0, t=.75)
        vect(d, (0, 0), pol(18, .15), ORANGE)
        nom(d, (23.2, 5.2), 'r+`d`r', 0, 0, couleur=ORANGE)
        for t in (pi / 2, pi * .85, -pi / 2):
            vect(d, pol(10, t), pol(23, t), ROSE)
        nom_vecteur(d, pol(21, pi / 2), 'j', 2.4, 0, 'start', ROSE)
    else:
        for r_, a_, texte, dx in ((a, .75, 'V_1', 2.4), (b, .25, 'V_2', 2.4)):
            p = pol(r_, a_)
            q = pol(b + 8, a_)
            if r_ < b:                      # liaison sortant par une extrémité du tube
                rappel(d, p, pol(b, a_))
                trait(d, pol(b, a_), q, NOIR)
            else:
                trait(d, p, q, NOIR)
            disque(d, p, .5)
            d.borne(pt(*q))
            nom(d, q, texte, dx, 0, 'start')
        nom(d, (-15, 9), 'γ')
    d.save(nom_fichier, F)


tube('EM9_5_enon_img1')
tube('EM9_5_cor_img1', couche=True)


# ══ EM9.6 : diode à vide ════════════════════════════════════════════════
def diode_vide(nom_fichier, corrige=False):
    d = Dessin()
    R = 18.0
    courbe(d, [pol(R, t) for t in suite(0, 2 * pi, 200)], PRUNE, .8)
    disque(d, (0, 0), .9)
    nom(d, (0, 0), '`fil`', 0, 3.6)
    rayon_oriente(d, R, 2.35, 'R', dx=1.8, dy=2.0, t=.6)
    # fil central relié à la masse
    rappel(d, (0, 0), (-8, -8))         # liaison sortant par une extrémité du cylindre
    rappel(d, (-8, -8), (-13.3, -12.1))
    d.fil(pt(-13.3, -12.1), pt(-26, -22))
    d.masse(pt(-26, -22))
    # cylindre, générateur, ampèremètre, masse
    A, B = pol(R, .55), (48.0, 0.0)
    d.fil(pt(*A), pt(A[0], 22), pt(28, 22))
    d.tension(pt(48, 22), pt(28, 22), None, 'h', fleche=corrige)
    nom(d, (38, 22), 'E_0', 0, 8.6 if corrige else 7.0)
    d.fil(pt(48, 22), pt(48, 2))
    rond(d, 5, tirets=False, o=(48, -3))
    nom(d, (48, -3), '`A`')
    d.fil(pt(48, -8), pt(48, -20))
    d.masse(pt(48, -20))
    if corrige:
        d.courant(pt(48, 6), pt(48, 22), None, 'd')
        nom(d, (51, 12), 'I', 0, 0, 'start')
        an = -.45                       # la vitesse de l'électron est radiale
        vect(d, pol(3, an), pol(13, an), PRUNE)
        nom_vecteur(d, pol(13, an), 'v', 1.4, -1.6, 'start', PRUNE)
        disque(d, pol(3, an), 1.2)
        rond(d, 10)
        nom(d, pol(10, -1.15), 'r', 1.2, -1.8, couleur=NOIR)
    d.save(nom_fichier, F)


diode_vide('EM9_6_enon_img1')
diode_vide('EM9_6_cor_img1', corrige=True)


# ══ EM9.8 : source radioactive ══════════════════════════════════════════
def source(nom_fichier, front=False):
    d = Dessin()
    disque(d, (0, 0), 1.3)
    nom(d, (0, 0), 'O', 2.8 if front else -2.6, -2.4)
    if front:
        rond(d, 26, tirets=True, couleur=NOIR)
        rayon_oriente(d, 26, -2.3, 'v_0t', dx=-3.6, dy=.6, t=.62)
        for k in range(6):
            an = pi / 3 * k + .25
            vect(d, pol(20, an), pol(11, an), ACIER)
        nom_vecteur(d, pol(16, .25), 'E', 0, 2.6, 'middle', ACIER)
        mot(d, *pol(34, .6), 'champ nul', ancre='start')
    else:
        for k, rr in enumerate((21, 15, 24, 18, 13, 22, 17, 25)):
            an = pi / 4 * k + .35
            p = pol(rr, an)
            disque(d, p, 1.2)
            vect(d, p, pol(rr + 7, an), PRUNE)
        nom_vecteur(d, pol(28, .35), 'v_0', 2.6, .4, 'start', PRUNE)
        nom(d, pol(21, .35), 'α', 0, -3.6)
        M = pol(30, -1.6)
        rayon_oriente(d, 30, -1.6, 'r', dx=-2.4, dy=0, t=.75)
        disque(d, M, .5)
        nom(d, M, 'M', -2.8, -.6)
    d.save(nom_fichier, F)


source('EM9_8_enon_img1')
source('EM9_8_cor_img1', front=True)


# ══ EM9.10 : champ en z ═════════════════════════════════════════════════
d = Dessin()
axe(d, (0, 0), (58, 0))
nom(d, (58, 0), 'z', 1.4, -.1, 'start')
axe(d, (0, 0), (0, 26))
nom(d, (0, 26), 'x', 2.0, -.5, 'start')
axe(d, (0, 0), (-16, -12))
nom(d, (-16, -12), 'y', -2.2, -1.2, 'end')
nom(d, (0, 0), 'O', -2.0, 2.2)
M = (34, 0)
disque(d, M, .5)
nom(d, M, 'M', 2.2, -2.8)
vect(d, M, (34, 17), ACIER)
nom_vecteur(d, (34, 17), 'E', 2.0, -1.0, 'start', ACIER)
vect(d, M, (25, -6.75), ACIER)
nom_vecteur(d, (25, -6.75), 'B', -1.8, -1.6, 'end', ACIER)
cote(d, (0, -15), (34, -15))
rappel(d, M, (34, -15))
rappel(d, (0, 0), (0, -15))
nom(d, (17, -15), 'z', 0, -3.2, couleur=ORANGE)
d.save('EM9_10_enon_img1', F)

d = Dessin()
W, H = 16.0, 9.0
axe(d, (-2.3 * W, 0), (2.5 * W, 0))
nom(d, (2.5 * W, 0), 'αz/c', 1.4, -.1, 'start')
axe(d, (0, -4.2 * H), (0, 4.6 * H))
for k in (-2, -1, 1, 2):
    trait(d, (k * W, -.8), (k * W, .8))
    nom(d, (k * W, 0), '`%s%d`' % ('−' if k < 0 else '', abs(k)), 0, -3.2 if k > 0 else 3.2)
trait(d, (-.8, H), (.8, H))
nom(d, (0, H), '`1`', -1.6, 1.4, 'end')
courbe(d, [(W * u, H * math.cosh(u)) for u in suite(-2, 2, 300)], ACIER, .45)
courbe(d, [(W * u, H * math.sinh(u)) for u in suite(-2, 2, 300)], PRUNE, .45)
nom(d, (-2 * W, H * math.cosh(2)), 'f/E_0', 2.2, 1.0, 'start', ACIER)
nom(d, (-2 * W, -H * math.sinh(2)), 'cg/E_0', 2.2, -1.6, 'start', PRUNE)
d.save('EM9_10_cor_graphe1', F)


# ══ EM9.11 : charge d'un condensateur ═══════════════════════════════════
d = Dessin()
a, haut, bas = 17.0, 9.0, -9.0
d.fil(pt(0, haut), pt(0, 24), pt(-42, 24))
d.res(pt(-42, 24), pt(-42, 4), 'R', 'g')
d.tension(pt(-42, 0), pt(-42, -22), 'V_0', 'g')   # + vers l'armature inférieure
d.fil(pt(-42, 0), pt(-42, 4))
d.fil(pt(-42, -22), pt(-42, -24), pt(0, -24), pt(0, bas))
disque_plan(d, bas, a)
disque_plan(d, haut, a)
rappel(d, (0, bas + 5), (0, haut - 5))
trait(d, (0, haut), (0, 15), NOIR)
nom(d, (a + 2, haut), '−q(t)', 0, 3.4, 'start')
nom(d, (a + 2, bas), 'q(t)', 0, -3.4, 'start')
for z in (bas, haut):
    rappel(d, (a, z), (a + 11, z))
cote(d, (a + 10, bas), (a + 10, haut))
nom(d, (a + 12, 0), 'e', 0, 0, 'start', ORANGE)
rayon_oriente(d, a, pi, 'a', o=(0, bas), dx=0, dy=2.4, t=.55)
vect(d, (-a - 5, haut), (-a - 5, bas), NOIR)
nom(d, (-a - 5, 0), 'V(t)', -1.6, 0, 'end')
d.save('EM9_11_enon_img1', F)

d = Dessin()
a, e = 22.0, 20.0
rappel(d, (0, -e / 2 - 7), (0, e / 2 + 6))
disque_plan(d, -e / 2, a)
vect(d, (-7, -e / 2 + 1), (-7, e / 2 - 3), ACIER)
nom_vecteur(d, (-7, 0), 'E', -1.6, 0, 'end', ACIER)
anneau(d, 0, a, .28, couleur=NOIR, largeur=.25)
t = -1.15
p = (a * cos(t), .28 * a * sin(t))
u = (-sin(t), .28 * cos(t))
vect(d, p, (p[0] + 9 * u[0], p[1] + 9 * u[1]), ACIER)
nom_vecteur(d, (p[0] + 9 * u[0], p[1] + 9 * u[1]), 'B', 1.0, -3.4, 'start', ACIER)
for x0, x1 in ((a + 12, a + 1), (-a - 12, -a - 1)):
    vect(d, (x0, 0), (x1, 0), ROSE)
nom_vecteur(d, (a + 12, 0), 'Π', 2.0, 0, 'start', ROSE)
disque_plan(d, e / 2, a)
axe(d, (0, e / 2 + 5), (0, e / 2 + 15))
nom(d, (0, e / 2 + 15), 'z', 2.0, -.5, 'start')
nom(d, (-a - 2.5, -e / 2), 'q(t)', 0, 0, 'end')
nom(d, (-a - 2.5, e / 2), '−q(t)', 0, 0, 'end')
d.save('EM9_11_cor_img1', F)

print('figures EM9 écrites')


# ══ EM9.2 : coupes pour le théorème d'Ampère et le théorème de Gauss ═════
d = Dessin()
a, r0 = 18.0, 8.0
for x in (-a, a):
    for k in range(9):                                   # spires coupées
        z = -20 + 5 * k
        courbe(d, [pol(1.6, t, (x, z)) for t in suite(0, 2 * pi, 40)], PRUNE, .35)
        if x > 0:                                        # courant entrant dans le plan
            for u in (1, -1):
                trait(d, (x - 1.0, z - u), (x + 1.0, z + u), PRUNE, .3)
        else:                                            # courant sortant
            d.brut(kc.point(pt(x, z), .9, PRUNE), pt(x, z))
rappel(d, (0, -26), (0, 24))
axe(d, (0, 23), (0, 33))
nom(d, (0, 33), 'z', 2.0, -.5, 'start')
courbe(d, [(r0, -12.5), (r0, 12.5), (26, 12.5), (26, -12.5), (r0, -12.5)], NOIR, .35)
vect(d, (r0, -4), (r0, 4), NOIR)
cote(d, (30, -12.5), (30, 12.5))
for z in (-12.5, 12.5):
    rappel(d, (26, z), (31, z))
nom(d, (31.5, 0), 'h', 0, 0, 'start', ORANGE)
vect(d, (0, -15), (r0, -15), ORANGE)
rappel(d, (r0, -12.5), (r0, -17))
nom(d, (r0 / 2, -15), 'r', 0, -2.6, couleur=ORANGE)
vect(d, (-8, -6), (-8, 6), ACIER)
nom_vecteur(d, (-8, 0), 'B', -1.6, 0, 'end', ACIER)
d.save('EM9_2_cor_img4', F)

d = Dessin()
a, e = 26.0, 18.0
for z in (-e / 2, e / 2):
    trait(d, (-a, z), (a, z), PRUNE, .9)
nom(d, (-a - 2.5, -e / 2), 'Q(t)', 0, 0, 'end')
nom(d, (-a - 2.5, e / 2), '−Q(t)', 0, 0, 'end')
rappel(d, (0, -e / 2 - 9), (0, e / 2 + 2))
axe(d, (0, e / 2 + 2), (0, e / 2 + 12))
nom(d, (0, e / 2 + 12), 'z', 2.0, -.5, 'start')
courbe(d, [(5, -e / 2 - 6), (17, -e / 2 - 6), (17, 1.5), (5, 1.5), (5, -e / 2 - 6)], NOIR, .3, True)
nom(d, (11, -e / 2 - 6), 'S', 0, -3.0)
vect(d, (-12, -e / 2 + 1), (-12, e / 2 - 3), ACIER)
nom_vecteur(d, (-12, 0), 'E', -1.6, 0, 'end', ACIER)
rappel(d, (17, 1.5), (31, 1.5))
nom(d, (31.5, 1.5), 'z', 0, 0, 'start')
d.save('EM9_2_cor_img5', F)
