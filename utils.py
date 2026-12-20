import json
import time

def chemin(nom):
    fichier = f"data/{nom}"
    return fichier

def charger_fichier(nom):
    with open(chemin(nom), "r", encoding="utf-8") as f:
        k = json.load(f)
    return k

def ecrire_json(donnees, nom):
    with open(chemin(nom), "w", encoding="utf-8") as f:
        json.dump(donnees, f, ensure_ascii=False, indent=4)

def noter_au_journal(message):
    dateheure = time.strftime("%d/%m/%Y %H:%M:%S")
    ligne = f"{dateheure} {message}\n"
    with open(chemin("journal_enquete.txt"), "a", encoding="utf-8") as f:
        f.write(ligne)

def remplacer_rapport(contenu):
    with open(chemin("rapport_final.txt"), "w", encoding="utf-8") as f:
        f.write(contenu)

def trier(scores):
    liste = []
    for code in scores:
        liste.append((code, scores[code]))

    for i in range(len(liste)):
        for j in range(i + 1, len(liste)):
            if liste[j][1] > liste[i][1]:
                temp = liste[i]
                liste[i] = liste[j]
                liste[j] = temp

    return liste
