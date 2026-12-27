"""Contrôles des corrigés EM8.1 et EM10.1 à EM10.9."""
import math, random
from math import sin, cos, tan, sqrt, pi, log, exp, atan
ok = ko = 0
def v(nom, a, b, tol=1e-6):
    global ok, ko
    if abs(a - b) <= tol * max(1, abs(a), abs(b)): ok += 1
    else: ko += 1; print('ECHEC', nom, a, b)
def der(f, x, h=1e-5): return (f(x + h) - f(x - h)) / (2 * h)
def integ(f, a, b, n=2000):
    h = (b - a) / n
    return sum(f(a + (k + .5) * h) for k in range(n)) * h
mu = 4e-7 * pi
rnd = random.Random(8)

# EM8.1 : Biot et Savart numérique
for u in (.01, .03):
    a, I = u, 1.0
    Bz = mu * I / (4 * pi) * integ(lambda p: (a*a - a*cos(p)) / (1 - 2*a*cos(p) + a*a) ** 1.5, 0, 2*pi)
    v('8.1 dl^PM', Bz / (-mu / 4 / pi * I * pi * a * a), 1, 3 * u * u)
    f = integ(lambda p: (u*u - u*cos(p)) / (1 - 2*u*cos(p) + u*u) ** 1.5, 0, 2*pi)
    v('8.1 DL', f / (-pi * u * u), 1, 3 * u * u)

for _ in range(6):
    I, D, R, x = (rnd.uniform(.5, 2) for _ in range(4))
    # EM10.1
    flux = lambda x: integ(lambda s: mu*I/(2*pi*s)*D, x, x + D)
    v('10.1 e', -der(flux, x) / (mu*I*D*D/(2*pi*x*(x+D))), 1, 1e-5)
    i = .7; tau = mu*I*D/(2*pi*R*i)
    X = lambda t: D*exp(t/tau)/(2 - exp(t/tau)); t = rnd.uniform(0, .6)*tau
    v('10.1 x0', X(0), D)
    v('10.1 i', mu*I*D*D/(2*pi*R)*(X(t+tau*1e-6)-X(t-tau*1e-6))/(2e-6*tau)/(X(t)*(X(t)+D))/i, 1, 1e-4)
    # EM10.2
    a, d, M, vit, N = rnd.uniform(.5, 2), rnd.uniform(.3, 2), 1.0, .8, 10
    r = lambda d: sqrt(a*a + d*d)
    def Brho(d): 
        th = atan(a/d); rr = r(d)
        return mu*M/(4*pi*rr**3)*(2*cos(th)*sin(th) + sin(th)*cos(th))
    def flux2(d):   # flux du dipôle par intégration du champ axial sur le disque
        return N*integ(lambda p: mu*M/(4*pi)*(3*d*d/(d*d+p*p)-1)/(d*d+p*p)**1.5*2*pi*p, 0, a)
    v('10.2 flux', flux2(d), N*mu*M*a*a/(2*r(d)**3), 1e-5)
    th = atan(a/d)
    ii = -(-der(flux2, d)*vit)/R*(-1) if False else (-(der(flux2, d)*(-vit))/R)
    v('10.2 i', ii, -3*N*mu*M*vit*sin(th)**4*cos(th)/(2*R*a*a), 1e-4)
    Fz = -ii*Brho(d)*N*2*pi*a
    v('10.2 F', Fz, 9*N*N*mu*mu*M*M*vit/(4*R*a**4)*sin(th)**8*cos(th)**2, 1e-4)
    v('10.2 puissance', Fz*vit, R*ii*ii, 1e-4)
    Fd = lambda d: (d*d*a**8/(a*a+d*d)**5) if d > 0 else 0
    v('10.2 d0', der(Fd, a/2, a*1e-5)*a/Fd(a/2), 0, 1e-4)
    # EM10.3
    z = rnd.uniform(.2, 2)
    Phi = lambda z: mu*M*a*a/(2*(a*a+z*z)**1.5)
    f = 3*mu*M*a*a*z/(2*(a*a+z*z)**2.5)
    v('10.3 e', -der(Phi, z)/f, 1, 1e-5)
    Bz = lambda z: mu*1.3*a*a/(2*(a*a+z*z)**1.5)
    al = atan(a/z)
    v('10.3 F', M*der(Bz, z)/(-f*1.3), 1, 1e-5)
    v('10.3 F alpha', f*1.3, 3*mu*M*1.3/(2*a*a)*sin(al)**4*cos(al))
    # EM10.4 : intégration des équations couplées, S1 déplacée de h
    k = rnd.uniform(.5, 2); h_, z0 = .5, 3.0
    lam = lambda z: k*(3.0/z)**8
    X, V, t, dt, T = z0, 0.0, 0.0, 2e-3, 1.0
    x1 = lambda t: h_*(1 - cos(pi*t/T))/2 if t < T else h_
    while t < 60:
        zz = X - x1(t); zdot = V - ((x1(t+1e-6)-x1(t-1e-6))/2e-6)
        V += -lam(zz)*zdot*dt; X += V*dt; t += dt
    v('10.4 déplacement', X - z0, h_, 5e-3)
    # EM10.5
    L, tau_p, Phi0 = rnd.uniform(.5, 2), rnd.uniform(.3, 3), 1.0
    tau = L/R
    it = lambda t: 2*Phi0/(R*(tau_p - tau))*(exp(-t/tau_p) - exp(-t/tau))
    t = rnd.uniform(.2, 2)
    v('10.5 edo', L*der(it, t) + R*it(t), 2*Phi0/tau_p*exp(-t/tau_p), 1e-5)
    v('10.5 charge', integ(it, 0, 60*max(tau, tau_p), 200000), 2*Phi0/R, 1e-4)
    v('10.5 K', integ(lambda th: mu*cos(th)/(2*pi*r(d)**3)*2*pi*r(d)**2*sin(th), 0, atan(a/d)), mu*a*a/(2*r(d)**3), 1e-5)
