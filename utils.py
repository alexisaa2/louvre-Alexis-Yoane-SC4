import json

def chemin(nom):
    fichier=f"data/{nom}"
    return fichier

def charger_fichier(nom):
    k=json.load(open(chemin(nom)))
    return k
