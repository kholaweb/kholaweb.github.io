"""Inscrit dans index.htm la date de la publication en cours.

À lancer à chaque publication, avant preparer-free.py :
    py scripts/dater.py               (date du jour)
    py scripts/dater.py 2027-01-05    (autre date)
"""
import datetime
import pathlib
import re
import sys

page = pathlib.Path(__file__).resolve().parent.parent / 'index.htm'
jour = datetime.date.fromisoformat(sys.argv[1]) if len(sys.argv) > 1 else datetime.date.today()

# lecture et écriture en octets : les fins de ligne du fichier sont conservées
contenu, n = re.subn(rb"var PUBLICATION = '\d{4}-\d{2}-\d{2}';",
                     b"var PUBLICATION = '%s';" % jour.isoformat().encode(), page.read_bytes())
if n != 1:
    sys.exit('index.htm : %d lignes « var PUBLICATION » au lieu d’une' % n)
page.write_bytes(contenu)
print('Date de publication inscrite dans index.htm :', jour.isoformat())
