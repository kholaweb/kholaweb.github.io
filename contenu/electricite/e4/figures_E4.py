"""Schémas, courbes et diagramme de Fresnel des exercices E4.1 à E4.8."""
import cmath, math, os, sys
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, '..', '..', '..', 'scripts'))
from schemas import Dessin, planche, line, arrow, COURBES   # noqa: E402
from couleurs import k as kc        # noqa: E402

F = os.path.join(ICI, 'figures')

# ------------------------------------------------------------------ E4.1
d = Dessin()
d.res((0, 0), (28, 0), 'R', 'h', variable=True); d.fil((28, 0), (30, 0)); d.cond((30, 0), (56, 0), 'C', 'h')
d.bob((0, 18), (28, 18), 'L', 'b'); d.bob((28, 18), (56, 18), 'L', 'b')
d.fil((0, 0), (0, 36)); d.fil((56, 0), (56, 36)); d.tension((56, 36), (0, 36), 'e(t)', 'b')
d.fleche((28, 14), (28, 3), 'u(t)', 'd')
d.point((28, 0), 'A', 'h'); d.point((28, 18), 'B', 'bg'); d.noeud((0, 18), 'G', 'g'); d.noeud((56, 18), 'H', 'd')
d.save('E4_1_enon_img1', F)


# ------------------------------------------------------------------ E4.2
d = Dessin()
d.tension((0, 30), (0, 0), 'e(t)', 'g'); d.res((0, 0), (32, 0), 'R')
d.bob((32, 0), (32, 30), 'L', 'g'); d.fil((32, 0), (50, 0)); d.cond((50, 0), (50, 30), 'C', 'd')
d.fil((0, 30), (50, 30)); d.fil((50, 0), (62, 0)); d.fil((50, 30), (62, 30)); d.fleche((61, 27), (61, 3), 'u(t)', 'd')
d.borne((62.6, 0)); d.borne((62.6, 30))
d.noeud((32, 0)); d.noeud((32, 30)); d.noeud((50, 0)); d.noeud((50, 30))
d.save('E4_2_enon_img1', F)

Q42 = 8.0
H42 = lambda x: 1 / math.sqrt(1 + (Q42 * (x - 1 / x)) ** 2)
x1 = math.sqrt(1 + 1 / (4 * Q42 ** 2)) - 1 / (2 * Q42)
x2 = x1 + 1 / Q42
d = Dessin()
g = d.graphe(0, 46, 70, 40)
d.axes(g, 1.62, -.04, 1.18, 'ω/ω_o', '|H|')
d.courbe(g, H42, .002, 1.55, n=900)
d.rappel(g, (0, 1), (1, 1)); d.rappel(g, (1, 1), (1, 0))
d.rappel(g, (0, H42(x1)), (x2, H42(x1)))
for x in (x1, x2):
    d.rappel(g, (x, H42(x)), (x, 0))
d.texte(g.X(1.0), g.Y(0) + 8.4, '1')
d.texte(g.X(x1) - 4.6, g.Y(0) + 4.2, 'ω_1/ω_o'); d.texte(g.X(x2) + 4.6, g.Y(0) + 4.2, 'ω_2/ω_o')
d.texte(g.X(0) - 2.0, g.Y(1) + 1.2, '1', 'end'); d.texte(g.X(0) - 2.0, g.Y(H42(x1)) + 1.2, '0,71', 'end')
d.save('E4_2_cor_img1', F)

# ------------------------------------------------------------------ E4.3
d = Dessin()
d.res((0, 0), (30, 0), 'R_1'); d.cond((30, 0), (60, 0), 'C', 'h')
d.res((0, 16), (30, 16), 'R_2'); d.bob((30, 16), (60, 16), 'L', 'h')
d.fil((0, 0), (0, 36)); d.fil((60, 0), (60, 36)); d.tension((60, 36), (0, 36), 'e(t)', 'b')
d.courant((14, 36), (4, 36), 'i(t)', 'h')
d.noeud((0, 16), 'A', 'g'); d.noeud((60, 16), 'B', 'd')
d.save('E4_3_enon_img1', F)


