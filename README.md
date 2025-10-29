# 🐝 Simulation Abeilles vs Frelons - Guide pour Enfants

## 🎯 Contexte et Objectif

Bienvenue dans le monde fascinant de la programmation écologique ! Tu vas créer ta propre simulation où des **abeilles jaunes** 🐝 et des **frelons rouges** 🐛 vivent, bougent et interagissent dans un monde virtuel. 

Cette simulation s'inspire du fameux modèle **Wa-Tor** (Water-Torus), un programme informatique créé pour étudier comment évoluent les populations d'animaux dans la nature. Ici, nous avons adapté le concept avec des abeilles et des frelons !

**Le but principal :** Programmer un écosystème vivant où :
- 🐝 Les **abeilles** se déplacent paisiblement dans le "ciel" (représenté par des cases bleues)
- 🐛 Les **frelons** sont des prédateurs qui chassent et mangent les abeilles
- 🌍 Tout se déroule sur une **grille** (comme un jeu de plateau géant)
- ⏰ Le temps avance automatiquement, et à chaque instant, tous les animaux bougent selon leurs règles

**Pourquoi c'est passionnant ?** Tu vas découvrir comment des règles simples peuvent créer des comportements complexes ! Parfois les abeilles prolifèrent, parfois les frelons dominent, et parfois un équilibre s'installe. C'est de la vie artificielle complexe !

## 🏗️ Ce que tu vas apprendre

À travers ce projet, tu vas maîtriser plusieurs concepts fondamentaux de la programmation :

- **🎮 Programmation orientée objet** : Créer des "objets" qui représentent des éléments de ton monde
- **🔄 Boucles et logique** : Faire répéter des actions à ces objets et leur faire prendre des décisions automatiquement
- **🎨 Interface graphique** : Afficher des couleurs et des formes à l'écran avec Pygame
- **🧠 Algorithmes** : Programmer des comportements intelligents (déplacement, chasse, survie)
- **⚡ Gestion du temps** : Créer une petite animation qui se met à jour en temps réel
- **🔧 Débogage** : Apprendre à tester et corriger ton code quand ça ne marche pas comme prévu

**Bonus :** Tu comprendras aussi comment fonctionnent les simulations scientifiques utilisées pour étudier la nature !

## 📋 Instructions étape par étape

### Étape 1 : Préparer ton environnement de travail

**🎯 Objectif :** Nous allons commencer par importer les outils Python nécessaires et définir les paramètres de base de la simulation.
Comme nous allons faire des dessins et que nous avons besoin de générer des nombres aléatoires, nous allons importer les modules `pygame` et `random`. Ensuite, on va définir quelques constantes importantes pour notre simulation, comme la taille de la grille et le nombre initial d'abeilles et de frelons.

```python
import pygame  # Pour créer des fenêtres et dessiner à l'écran
import random  # Pour générer des nombres aléatoires (déplacements, positions...)

# Définir les constantes (comme les réglages du jeu)
TAILLE_GRILLE = 128          # Notre monde fera 128x128 cases (16 384 cases au total !)
NOMBRE_ABEILLES = 50         # 50 abeilles occuperont la grille au début
NOMBRE_FRELONS  = 30          # 30 frelons occuperont la grille au début

# Calculer la taille de la fenêtre automatiquement
FENETRE_LARGEUR = (800 // TAILLE_GRILLE) * TAILLE_GRILLE  # Largeur ajustée
FENETRE_HAUTEUR = (600 // TAILLE_GRILLE) * TAILLE_GRILLE  # Hauteur ajustée
```

**🤔 Pourquoi ces valeurs ?**
- **128x128** : Assez grand pour voir des comportements complexes, mais pas trop pour que ça reste rapide
- **50 abeilles et 30 frelons** : Un bon équilibre pour commencer, assez d'animaux pour voir des interactions
- **Fenêtre ajustée** : On s'assure que chaque case aura une taille entière en pixels

Maintenant que nous avons défini les constantes de notre monde, nous allons commencer par créer une fenêtre et faire notre premier dessin.
Pour cela, nous allons utiliser Pygame pour ouvrir une fenêtre et colorier le fond en blanc. Nous allons aussi gérer les événements pour pouvoir fermer la fenêtre proprement quand l'utilisateur clique sur la croix.

