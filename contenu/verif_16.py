# Contrôle du lot M1.12, M2.13, MF5.3, MF5.5, MF5.6
import math
def proche(a, b, tol=0.01):
    assert abs(a - b) <= tol * max(abs(b), 1e-30), (a, b)
def integrer(f, y0, t1, n=20000):
    y, t, h = y0, 0.0, t1 / n
    for _ in range(n):
        k1 = f(y); k2 = f([a + h*b/2 for a, b in zip(y, k1)]); k3 = f([a + h*b/2 for a, b in zip(y, k2)]); k4 = f([a + h*b for a, b in zip(y, k3)])
        y = [a + h*(b + 2*c + 2*d + e)/6 for a, b, c, d, e in zip(y, k1, k2, k3, k4)]
    return y

# M1.12 : intégration numérique de dv/dt = -k v^n
v0 = 20.0
for n, t150, v150 in ((1, 13.86, 5.0), (2, 11.17, 9.447), (4, 9.84, 12.649)):
    k = 2.0 / v0**n
    x, v = integrer(lambda s: [s[1], -k*s[1]**n], [0.0, v0], t150)
    proche(x, 150, 0.002); proche(v, v150, 0.002)
    print('M1.12 n=%d : k=%.4g  x(t150)=%.2f  v=%.3f' % (n, k, x, v))
k = 2.0 / v0**4; proche(((1 + 3*k*v0**3*7.0)**(2/3) - 1)/(2*k*v0**2), integrer(lambda s: [s[1], -k*s[1]**4], [0.0, v0], 7.0)[0])

# M2.13 : N/mg le long du mouvement intégré
g, a = 9.81, 0.5
th, om = integrer(lambda s: [s[1], -g/a*math.sin(s[0])], [0.0, 2*math.sqrt(g/a)], 0.3)
proche(om**2, 2*g/a*(1 + math.cos(th))); proche(math.cos(th) + a*om**2/g, 2 + 3*math.cos(th))
th, om = integrer(lambda s: [s[1], g/a*math.sin(s[0])], [1e-4, math.sqrt(2*g/a*(1 - math.cos(1e-4)))], 2.2)
proche(om**2, 2*g/a*(1 - math.cos(th)), 0.001)
proche(math.degrees(math.acos(-2/3)), 131.81, 0.001); proche(math.degrees(math.acos(2/3)), 48.19, 0.001)
print('M2.13 : correct')

# MF5.3 : conditions aux limites et maximum
G, b = 3.0, 2.0
for e1, e2 in ((1.0, 1.0), (1.0, 5.0), (1.0, 0.2)):
    D = G*b/4*(e2 - e1)/(e1 + e2); B = G*b*b/(4*(e1 + e2))
    v = lambda z, e: B + D/e*z - G/(2*e)*z*z
    assert abs(v(b/2, e1)) < 1e-12 and abs(v(-b/2, e2)) < 1e-12
    h = 1e-6
    proche(e1*(v(h, e1) - v(-h, e1))/(2*h), e2*(v(h, e2) - v(-h, e2))/(2*h) if D else 0.0) if D else None
    zm = D/G; ev = e1 if zm >= 0 else e2
    assert v(zm, ev) >= v(zm + 1e-3, ev) and v(zm, ev) >= v(zm - 1e-3, ev) and abs(zm) < b/4 + 1e-12
print('MF5.3 : correct')

# MF5.5 : débit
rho, g, al, eta, e, l = 1000.0, 9.81, math.radians(30), 0.1, 2e-3, 0.3
v = lambda y: rho*g*math.sin(al)/(2*eta)*y*(2*e - y)
Dm = sum(rho*v((i + .5)*e/2000)*l*e/2000 for i in range(2000))
proche(Dm, rho**2*g*l*e**3*math.sin(al)/(3*eta), 1e-5); proche(Dm/(rho*e*l), 2/3*v(e), 1e-5)
print('MF5.5 : correct')

# MF5.6
Q, S, aa, ac, rho, eta, C, d = 8.3e-5, 0.20, 1.0e-2, 10e-6, 1.06e3, 2.0e-3, 1.97e-3, 9.0e-6
Ua, Uc = Q/(math.pi*aa**2), Q/S
proche(Ua, 0.264); proche(Uc, 4.15e-4); proche(S/(math.pi*ac**2), 6.37e8)
proche(8*eta*Ua/aa**2, 42.3); proche(8*eta*Uc/ac**2, 6.64e4)
proche(rho*Ua*2*aa/eta, 2.80e3); proche(rho*Uc*2*ac/eta, 4.40e-3)
ec = C/(1 + d/ac)**2; proche(ec, 5.46e-4); proche(8*ec*Uc/ac**2, 1.81e4)
print('MF5.6 : correct ; rapport des pertes = %.0f ; capillaire de 1 mm : %.0f Pa' % ((8*eta*Uc/ac**2)/(8*eta*Ua/aa**2), 8*eta*Uc/ac**2*1e-3))
