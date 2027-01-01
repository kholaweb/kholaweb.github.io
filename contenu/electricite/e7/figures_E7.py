"""Schémas et constructions de Fresnel des exercices E7.1 à E7.5."""
import math, os, sys
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, '..', '..', '..', 'scripts'))
from schemas import Dessin, planche, VECT   # noqa: E402
from couleurs import k as kc        # noqa: E402

F = os.path.join(ICI, 'figures')


def appareil(d, a, b, lettre, r=3.2):
    """Appareil (moteur, ampèremètre) : un cercle marqué d'une lettre entre a et b."""
    c = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    l = math.hypot(b[0] - a[0], b[1] - a[1])
    u = ((b[0] - a[0]) / l, (b[1] - a[1]) / l)
    d.fil(a, (c[0] - u[0] * r, c[1] - u[1] * r)); d.fil((c[0] + u[0] * r, c[1] + u[1] * r), b)
    d.brut('<circle class="s" cx="%.3f" cy="%.3f" r="%.3f"/>' % (c[0], c[1], r),
           (c[0] - r, c[1] - r), (c[0] + r, c[1] + r))
    d.texte(c[0], c[1] + 1.1, lettre)


def arc(d, o, r, a0, a1, nom=None, dx=1.0, dy=0.0):
    """Déphasage : de l'axe fixe a0 vers le vecteur d'angle a1, où se place la pointe
    (radians, comptés vers le bas)."""
    p = (o[0] + r * math.cos(a0), o[1] + r * math.sin(a0))
    q = (o[0] + r * math.cos(a1), o[1] + r * math.sin(a1))
    d.brut(kc.arc(o, r, -math.degrees(a0), -math.degrees(a1), color=kc.ORANGE, width=.25,
                  fleche=r * abs(a1 - a0) > 2.6), p, q)
    if nom:
        m = (a0 + a1) / 2
        d.texte(o[0] + (r + dx) * math.cos(m), o[1] + (r + dx) * math.sin(m) + 1.1 + dy, nom, 'start', kc.ORANGE)


def phaseur(d, a, b, nom=None, cote=None, couleur=None):
    """Vecteur de Fresnel et son nom : intensités en vieux rose, tension de référence en noir."""
    couleur = couleur or kc.VIEUX_ROSE
    c, u, n, cote = d._repere(a, b, cote)
    d.brut(kc.arrow(a, b, color=couleur, width=.3), a, b)
    if nom is None:
        return
    vx, vy = VECT[cote]
    y = c[1] + vy * 1.6 + (-.3 if vy < 0 else 2.5 if vy > 0 else 1.1)
    d.texte(c[0] + vx * 1.6, y, nom, 'start' if vx > 0 else 'end' if vx < 0 else 'middle', couleur)


# ------------------------------------------------------------------ E7.1
d = Dessin()
d.tension((0, 40), (0, 0), 'u', 'g'); d.fil((0, 0), (70, 0)); d.fil((0, 40), (70, 40))
d.cond((24, 0), (24, 20), 'C_1', 'g'); d.bob((24, 20), (24, 40), 'L_1', 'g')
d.res((48, 0), (48, 40), 'R', 'g')
d.cond((70, 0), (70, 20), 'C_2', 'g'); d.res((70, 20), (70, 40), 'R_2', 'g')
for x, nom in ((24, 'i_1'), (48, 'i_3'), (70, 'i_2')):
    d.courant((x, 0), (x, 8), nom, 'd')
d.courant((0, 0), (14, 0), 'i', 'h')
for p in ((24, 0), (48, 0), (24, 40), (48, 40)):
    d.noeud(p)
d.save('E7_1_enon_img1', F)


# ------------------------------------------------------------------ E7.2
def installation(condensateur):
    d = Dessin()
    d.tension((0, 40), (0, 0), 'u', 'g'); d.fil((0, 0), (44, 0)); d.fil((0, 40), (44, 40))
    d.res((44, 0), (44, 20), 'R', 'd'); d.bob((44, 20), (44, 40), 'L', 'd')
    d.courant((4, 0), (14, 0), 'i' if not condensateur else "i'", 'h')
    marquer = d.noeud if condensateur else d.point            # nœuds seulement avec le condensateur
    marquer((28, 0), 'A', 'h'); marquer((28, 40), 'B', 'b')
    if condensateur:
        d.cond((28, 0), (28, 40), 'C', 'g'); d.courant((28, 0), (28, 9), 'i_C', 'd')
        d.courant((30, 0), (44, 0), 'i_M', 'h')
    d.fil((40, 2), (40, 38), pointille=True); d.fil((53, 2), (53, 38), pointille=True)
    d.fil((40, 2), (53, 2), pointille=True); d.fil((40, 38), (53, 38), pointille=True)
    d.texte(56.5, 21, '`M`')
    return d


installation(False).save('E7_2_enon_img1', F)
installation(True).save('E7_2_cor_img1', F)