```python
# Initialiser Pygame
pygame.init()

# Créer la fenêtre
fenetre = pygame.display.set_mode((FENETRE_LARGEUR, FENETRE_HAUTEUR))
pygame.display.set_caption("Simulation Abeilles vs Frelons") # Donner un titre à la fenêtre

# Boucle principale
while True:
    # Gérer les événements (fermeture de la fenêtre)
    for evenement in pygame.event.get():
        if evenement.type == pygame.QUIT:
            pygame.quit()
            exit()

    # Colorier le fond en blanc
    fenetre.fill((255, 255, 255))

    # Mettre à jour l'affichage
    pygame.display.flip()
```

### Étape 2 : Créer la classe Grille (le terrain de jeu)

**🎯 Objectif :** Pour gérer la grille, nous allons créer une classe qui représente notre monde en 2D avec toutes ses cases. Une classe `Grille` va nous aider à organiser tout ça. Une classe est un concept informatique qui permet de regrouper dans un même objet les informations (appelés aussi :**attributs**) et les différentes fonctionnalités (que l'on appelle aussi des **méthodes**) d'un objet. Pour être défini, un objet à besoin de pouvoir être construit, ce qui implique qu'il doit avoir une méthode qui décrit les étapes de la construction de l'objet, ce que l'on nomme le **constructeur**. En python, cela se fait avec la méthode spéciale `__init__`. C'est la seule méthode spéciale que nous avons besoin de définir pour notre classe. Pour le reste, nous allons simplement lister les fonctionnalités dont nous avons besoin. Pour le moment, nous voulons simplement créer la grille, y mettre les abeilles et les frelons, et pouvoir accéder à la grille depuis l'extérieur de la classe. La définition de toutes ces fonctionnalités nous donne le code suivant. À vous de le remplir !

```python
class Grille:
    # Les différents types de cases (comme des constantes)
    CIEL = 0      # Case vide, représentée en bleu
    ABEILLE = 1   # Case occupée par une abeille, représentée en jaune
    FRELON = 2    # Case occupée par un frelon, représentée en rouge

    def __init__(self, largeur, hauteur):
        # À compléter : Créer une grille vide de la taille demandée
        pass

    def set_cellule(self, x, y, cellule):
        # À compléter : Placer quelque chose (abeille/frelon/ciel) à une position précise
        pass

    def get_cellule(self, x, y):
        # À compléter : Regarder ce qu'il y a à une position donnée
        pass

    def initialiser(self, nombre_abeilles, nombre_frelons):
        # À compléter : Placer des abeilles et frelons au hasard sur la grille au début
        pass
```

**🔧 Méthodes à programmer :**
Pour vous aider, voici un résumé des méthodes à implémenter dans la classe `Grille` :

1. **`__init__(self, largeur, hauteur)`** 
   - **Rôle :** Créer une grille vide de la taille demandée

2. **`set_cellule(self, x, y, cellule)`**
   - **Rôle :** Placer quelque chose (abeille/frelon/ciel) à une position précise

3. **`get_cellule(self, x, y)`**
   - **Rôle :** Regarder ce qu'il y a à une position donnée

6. **`initialiser(self, pourcentage_abeilles, pourcentage_frelons)`**
   - **Rôle :** Placer des abeilles et frelons au hasard sur la grille au début
   - **Méthode :** 
     1. Remplir toute la grille de CIEL
     2. Boucler et placer chaque abeille à une position aléatoire
     3. Faire pareil pour les frelons

Maintenent que tu as défini la classe Grille, tu peux l'utiliser pour créer une grille dans ta simulation et y placer des abeilles et des frelons au hasard.
Une fois que tu auras fait cela, tu pourras rajouter l'affichage de la grille dans ta boucle principale pour voir le résultat ! Attention, il te faudra aussi coder la méthode `afficher()` de la grille et l'appeler dans la boucle principale pour qu'elle se dessine à l'écran.

7. **`afficher(self, surface)`**
   - **Rôle :** Dessiner la grille avec les bonnes couleurs sur l'écran
   - **Technique :** Pour chaque case, dessiner un rectangle coloré
   - **Calcul de taille :** `largeur_case = largeur_écran / nombre_cases`

Maintenant que l'on peut créer une grille et y placer des animaux, il est temps de leur apprendre à se déplacer !

### Étape 3 : Créer la classe Simulation (les règles du jeu et le chef d'orchestre)

**🎯 Objectif :** Programmer l'intelligence artificielle de tes animaux ! Cette classe contient toute la logique qui fait que ta simulation semble vivante. Pour cela, nous allons coder une classe `Simulation`.
Cette classe va gérer les déplacements des abeilles et des frelons selon des règles simples mais efficaces. Chaque type d'animal aura son propre comportement.
Voici les règles dont on va avoir besoin :

**🐝 Règles détaillées pour les abeilles :**
- **Comportement :** Les abeilles sont paisibles, elles ne font que se déplacer tranquillement
- **Algorithme :**
  1. Regarder autour de soi (4 cases adjacentes)
  2. **SI** il y a des cases vides → choisir une au hasard et s'y déplacer
  3. **SINON** → rester sur place (patience !)

**🐛 Règles détaillées pour les frelons :**
- **Comportement :** Les frelons sont des prédateurs actifs qui chassent pour survivre
- **Algorithme (par ordre de priorité) :**
  1. Regarder autour de soi pour chercher des abeilles
  2. **SI** il y a des abeilles à côté → en choisir une au hasard et la "manger" (prendre sa place)
  3. **SINON SI** il y a des cases vides → s'y déplacer au hasard (exploration)
  4. **SINON** → rester sur place (attendre une opportunité)
- **Pourquoi cette hiérarchie ?** Manger est prioritaire sur explorer, sinon les frelons mourraient de faim !

On sait donc ce que l'on doit faire pour les déplacer les abeilles et les frelons. Pour gérer au mieux tous les comportements des animaux et les étapes de mises à jour, nous allons créer une classe `Simulation` qui contiendra toutes les méthodes nécessaires pour faire bouger les animaux selon leurs règles.

```python
class Simulation:
    def __init__(self, grille):
        self.grille = grille
    
    def deplacer_abeille(self, x, y, grille):
        """
        Déplace une abeille selon ses règles de comportement
        
        Paramètres:
        - x, y : position actuelle de l'abeille
        - grille : la grille de jeu pour vérifier les cases voisines
        """
        pass
    
    def deplacer_frelon(self, x, y, grille):
        """
        Déplace un frelon selon ses règles de comportement (chasse puis exploration)
        """
        pass
    
    def mettre_a_jour(self):
        """
        Met à jour TOUS les animaux de la grille en une seule fois
        """
       pass
```

C'est maintenant à vous de coder chacunes de ces méthodes ! Pour t'aider, tu as le droit de rajouter des attributs ou des méthodes supplémentaires si tu en ressens le besoin, y compris dans la classe `Grille`. Tu peux par exemple ajouter une méthode pour obtenir les positions des cases voisines d'une position donnée, ce qui te facilitera la tâche pour regarder ce qui se passe autour des animaux.

**Note :** une chose importante à ce demander est que se passe-t-il si une abeille ou un frelon sont sur le bord de la grille ? On pourrait se dire que les animaux sont bloqués. Et en effet, mais cela ne nous permettra pas de voir des comportements intéressants. Pour résoudre ce problème, nous allons faire en sorte que la grille n'ait pas de bords : quand un animal sort d'un côté, il réapparaît de l'autre (comme sur la surface d'une bouée). Cela peut paraître étrange, mais c'est une technique courante dans les simulations pour éviter les effets de gérer les comportement dans ces cas très spécifiques. Ainsi, si un animal est, par exemple, sur le bord gauche, donc en (0, y) et qu'il veut aller encore plus à gauche, il se retrouvera en réalité à droite, c'est-à-dire en (largeur-1, y). Pour cela, tu peux utiliser l'opérateur modulo `%` pour calculer les nouvelles coordonnées.

