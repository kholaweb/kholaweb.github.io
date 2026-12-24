"""Schémas des exercices AO2.1 et AO2.2.  py contenu/electronique/ao2/figures_AO2.py"""
import math, os, sys
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, '..'))
from outils_ao import Dessin, planche, chrono   # noqa: E402
from schemas import isource   # noqa: E402

F = os.path.join(ICI, 'figures')


def integrateur(avec_r):
    d = Dessin()
    a = d.aop(34, 18)
    d.borne((0, 14), None); d.res((0.7, 14), (24, 14), 'R', 'b'); d.courant((0.7, 14), (7, 14), 'i_e' if not avec_r else 'i', 'h')
    d.noeud((27, 14)); d.fil((24, 14), a['m'])
    d.fil((27, 14), (27, 0)); d.cond((27, 0), (54, 0), 'C', 'h')
    d.fil((54, 0), (54, 18)); d.noeud((54, 18)); d.fil(a['s'], (59.4, 18)); d.borne((60, 18), None)
    if avec_r:
        d.noeud((27, 0)); d.fil((27, 0), (27, -13)); d.res((27, -13), (54, -13), "R'"); d.fil((54, -13), (54, 0))
        d.noeud((54, 0))
        d.courant((27, -13), (35, -13), "i'", 'h'); d.courant((27, 0), (37, 0), 'i_C', 'h')
    d.fil(a['p'], (30, 22), (30, 36))
    d.fil((0, 36), (60, 36)); d.masse((30, 36))
    d.fleche((0, 35), (0, 15.4), 'v_e', 'd'); d.fleche((60, 35), (60, 19.4), 'v_s', 'd')
    return d, a


d, a = integrateur(False)
d.save('AO2_1_enon_img1', F)

d = Dessin()
# courant de polarisation
a = d.aop(30, 4)
d.borne((0, 0), '`E`^-', 'g'); d.fil((0.7, 0), a['m']); d.noeud((12, 0))
d.borne((0, 8), '`E`^+', 'g'); d.fil((0.7, 8), a['p'])
d.courant((12, 0), (12, 7), 'i_p', 'g')
d._source(isource, (12, 11), (12, 24), None, None, .5, fleche=False); d.fil((12, 0), (12, 11)); d.masse((12, 24))
d.fil((30, 8), (30, 8))
# tension de décalage
b = d.aop(88, 4)
d.borne((52, 0), '`E`^-', 'g'); d.tension((79, 0), (59, 0), 'V_d', 'h'); d.fil((52.7, 0), (59, 0)); d.fil((79, 0), b['m'])
d.borne((52, 8), '`E`^+', 'g'); d.fil((52.7, 8), b['p'])
d.save('AO2_1_enon_img2', F)

d, a = integrateur(True)
d.save('AO2_2_enon_img1', F)

d = Dessin()
T, h = 14.0, 30.0 / 10
g = d.graphe(0, 0, 14, 3.2)
d.axes(g, 5.4, -11.6, 1.6, 't `(ms)`', 'v_s `(V)`')
d.courbe(g, lambda t: -10 * (1 - math.exp(-t)), 0, 5.1)
d.rappel(g, (0, -10), (5.1, -10)); d.rappel(g, (1, 0), (1, -10))
d.fil(g.P(0, 0), g.P(1, -10), pointille=True)
d.repere(g, x=1, nom='1', cote='h'); d.repere(g, y=-10, nom='-10')
d.save('AO2_2_cor_img1', F)
if __name__ == '__main__':
    planche(F, os.path.join(os.environ['TEMP'], 'planche_AO.png'))
