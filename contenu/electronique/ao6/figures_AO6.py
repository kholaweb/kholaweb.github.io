"""Schémas et courbes des exercices AO6.1 et AO6.2.  py contenu/electronique/ao6/figures_AO6.py"""
import math, os, sys
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, '..'))
from outils_ao import Dessin, planche, chrono, trait   # noqa: E402
from kholor_svg import circle   # noqa: E402

F = os.path.join(ICI, 'figures')


def gbf(d, haut, bas):
    """Générateur basse fréquence entre les points haut et bas (verticaux)."""
    x, y = haut[0], (haut[1] + bas[1]) / 2
    d.fil(haut, (x, y - 4.6)); d.fil((x, y + 4.6), bas)
    d.brut(circle((x, y), 4.6), (x - 4.6, y - 4.6), (x + 4.6, y + 4.6))
    d.texte(x, y + 1.1, '`GBF`')


# ------------------------------------------------------------------ AO6.1 : montage 1
d = Dessin()
a = d.aop(20, 18)
d.noeud((12, 22), '`E`', 'h'); d.fil((12, 22), a['p'])
d.diode((34, 18), (48, 18), 'D', 'h'); d.noeud((50, 18), '`S`', 'hd'); d.fil((48, 18), (50, 18))
d.courant((34, 18), (38, 18), 'i', 'h')
d.res((50, 18), (50, 40), 'R_u', 'g'); d.masse((50, 40))
d.fil((50, 18), (50, 2), (14, 2), (14, 14), a['m'])
gbf(d, (4, 22), (4, 40)); d.fil((4, 22), (12, 22)); d.masse((4, 40))
d.fleche((12, 40), (12, 24), 'v_e', 'd'); d.masse((12, 40))
d.fleche((37, 40), (37, 20), 'v_{.s0}', 'g'); d.masse((37, 40))
d.fleche((58, 40), (58, 20), 'v_s', 'd'); d.masse((58, 40))
d.save('AO6_1_enon_img1', F)

# montage 2
d = Dessin()
a = d.aop(40, 12, plus_en_haut=True)
d.borne((0, 8), None); d.res((0.7, 8), (18, 8), 'R'); d.noeud((22, 8)); d.fil((18, 8), a['p'])
d.res((22, 8), (22, 20), 'R', 'd'); d.masse((22, 20))
d.borne((0, 28), None); d.res((0.7, 28), (18, 28), '2R'); d.noeud((22, 28)); d.fil((18, 28), (32, 28))
d.res((22, 28), (22, 42), 'R', 'd'); d.masse((22, 42))
d.fil(a['m'], (32, 16), (32, 28)); d.noeud((32, 28)); d.res((32, 28), (60, 28), '2R', 'b'); d.fil((60, 28), (60, 12))
d.noeud((60, 12)); d.fil(a['s'], (67.4, 12)); d.borne((68, 12), None)
d.fleche((0, 21), (0, 9.4), 'v_r', 'd'); d.masse((0, 21))
d.fleche((0, 42), (0, 29.4), 'v_e', 'd'); d.masse((0, 42))
d.fleche((68, 28), (68, 13.4), 'v_s', 'd'); d.masse((68, 28))
d.save('AO6_1_enon_img2', F)

# montage 3
d = Dessin()
a1 = d.aop(20, 32)
gbf(d, (2, 36), (2, 62)); d.masse((2, 62)); d.fil((2, 36), a1['p']); d.noeud((10, 36), '`E`', 'h')
d.fil(a1['s'], (42, 32)); d.noeud((42, 32), '`S`_0', 'd')
d.diode((42, 32), (42, 14), 'D', 'd'); d.diode((42, 50), (42, 32), "D'", 'd'); d.masse((42, 50))
d.noeud((42, 12)); d.fil((42, 14), (42, 12)); d.fil((42, 12), (15, 12), (15, 28), a1['m'])
a2 = d.aop(78, 16, plus_en_haut=True)
d.res((42, 12), (64, 12), 'R'); d.noeud((66, 12)); d.fil((64, 12), a2['p'])
d.res((66, 12), (66, 28), 'R', 'd'); d.masse((66, 28))
d.noeud((10, 36)); d.fil((10, 36), (10, 62)); d.res((10, 62), (62, 62), '2R', 'b'); d.noeud((66, 62))
d.fil((62, 62), (66, 62)); d.res((66, 62), (66, 76), 'R', 'd'); d.masse((66, 76))
d.fil((66, 62), (74, 62), (74, 20), a2['m']); d.noeud((74, 40)); d.res((74, 40), (96, 40), '2R', 'b')
d.fil((96, 40), (96, 16)); d.noeud((96, 16)); d.fil(a2['s'], (106, 16)); d.noeud((106, 16), '`S`', 'h')
d.res((106, 16), (106, 34), 'R_u', 'g'); d.masse((106, 34))
d.fil((106, 16), (114, 16)); d.fleche((114, 34), (114, 17.4), 'v_s', 'd'); d.masse((114, 34))
d.fleche((34, 46), (34, 34), 'v_{.s0}', 'g'); d.masse((34, 46))
d.fleche((32, 26), (32, 13.4), 'v_r', 'g') if False else d.fleche((52, 27), (52, 14), 'v_r', 'd'); d.masse((52, 27))
d.save('AO6_1_enon_img3', F)

