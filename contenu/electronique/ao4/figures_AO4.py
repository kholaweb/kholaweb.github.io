"""Schémas de l'exercice AO4.1.  py contenu/electronique/ao4/figures_AO4.py"""
import os, sys
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, '..'))
from outils_ao import Dessin, planche, cycle_inverseur   # noqa: E402

F = os.path.join(ICI, 'figures')
d = Dessin()
a = d.aop(26, 16)
d.borne((0, 12), None); d.fil((0.7, 12), a['m'])
d.fil(a['s'], (57.4, 16)); d.borne((58, 16), None)
d.fil(a['p'], (22, 20), (22, 32)); d.noeud((22, 32))
d.res((22, 32), (22, 46), 'R_3', 'd'); d.res((22, 32), (52, 32), 'R_4', 'b'); d.fil((52, 32), (52, 16)); d.noeud((52, 16))
d.courant((40, 32), (30, 32), 'i', 'h') if False else d.courant((34, 32), (26, 32), 'i', 'h')
d.fil((0, 46), (58, 46)); d.masse((22, 46))
d.fleche((0, 45), (0, 13.4), 'v_e', 'd'); d.fleche((58, 45), (58, 17.4), 'v_s', 'd')
d.fleche((19, 13), (19, 19), 'ε', 'g')
d.save('AO4_1_enon_img1', F)

cycle_inverseur('v_e `(V)`', 'v_s `(V)`', '4,7', '-4,7', '14,7').save('AO4_1_cor_img1', F)
if __name__ == '__main__':
    planche(F, os.path.join(os.environ['TEMP'], 'planche_AO.png'))
