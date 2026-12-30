"""Rend continue la numérotation des exercices de chaque chapitre.

    py -X utf8 scripts/renumeroter.py           essai : annonce sans rien écrire
    py -X utf8 scripts/renumeroter.py --ecrire  renomme et met à jour les références

Renomme les sources et figures de contenu/, les pages de exercices/, et met à jour
data/exercises.json, index.htm, .htaccess, les renvois de l'ancien site, les scripts
de figures et de contrôle, et scripts/composer-page.py. La correspondance ancien
numéro -> nouveau est cumulée dans data/renumerotation.json.

Ne touche ni à Word/ (rangé selon les numéros de l'ancien site), ni à rapports/.
Après --ecrire : composer-page.py pour toutes les pages, puis sitemap.py.
"""
import io, json, os, re, sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
ECRIRE = '--ecrire' in sys.argv
CATALOGUE = RACINE / 'data' / 'exercises.json'
HISTOIRE = RACINE / 'data' / 'renumerotation.json'


def lire(p, code='utf-8'):
    return io.open(p, encoding=code, newline='').read()


def ecrire(p, s, code='utf-8'):
    if s != lire(p, code):
        modifies.append(str(p.relative_to(RACINE)).replace('\\', '/'))
        if ECRIRE:
            io.open(p, 'w', encoding=code, newline='').write(s)


donnees = json.loads(lire(CATALOGUE))
M = {}                                            # ancien code -> nouveau code
for di in donnees['disciplines']:
    for ch in di['chapters']:
        for i, e in enumerate(ch['exercises'], 1):
            neuf = '%s.%d' % (ch['code'], i)
            if neuf != e['code']:
                M[e['code']] = neuf
if not M:
    sys.exit('numérotation déjà continue')

# formes : « M2.15 » dans un texte, « m2_15 » ou « M2_15 » dans un nom
F = dict(M)
F.update({a.replace('.', '_'): n.replace('.', '_') for a, n in M.items()})
_points = '|'.join(sorted((re.escape(k) for k in M), key=len, reverse=True))
_soulig = '|'.join(sorted((k.replace('.', '_') for k in M), key=len, reverse=True))
MOTIF = re.compile(r'(?<![A-Za-z0-9_.])(?:%s)(?![0-9])|(?i:(?<![A-Za-z0-9])(?:%s)(?![0-9]))' % (_points, _soulig))


def remplacer(m):
    t = m.group(0)
    neuf = F.get(t) or F[t.upper()]
    return neuf.lower() if t[0].islower() else neuf


def tout(s):
    return MOTIF.sub(remplacer, s)


PAGE = re.compile(r'exercices/[a-z]+/[a-z0-9]+/[a-z0-9_]+\.html')
modifies, renommes = [], []

# ------------------------------------------------------------------ catalogue
for di in donnees['disciplines']:
    for ch in di['chapters']:
        for e in ch['exercises']:
            if e['code'] in M:
                e['code'] = M[e['code']]
                e['contentFile'] = tout(e['contentFile'])     # externalUrl : ancien site, inchangé
ecrire(CATALOGUE, json.dumps(donnees, ensure_ascii=False, indent=2) + '\n')

# ------------------------------------------------------------------ accueil
morceaux = re.split(r'(<[^>]*>)', lire(RACINE / 'index.htm'))
for i, t in enumerate(morceaux):
    morceaux[i] = PAGE.sub(lambda m: tout(m.group(0)), t) if i % 2 else tout(t)
ecrire(RACINE / 'index.htm', ''.join(morceaux))

# ------------------------------------------------------------------ redirections et renvois
# seule la cible change : les adresses d'origine de l'ancien site restent
ecrire(RACINE / '.htaccess', PAGE.sub(lambda m: tout(m.group(0)), lire(RACINE / '.htaccess')))
for dossier in ('electricite', 'electromagnetisme', 'electronique', 'mecanique', 'optique', 'thermodynamique'):
    for p in (RACINE / dossier).rglob('*.htm*'):
        # pages de l'ancien site : codage libre, relu et réécrit octet pour octet
        ecrire(p, PAGE.sub(lambda m: tout(m.group(0)), lire(p, 'latin-1')), 'latin-1')
for p in RACINE.glob('page_base_*.htm'):
    ecrire(p, PAGE.sub(lambda m: tout(m.group(0)), lire(p, 'latin-1')), 'latin-1')

# ------------------------------------------------------------------ sources et scripts
for p in list((RACINE / 'contenu').rglob('*.txt')) + list((RACINE / 'contenu').rglob('*.py')):
    ecrire(p, tout(lire(p)))
ecrire(RACINE / 'scripts' / 'composer-page.py', tout(lire(RACINE / 'scripts' / 'composer-page.py')))

# ------------------------------------------------------------------ noms de fichiers
a_renommer = []
for dossier in ('contenu', 'exercices'):
    for p in (RACINE / dossier).rglob('*'):
        neuf = tout(p.name)
        if neuf != p.name:
            a_renommer.append((p, p.with_name(neuf)))
# les plus profonds d'abord, en deux temps pour qu'aucun nom n'en écrase un autre
a_renommer.sort(key=lambda c: -len(c[0].parts))
sources = {a for a, _ in a_renommer}
for a, b in a_renommer:
    assert not b.exists() or b in sources, 'destination occupée : %s' % b
assert len({str(b).lower() for _, b in a_renommer}) == len(a_renommer), 'deux fichiers vers un même nom'
if ECRIRE:
    for a, b in a_renommer:
        os.rename(a, a.with_name(a.name + '.renum'))
    for a, b in a_renommer:
        os.rename(a.with_name(a.name + '.renum'), b)
renommes = a_renommer

# ------------------------------------------------------------------ mémoire de la correspondance
if ECRIRE:
    histoire = json.loads(lire(HISTOIRE)) if HISTOIRE.exists() else []
    histoire.append(M)
    io.open(HISTOIRE, 'w', encoding='utf-8', newline='\n').write(
        json.dumps(histoire, ensure_ascii=False, indent=1) + '\n')

print('%s : %d exercices renumérotés, %d fichiers renommés, %d fichiers réécrits'
      % ('écrit' if ECRIRE else 'essai', len(M), len(renommes), len(modifies)))
from collections import Counter
print('renommés par dossier :', dict(Counter(a.relative_to(RACINE).parts[0] for a, _ in renommes)))
print('réécrits par dossier :', dict(Counter(f.split('/')[0] for f in modifies)))
