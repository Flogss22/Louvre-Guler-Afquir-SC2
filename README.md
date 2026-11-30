Le Mystère du Louvre

Jeu d'enquête policière en Python qui se joue dans le terminal. On joue un détective qui doit retrouver qui a volé quatre bijoux dans la Galerie d'Apollon du Louvre. A chaque nouvelle partie le type d'affaire, le coupable et le complice changent.

Contributeurs : Guler et Afquir, groupe SC2.

Installation : cloner le dépôt avec git clone https://github.com/Flogss22/Louvre-Guler-Afquir-SC2.git puis aller dans le dossier. Il faut seulement Python 3, aucune bibliothèque à installer.

Utilisation : lancer python3 main.py depuis la racine du projet, entrer son nom puis suivre les instructions.

Fonctionnalités : génération aléatoire de l'affaire, gestion des suspects, interrogatoires, découverte et analyse des indices, mini-jeux, six chapitres, sauvegarde et reprise de l'enquête, accusation finale.

Journal de bord :
Étape 1 : création de la structure du projet, des modules utils, personnages, sauvegarde, main et du chapitre 1 de jeu.

Répartition des tâches : à compléter.

Tests :
Le nom du détective ne peut pas être vide.
La génération d'une affaire a été testée plusieurs fois : le total des bijoux fait bien 20600000 euros, les scores de départ sont entre 5 et 30, il n'y a pas de coupable dans un faux vol, un complice seulement dans un vol avec complice et un visiteur piégé seulement dans une mise en scène.
La sauvegarde et la reprise fonctionnent : on reprend au bon chapitre avec le même scénario.

Bugs connus : aucun pour l'instant.
