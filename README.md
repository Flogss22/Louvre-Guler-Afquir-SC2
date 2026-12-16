Le Mystère du Louvre

Jeu d'enquête policière en Python qui se joue dans le terminal. On joue un détective qui doit retrouver qui a volé quatre bijoux dans la Galerie d'Apollon du Louvre. A chaque nouvelle partie le type d'affaire, le coupable et le complice changent.

Installation : cloner le dépôt avec git clone https://github.com/Flogss22/Louvre-Guler-Afquir-SC2.git puis aller dans le dossier.

Utilisation : lancer python3 main.py depuis le dossier, entrer son nom puis suivre les instructions.

Fonctionnalités : génération aléatoire de l'affaire, gestion des suspects, interrogatoires, découverte et analyse des indices, mini-jeux, six chapitres, sauvegarde et reprise de l'enquête, accusation finale.

Journal de bord :
Étape 1 : création de la structure du projet, des modules utils, personnages, sauvegarde, main et du chapitre 1 de jeu.
Étape 2 : module indices (indices disponibles selon le type d'affaire, personnes accusées ou innocentées par chaque indice, calcul des scores de suspicion), énigme du code de la salle des caméras et chapitre 2. Au début les chapitres étaient rangés dans une liste de fonctions, on l'a remplacée par des if/elif pour rester sur ce qu'on a vu en cours.
Étape 3 : module enquete (recherche d'un personnage par son code, interrogatoires avec un témoignage et une micro-attitude), mini-jeu des mots-clés et chapitre 3.

Répartition des tâches : à compléter.

Tests :
Le nom du détective ne peut pas être vide.
La génération d'une affaire a été testée plusieurs fois : le total des bijoux fait bien 20600000 euros, les scores de départ sont entre 5 et 30, il n'y a pas de coupable dans un faux vol, un complice seulement dans un vol avec complice et un visiteur piégé seulement dans une mise en scène.
La sauvegarde et la reprise fonctionnent : on reprend au bon chapitre avec le même scénario.
Énigme du code : la bonne réponse est acceptée même avec des espaces autour et donne 10 points. Après trois erreurs la porte est forcée, on perd 10 points mais l'enquête continue.
Mots-clés : la réponse est acceptée avec ou sans accents et majuscules (reserves, RÉSERVES). Chaque erreur enlève 2 points et après trois erreurs le bon mot est affiché.
Un indice n'est jamais ajouté deux fois, et un indice qui n'existe pas pour le type d'affaire n'est pas ajouté (par exemple I02 dans un faux vol).
Interrogatoires : un code inconnu affiche un message et on peut retaper, aide affiche les codes, interroger deux fois la même personne ne donne les 5 points qu'une fois. Le témoignage vient bien de la version coupable ou innocente selon le scénario.
Les scores de suspicion restent toujours entre 0 et 100.

Bugs connus : aucun pour l'instant.
