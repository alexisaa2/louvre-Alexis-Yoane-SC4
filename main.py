import time
from jeu import debuter_enquete

def titre():
    print("\nParis, une nuit de mars. Quatre bijoux majeurs disparaissent de la Galerie d'Apollon du Louvre :\n")
    time.sleep(1)
    print("- le Collier de la Reine")
    time.sleep(1)
    print("- le Diadème impérial")
    time.sleep(1)
    print("- la Broche des Bourbon")
    time.sleep(1)
    print("- le Bracelet de l'Impératrice")
    time.sleep(1)
    print("Un appel du musée vous confie la mission de résoudre l'affaire.")

def main():
    nom_saisi = input("Nom du détective : ").strip()
    while nom_saisi == "":
        nom_saisi = input("Veuillez saisir un nom : ").strip()

    detective = {
        "nom": nom_saisi,
        "chapitre": 1,
        "score": 0,
        "suspects_identifies": [],
        "indices_trouves": []
    }

    titre()
    print(f"À vous de jouer, détective {nom_saisi} !")
    debuter_enquete(detective)

if __name__ == "__main__":
    main()
