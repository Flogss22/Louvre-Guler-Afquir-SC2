import random
import time

import sauvegarde
from enquete import trouver_personne, interroger
from indices import choisir_indices
from mini_jeux import enigme_logique, mots_cles
from personnages import VISITEURS, EMPLOYES, CODES
from utils import charger_fichier, ecrire_json, noter_au_journal


def entrer():
    input("\nAppuyez sur Entrée pour continuer…")


def _generer_partie():
    type_affaire = random.choice(["voleur_unique", "voleur_complice", "mise_en_scene", "faux_vol"])
    codes_visiteurs = [v[0] for v in VISITEURS]
    coupable = None
    complice = None
    innocente = None
    if type_affaire != "faux_vol":
        coupable = random.choice(codes_visiteurs)
    if type_affaire == "voleur_complice":
        complice = random.choice([e[0] for e in EMPLOYES])
    if type_affaire == "mise_en_scene":
        innocente = random.choice([c for c in codes_visiteurs if c != coupable])
    scores = {}
    for code in CODES:
        scores[code] = random.randint(5, 30)
    total = 0
    for objet in charger_fichier("objets_voles.json"):
        total += objet["valeur_estimee"]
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
    suspects = [CODES[c] for c in detective["suspects_identifies"]]
    indices = detective["indices_trouves"]
    print(f"\n--- État de l'enquête — Chapitre {detective['chapitre']} ---")
    print(f"Score du détective : {detective['score']}")
    print(f"Suspects identifiés ({len(suspects)}/{len(VISITEURS)}) : {', '.join(suspects)}")
    print(f"Indices trouvés ({len(indices)}/{len(choisir_indices(verite['type_affaire']))}) : {', '.join(indices)}")


def _relever_indice(detective, code, verite):
    if code in choisir_indices(verite["type_affaire"]) and code not in detective["indices_trouves"]:
        detective["indices_trouves"].append(code)
        print(f"[+ Indice {code} ajouté à votre dossier]")


def _chapitre1(detective, contexte, verite):
    print("\n" + "=" * 62)
    print("CHAPITRE 1 — DÉCOUVERTE DU VOL")
    print("=" * 62 + "\n")
    print("Paris, 8 h 05. Une nuit froide de mars vient de s'achever.")
    print("Le téléphone sonne : le directeur du musée du Louvre est au bout du fil.\n")
    time.sleep(1)
    print(f"« Détective {detective['nom']}, il faut venir immédiatement ! Cette nuit, la Galerie")
    print("d'Apollon a été dérobée. Quatre pièces majeures ont disparu »\n")
    time.sleep(1)
    print("Liste des pièces disparues :")
    for objet in charger_fichier("objets_voles.json"):
        print(f"  • {objet['id']} — {objet['nom']} — vitrine {objet['vitrine']}, "
              f"{objet['emplacement']} — {objet['valeur_estimee']} €")
    print(f"  Valeur totale estimée : {verite['vol_au_depart']} €\n")
    time.sleep(1)
    print("Vous gagnez la Galerie d'Apollon : quatre vitrines vides, un sas d'alarme")
    print("neutralisé, et un personnel sous le choc. L'enquête commence.")
    noter_au_journal(f"[{time.strftime('%d/%m/%Y %H:%M:%S')}] Chapitre 1 : "
                     f"le détective {detective['nom']} découvre le vol.")
    detective["chapitre"] = 2
    entrer()


