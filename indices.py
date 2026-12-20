from utils import charger_fichier, trier

def choisir_indices(type_affaire):
    if type_affaire == "faux_vol":
        return ["I01", "I07", "I09", "I10"]

    indices = ["I01", "I02", "I03", "I04", "I05", "I06", "I07"]
    if type_affaire == "mise_en_scene":
        indices.append("I08")
    return indices

def _cibles(role, verite):
    implique = []
    innocente = []
    coupable = verite["coupable_principal"]
    complice = verite["complice"]
    piege = verite["innocente"]
    cible = None

    if role == "contournement_alarme" or role == "temoignage_contradictoire":
        if complice != None:
            cible = complice
        else:
            cible = coupable
    elif role == "empreinte_gants" or role == "chronologie_trou":
        cible = coupable
    elif role == "extrait_camera":
        if verite["type_affaire"] == "mise_en_scene":
            cible = piege
        else:
            cible = coupable
    elif role == "mise_en_scene":
        cible = piege
    elif role == "alibi_solide" or role == "faux_vol":
        visiteurs = charger_fichier("visiteurs.json")
        for visiteur in visiteurs:
            code = visiteur["code"]
            if role == "faux_vol" or (code != coupable and code != piege):
                innocente.append(code)

    if cible != None:
        implique.append(cible)

    return implique, innocente

def cartes_trouvees(detective, verite):
    cartes = charger_fichier("indices.json")
    resultat = []
    for carte in cartes:
        if carte["id"] in detective["indices_trouves"]:
            implique, innocente = _cibles(carte["role"], verite)
            carte["implique"] = implique
            carte["innocente"] = innocente
            resultat.append(carte)
    return resultat

def analyser(detective, verite):
    scores = {}
    base = verite["scores_de_base"]
    for code in base:
        scores[code] = base[code]

    for carte in cartes_trouvees(detective, verite):
        for code in carte["implique"]:
            scores[code] = scores[code] + 15
        for code in carte["innocente"]:
            scores[code] = scores[code] - 20

    hypotheses = []
    personnes = charger_fichier("visiteurs.json") + charger_fichier("employes.json")
    for personne in personnes:
        code = personne["code"]
        nom = personne["nom"]
        if scores[code] > 100:
            scores[code] = 100
        elif scores[code] < 0:
            scores[code] = 0

        if scores[code] >= 70:
            hypotheses.append(nom + " : tres suspect, concentrez vos recherches.")
        elif scores[code] >= 45:
            hypotheses.append(nom + " : suspect, a interroger en priorite.")
        elif scores[code] <= 10:
            hypotheses.append(nom + " : quasiment innocente.")

    detective["hypotheses"] = hypotheses
    return scores

def afficher_cartes(detective, verite):
    for carte in cartes_trouvees(detective, verite):
        print(carte["titre"])
        print(carte["texte"])
        print()

def afficher_scores(scores):
    personnes = charger_fichier("visiteurs.json") + charger_fichier("employes.json")
    for code, score in trier(scores):
        for personne in personnes:
            if personne["code"] == code:
                print(f"{code} - {personne['nom']} : {score}/100")