# ------------------------------------------------------------------ E4.4
def voltmetre(d, x, y0, y1):
    ym = (y0 + y1) / 2
    d.fil((x, y0), (x, ym - 3.6)); d.fil((x, ym + 3.6), (x, y1))
    d.brut('<circle class="s" cx="%.3f" cy="%.3f" r="3.6" fill="none"/>' % (x, ym), (x - 3.6, ym - 3.6), (x + 3.6, ym + 3.6))
    d.texte(x, ym + 1.4, '`V`')


d = Dessin()
d.tension((0, 30), (0, 0), 'e(t)', 'g')
d.res((0, 0), (24, 0), 'R', 'h'); d.bob((24, 0), (48, 0), 'L', 'h'); d.fil((48, 0), (52, 0))
d.cond((52, 0), (52, 30), 'C', 'g'); d.fil((0, 30), (52, 30))
d.brut(arrow((47, 19), (57, 11), color='#000', width=.25), (47, 19), (57, 11))
d.fil((52, 0), (66, 0)); d.fil((52, 30), (66, 30)); voltmetre(d, 66, 0, 30)
d.noeud((52, 0)); d.noeud((52, 30))
d.brut(line((2, -7), (46, -7), dashed=True), (2, -7)); d.brut(line((2, 7), (46, 7), dashed=True), (46, 7))
d.brut(line((2, -7), (2, 7), dashed=True), (2, 7)); d.brut(line((46, -7), (46, 7), dashed=True), (46, 7))
d.texte(24, -9, '`bobine`')
d.save('E4_4_enon_img1', F)

# amplitude aux bornes de C en fonction de la capacité (C en unités de C_r), Q = 8 pour la lisibilité
q_ = 8.0
um = lambda c: math.sqrt(1 + q_ * q_) / math.sqrt(1 + (q_ * (c - 1))**2)
d = Dessin()
g = d.graphe(0, 48, 44, 4.9)
d.axes(g, 2.05, -.4, 9.4, 'C', 'U_{.m}')
d.courbe(g, um, 0, 1.95, n=900)
h_ = math.sqrt(1 + q_ * q_) / math.sqrt(2)
d.rappel(g, (0, um(1)), (1, um(1))); d.rappel(g, (0, h_), (1 + 1 / q_, h_))
for x_ in (1 - 1 / q_, 1 + 1 / q_):
    d.rappel(g, (x_, 0), (x_, h_))
d.rappel(g, (1, 0), (1, um(1)))
d.repere(g, x=1, nom='C_{.r}')
d.texte(g.X(0) - 1.6, g.Y(um(1)) + 1.2, 'U_{.max}', 'end')
d.texte(g.X(0) - 1.6, g.Y(h_) + 1.2, 'U_{.max}` /√2`', 'end')
d.fleche((g.X(1 - 1 / q_), g.Y(0) + 6.0), (g.X(1 + 1 / q_), g.Y(0) + 6.0))
d.fleche((g.X(1 + 1 / q_), g.Y(0) + 6.0), (g.X(1 - 1 / q_), g.Y(0) + 6.0))
d.texte(g.X(1), g.Y(0) + 10.6, '`Δ`C')
d.save('E4_4_cor_img1', F)

# ------------------------------------------------------------------ E4.5
d = Dessin()
d.borne((0, 0), 'A'); d.borne((0, 30), 'B'); d.res((.6, 0), (30, 0), 'R'); d.res((30, 0), (58, 0), 'R')
d.bob((30, 0), (30, 30), 'L', 'd'); d.cond((58, 0), (58, 30), 'C', 'g'); d.fil((.6, 30), (70, 30)); d.fil((58, 0), (70, 0))
d.borne((70.6, 0), 'C', 'd'); d.borne((70.6, 30), 'D', 'd')
d.fleche((3, 27), (3, 3), 'e', 'd'); d.fleche((68, 27), (68, 3), 'v', 'g')
d.noeud((30, 0), 'K', 'h'); d.noeud((30, 30)); d.noeud((58, 0)); d.noeud((58, 30))
d.save('E4_5_enon_img1', F)

# ------------------------------------------------------------------ E4.6
d = Dessin()
d.tension((0, 46), (0, 0), 'u(t)', 'g'); d.fil((0, 0), (44, 0)); d.courant((8, 0), (20, 0), 'i', 'h')
d.bob((26, 0), (26, 23), 'L', 'g'); d.res((26, 23), (26, 46), 'R', 'g'); d.cond((44, 0), (44, 46), 'C', 'd')
d.fil((0, 46), (44, 46)); d.courant((26, 1), (26, 9), 'i_L', 'd'); d.courant((44, 6), (44, 16), 'i_C', 'd')
d.noeud((26, 0)); d.noeud((26, 46))
d.save('E4_6_enon_img1', F)