def _chapitre2(detective, contexte, verite):
    print("\n" + "=" * 62)
    print("CHAPITRE 2 — INSPECTION DE LA SCÈNE")
    print("=" * 62 + "\n")
    print("La scène est bouclée, rubalises déployées. Vous examinez les vitrines :")
    print("les serrures V12, V14, V16 et V18 présentent des micro-rayures récentes,")
    print("et le système d'alarme a été neutralisé de 23 h 52 à 00 h 01.\n")
    time.sleep(1)
    _relever_indice(detective, "I01", verite)
    print("Seule une personne connaissant le code de maintenance a pu agir ainsi.\n")
    time.sleep(1)
    print("Le directeur vous confie les accès : « Ouvrez la salle des caméras pour")
    print("consulter les enregistrements de la nuit. »")
    if enigme_logique(detective):
        print("\nLa salle des caméras est ouverte.")
        resultat = "ouvre la salle des caméras avec le code"
    else:
        print("\nLa porte cède sous le pied-de-biche.")
        resultat = "force la porte de la salle des caméras"
    print("Les images sont copiées ; leur analyse demandera quelques heures")
    print("(elle sera disponible au chapitre 4).")
    noter_au_journal(f"[{time.strftime('%d/%m/%Y %H:%M:%S')}] Chapitre 2 : "
                     f"le détective {detective['nom']} relève l'indice I01 et {resultat}.")
    detective["chapitre"] = 3
    entrer()


def _chapitre3(detective, contexte, verite):
    print("\n" + "=" * 62)
    print("CHAPITRE 3 — INTERROGATOIRES")
    print("=" * 62 + "\n")
    print("Sept visiteurs étaient présents au musée durant la nuit :")
    for visiteur in VISITEURS:
        print(f" {visiteur[0]} — {visiteur[1]} ({visiteur[2]})")
    print("Cinq employés étaient de service :")
    for employe in EMPLOYES:
        print(f" {employe[0]} — {employe[1]} ({employe[2]})")
    print("\nInterrogez les personnes une à une. Tapez un code (V01 à V07, E01 à")
    print("E05), 'aide' pour rappeler la liste, ou 'suite' pour passer au chapitre suivant.")
    saisie = ""
    while saisie != "suite":
        saisie = input("\nCode : ").strip().lower()
        if saisie == "aide":
            print(" Visiteurs : V01 à V07. Employés : E01 à E05.")
        elif saisie != "suite":
            code = saisie.upper()
            categorie, nom, role = trouver_personne(code)
            if categorie is None:
                print(f" Code inconnu : {code}. Tapez 'aide' pour voir les codes.")
            else:
                interroger(detective, code, verite, contexte)
    print("\nAvant de quitter le musée, un gardien vous remet le registre de nuit")
    print("retrouvé sur une clé USB dans le bureau de la sécurité.")
    _relever_indice(detective, "I03", verite)
    if mots_cles(detective):
        _relever_indice(detective, "I04", verite)
    else:
        print("Le registre reste inexploitable.")
    if "I05" in choisir_indices(verite["type_affaire"]):
        print("\nEn recoupant les déclarations, vous repérez une contradiction nette.")
        _relever_indice(detective, "I05", verite)
    noter_au_journal(f"[{time.strftime('%d/%m/%Y %H:%M:%S')}] Chapitre 3 : le détective "
                     f"{detective['nom']} interroge {len(contexte['interroges'])} personne(s).")
    detective["chapitre"] = 4
    entrer()


def debuter_enquete(detective):
    verite = None
    if sauvegarde.verifier():
        reponse = ""
        while reponse not in ["o", "n"]:
            reponse = input("Une enquête sauvegardée existe. La reprendre ? (o/n) : ").strip().lower()
        if reponse == "o":
            detective, contexte, verite = sauvegarde.charger()
            print(f"\nReprise de l'enquête du détective {detective['nom']}.")
            _afficher_etat(detective, verite)
            entrer()
    if verite is None:
        verite = _generer_partie()
        contexte = {"interroges": []}
    while detective["chapitre"] <= 3:
        if detective["chapitre"] == 1:
            _chapitre1(detective, contexte, verite)
        elif detective["chapitre"] == 2:
            _chapitre2(detective, contexte, verite)
        elif detective["chapitre"] == 3:
            _chapitre3(detective, contexte, verite)
        sauvegarde.sauvegarder(detective, contexte, verite)
    if detective["chapitre"] > 6:
        sauvegarde.effacer()
    else:
        print("\nPartie sauvegardée. La suite de l'enquête arrive bientôt.")
