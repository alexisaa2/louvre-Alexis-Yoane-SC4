from utils import charger_fichier
import unicodedata

def _charger_enigme(identifiant):
    enigmes = charger_fichier("enigmes.json")
    for enigme in enigmes:
        if enigme["id"] == identifiant:
            return enigme
    return {}

def _normaliser(texte):
    texte = texte.strip().lower()
    texte = unicodedata.normalize("NFD", texte)
    resultat = ""
    for lettre in texte:
        if lettre < "\u0300" or lettre > "\u036f":
            resultat = resultat + lettre
    return resultat

def enigme_logique(detective):
    enigme = _charger_enigme("E01")
    print(enigme["titre"])
    print(enigme["question"])

    for i in range(3):
        reponse = input("Code : ").strip()
        if reponse == enigme["reponse"]:
            detective["score"] = detective["score"] + 10
            print("Code correct, la porte est ouverte.")
            return True

        print("Code incorrect.")
        print(enigme["indice"])

    detective["score"] = detective["score"] - 10
    print("Vous forcez la porte avec un pied-de-biche.")
    return False

def mots_cles(detective):
    enigme = _charger_enigme("E02")
    print(enigme["titre"])
    print(enigme["texte"])
    print("Quel mot revient le plus souvent ?")

    for i in range(3):
        reponse = _normaliser(input("Mot-clé : "))
        if reponse == _normaliser(enigme["reponse"]):
            detective["score"] = detective["score"] + 10
            print("Bonne réponse.")
            return True

        detective["score"] = detective["score"] - 2
        print("Mauvaise réponse.")
        print(enigme["indice"])

    print("La réponse était", enigme["reponse"])
    return False