# EM10.6
a, L, B, g, m = .03, 2e-7, .1, 9.81, 3e-3
Zeq = m*g*L/(a*a*B*B); v('10.6 Zeq', Zeq, 6.54e-4, 1e-3); v('10.6 i', m*g/(a*B), 9.81)
w0 = a*B/sqrt(m*L); v('10.6 w0', w0, sqrt(g/Zeq)); v('10.6 w0 num', w0, 122.5, 1e-3)
# EM10.7
B0, d_, a, R, m = 1.0, 2.0, .3, .5, .02
tau = m*R*d_**2/(a**4*B0**2)
v('10.7', m*(1/tau), a**4*B0**2/(R*d_**2))
# EM10.8
m, R, a, B, k = .05, .02, .2, .5, 3.0
tau = 2*m*R/(a*a*B*B); w = sqrt(k/m - 1/tau**2)
Z = lambda t: exp(-t/tau)*cos(w*t)
h = 1e-4
v('10.8 edo', (Z(.4+h)-2*Z(.4)+Z(.4-h))/h**2 + a*a*B*B/(m*R)*der(Z, .4) + k/m*Z(.4), 0, 1e-5)
v('10.8 T', 2*pi/w, 2*pi/sqrt(k/m - (a*a*B*B/(2*m*R))**2))
# EM10.9
N, S, l0, k = 500, 2e-4, 1.0, 25.0
l = l0 - 1e-3; i = l*sqrt(2*k*1e-3/(mu*N*N*S))
v('10.9 F nulle', k*(l-l0) + mu*N*N*S/(2*l*l)*i*i, 0); v('10.9 i', i, 28.2, 2e-3)
# EM10.7 : champ à symétrie de révolution
B0, d_, a_, R_, m_, v0_ = .5, .05, .02, 2e-3, 5e-3, .05
Br = lambda r, z: B0 * r * z / d_ ** 2
Bz = lambda r, z: B0 * (r * r / 2 - z * z) / d_ ** 2
r_, z_ = .07, .013
v('10.7 div', (der(lambda r: r * Br(r, z_), r_) / r_) + der(lambda z: Bz(r_, z), z_), 0, 1e-6)
v('10.7 rot', der(lambda z: Br(r_, z), z_) - der(lambda r: Bz(r, z_), r_), 0, 1e-6)
def flux(X, Y, n=200):
    h = a_ / n
    return sum(Bz(math.hypot(X - a_/2 + (i+.5)*h, Y - a_/2 + (j+.5)*h), 0) for i in range(n) for j in range(n)) * h * h
X, Y = .06, .03
v('10.7 flux', flux(X, Y), a_ ** 2 * B0 / (2 * d_ ** 2) * (X*X + Y*Y + a_ ** 2 / 6), 1e-4)
k_ = a_ ** 4 * B0 ** 2 / (R_ * d_ ** 4)
v('10.7 k', k_, 3.2)
rm = (3 * m_ * v0_ / k_) ** (1/3)
v('10.7 rm', rm, .06165, 1e-3)
v('10.7 champ en rm', abs(Bz(rm, 0)), .380, 1e-2)
# résultante des forces de Laplace sur les quatre côtés (courant direct autour de e_z, i = 1)
N_ = 400
ys = [-a_/2 + (j+.5)*a_/N_ for j in range(N_)]
Fx = sum(Bz(math.hypot(X+a_/2, Y+t), 0) - Bz(math.hypot(X-a_/2, Y+t), 0) for t in ys) * a_/N_
Fy = sum(Bz(math.hypot(X+t, Y+a_/2), 0) - Bz(math.hypot(X+t, Y-a_/2), 0) for t in ys) * a_/N_
v('10.7 Fx', Fx, a_**2*B0*X/d_**2, 1e-5); v('10.7 Fy', Fy, a_**2*B0*Y/d_**2, 1e-5)
# lancement depuis O : intégration de l'équation du mouvement
r, w, dt = 0.0, v0_, 2e-6
while w > 1e-6:
    w -= k_ * r * r * w / m_ * dt; r += w * dt
v('10.7 distance d’arrêt', r, rm, 2e-4)
# lancement perpendiculaire : comportement aux grands instants (grandeurs réduites m = k = C = 1)
r, w, t, dt = 1.0, 0.0, 0.0, 1e-3
while t < 4000:
    def F(r, w): return 1 / r ** 3 - r * r * w
    k1r, k1w = w, F(r, w)
    k2r, k2w = w + dt/2*k1w, F(r + dt/2*k1r, w + dt/2*k1w)
    r += dt * k2r; w += dt * k2w; t += dt
    dt = min(.02, 1e-3 + t * 1e-5) if r ** 2 * dt < .5 else dt
v('10.7 loi en t^(1/6)', r, (6 * t) ** (1/6), 2e-2)
print('%d controles reussis, %d echecs' % (ok, ko))