Une fois que tu auras codé ces méthodes, tu pourras appeler `mettre_a_jour()` dans ta boucle principale pour faire évoluer la simulation à chaque frame. Si tout fonctionne bien, tu devrais voir les abeilles et les frelons se déplacer à l'écran selon leurs règles respectives !

### Étape 4 : Gérer la reproduction et la mort

**🎯 Objectif :** Ajouter des mécanismes de reproduction pour les abeilles et de mort pour les frelons. Ajouter la consommation d'énergie pour les frelons.

Si vous avez réussi à faire bouger les abeilles et les frelons, félicitations ! 
Cependant, une simulation vivante ne serait pas complète sans des mécanismes de reproduction et de mort. Nous allons donc ajouter ces fonctionnalités pour rendre la simulation plus réaliste.
Pour ne pas se prendre la tête, nous allons commencer par des règles simples :
- **Abeilles :**
  - **Reproduction :** Si une abeille a survécu pendant un certain nombre de tours (par exemple 3), elle crée une nouvelle abeille dans une case vide adjacente (si possible). En fait, pour simplifier, on peut dire qu'à chaque fois qu'une abeille se déplace, si elle a atteint un certain âge, elle laisse une nouvelle abeille à l'endroit où elle se trouvait avant de bouger.
- **Frelons :**
  - **Mort :** Pour le frelon c'est la même chose, sauf qu'en plus de cela, chaque frelon a une énergie qui diminue à chaque tour. Si un frelon mange une abeille, son énergie augmente. Si l'énergie d'un frelon tombe à zéro, il meurt et la case sur laquelle il se trouve redevient vide (CIEL).

