import time


def titre():
    print("\n Paris, une nuit de mars. Quatre bijoux majeurs disparaissent de la Galerie d'Apollon du Louvre :\n ")
    time.sleep(4)
    print("-le Collier de la Reine ")
    time.sleep(1)
    print("-le Diadème impérial ")
    time.sleep(1)
    print("-la Broche des Bourbon ")
    time.sleep(1)
    print("-le Collier de la Reine \n ")
    time.sleep(1)
    print("Un appel du musée vous confie la mission de résoudre l’affaire. À vous de jouer, Détective !")
    time.sleep(3)

def main():
    nom_saisi = None
    while nom_saisi is None:
        nom_saisi = input("Nom du lien : ")
    detective = {
        "nom": nom_saisi,
        "chapitre": 1,
        "score": 0,
        "suspects_identifies": [],
        "indices_trouves": []
    }

