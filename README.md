# Pyxel Push

## Description
Le but du jeu est de pousser toutes les caisses sur les cibles. Le joueur ne peut
pousser qu'une caisse à la fois et ne peut jamais en tirer. Il existe 3 niveaux et des difficultés différent.
Pyxel Push est un jeu de type sokoban developpé en Python avec la bibliotheque pyxel.

## Installation et lancement
1. Installer Python : https://www.python.org/downloads/  
2. Installer Pyxel : `python -m pip install pyxel`
3. Lancer le jeu : `python main.py`

Les niveaux sont dans le dossier `niveaux/` (`level1.txt`, `level2.txt`, `level3.txt`),
qui doit rester a côté de `main.py`.

## Commandes
| Touche | Action |
|---|---|
| ↑ ↓ ← → | Déplacer le joueur / pousser une caisse |
| R | Recommencer le niveau |
| Échap | Quitter le jeu |

## Représentation interne des niveaux
Chaque niveau est lu depuis un fichier .txt, au format standard Sokoban

Chaque niveau est lu depuis un fichier .txt, au format standard Sokoban
(`#` mur, espace sol, `.` cible, `$` caisse, `*` caisse sur cible, `@` joueur, `+` joueur sur cible).

Le niveau est ensuite séparé en deux parties :
- **Le decor**, qui ne bouge jamais, est ranger dans `self.grille` : une liste de listes
  de caractères (une liste par ligne). Elle ne contient que les murs et le sol.
- **Les éléments du jeu** sont rangés sous forme de positions `(x, y)` :
  `self.joueur` pour le joueur, `self.caisses` pour la liste des caisses
  et `self.cibles` pour la liste des cibles.

## Groupe
- Tristan
- Lydie
- Dylan