Pour prendre en compte ces nouvelles règles, nous allons créer une classe dédiée à la gestion du comportement des différents animaux. Au lieu d'avoir simplement trois valeurs dans la classe `Grille`, nous allons avoir une classe `Cellule` qui va représenté le contenu d'une cellule et gérer à la fois le cicle de reproduction des animaux ainsi que leur mort. Les fonctionnalités de cette classe sont donc `manger` (pour les frelons) et `reproduire` pour tout ce qui n'est pas CIEL. La classe `Cellule` a donc la forme suivante :

```python
class Cellule:
    CIEL = 0
    ABEILLE = 1
    FRELON = 2

    def __init__(self, type_cellule):
        pass

    def reproduire(self) -> Cellule:
        """Tentative de reproduction de la cellule. Si le décompte atteint zéro, une nouvelle cellule est créée, sinon on crée une cellule ciel."""
        pass

    def maj_reproduction(self):
        """Met à jour le décompte de reproduction."""
        pass

    def maj_energie(self):
        """Met à jour l'énergie du frelon."""
        pass

    def manger(self):
        pass
```

À vous donc de coder cette classe et de l'utiliser dans votre précédent code pour que votre simulation soit plus "réaliste".

### Étape 5 : Créer la classe Interface (l'affichage et l'interaction)

**🎯 Objectif :** Gérer tout ce qui concerne l'affichage à l'écran et l'interaction avec l'utilisateur.

Jusqu'ici, nous avons un petit outil de simulation qui gère la logique interne (grille, animaux, déplacements). Maintenant, il est temps de créer une interface graphique pour afficher tout ça joliment à l'écran et permettre à l'utilisateur d'interagir avec la simulation. On sait déjà comment faire en sorte de quitter le programme proprement quand l'utilisateur clique sur la croix rouge. Mais ce n'est pas suffisant.
Une chose qu'il manque à notre simulation est une interface graphique qui affiche la grille et les animaux à l'écran, et qui gère les interactions avec l'utilisateur, comme pouvoir mettre en pause la simulation ou réinitialiser la grille, tout cela en pouvant cliquer sur des boutons.
Pour cela, nous allons créer plusieurs classes. La première qui va nous intéresser est la classe `ImageBouton`. L'idée de cette classe est de dessiner une image de bouton cliquable à l'écran et de faire en sorte qu'on puisse détecter quand l'utilisateur clique dessus, puis d'effectuer une action en conséquence. Pour que cette classe soit réutilisable, nous allons lui passer en paramètre l'image à afficher, la position du bouton, et une fonction à appeler quand le bouton est cliqué.

```python
from typing import Callable # Pour indiquer qu'un paramètre est une fonction

class ImageBouton:
    def __init__(self, x, y, largeur, hauteur, location, action :Callable):
        pass

    def dessiner(self, surface): # Dessine le bouton à l'écran
        pass

    def est_clique(self, position) -> bool:
        pass
    
    def gerer_clic(self, position):
        if self.est_clique(position):
            self.action()

```

Cette classe `ImageBouton` a l'avantage de pouvoir être utilisée pour créer différents boutons avec différentes images et actions. Par exemple, on pourrait créer un bouton "Pause" qui met en pause la simulation, un bouton "Play" qui la reprend, un bouton "Reset" qui réinitialise la grille, etc.
Nous allons d'ailleurs utiliser dans la classe `Interface` pour gérer tous les aspects graphiques et interactifs de notre simulation. Cette classe va contenir une liste de boutons, gérer leur affichage, et détecter les clics de l'utilisateur pour déclencher les actions associées.
L'interface va aussi s'occuper d'afficher la grille de la simulation à l'écran, en utilisant la méthode `afficher()` de la classe `Grille`. Voici un squelette de la classe `Interface` :

