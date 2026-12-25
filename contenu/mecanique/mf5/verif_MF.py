"""Contrôles des corrigés MF5 et MF7."""
import math, random, cmath
from math import sin, cos, sqrt, pi, radians
ok = ko = 0
def v(nom, a, b, tol=1e-6):
    global ok, ko
    if abs(a - b) <= tol * max(1, abs(a), abs(b)): ok += 1
    else: ko += 1; print('ECHEC', nom, a, b)
rnd = random.Random(5)
h = 1e-4
for _ in range(20):
    rho, eta, w, v0 = (rnd.uniform(.5, 2) for _ in range(4))
    d = sqrt(2*eta/(rho*w))
    vx = lambda z, t: v0*math.exp(-z/d)*cos(w*t - z/d)
    z, t = rnd.uniform(.1, 1), rnd.uniform(0, 3)
    v('5.1 edp', rho*(vx(z,t+h)-vx(z,t-h))/(2*h), eta*(vx(z+h,t)-2*vx(z,t)+vx(z-h,t))/h**2, 1e-5)
    # MF5.2 : moment et énergie par intégration numérique
    a, H, O0 = (rnd.uniform(.5, 2) for _ in range(3))
    vt = lambda r, t: a*O0*math.exp(-(r-a)/d)*cos(w*t-(r-a)/d)
    sig = eta*(vt(a+h,t)-vt(a-h,t))/(2*h)
    M = -2*pi*eta*a**3*H*O0/d*(cos(w*t)-sin(w*t))
    v('5.2 M', 2*pi*a*H*sig*a, M, 1e-6)
    v('5.2 M bis', M, -2*sqrt(2)*pi*eta*a**3*H*O0/d*cos(w*t+pi/4))
    N, T = 2000, 2*pi/w
    W = sum(2*pi*eta*a**3*H*O0/d*(cos(w*tk)-sin(w*tk))*O0*cos(w*tk) for tk in ((k+.5)*T/N for k in range(N)))*T/N
    v('5.2 W', W, pi**2*a**3*H*O0**2*sqrt(2*eta*rho/w))
    # dissipation volumique dans le fluide
    Wf = 0
    for k in range(200):
        tk = (k+.5)*T/200
        Wf += sum(eta*((vt(a+x+h,tk)-vt(a+x-h,tk))/(2*h))**2 for x in ((j+.5)*d*12/400 for j in range(400)))*d*12/400*2*pi*a*H*T/200
    v('5.2 W fluide', Wf, W, 2e-3)
    # MF7.1
    S, s, v0_, P0 = 3.0, rnd.uniform(.3, 2), rnd.uniform(1, 5), 1e5
    vs = v0_*S/s; P = P0 + .5*1000*(vs**2 - v0_**2); Dm = 1000*S*v0_
    R = Dm*(vs-v0_) - P*S + P0*s
    v('7.1 F', -R - P0*(S-s), .5*1000*S*v0_**2*(S/s-1)**2)
    # MF7.2
    a2, hh, g = rnd.uniform(0, 1), rnd.uniform(.5, 2), 9.81
    vs = sqrt(2*g*hh); V = a2*vs; P = P0 + 1000*g*hh - .5*1000*V**2
    v('7.2 P', P - P0, 1000*g*hh*(1-a2**2))
    R = 1000*a2*S*vs*(vs-V) - P*S + P0*a2*S
    v('7.2 F', -R - P0*(S - a2*S), 1000*g*S*hh*(1-a2)**2)
    # MF7.3 : intégration de la quantité de mouvement dans le référentiel terrestre
    Mc, r, th, sec, V = rnd.uniform(2, 5), rnd.uniform(.3, 1), rnd.uniform(.3, 2.5), .001, 10.0
    me = 1000*sec*r*th; u = V - rnd.uniform(0, 8); vc = V - u
    acc = lambda u: 1000*sec*u*u*(1-cos(th))/(Mc + 1000*sec*r*(th - sin(th)))
    Pg = lambda vc: (Mc+me)*vc + 1000*sec*(V-vc)*r*sin(th)
    ac = acc(u)
    flux = 1000*sec*u*((vc + u*cos(th)) - V)
    v('7.3', (Pg(vc+ac*h)-Pg(vc-ac*h))/(2*h) + flux, 0, 1e-6)
    # MF7.4
    al = rnd.uniform(.5, pi); cst = 1000*.002*30**3*(1-cos(al))
    Ps = [1000*.002*x*30*(30-x*30)**2*(1-cos(al)) for x in (i/3000 for i in range(3001))]
    v('7.4 Pmax', max(Ps), 4/27*cst); v('7.4 eta', max(Ps)/(.5*1000*.002*30**3), 8/27*(1-cos(al)))
    Pr = [1000*.002*30*x*30*(30-x*30)*(1-cos(al)) for x in (i/3000 for i in range(3001))]
    v('7.4 roue', max(Pr)/27000, (1-cos(al))/2)
v('7.4 num 120', 4/27*54000*1.5, 12000); v('7.4 num 180', 4/27*54000*2, 16000)
v('7.4 roue 120', .75*27000, 20250)
# MF7.5 : moments par rapport à l'axe
for _ in range(20):
    m, c, a, b, S, rho = 2.0, .6, rnd.uniform(.7, 1), .3, 1e-3, 1000
    Dm = rnd.uniform(.2, 1.5); g = 9.81
    al = math.asin(a*Dm**2/(rho*S*m*g*c))
    es, eb = (-sin(al), -cos(al)), (cos(al), -sin(al))
    cr = lambda p, q: p[0]*q[1]-p[1]*q[0]
    sortie = (a*es[0]+b*eb[0], a*es[1]+b*eb[1]); vit = Dm/(rho*S)
    flux = Dm*cr(sortie, (vit*eb[0], vit*eb[1]))
    poids = cr((c*es[0], c*es[1]), (0, -m*g))
    v('7.5', poids, flux)
# MF5.1 valeur numérique
v('5.1 delta', sqrt(2*1e-6/(2*pi*100)), 56.4e-6, 1e-2)
print('%d controles reussis, %d echecs' % (ok, ko))
