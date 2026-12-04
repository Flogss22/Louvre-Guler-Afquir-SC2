from personnages import VISITEURS, CODES
from utils import charger_fichier, trier


def choisir_indices(type_affaire):
    if type_affaire == "faux_vol":
        return ["I01", "I07", "I09", "I10"]
    disponibles = ["I01", "I02", "I03", "I04", "I05", "I06", "I07"]
    if type_affaire == "mise_en_scene":
        disponibles.append("I08")
    return disponibles


def _cibles(role, verite):
    implique = []
    innocente = []
    coupable = verite["coupable_principal"]
    complice = verite["complice"]
    piege = verite["innocente"]
    if role == "contournement_alarme" or role == "temoignage_contradictoire":
        if complice is not None:
            implique.append(complice)
        elif coupable is not None:
            implique.append(coupable)
    elif role == "empreinte_gants" or role == "chronologie_trou":
        if coupable is not None:
            implique.append(coupable)
    elif role == "extrait_camera":
        if verite["type_affaire"] == "mise_en_scene":
            if piege is not None:
                implique.append(piege)
        elif coupable is not None:
            implique.append(coupable)
    elif role == "mise_en_scene":
        if piege is not None:
            implique.append(piege)
    elif role == "alibi_solide":
        for visiteur in VISITEURS:
            if visiteur[0] != coupable and visiteur[0] != piege:
                innocente.append(visiteur[0])
    elif role == "faux_vol":
        for visiteur in VISITEURS:
            innocente.append(visiteur[0])
    return implique, innocente


def cartes_trouvees(detective, verite):
    cartes = []
    for carte in charger_fichier("indices.json"):
        if carte["id"] in detective["indices_trouves"]:
            implique, innocente = _cibles(carte["role"], verite)
            carte["implique"] = implique
            carte["innocente"] = innocente
            cartes.append(carte)
    return cartes


def analyser(detective, verite):
    scores = {}
    for code in verite["scores_de_base"]:
        scores[code] = verite["scores_de_base"][code]
    for carte in cartes_trouvees(detective, verite):
        for code in carte["implique"]:
            scores[code] = scores[code] + 15
            if scores[code] > 100:
                scores[code] = 100
        for code in carte["innocente"]:
            scores[code] = scores[code] - 20
            if scores[code] < 0:
                scores[code] = 0
    hypotheses = []
    for code in scores:
        if scores[code] >= 70:
            hypotheses.append(f"{CODES[code]} : très suspect — concentrez vos recherches.")
        elif scores[code] >= 45:
            hypotheses.append(f"{CODES[code]} : suspect — à interroger en priorité.")
        elif scores[code] <= 10:
            hypotheses.append(f"{CODES[code]} : quasiment innocenté.")
    detective["hypotheses"] = hypotheses
    return scores


def afficher_cartes(detective, verite):
    for carte in cartes_trouvees(detective, verite):
        print(f"  ◈ {carte['titre']}")
        print(f"    {carte['texte']}")


def afficher_scores(scores):
    print("--- Scores de suspicion (sur 100) ---")
    classement = trier(scores)
    for i in range(len(classement)):
        nom = CODES[classement[i][0]]
        ligne = "  " + nom + " " * (24 - len(nom)) + str(classement[i][1])
        if i == 0:
            ligne = ligne + " ◄"
        print(ligne)