k = 1.2                                                       # mm par ampère
phi, phi1 = math.acos(.6), math.acos(.9)
I, I1 = 4400 / (220 * .6), 4400 / (220 * .9)
o = (0, 0)
m = (k * I * math.cos(phi), k * I * math.sin(phi))
s = (k * I1 * math.cos(phi1), k * I1 * math.sin(phi1))
d = Dessin()
phaseur(d, o, (44, 0), 'U', 'h', '#000'); phaseur(d, o, m, 'I', 'g'); phaseur(d, m, s, 'I_C', 'd'); phaseur(d, o, s)
d.texte(19.5, 14.0, "I'", 'middle', kc.VIEUX_ROSE)
arc(d, o, 10, 0, phi); d.texte(10.0, 9.4, 'φ', 'middle', kc.ORANGE)
arc(d, o, 18, 0, phi1, "φ'", 1.0, 0)
d.point(o)
d.save('E7_2_cor_img2', F)


# ------------------------------------------------------------------ E7.3
def chauffage(condensateur):
    d = Dessin()
    d.tension((0, 36), (0, 0), 'u', 'g'); d.fil((0, 0), (52, 0)); d.fil((0, 36), (52, 36))
    d.res((32, 0), (32, 36), 'R_1', 'g'); appareil(d, (52, 0), (52, 36), '`M`')
    d.courant((4, 0), (14, 0), 'i', 'h')
    d.courant((32, 0), (32, 8), 'i_1', 'd'); d.courant((52, 0), (52, 9), 'i_2', 'd')
    d.noeud((32, 0)); d.noeud((32, 36))
    if condensateur:
        d.cond((18, 0), (18, 36), 'C', 'g'); d.courant((18, 0), (18, 8), 'i_C', 'd')
        d.noeud((18, 0)); d.noeud((18, 36))
    return d


chauffage(False).save('E7_3_enon_img1', F)
chauffage(True).save('E7_3_cor_img2', F)

k = 1.8
i1, i2 = 1000 / 220, 2000 / (220 * .5)
a = (k * i1, 0)
b = (a[0] + k * i2 * .5, k * i2 * math.sin(math.pi / 3))
d = Dessin()
phaseur(d, o, a, 'I_1', 'h'); phaseur(d, a, b, 'I_2', 'd'); phaseur(d, o, b, 'I', 'g')
d.fil((a[0], 0), (24, 0), pointille=True); phaseur(d, (24, 0), (46, 0), 'U', 'h', '#000')
arc(d, o, 5.5, 0, math.atan2(b[1], b[0])); d.texte(6.3, 3.4, 'φ', 'start', kc.ORANGE)
arc(d, a, 7, 0, math.pi / 3, 'φ_2', 1.0, .4)
d.point(o)
d.save('E7_3_cor_img1', F)


# ------------------------------------------------------------------ E7.4
d = Dessin()
d.borne((0, 8)); appareil(d, (.6, 8), (20, 8), '`A`_1'); d.courant((.6, 8), (6, 8), 'i_1', 'h')
d.fil((20, 8), (26, 8)); d.fil((26, 0), (26, 20))
appareil(d, (26, 0), (44, 0), '`A`_2'); d.res((44, 0), (66, 0), 'Z', 'h')
appareil(d, (26, 20), (44, 20), '`A`_3'); d.res((44, 20), (66, 20), 'R', 'h')
d.courant((44, 0), (47.6, 0), 'i_2', 'h'); d.courant((44, 20), (47.6, 20), 'i_3', 'h')
d.fil((66, 0), (66, 20)); d.fil((66, 8), (76, 8)); d.borne((76.6, 8))
d.noeud((26, 8)); d.noeud((66, 8))
d.fleche((74, 28), (3, 28), 'u', 'b'); d.fil((53.9, -2.0), (56.1, -2.0))
d.save('E7_4_enon_img1', F)

i3, i2, i1 = 12.0, 30.0, 40.0
c = (i1 ** 2 - i2 ** 2 - i3 ** 2) / (2 * i2 * i3)
k = 1.3
a = (k * i3, 0)
b = (a[0] + k * i2 * c, k * i2 * math.sqrt(1 - c * c))
d = Dessin()
phaseur(d, o, a, 'I_3', 'h'); phaseur(d, a, b, 'I_2', 'd'); phaseur(d, o, b, 'I_1', 'g')
d.fil((a[0], 0), (34, 0), pointille=True); phaseur(d, (34, 0), (46, 0), 'U', 'h', '#000')
arc(d, a, 7, 0, math.atan2(b[1], b[0] - a[0]), 'φ', 1.0, .6)
d.point(o)
d.save('E7_4_cor_img1', F)

# ------------------------------------------------------------------ E7.5
d = Dessin()
d.tension((0, 36), (0, 0), 'E_o', 'g'); d.fil((0, 0), (38, 0)); d.fil((0, 36), (68, 36))
d.bob((20, 0), (20, 36), 'L_o', 'g'); d.cond((38, 0), (38, 36), 'C', 'd')
d.bob((38, 0), (68, 0), 'L_1', 'h'); d.res((68, 0), (68, 36), 'R', 'd', variable=True)
for p in ((20, 0), (38, 0), (20, 36), (38, 36)):
    d.noeud(p)
d.save('E7_5_enon_img1', F)

planche(F, os.path.join(os.environ.get('TEMP', ICI), 'planche_E7.png'))
print('figures écrites')