```python
class Interface:
    def __init__(self, width, height):
        self.width   = width
        self.height  = height
        self.screen  = pygame.display.set_mode((self.width, self.height))
        self.buttons = []
        pygame.display.set_caption("Abeilles VS Frelons")

    def initialiser_bouttons(self, simulation : Simulation):
        bouton_stop        = ImageBoutton(10, 10, 50, 50, "images/stop.png", simulation.arret)
        bouton_play        = ImageBoutton(70, 10, 50, 50, "images/play.png", simulation.play)
        bouton_recommencer = ImageBoutton(130, 10, 50, 50, "images/reset.png", simulation.recomencer)
        bouton_accelerer   = ImageBoutton(190, 10, 50, 50, "images/accelerate.png", accelerer_fps)
        bouton_ralentir    = ImageBoutton(250, 10, 50, 50, "images/decelerate.png", ralentir_fps)
        self.buttons.append(bouton_stop)
        self.buttons.append(bouton_play)
        self.buttons.append(bouton_recommencer)
        self.buttons.append(bouton_accelerer)
        self.buttons.append(bouton_ralentir)

    def afficher_boutons(self, xshift=0, yshift=0):
        surface_boutons = pygame.Surface((self.width - xshift, self.height - yshift))
        surface_boutons.fill((255, 255, 255))
        # À vous d'afficher les boutons sur la surface que l'on vient de créer

    def decalage_boutons(self):
        return min(self.width, self.height), 0

    def gerer_evenements(self):
        pass
    
    def afficher(self, simulation : Simulation):
        pass

```

Tu peux maintenant compléter les différentes méthodes de la classe `Interface` pour gérer l'affichage des boutons, la gestion des clics, et l'affichage de la grille de la simulation. N'oublie pas d'appeler ces méthodes dans ta boucle principale pour que tout fonctionne correctement ! N'oublie pas aussi de bien t'assurer que les images des boutons sont présentes et de les placer dans un dossier `images` à côté de ton script Python !

### Étape 6 : Soyez maître de votre environnement !

**🎯 Objectif :** Pouvoir changer la taille de la grille, le nombre de frelons/abeilles, etc.

L'idée est maintenant de pouvoir changer la taille de la fenêtre pour voir ce qu'il se passe si on décide de regarder un monde plus grand. Pour cela il va nous falloir jouer avec les constantes de l'environnements. On se propose donc de gérer cela avec des curseurs (aussi appelés sliders). L'idée est de fixer une valeur minimale et maximale pour chaque paramètre et de permettre à l'utilisateur de pouvoir changer ces paramètres entre les simulations.
Quand l'utilisateur cliquera sur le bouton réinitialiser, on mettra à jour les paramètres et on créera une nouvelle grille avec les nouveaux paramètres. Pour vous aider, voici un exemple de code pour la classe sliders. À vous de l'utiliser pour pouvoir faire varier vos paramètres de simulations.

```python
class Slider:
    def __init__(self, x, y, largeur, hauteur, min_value, max_value, valeur_initiale, modificateur :Callable):
        self.rect = pygame.Rect(x, y, largeur, hauteur) # Représente le curseur
        self.min_value    = min_value
        self.max_value    = max_value
        self.valeur       = valeur_initiale
        self.modificateur = modificateur
        self.dragging     = False

    def dessiner(self, surface):
        pass

    def gerer_evenement(self, evenement, decalage=(0,0)):
        if evenement.type == pygame.MOUSEBUTTONDOWN:
            pass
        elif evenement.type == pygame.MOUSEBUTTONUP:
            pass
        elif evenement.type == pygame.MOUSEMOTION:
            pass
```

Une fois que vous avez codé cette classe, utilisez là pour faire varier la taille de la grille ainsi que le nombre de frelons ou d'abeilles au début de la simulation. Observez vous des comportements en particulier ?

## Idées d'amélioration

Maintenant que vous avez une simulation de vie artificielle avec de jolis effets, vous pouvez essayer de l'améliorer pour explorer encore plus de situations particulières.
Voici quelques idées.

### 📊 Niveau 1 : Statistiques et graphiques
**Concept :** Afficher des données sur l'évolution des populations
- Compter abeilles et frelons à chaque frame
- Afficher les nombres dans la fenêtre avec `pygame.font`
- **Bonus :** Créer un graphique simple de l'évolution temporelle
- **Super bonus :** Sauvegarder les données dans un fichier CSV

