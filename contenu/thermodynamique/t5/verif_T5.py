"""Contrôle des résultats des exercices T5.1 à T5.18."""
from math import log, sqrt, exp
ok = ko = 0


def v(nom_, calcule, annonce, tol=.006):
    global ok, ko
    if abs(calcule - annonce) <= tol * max(abs(annonce), 1e-12):
        ok += 1
    else:
        ko += 1
        print('ÉCHEC', nom_, calcule, annonce)


R = 8.31
# T5.1
W = 1000 * 4180 * ((320 - 280) - 280 * log(320 / 280))
v('1 W', W, 1.1e7, .02); v('1 e', 1000 * 4180 * 40 / W, 15.3)
# T5.2 et T5.15 : rendement Diesel recalculé par les températures
g, a, b = 1.4, 18.0, 6.0
TB = a ** (g - 1); TC = TB * a / b; TD = TC * b ** (1 - g)
eta = 1 - (TD - 1) / (g * (TC - TB))
v('2', 1 - (b ** -g - a ** -g) / (g * (1 / b - 1 / a)), eta, 1e-9)
v('15', 1 - ((a / b) ** g - 1) / (g * (a ** g / b - a ** (g - 1))), eta, 1e-9)
v('2 TD', TD, (a / b) ** g, 1e-9)
# T5.3
T1, T2 = 400, 250; Tf = sqrt(T1 * T2)
v('3', T1 + T2 - 2 * Tf, (sqrt(T1) - sqrt(T2)) ** 2, 1e-9)
# T5.4
VA = R * 300 / 1e5; TB = 300 * 8 ** .4; TC = TB + .4 * 25000 / R; TD = TC * 8 ** -.4
v('4 VA', VA * 1e3, 24.9); v('4 VB', VA / 8 * 1e3, 3.12); v('4 TB', TB, 689); v('4 PB', 8 ** 1.4, 18.4)
v('4 TC', TC, 1893); v('4 PC', 8 ** 1.4 * TC / TB, 50.5); v('4 TD', TD, 824); v('4 PD', TD / 300, 2.75)
W = -(25000 + R * (300 - TD) / .4)
v('4 W', W, -14.1e3); v('4 eta', -W / 25000, .56, .01); v('4 eta2', 1 - 8 ** -.4, -W / 25000, 1e-9)
# T5.7
g, Tc, Tfr, x = 1.4, 600, 300, 4
W = -R * (Tc - Tfr) * log(x); Q = R * (g * (Tc - Tfr) / (g - 1) + Tc * log(x))
v('7', -W / Q, (Tc - Tfr) * log(x) / (Tc * log(x) + g * (Tc - Tfr) / (g - 1)), 1e-9)
# T5.8
Wr = 5e6 * ((293 - 298) + 298 * log(298 / 293))
v('8 W', Wr, 213e3); v('8 t', Wr / 250, 850, .01)
h, P, Tex = 100, 250, 298
Tl = Tex - (sqrt(P * P + 4 * h * P * Tex) - P) / (2 * h)
v('8 Tl', h * (Tex - Tl) ** 2, P * Tl, 1e-6)
# T5.9
al = .4 / 1.4; n = 1000 / 29; CP = n * R / al
T1 = 300 * 10 ** al; T3 = 1000 * 10 ** -al
v('9 T1', T1, 579); v('9 T3', T3, 518); v('9 n', n, 34.5); v('9 CP', CP, 1003)
QBC = CP * (1000 - T1); QDA = CP * (300 - T3)
v('9 QBC', QBC, 422e3); v('9 QDA', QDA, -219e3); v('9 W', -(QBC + QDA), -203e3)
v('9 eta', (QBC + QDA) / QBC, .482); v('9 eta2', 1 - 10 ** -al, (QBC + QDA) / QBC, 1e-9)
v('9 Sc', -QBC / 1000 - QDA / 300, 307); v('9 dS', CP * log(1000 / T1), 548); v('9 dS2', CP * log(300 / T3), -548)
k = (1000 / 300) ** (1.4 / .8); v('9 k', k, 8.2)
Wm = lambda k: CP * (1300 - 300 * k ** al - 1000 * k ** -al)
v('9 Wm', Wm(k), CP * (sqrt(1000) - sqrt(300)) ** 2, 1e-9); v('9 Wm2', Wm(k), 205e3)
assert Wm(k) > Wm(k * 1.05) and Wm(k) > Wm(k / 1.05)
# T5.10
P1 = R * 373 / 1e-3; T2 = 373 * .1 ** (1 / 3)
v('10 P1', P1, 3.1e6); v('10 T2', T2, 173)
QBC = R * T2 * log((T2 / 373) / 10); QCA = 4 * R * (373 - T2)
v('10 QBC', QBC, -4.4e3, .01); v('10 QCA', QCA, 6.6e3, .01); v('10 dSBC', QBC / T2, -25.5); v('10 dSCA', 4 * R * log(373 / T2), 25.5)
v('10 Sc', 4 * R * log(373 / T2) - QCA / 373, 7.7); v('10 W', -(QBC + QCA), -2.2e3, .02)
v('10 eta', (QBC + QCA) / QCA, .335); v('10 C', 1 - T2 / 373, .536)
# T5.11
v('11 Sc', 1000 * log(350 ** 2 / 120000), 20.6); v('11 Tf', sqrt(120000), 346); v('11 W', 1000 * (700 - 2 * sqrt(120000)), 7.2e3)
# T5.12
r = 150 * log(5) / (450 * log(5) + 150 / .4)
v('12 r', r, .22); v('12 r2', 1 - 300 / 450, .333)
# T5.14
R2 = 8.314
VB = 2.4 * (323 / 954) ** 2.5; pB = (2.4 / VB) ** 1.4; TC = 954 * .24 / VB; TD = TC * .1 ** .4
v('14 VB', VB, .160); v('14 pB', pB, 44.3); v('14 TC', TC, 1430); v('14 TD', TD, 569); v('14 pD', TD / 323, 1.76)
n = 1e5 * 2.4e-3 / (R2 * 323); Cv = n * R2 / .4
v('14 n', n, 8.94e-2); v('14 Cv', Cv, 1.86); v('14 Cp', 1.4 * Cv, 2.60)
WAB = Cv * (954 - 323); QBC = 1.4 * Cv * (TC - 954); WBC = -pB * 1e5 * (.24 - VB) * 1e-3
WCD = Cv * (TD - TC); QDA = Cv * (323 - TD)
v('14 WAB', WAB, 1172, .002); v('14 WBC', WBC, -354, .002); v('14 QBC', QBC, 1239, .002)
v('14 WCD', WCD, -1599, .002); v('14 QDA', QDA, -458, .002)
W = WAB + WBC + WCD
v('14 W', W, -781, .002); v('14 bilan', -(QBC + QDA), W, 1e-9); v('14 e', -W / QBC, .63); v('14 eC', 1 - 323 / TC, .774)
# T5.16
v('16 min', (373 * 273 ** 10) ** (1 / 11), 280.9, .0005); v('16 max', (373 + 2730) / 11, 282.1, .0005)
# T5.17
CP = 5 * 8.32 * 3.5; b = 2 / 7
TD = 298 * 2 ** -b; TG = 263 * 2 ** b; QDF = CP * (263 - TD); QGC = CP * (298 - TG)
v('17 TD', TD, 244); v('17 TG', TG, 321); v('17 QDF', QDF, 2.70e3); v('17 QGC', QGC, -3.29e3)
v('17 W', -(QDF + QGC), .59e3, .01); v('17 e', -QDF / (QDF + QGC), 4.6, .01); v('17 e2', 1 / (2 ** b - 1), -QDF / (QDF + QGC), 1e-9)
v('17 emax', 263 / 35, 7.5, .01)
# T5.18
cp = 3.5 * 8.314 / .029; T4 = 293 * 2 ** b; T6 = 268 * 2 ** -b
v('18 cp', cp, 1.00e3); v('18 T4', T4, 357); v('18 T6', T6, 220)
v('18 W34', cp * (T4 - 293), 64.4e3); v('18 W56', cp * (T6 - 268), -48.3e3)
W = cp * (T4 - 293 + T6 - 268)
v('18 W', W, 16.1e3); v('18 e', cp * (T4 - 293) / W, 4.0, .01); v('18 eC', 293 / 25, 11.7)
print('%d vérifications réussies, %d en échec' % (ok, ko))
