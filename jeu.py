import random
from personnages import VISITEURS, EMPLOYES, CODES
from utils import charger_fichier, ecrire_json, noter_au_journal
from indices import choisir_indices
from enquete import interroger
from mini_jeux import enigme_logique, mots_cles
from sauvegarde import verifier, charger, sauvegarder

def entrer():
    input("Appuyez sur Entrée pour continuer...")

def _generer_partie():
    type_affaire = random.choice(["voleur_unique", "voleur_complice", "mise_en_scene", "faux_vol"])
    coupable = None
    complice = None
    innocente = None

    if type_affaire != "faux_vol":
        coupable = random.choice(VISITEURS)[0]

    if type_affaire == "voleur_complice":
        complice = random.choice(EMPLOYES)[0]
    elif type_affaire == "mise_en_scene":
        innocents = []
        for code, nom, role in VISITEURS:
            if code != coupable:
                innocents.append(code)
        innocente = random.choice(innocents)

    scores = {}
    for code in CODES:
        scores[code] = random.randint(5, 30)

    total = 0
    for objet in charger_fichier("objets_voles.json"):
        total = total + objet["valeur_estimee"]

    verite = {
        "coupable_principal": coupable,
        "complice": complice,
        "type_affaire": type_affaire,
        "innocente": innocente,
        "vol_au_depart": total,
        "scores_de_base": scores
    }

    ecrire_json(verite, "verite_partie.json")
    return verite

def _afficher_etat(detective, verite):
    suspects = []
    for code in detective["suspects_identifies"]:
        suspects.append(CODES[code])

    indices = detective["indices_trouves"]
    disponibles = choisir_indices(verite["type_affaire"])

    print(f"État de l'enquête - chapitre {detective['chapitre']}")
    print(f"Score : {detective['score']}")
    print(f"Suspects ({len(suspects)}/{len(VISITEURS)}) : {', '.join(suspects)}")
    print(f"Indices ({len(indices)}/{len(disponibles)}) : {', '.join(indices)}")

def _relever_indice(detective, code, verite):
    if code in choisir_indices(verite["type_affaire"]) and code not in detective["indices_trouves"]:
        detective["indices_trouves"].append(code)
        print(f"Indice {code} ajouté au dossier.")

def _chapitre1(detective, contexte, verite):
    print("\nCHAPITRE 1 - DÉCOUVERTE DU VOL")
    print(f"Détective {detective['nom']}, le directeur du Louvre vous appelle.")
    print("Quatre bijoux ont disparu dans la Galerie d'Apollon.")
    print("Objets disparus :")

    for objet in charger_fichier("objets_voles.json"):
        print(f"{objet['id']} : {objet['nom']}, {objet['vitrine']}, {objet['emplacement']}, {objet['valeur_estimee']} €")

    print(f"Valeur totale : {verite['vol_au_depart']} €")
    noter_au_journal("Découverte du vol des bijoux.")
    detective["chapitre"] = 2

def _chapitre2(detective, contexte, verite):
    print("\nCHAPITRE 2 - INSPECTION DE LA SCÈNE")
    for objet in charger_fichier("objets_voles.json"):
        print(f"Inspection de la vitrine {objet['vitrine']}.")

    print("Le système d'alarme a été neutralisé.")
    _relever_indice(detective, "I01", verite)
    print("Vous devez accéder à la salle des caméras.")
    enigme_logique(detective)
    print("Les enregistrements ont été récupérés.")

    noter_au_journal("Inspection des vitrines et récupération des images.")
    detective["chapitre"] = 3

def _chapitre3(detective, contexte, verite):
    print("\nCHAPITRE 3 - INTERROGATOIRES")
    print("Visiteurs :")
    for code, nom, role in VISITEURS:
        print(f"{code} : {nom} ({role})")
    print("Employés :")
    for code, nom, role in EMPLOYES:
        print(f"{code} : {nom} ({role})")

    choix = ""
    while choix != "suite":
        choix = input("Code, aide ou suite : ").strip().lower()

        if choix == "aide":
            print("Visiteurs V01 à V07, employés E01 à E05.")
        elif choix != "suite":
            code = choix.upper()
            if code in CODES:
                interroger(detective, code, verite, contexte)
            else:
                print("Code invalide.")

    print("Un registre de nuit est retrouvé sur une clé USB.")
    _relever_indice(detective, "I03", verite)

    if mots_cles(detective):
        _relever_indice(detective, "I04", verite)
    else:
        print("Le registre reste inexploitable.")

    _relever_indice(detective, "I05", verite)
    noter_au_journal("Fin des interrogatoires.")
    detective["chapitre"] = 4

def debuter_enquete(detective):
    reprise = False

    if verifier():
        choix = input("Reprendre la sauvegarde ? (oui/non) : ").strip().lower()
        while choix != "oui" and choix != "non":
            choix = input("Répondez oui ou non : ").strip().lower()

        if choix == "oui":
            detective, contexte, verite = charger()
            reprise = True
            _afficher_etat(detective, verite)

    if not reprise:
        verite = _generer_partie()
        contexte = {"interroges": []}
        sauvegarder(detective, contexte, verite)

    while detective["chapitre"] <= 3:
        if detective["chapitre"] == 1:
            _chapitre1(detective, contexte, verite)
        elif detective["chapitre"] == 2:
            _chapitre2(detective, contexte, verite)
        elif detective["chapitre"] == 3:
            _chapitre3(detective, contexte, verite)

        sauvegarder(detective, contexte, verite)
        entrer()

    print("Fin du dépôt intermédiaire. Votre enquête est sauvegardée au chapitre 4.")
