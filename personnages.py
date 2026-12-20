from utils import charger_fichier

def _lire_personnages(nom_fichier):
    personnes = charger_fichier(nom_fichier)
    liste = []

    for personne in personnes:
        liste.append((personne["code"], personne["nom"], personne["role"]))

    return tuple(liste)

VISITEURS = _lire_personnages("visiteurs.json")
EMPLOYES = _lire_personnages("employes.json")

CODES = {}
for code, nom, role in VISITEURS + EMPLOYES:
    CODES[code] = nom
