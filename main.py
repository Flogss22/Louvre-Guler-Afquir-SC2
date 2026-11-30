import time

from jeu import debuter_enquete


def titre():
    print("=" * 62)
    print("              LE MYSTÈRE DU LOUVRE")
    print("        Enquête policière interactive en Python")
    print("=" * 62)
    print("Paris, une nuit de mars. Quatre bijoux disparaissent de la")
    print("Galerie d'Apollon. Le musée fait appel à vous.")
    print("=" * 62)


def main():
    nom = ""
    while nom == "":
        nom = input("Entrez votre nom, détective : ").strip()
    detective = {
        "nom": nom,
        "chapitre": 1,
        "score": 0,
        "suspects_identifies": [],
        "indices_trouves": []
    }
    titre()
    time.sleep(1)
    print(f"\nL'enquête commence, détective {nom}.\n")
    time.sleep(1)
    debuter_enquete(detective)


if __name__ == "__main__":
    main()
