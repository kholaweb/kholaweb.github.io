"""Contrôle des résultats de M9.26 et M9.30 (intégrations numériques)."""
import math

OK = KO = 0


def v(nom, calc, attendu, tol=1e-2, absolu=False):
    global OK, KO
    ecart = abs(calc - attendu) if absolu or attendu == 0 else abs(calc / attendu - 1)
    if ecart <= tol:
        OK += 1
    else:
        KO += 1
        print('ÉCHEC', nom, calc, attendu)


g = 9.81


# ── M9.26
def sphere(al, f, duree=1.0, h=1e-5, m=1.0, R=.1):
    J = .4 * m * R * R
    x = vx = w = Q = 0.0
    t = 0.0
    N = m * g * math.cos(al)
    while t < duree - h / 2:
        Troul = m * g * math.sin(al) * J / (J + m * R * R)
        glisse = vx - R * w
        if glisse > 1e-9 or Troul > f * N:
            T = f * N
        else:
            T = Troul
        ax = g * math.sin(al) - T / m
        dw = R * T / J
        Q += T * max(vx - R * w, 0) * h
        x += vx * h + ax * h * h / 2
        vx += ax * h; w += dw * h; t += h
    return x, vx, w, Q, m, R, J


al = math.radians(30)
x, vx, w, Q, m, R, J = sphere(al, .30)
v('26 x roule', x, .5 * 5 / 7 * g * math.sin(al), 1e-3)
v('26 ω roule', w, 5 * g * math.sin(al) / (7 * R), 1e-3); v('26 sans glissement', vx, R * w, 1e-6)
f = .10
x, vx, w, Q, m, R, J = sphere(al, f)
s, c = math.sin(al), math.cos(al)
v('26 x glisse', x, .5 * g * (s - f * c), 1e-3); v('26 ω glisse', w, 5 * f * g * c / (2 * R), 1e-3)
v('26 vg', vx - R * w, g * (s - 3.5 * f * c), 1e-3)
Qf = .5 * f * m * g * g * c * (s - 3.5 * f * c)
v('26 Q', Q, Qf, 2e-3); v('26 bilan', m * g * x * s - (.5 * m * vx * vx + .5 * J * w * w), Qf, 2e-3)
v('26 fmin', 2 * math.tan(al) / 7, .165, 2e-3); v('26 acc glisse', g * (s - f * c), 4.1, 2e-2)
v('26 acc roule', 5 / 7 * g * s, 3.5); v('26 acc libre', g * s, 4.9)

# ── M9.30
a, mu, Om, ro = 4.0, .40, 3.0, 3.7
Omin = math.sqrt(g / (mu * a))
v('30 Ωmin', Omin, 2.5); v('30 tr/min', Omin * 60 / (2 * math.pi), 24, 2e-2)
v('30 N', Om ** 2 * a / g, 3.7); v('30 β', math.degrees(math.atan(g / (Om ** 2 * a))), 15, 2e-2)
v('30 az', g - mu * 2.0 ** 2 * a, 3.4)
t1 = math.sqrt(a * a - ro * ro) / (Om * ro)
v('30 t1', t1, .14, 3e-2); v('30 chute', g * t1 ** 2 / 2, .09, 3e-2)
retard = a * (Om * t1 - math.acos(ro / a))
v('30 retard', retard, .08, 6e-2)
# la balle vue dans le référentiel tournant : équations avec entraînement et Coriolis
x, y, u, w, z, uz, t, h = ro, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 1e-6
while math.hypot(x, y) < a:
    ax = Om ** 2 * x + 2 * Om * w
    ay = Om ** 2 * y - 2 * Om * u
    x += u * h + ax * h * h / 2; y += w * h + ay * h * h / 2; z += uz * h + g * h * h / 2
    u += ax * h; w += ay * h; uz += g * h; t += h
v('30 t1 tournant', t, t1, 1e-3); v('30 chute tournant', z, g * t1 ** 2 / 2, 1e-3)
v('30 retard tournant', -a * math.atan2(y, x), retard, 2e-3)
lim = math.sqrt(math.sqrt(g * g + (a * .20) ** 2) / (mu * a))
v('30 limite freinage', lim, 2.480, 3e-4, True); v('30 Ωmin fin', Omin, 2.476, 5e-4, True)
v('30 surplus', math.sqrt(g * g + .8 ** 2) / g - 1, .0033, 5e-4, True)
print(OK, 'contrôles réussis,', KO, 'échec(s)')
