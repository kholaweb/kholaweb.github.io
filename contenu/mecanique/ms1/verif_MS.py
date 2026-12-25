"""Contrôles des corrigés MS1 à MS3."""
import math, random
from math import sin, cos, tan, sqrt, pi, radians
ok = ko = 0
def v(nom, a, b, tol=1e-6):
    global ok, ko
    if abs(a - b) <= tol * max(1, abs(a), abs(b)): ok += 1
    else: ko += 1; print('ECHEC', nom, a, b)
def d(f, x, h=1e-6): return (f(x + h) - f(x - h)) / (2 * h)
rnd = random.Random(3)
for _ in range(20):
    # MS1.1 : vitesses au point de contact
    a, b, th, thp, rhp = (rnd.uniform(.5, 2) for _ in range(5))
    psp = (a * thp + b * rhp) / (a + b)
    e = (-sin(th), cos(th))
    v('1.1', (a + b) * psp * e[0], a * thp * e[0] + b * rhp * e[0])
    # MS1.2 : roulement, avec produits vectoriels
    l, r, ps, th = (rnd.uniform(.5, 2) for _ in range(4))
    cr = lambda x, y: (x[1]*y[2]-x[2]*y[1], x[2]*y[0]-x[0]*y[2], x[0]*y[1]-x[1]*y[0])
    ux, uz = (1, 0, 0), (0, 0, 1)
    for s in (1, -1):
        phi = s * l * (th - ps) / r
        om = (phi * ux[0], 0, th)
        C = (s * l, 0, -r); I = (s * l, 0, 0)
        vC = cr((0, 0, th), C)
        vI = tuple(x + y for x, y in zip(vC, cr(om, (0, 0, r))))
        vP = cr((0, 0, ps), I)
        v('1.2', vI[1], vP[1])
        # plateau bloqué : omega porté par O'I
        om0 = (s * l * th / r, 0, th)
        v('1.2 axe', sum(x * x for x in cr(om0, (s * l, 0, r))), 0)
    # MS1.3
    a, m, t, tp = (rnd.uniform(.3, 1.4) for _ in range(4))
    N = 4000; sig = ec = 0
    for k in range(N):
        s = (k + .5) / N
        for x, y, vx, vy in ((s*a*cos(t), s*a*sin(t), -s*a*sin(t)*tp, s*a*cos(t)*tp),
                             (a*cos(t)*(1+s), a*sin(t)*(1-s), -a*sin(t)*(1+s)*tp, a*cos(t)*(1-s)*tp)):
            sig += m / N * (x * vy - y * vx); ec += .5 * m / N * (vx*vx + vy*vy)
    v('1.3 sigma', sig, m*a*a*tp, 1e-4); v('1.3 Ec', ec, m*a*a*tp*tp*(1/3 + sin(t)**2), 1e-4)
    # MS1.4
    l, R, al = 2.0, rnd.uniform(.2, .5), rnd.uniform(.35, .8)
    zC = lambda x: 2*l*cos(x) - R/sin(x)
    vJD = (0, d(zC, al))
    v('1.4 vC', vJD[1], -2*l*sin(al) + R*cos(al)/sin(al)**2)
    s = R / tan(al)
    vJt = (d(lambda x: s*sin(x), al), d(lambda x: (2*l - s)*cos(x), al))
    g = (vJD[0]-vJt[0], vJD[1]-vJt[1])
    k = R / tan(al)**2
    v('1.4 gx', g[0], -k*sin(al)); v('1.4 gz', g[1], k*cos(al))
    J = (R*cos(al), zC(al) + R*sin(al))
    # J est bien sur PB et CJ perpendiculaire à PB
    P, B = (0, 2*l*cos(al)), (l*sin(al), l*cos(al))
    v('1.4 J sur PB', (J[0]-P[0])*(B[1]-P[1]) - (J[1]-P[1])*(B[0]-P[0]), 0)
    # MS2.1 : énergie
    m, k_, g_ = (rnd.uniform(.5, 2) for _ in range(3))
    D = m*g_/(2*k_); w = sqrt(8*k_/(3*m)); X = .2*D
    E = lambda t: .75*m*(X*w*sin(w*t))**2 - m*g_*X*cos(w*t) + .5*k_*(D + 2*X*cos(w*t))**2
    v('2.1 E', E(.3), E(1.7))
    x = rnd.uniform(-1, 1)*D/2; acc = -w*w*x
    T1 = k_*(D + 2*x); T2 = m*g_ - T1 - m*acc
    v('2.1 T2', T2, m*g_/2 + 2*k_*x/3); v('2.1 TMC', (T2 - T1), m*acc/2)
# MS2.2
tg = math.degrees(math.atan(14/3) - math.asin(8/sqrt(205)))
v('2.2 racine', sin(radians(tg)), 2/3*(7*cos(radians(tg)) - 4)); v('2.2 tg', tg, 43.93, 1e-3)
v('2.2 rupture', math.degrees(math.acos(4/7)), 55.15, 1e-3)
# MS2.3
g_, r, v0, al, mu = 9.81, .1, 2.0, radians(20), .3
dt = 1e-5; x = xp = th = thp = 0.0; t = 0.0
t1 = v0/(g_*(3*mu*cos(al) - sin(al)))
while t < t1*.999:
    T = mu*g_*cos(al); xp += (T - g_*sin(al))*dt; thp += -2*T/r*dt; t += dt
v('2.3 glissement', xp - r*thp - v0, -v0*.001, 3e-2)
T = g_*sin(al)/3
v('2.3 roulement', (T - g_*sin(al)), r*(-2*T/r)); v('2.3 acc', T - g_*sin(al), -2/3*g_*sin(al))
# MS3.1 : barres discrétisées
m, l, t, tp, N = 1.3, .9, .6, -.8, 4000
ec = 0
for k in range(N):
    s = (k + .5)/N                 # de C (au sol) vers A
    vx = d(lambda x: l*cos(x)*(1 - s), t)*tp; vy = d(lambda x: l*sin(x)*s, t)*tp
    ec += 2 * .5*m/N*(vx*vx + vy*vy)
v('3.1 Ec', ec, m*l*l*tp*tp/3, 1e-5)
h = .7; g_ = 9.81
v('3.1 v', l*sqrt(3*g_*(h/l)/l), sqrt(3*g_*h))
# MS3.2 : énergie conservée par intégration
M, m, R, g_ = 2.0, .5, .3, 9.81
acc = lambda th, w: -(m*R*sin(th)*w*w + m*g_*sin(th))/(2*R*(M + m*(1 - cos(th))))
E = lambda th, w: R*R*w*w*(M + m*(1 - cos(th))) - m*g_*R*cos(th)
th, w, dt = 1.0, 0.0, 1e-4; E0 = E(th, w)
for _ in range(20000):
    k1w = acc(th, w); thm, wm = th + w*dt/2, w + k1w*dt/2; th, w = th + wm*dt, w + acc(thm, wm)*dt
v('3.2 E', E(th, w), E0, 1e-6)
# MS3.3 : période des petites oscillations
m, J, R, r = 1.0, .02, .5, .05
T = 2*pi*sqrt((R - r)*(1 + J/(m*r*r))/g_)
th, w, t, dt = .01, 0.0, 0.0, 1e-5
while th > 0:
    w += -g_/((R - r)*(1 + J/(m*r*r)))*sin(th)*dt; th += w*dt; t += dt
v('3.3 T', 4*t, T, 1e-4)
print('%d controles reussis, %d echecs' % (ok, ko))