w, L, C, R, U = 2 * math.pi * 500, .5, .1e-6, 500.0, 127 * math.sqrt(2)
IL = U / (R + 1j * L * w)
IC = U * 1j * C * w
I = IL + IC
k = 420.0                                                     # mm par ampère
O = (0.0, 0.0)
P = lambda z: (z.real * k, -z.imag * k)
d = Dessin()
d.fil((0, 0), (46, 0), pointille=True)
d.brut(kc.arrow((46, 0), (62, 0), color='#000', width=.3), (46, 0), (62, 0)); d.texte(62, -2.0, 'u', 'end')
for z in (IL, IC, I):
    d.brut(kc.arrow(O, P(z), color=kc.VIEUX_ROSE, width=.3), O, P(z))
d.fil(P(IC), P(I), pointille=True); d.fil(P(IL), P(I), pointille=True)
for z, nom, dx, dy in ((IL, 'I_L', 1.5, 2.5), (IC, 'I_C', 1.5, 1.0), (I, 'I', 1.5, 2.0)):
    d.texte(P(z)[0] + dx, P(z)[1] + dy, nom, 'start', kc.VIEUX_ROSE)
for z, r, nom, dx in ((IL, 9.0, 'φ_L', 1.0), (I, 19.0, 'φ', 1.5)):
    a = -cmath.phase(z)
    p0, p1 = (r, 0.0), (r * math.cos(a), r * math.sin(a))
    d.brut(kc.arc(O, r, 0, -math.degrees(a), color=kc.ORANGE, width=.25, fleche=True), p0, p1)
    if nom == 'φ_L':          # contre son arc, sous l'axe, pour ne pas se lire comme l'angle de I à I_L
        m = math.radians(22)
        d.texte(12.6 * math.cos(m), 12.6 * math.sin(m) + 1.0, nom, 'middle', kc.ORANGE)
    else:
        d.texte((r + dx) * math.cos(a / 2), (r + dx) * math.sin(a / 2) + 1.4, nom, 'start', kc.ORANGE)
d.point(O, 'O', 'g')
d.save('E4_6_cor_img1', F)


# ------------------------------------------------------------------ E4.7
def cellule():
    d = Dessin()
    d.borne((0, 0), 'A_1'); d.borne((0, 30), 'B_1'); d.bob((.6, 0), (32, 0), 'L'); d.bob((32, 0), (62, 0), 'L')
    d.cond((32, 0), (32, 30), 'C', 'd'); d.res((62, 0), (62, 30), 'Z_2', 'd'); d.fil((.6, 30), (62, 30)); d.fil((64.5, 17.4), (66.7, 17.4))
    d.fleche((3, 27), (3, 3), 'u_1', 'd'); d.fleche((54, 27), (54, 3), 'u_2', 'g')
    d.noeud((32, 0), 'K', 'h'); d.noeud((32, 30), 'M', 'b'); d.point((62, 0), 'A_2', 'h'); d.point((62, 30), 'B_2', 'b')
    return d


cellule().save('E4_7_enon_img1', F)

# ------------------------------------------------------------------ E4.8
d = Dessin()
d.tension((0, 32), (0, 0), 'e(t)', 'g'); d.bob((0, 0), (32, 0), '`2`L'); d.res((32, 0), (62, 0), '`2`R')
d.cond((32, 0), (32, 32), 'C', 'g'); d.bob((62, 0), (62, 32), 'L', 'g'); d.fil((62, 0), (80, 0))
d.res((80, 0), (80, 32), 'R', 'd'); d.courant((80, 3), (80, 9), 'i', 'd'); d.fil((0, 32), (80, 32))
d.noeud((32, 0), 'K', 'h'); d.noeud((62, 0), 'M', 'h'); d.noeud((62, 32), 'N', 'b'); d.noeud((32, 32))
d.save('E4_8_enon_img1', F)

if '--planche' in sys.argv:
    planche(F, sys.argv[sys.argv.index('--planche') + 1])
else:
    print('figures écrites')
