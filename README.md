# Mon projet – Jeu de course 2D

Ce projet consiste à développer un jeu de course de voitures en 2D, inspiré de Mario Kart et de Trackmania, en utilisant Python et la bibliothèque Pygame.

Le jeu permet à deux joueurs de contrôler leurs voitures sur différents types de terrains. L'objectif est de terminer la course en franchissant tous les checkpoints avant de passer la ligne d'arrivée. 

Le jeu comprend plusieurs fonctionnalités :
- Le déplacement des voitures : accélération, freinage et direction.
- Un système de dérapage (drift) avec gestion de la vitesse, de l'inertie et des frottements.
- Plusieurs types de terrains : route, herbe, terre et glace.
- Des checkpoints à franchir avant d'atteindre la ligne d'arrivée.
- Des blocs de boost permettant d'augmenter l'accélération des voitures.
- Une interface graphique affichant le circuit et les voitures.
- Un système de course permettant de gérer la progression des joueurs.

## Prérequis

- Python 3
- pip
- Pygame

## Installation

1. Cloner le dépôt :
    ```sh
    git clone url_de_mon_projet.git
    ```

2. Créer un environnement virtuel :
    ```sh
    python -m venv venv
    ```
3. Activer l'environnement virtuel :

    Sous Windows :
    ```sh
    venv\Scripts\activate
    ```

    Sous macOS / Linux :
    ```sh
    source venv/bin/activate
    ```
4. Installer les dépendances :
    ```sh
    pip install -r requirements.txt
    ```

## Utilisation

Pour lancer le jeu, exécuter la commande suivante :

```sh
python main.py
```


## Commandes du jeu

| Action | Joueur 1 | Joueur 2 |
|---|---|---|
| Accélérer | Z / W | Flèche du haut |
| Freiner / Reculer | S | Flèche du bas |
| Tourner à gauche | Q / A | Flèche de gauche |
| Tourner à droite | D | Flèche de droite |


## Contributrices 
-Elina
-Luna
-Savvianna

### Contributions

- **Elina** : réalisation de la Game View, mise en place des checkpoints et création de la ligne d'arrivée (Finish Line). Elle a également utilisé ChatGPT comme aide pour comprendre et utiliser les différentes fonctions de Pygame, notamment `blit()` et `pygame.draw.rect()`, ainsi que pour travailler sur les polices d'écriture (fonts) et les couleurs de l'interface.

- **Savvianna** : réalisation du Game Controller, création des blocs de boost et des commentaires. Elle a utilisé ChatGPT pour comprendre le code fourni au début du projet, obtenir de l'aide pour l'installation de Pygame et ajouter dans `road_tile` l'affichage d'un « B » blanc lorsqu'une case correspond à un boost.

- **Luna** : réalisation du Game Model et développement de la dynamique de la voiture. Elle a utilisé ChatGPT pour :
  - Comprendre la syntaxe Python et le fonctionnement du code existant.
  - Comprendre les principes de vitesse, d'inertie, de frottement et de dérapage (drift) pour la classe `Car`.
  - Comprendre la transmission des informations sur le type de terrain entre `GameModel` et `Car`.
  - Identifier et analyser les erreurs dans le code, notamment en comparant ses modifications avec celles d'Elina et des autres membres du groupe, afin de vérifier leur compatibilité et de détecter d'éventuelles erreurs.
  - Comprendre l'utilisation de GitHub, notamment les branches, les Pull Requests et les opérations de merge.