# caractéristique de la diode idéale et de l'ensemble
d = Dessin()
d.fil((-22, 0), (20, 0)); d.fil((0, 4), (0, -22))
d.brut('', (-24, -24), (24, 8))
trait(d, (-20, 0), (0, 0), (0, -20))
d.texte(21, 4.0, 'u', 'end'); d.texte(1.8, -20, 'i', 'start')
d.save('AO6_1_cor_img1', F)

d = Dessin()
d.fil((-24, 0), (26, 0)); d.fil((0, 4), (0, -24))
trait(d, (-20, -20), (0, 0), (20, -20))
d.texte(27, 4.0, 'v_e', 'end'); d.texte(1.8, -22, 'v_s', 'start')
d.texte(14, -8, 'v_s = v_e', 'start'); d.texte(-14, -8, 'v_s = -v_e', 'end')
d.save('AO6_1_cor_img2', F)

# diode réelle : caractéristique et circuit équivalent
d = Dessin()
d.fil((-22, 0), (22, 0)); d.fil((0, 4), (0, -24))
d.brut('', (-24, -26), (26, 8))
pts = [(-20, .4), (0, 0)] + [(x / 4, -2.2 * math.exp((x / 4 - 11) / 1.5)) for x in range(1, 61)]
trait(d, *[p for p in pts if p[1] > -22])
d.fil((11, 0), (15.6, -22), pointille=True)
d.texte(23, 4.0, 'u', 'end'); d.texte(1.8, -22, 'i', 'start'); d.texte(11, 4.2, 'U_{.s}')
d.borne((32, -10), '`A`', 'h'); d.fil((32.7, -10), (36, -10)); d.diode((36, -10), (50, -10), 'D', 'h')
d.pile((62, -10), (50, -10)); d.texte(56, -15, 'U_{.s}')
d.res((62, -10), (78, -10), 'r', 'h'); d.fil((78, -10), (81.4, -10)); d.borne((82, -10), '`K`', 'h')
d.save('AO6_1_cor_img0', F)

# ------------------------------------------------------------------ AO6.2
d = Dessin()
a = d.aop(34, 24)
gbf(d, (0, 20), (0, 48)); d.masse((0, 48)); d.noeud((0, 20), '`E`', 'h')
d.res((0, 20), (24, 20), 'R_1'); d.noeud((26, 20)); d.fil((24, 20), a['m'])
d.fil(a['p'], (30, 28), (30, 32)); d.masse((30, 32))
d.fil(a['s'], (62, 24)); d.noeud((62, 24), '`S`_0', 'd')
d.diode((62, 8), (62, 24), 'D', 'd'); d.diode((62, 24), (62, 40), "D'", 'd')
d.courant((62, 8), (62, 12), 'i', 'g'); d.courant((62, 25), (62, 29), "i'", 'g')
d.fil((26, 20), (26, 8)); d.res((26, 8), (62, 8), 'R_2'); d.fil((26, 20), (26, 40)); d.res((26, 40), (62, 40), 'R_2')
d.noeud((62, 8)); d.noeud((62, 40)); d.fil((62, 8), (76, 8)); d.fil((62, 40), (76, 40))
d.noeud((76, 8), '`S`', 'h'); d.noeud((76, 40), "`S`'", 'h')
d.res((76, 8), (76, 24), 'R_u', 'g'); d.masse((76, 24)); d.res((76, 40), (76, 56), 'R_u', 'g'); d.masse((76, 56))
d.fil((76, 8), (86, 8)); d.fleche((86, 24), (86, 9.4), 'v_s', 'd'); d.masse((86, 24))
d.fil((76, 40), (86, 40)); d.fleche((86, 56), (86, 41.4), "v_s'", 'd'); d.masse((86, 56))
d.save('AO6_2_enon_img1', F)

d = Dessin()
N = 240
sinus = [(2 * k / N, math.sin(2 * math.pi * k / N)) for k in range(N + 1)]
chrono(d, 0, 7, 34, 2, sinus, 'v_e')
chrono(d, 35, 14, 34, 2, [(t, -max(y, 0)) for t, y in sinus], 'v_s')
chrono(d, 80, 14, 34, 2, [(t, -min(y, 0)) for t, y in sinus], "v_s'")
d.save('AO6_2_cor_img1', F)
if __name__ == '__main__':
    planche(F, os.path.join(os.environ['TEMP'], 'planche_AO.png'))
