from utils import charger_fichier


def _charger_enigme(identifiant):
    for enigme in charger_fichier("enigmes.json"):
        if enigme["id"] == identifiant:
            return enigme
    return {}


def _normaliser(texte):
    texte = texte.strip().lower()
    accents = "àâäéèêëîïôöùûüÿç"
    sans_accents = "aaaeeeeiioouuuyc"
    for i in range(len(accents)):
        texte = texte.replace(accents[i], sans_accents[i])
    return texte


def enigme_logique(detective):
    enigme = _charger_enigme("E01")
    print("\n--- ÉNIGME LOGIQUE ---")
    print(enigme["question"])
    tentatives = 3
    while tentatives > 0:
        code = input("Code (3 chiffres) : ").strip()
        if code == enigme["reponse"]:
            print("Bien vu ! Le voyant passe au vert.")
            detective["score"] = detective["score"] + 10
            return True
        tentatives = tentatives - 1
        if tentatives > 0:
            print(f"Code refusé ({tentatives} tentative(s) restante(s)). Indice : {enigme['indice']}")
    print("Code refusé. Vous forcez la porte avec un pied-de-biche (-10 points).")
    detective["score"] = detective["score"] - 10
    return False


def mots_cles(detective):
    enigme = _charger_enigme("E02")
    print("\n--- RECHERCHE DE MOTS-CLÉS ---")
    print("Contenu du registre (clé USB trouvée dans le bureau de la sécurité) :")
    print(f" « {enigme['texte']} »")
    print("Quel mot-clé revient le plus souvent dans ce registre ?")
    tentatives = 3
    while tentatives > 0:
        mot = input("Mot-clé : ")
        if _normaliser(mot) == _normaliser(enigme["reponse"]):
            print("Exact. Ce détail confirme plusieurs présences.")
            detective["score"] = detective["score"] + 10
            return True
        tentatives = tentatives - 1
        detective["score"] = detective["score"] - 2
        if tentatives > 0:
            print(f"Ce n'est pas ce mot (-2 points, {tentatives} tentative(s) restante(s)). Indice : {enigme['indice']}")
    print(f"Ce n'est pas ce mot (-2 points). Le mot-clé était « {enigme['reponse']} ».")
    return False


def incoherence(detective, verite):
    enigme = _charger_enigme("E03")
    version = {}
    for v in enigme["versions"]:
        if v["type"] == verite["type_affaire"]:
            version = v
    if version == {}:
        return False
    print("\n--- DÉTECTION D'INCOHÉRENCES ---")
    print(version["question"])
    for lettre in version["choix"]:
        print(f"  {lettre}. {version['choix'][lettre]}")
    tentatives = 3
    while tentatives > 0:
        choix = input("Votre choix (A, B ou C) : ").strip().upper()
        if choix not in version["choix"]:
            print("Choix invalide : tapez A, B ou C.")
        elif choix == version["bonne_reponse"]:
            print("Incohérence identifiée : vous savez désormais interpréter ces éléments.")
            detective["score"] = detective["score"] + 10
            return True
        else:
            tentatives = tentatives - 1
            detective["score"] = detective["score"] - 3
            if tentatives > 0:
                print(f"Ce n'est pas la bonne explication (-3 points, {tentatives} tentative(s) restante(s)).")
    print(f"Ce n'est pas la bonne explication (-3 points). La bonne réponse était "
          f"{version['bonne_reponse']}. {version['choix'][version['bonne_reponse']]}")
    return False
