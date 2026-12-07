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
