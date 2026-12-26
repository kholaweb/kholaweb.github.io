# -*- coding: utf-8 -*-
"""Contrôle numérique du corrigé T6.11 (R12)."""
import io, os, math

ICI = os.path.dirname(os.path.abspath(__file__))
# Mêmes table et modèle que le diagramme dessiné.
_s = io.open(os.path.join(ICI, 'figures_T6b.py'), encoding='utf-8').read()
_tab = _s[_s.index('from scipy.interpolate'):_s.index('LW, LH =')]
exec(_tab)

n_ = echec = 0


def ok(nom, valeur, attendu, tol=0.01):
    global n_, echec
    n_ += 1
    if abs(valeur - attendu) > tol * max(abs(attendu), 1e-12):
        echec += 1
        print('ÉCHEC', nom, valeur, 'au lieu de', attendu)


h1, s1 = float(HV12(-10)), float(SV12(-10))
p4 = math.exp(float(lnP12(-10)))
t3 = float(Tsat(math.log(15)))
h3, s3 = float(HL12(t3)), float(SL12(t3))
t2, h2 = etat2(15, s1)
x4 = (h3 - float(HL12(-10))) / (h1 - float(HL12(-10)))
s4 = float(SL12(-10)) + x4 * (s1 - float(SL12(-10)))
ok('p4', p4, 2.2); ok('h1', h1, 183, .003); ok('s1', s1, .70, .005)
ok('t2', t2, 69); ok('h2', h2, 217, .004); ok('t3', t3, 59, .01); ok('h3', h3, 95, .005); ok('s3', s3, .33, .02)
ok('s4', s4, .37, .012); ok('x4', x4, .44, .015); ok('x4 par s', (.37 - .11) / (.70 - .11), .44)
# vaporisation à 3 bar
t0 = float(Tsat(math.log(3)))
ok('t0', t0 + 273.15, 272, .002)
ok('L par h', float(HV12(t0) - HL12(t0)), 150, .02)
ok('L par s', (t0 + 273.15) * float(SV12(t0) - SL12(t0)), 150, .02)
ok('s_l', float(SL12(t0)), .14, .02); ok('s_v', float(SV12(t0)), .70, .006)
# cycle
qc, qf, w = 95 - 217, 183 - 95, 217 - 183
ok('bilan', qc + qf + w + 1, 1, 1e-6); ok('e', qf / w, 2.6, .01)
ok('Carnot', 263 / (332 - 263), 3.8, .01)
ok('s_v(t3)', float(SV12(t3)), .68, .006)
# capacité thermique sur l'isobare de 2 bar
ok('s(-10)', vapeur(2, -10)[1], .71, .005); ok('s(30)', vapeur(2, 30)[1], .80, .008)
ok('cp', 283 * (.80 - .71) / 40, .6, .08)
# séparation de phases
p3p = math.sqrt(15 * 2.2)
t3p = float(Tsat(math.log(p3p)))
ok('p3’', p3p, 5.7, .01); ok('t3’', t3p, 20, .03)
ok('h_L’', float(HL12(t3p)), 55, .01); ok('h_v’', float(HV12(t3p)), 196, .003)
x3 = (95 - 55) / (196 - 55)
ok('x3’', x3, .28, .02); ok('q’f', 183 - 55, 128, .001)
ok('e’', (1 - .28) * 128 / (.85 * 34), 3.2, .01)
ok('gain', ((1 - x3) * 128 / (.85 * 34)) / (88 / 34) - 1, .22, .06)

# T6.17 : calcul avec les données de l'énoncé, puis lectures (tables de l'ammoniac)
TA, TC, pA, pB, cp, g, LA, LC = 263, 293, 2.8, 8.6, 2.12, 1.29, 1300, 1180
TB = TA * (pB / pA) ** ((g - 1) / g)
x = 1 - (LC + cp * (TA - TC)) / LA
qBC, qDA = cp * (TC - TB) - LC, (1 - x) * LA
ok('TB', TB, 338, .002); ok('x', x, .14, .02); ok('qBC', qBC, -1280, .005); ok('qDA', qDA, 1120, .005)
w = -(qBC + qDA)
ok('w', w, 160, .01); ok('e', qDA / w, 7.0, .01)
hA, hB, hC, hE = 1450.7, 1601, 293.8, 1480
ok('x lu', (hC - 154) / (hA - 154), .11, .03); ok('hA-hE', hA - hE, -30, .03)
ok('qBC lu', 295 - 1600, -1310, .005); ok('qDA lu', 1450 - 295, 1160, .005); ok('e lu', 1155 / 150, 7.7, .001)
ok('tables', (hB - hA), 150, .01); ok('Carnot', TA / (TC - TA), 8.8, .005)

print('%d contrôles, %d échec(s)' % (n_, echec))
