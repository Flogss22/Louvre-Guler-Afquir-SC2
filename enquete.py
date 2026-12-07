import random

from personnages import VISITEURS, EMPLOYES
from utils import charger_fichier


def trouver_personne(code):
    for visiteur in VISITEURS:
        if visiteur[0] == code:
            return "visiteur", visiteur[1], visiteur[2]
    for employe in EMPLOYES:
        if employe[0] == code:
            return "employe", employe[1], employe[2]
    return None, None, None


def interroger(detective, code, verite, contexte):
    categorie, nom, role = trouver_personne(code)
    temoignages = {}
    for personne in charger_fichier("temoignages.json"):
        if personne["code"] == code:
            temoignages = personne
    implique = code == verite["coupable_principal"] or code == verite["complice"]
    if implique:
        temoignage = random.choice(temoignages["coupable"])
    else:
        temoignage = random.choice(temoignages["innocent"])
    nerveux = implique
    if random.randint(1, 10) <= 3:
        nerveux = not nerveux
    print(f"\nVous interrogez {nom}, {role} (présent(e) hier soir).")
    print(f"{nom} déclare : « {temoignage} »")
    if nerveux:
        print("  (Micro-attitude : le témoin est nerveux et hésite avant de répondre.)")
    else:
        print("  (Micro-attitude : le témoin est calme et répond avec précision.)")
    if code not in contexte["interroges"]:
        contexte["interroges"].append(code)
        detective["score"] = detective["score"] + 5
    if categorie == "visiteur" and code not in detective["suspects_identifies"]:
        detective["suspects_identifies"].append(code)
