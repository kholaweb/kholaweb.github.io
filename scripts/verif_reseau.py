"""Vérification des réseaux linéaires par analyse nodale complète (sympy).

    V, I = resoudre([('R', 'R1', 'A', 'M', R1), ('E', 'E1', 'A', 'M', E1), …], masse='M')

('R', nom, a, b, valeur)            I[nom] : courant de a vers b
('E', nom, plus, moins, valeur)     I[nom] : courant sorti par la borne plus
('J', nom, de, vers, valeur)        source de courant, de « de » vers « vers » ;
                                    valeur peut être une fonction (V, I) pour une source liée
"""
import sys
import sympy as sp

sys.stdout.reconfigure(encoding='utf-8')
_bilan = {'ok': 0, 'echec': 0}


def resoudre(elements, masse):
    noeuds = sorted({n for e in elements for n in (e[2], e[3])}, key=str)
    V = {n: (sp.Integer(0) if n == masse else sp.Symbol('V_%s' % n)) for n in noeuds}
    I = {e[1]: (V[e[2]] - V[e[3]]) / e[4] for e in elements if e[0] == 'R'}
    inconnues = [V[n] for n in noeuds if n != masse]
    for e in elements:
        if e[0] == 'E':
            I[e[1]] = sp.Symbol('i_%s' % e[1])
            inconnues.append(I[e[1]])
    somme = {n: 0 for n in noeuds}
    equations = []
    for t, nom, a, b, v in elements:
        if t == 'R':
            somme[a] += I[nom]
            somme[b] -= I[nom]
        elif t == 'E':
            somme[a] -= I[nom]
            somme[b] += I[nom]
            equations.append(V[a] - V[b] - v)
        elif t == 'J':
            j = v(V, I) if callable(v) else v
            I[nom] = j
            somme[a] += j
            somme[b] -= j
    equations += [somme[n] for n in noeuds if n != masse]
    sol = sp.solve(equations, inconnues, dict=True)[0]
    V = {n: sp.together(x.subs(sol)) if n != masse else x for n, x in V.items()}
    I = {k: sp.together(sp.sympify(x).subs(sol)) for k, x in I.items()}
    return V, I


def egal(nom, obtenu, attendu):
    """Contrôle que l'expression écrite dans la page est celle que donne le calcul."""
    d = sp.simplify(sp.together(sp.sympify(obtenu) - sp.sympify(attendu)))
    vrai(nom, d == 0, 'écart : %s' % d)


def vrai(nom, condition, detail=''):
    if condition:
        _bilan['ok'] += 1
    else:
        _bilan['echec'] += 1
        print('  ÉCHEC %s  %s' % (nom, detail))


def transitoire(elements, fin, pas=200000, masse='0'):
    """Intégration d'un réseau linéaire (Euler implicite), indépendante des formules du corrigé.
    ('R', nom, a, b, r), ('C', nom, a, b, c, u0), ('L', nom, a, b, l, i0),
    ('E', nom, plus, moins, f(t)), ('J', nom, de, vers, f(t)), ('AOP', nom, p, m, sortie).
    Rend une fonction releve(t) -> (V, I) ; I suit le sens a -> b (C, L, R) et, pour 'E',
    le courant sortant de la borne positive."""
    import numpy as np
    h = fin / pas
    noeuds = []
    for el in elements:
        for n in (el[2:5] if el[0] == 'AOP' else el[2:4]):
            if n != masse and n not in noeuds:
                noeuds.append(n)
    idx = {n: k for k, n in enumerate(noeuds)}
    extra = [el for el in elements if el[0] in ('E', 'AOP')]
    dim = len(noeuds) + len(extra)
    M = np.zeros((dim, dim))

    def cond(a, b, g):
        for x, y in ((a, b), (b, a)):
            if x != masse:
                M[idx[x], idx[x]] += g
                if y != masse:
                    M[idx[x], idx[y]] -= g

    for el in elements:
        if el[0] == 'R':
            cond(el[2], el[3], 1 / el[4])
        elif el[0] == 'C':
            cond(el[2], el[3], el[4] / h)
        elif el[0] == 'L':
            cond(el[2], el[3], h / el[4])
    for k, el in enumerate(extra):
        r = len(noeuds) + k
        if el[0] == 'E':
            plus, moins = el[2], el[3]
            if plus != masse:
                M[r, idx[plus]] += 1
                M[idx[plus], r] -= 1
            if moins != masse:
                M[r, idx[moins]] -= 1
                M[idx[moins], r] += 1
        else:
            p_, m_, s_ = el[2], el[3], el[4]
            if p_ != masse:
                M[r, idx[p_]] += 1
            if m_ != masse:
                M[r, idx[m_]] -= 1
            M[idx[s_], r] -= 1
    inv = np.linalg.inv(M)
    etat = {el[1]: el[5] for el in elements if el[0] in ('C', 'L')}
    histoire = []
    V_ = lambda x, n: 0.0 if n == masse else x[idx[n]]
    for k in range(1, pas + 1):
        t = k * h
        b = np.zeros(dim)

        def injecter(a, c, i):                       # courant i imposé de a vers c
            if a != masse:
                b[idx[a]] -= i
            if c != masse:
                b[idx[c]] += i

        for el in elements:
            if el[0] == 'C':
                injecter(el[3], el[2], el[4] / h * etat[el[1]])
            elif el[0] == 'L':
                injecter(el[2], el[3], etat[el[1]])
            elif el[0] == 'J':
                injecter(el[2], el[3], el[4](t))
        for j, el in enumerate(extra):
            if el[0] == 'E':
                b[len(noeuds) + j] = el[4](t)
        x = inv @ b
        I = {}
        for el in elements:
            if el[0] in ('R', 'C', 'L'):
                u = V_(x, el[2]) - V_(x, el[3])
                if el[0] == 'R':
                    I[el[1]] = u / el[4]
                elif el[0] == 'C':
                    I[el[1]] = el[4] * (u - etat[el[1]]) / h
                    etat[el[1]] = u
                else:
                    etat[el[1]] += h / el[4] * u
                    I[el[1]] = etat[el[1]]
        for j, el in enumerate(extra):
            I[el[1]] = x[len(noeuds) + j]
        V = {n: x[idx[n]] for n in noeuds}
        V[masse] = 0.0
        histoire.append((V, I))
    return lambda t: histoire[min(pas, max(1, int(round(t / h)))) - 1]


def bilan():
    print('%d contrôles réussis, %d échec(s)' % (_bilan['ok'], _bilan['echec']))
    if _bilan['echec']:
        sys.exit(1)
