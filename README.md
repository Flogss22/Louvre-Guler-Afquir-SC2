# Le Mystère du Louvre

Jeu d'enquête policière textuel en Python, jouable dans le terminal. Le détective enquête sur la disparition de quatre bijoux de la Galerie d'Apollon. Le coupable, l'éventuel complice et le type d'affaire changent à chaque partie.

## Lancer le jeu

Depuis la racine du projet :

```bash
python3 main.py
```

## Organisation

- `main.py` : saisie du nom du détective et lancement
- `jeu.py` : génération de l'affaire et enchaînement des chapitres
- `enquete.py` : interrogatoires
- `personnages.py` : visiteurs et employés
- `indices.py` : indices et scores de suspicion
- `mini_jeux.py` : les quatre mini-jeux
- `sauvegarde.py` : sauvegarde et reprise d'une partie
- `utils.py` : lecture/écriture des fichiers et tri
- `data/` : fichiers JSON du jeu

## Règles

L'enquête se déroule en six chapitres : découverte du vol, inspection de la scène, interrogatoires, analyse des indices, reconstitution chronologique et accusation finale. La partie est sauvegardée à la fin de chaque chapitre et peut être reprise au lancement suivant.

Les types d'affaire possibles sont `voleur_unique`, `voleur_complice`, `mise_en_scene` et `faux_vol`.
