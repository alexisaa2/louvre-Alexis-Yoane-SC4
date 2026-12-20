import random
from utils import charger_fichier

def trouver_personne(code):
    visiteurs = charger_fichier("visiteurs.json")
    employes = charger_fichier("employes.json")

    for visiteur in visiteurs:
        if visiteur["code"] == code:
            return "visiteur", visiteur["nom"], visiteur["role"]

    for employe in employes:
        if employe["code"] == code:
            return "employe", employe["nom"], employe["role"]

    return None, None, None

def interroger(detective, code, verite, contexte):
    categorie, nom, role = trouver_personne(code)
    if categorie == None:
        print("Personne introuvable.")
        return

    implique = code == verite["coupable_principal"] or code == verite["complice"]
    temoignages = charger_fichier("temoignages.json")

    for personne in temoignages:
        if personne["code"] == code:
            if implique:
                temoignage = random.choice(personne["coupable"])
            else:
                temoignage = random.choice(personne["innocent"])

    nerveux = implique
    if random.randint(1, 10) <= 3:
        nerveux = not nerveux

    print(f"Vous interrogez {nom}, {role}.")
    print(f"{nom} declare : {temoignage}")

    if nerveux:
        print("Micro-attitude : le temoin parait nerveux.")
    else:
        print("Micro-attitude : le temoin est calme.")

    if code not in contexte["interroges"]:
        contexte["interroges"].append(code)
        detective["score"] = detective["score"] + 5

    if categorie == "visiteur" and code not in detective["suspects_identifies"]:
        detective["suspects_identifies"].append(code)