### 🌍 Niveau 2 : Améliorations du monde
**Concept :** Rendre l'environnement plus complexe
- **Obstacles :** Ajouter des "rochers" que personne ne peut traverser
- **Zones spéciales :** Des zones où les abeilles se reproduisent plus vite
- **Migration :** Les animaux ont tendance à se diriger vers certaines zones
- **Saisons :** Changer les règles selon le "temps" (hiver = moins de reproduction)

### 🧬 Niveau 3 : Évolution et génétique
**Concept :** Les animaux ont des caractéristiques héréditaires
- **Vitesse :** Certains animaux bougent plus souvent que d'autres
- **Reproduction :** Certaines abeilles se reproduisent plus vite
- **Efficacité :** Certains frelons sont meilleurs chasseurs
- **Hérédité :** Les bébés héritent des caractéristiques des parents
- **Sélection naturelle :** Les plus adaptés survivent et transmettent leurs gènes

### 🎯 Défis de programmation avancés
1. **Performance :** Optimiser pour gérer 1000x1000 cases
2. **Intelligence artificielle :** Frelons qui "apprennent" les meilleurs trajets

## 🤔 Questions pour t'aider à déboguer

**🐛 Problèmes courants et solutions :**

### "Ma grille ne s'affiche pas !"
- ✅ As-tu appelé `pygame.display.flip()` après avoir dessiné ?
- ✅ As-tu bien initialisé pygame avec `pygame.init()` ?
- ✅ La taille des cellules est-elle correcte ? (pas 0 ou négative)
- ✅ Les couleurs sont-elles bien définies ?

### "Les animaux ne bougent pas !"
- ✅ La méthode `mettre_a_jour()` est-elle appelée dans la boucle principale ?
- ✅ Les règles de déplacement sont-elles bien programmées ?
- ✅ Y a-t-il des cases libres où se déplacer ?
- ✅ Utilises-tu bien `random.choice()` pour les choix aléatoires ?

### "Tout va trop vite ou trop lentement !"
- ✅ Ajuste la valeur dans `horloge.tick(60)` (plus petit = plus lent)
- ✅ Vérifie que tu ne fais pas bouger les animaux plusieurs fois par frame

### "Les animaux disparaissent mystérieusement !"
- ✅ Vérifies-tu bien qu'une cellule contient un animal avant de le déplacer ?
- ✅ N'oublies-tu pas de vider l'ancienne case après un déplacement ?
- ✅ Les coordonnées des voisins sont-elles correctes (gestion des bords) ?

### "J'ai des erreurs de coordonnées !"
- ✅ Souviens-toi: `grille[y][x]` et pas `grille[x][y]` !
- ✅ Les coordonnées vont de 0 à taille-1, pas de 1 à taille
- ✅ Utilise `%` (modulo) pour gérer les bords torique : `(x+1) % largeur`

**🔍 Techniques de débogage :**
```python
# Ajouter des prints pour suivre ce qui se passe
print(f"Déplacement de l'abeille de ({x},{y}) vers ({nx},{ny})")

# Compter les animaux pour vérifier qu'ils ne disparaissent pas
abeilles, frelons = simulation.compter_populations()
print(f"Populations: {abeilles} abeilles, {frelons} frelons")

# Vérifier le contenu d'une case spécifique
print(f"Case (10,10) contient : {grille.get_cellule(10, 10)}")
```

## 🎯 Résultat attendu et critères de réussite

### 🏆 Ta simulation réussie devrait montrer :

**🖼️ Visuellement :**
- Une fenêtre avec un carré coloré représentant ton monde
- Des **points bleus** (ciel vide) qui occupent la majorité de l'espace
- Des **points jaunes** (abeilles) qui se déplacent de manière apparemment aléatoire
- Des **points rouges** (frelons) qui semblent "poursuivre" et faire disparaître les abeilles
- Une **animation fluide** à 60 FPS (pas de saccades)

**📈 Comportements observables :**
- **Phase d'exploration** : Au début, les animaux explorent le territoire
- **Phase de contact** : Les frelons commencent à rencontrer et manger des abeilles
- **Évolution des populations** : 
  - Parfois les frelons mangent toutes les abeilles puis meurent de faim
  - Parfois un équilibre dynamique s'installe
  - Parfois les abeilles fuient dans des zones et survivent

**Bon codage, et que la force des algorithmes soit avec toi ! 🚀✨**
