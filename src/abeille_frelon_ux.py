import pygame
import random
from typing import List, Tuple, Callable

TAILLE_GRILLE = 128
POURCENTAGE_ABEILLES = 0.2
POURCENTAGE_FRELONS = 0.05
WINDOW_WIDTH, WINDOW_HEIGHT = (1200//TAILLE_GRILLE)*TAILLE_GRILLE, (800//TAILLE_GRILLE)*TAILLE_GRILLE
REPRODUCTION_ABEILLE = 3  # Nombre de cycles avant qu'une abeille puisse se reproduire
REPRODUCTION_FRELON = 10  # Nombre de cycles avant qu'un frelon puisse se reproduire
ENERGIE_FRELON = 10  # Énergie initiale pour les frelons
FPS = 30  # Nombre de frames par seconde

def accelerer_fps():
    global FPS
    FPS = 10000000000000

def ralentir_fps():
    global FPS
    FPS = 1
    print(FPS)

class Cellule:
    CIEL = 0
    ABEILLE = 1
    FRELON = 2

    def __init__(self, type_cellule):
        self.decompte_reproduction = 0  # Temps avant la prochaine reproduction possible
        self.type_cellule          = type_cellule
        self.energie               = 0  # Énergie pour les frelons, non utilisée pour les abeilles
        if type_cellule == Cellule.ABEILLE:
            self.decompte_reproduction = REPRODUCTION_ABEILLE
        elif type_cellule == Cellule.FRELON:
            self.decompte_reproduction = REPRODUCTION_FRELON
            self.energie = ENERGIE_FRELON

    def reproduire(self):
        """Tentative de reproduction de la cellule. Si le décompte atteint zéro, une nouvelle cellule est créée, sinon on crée une cellule ciel."""
        if self.decompte_reproduction == 0:
            self.decompte_reproduction = 5  # Réinitialiser le décompte
            return Cellule(self.type_cellule)  # Retourner une nouvelle cellule
        return Cellule(Cellule.CIEL)  # Retourner une cellule ciel

    def maj_reproduction(self):
        """Met à jour le décompte de reproduction."""
        if self.type_cellule != Cellule.CIEL and self.decompte_reproduction > 0:
            self.decompte_reproduction -= 1

    def maj_energie(self):
        """Met à jour l'énergie du frelon."""
        if self.type_cellule == Cellule.FRELON:
            self.energie -= 1  # Le frelon perd de l'énergie à chaque cycle
            if self.energie <= 0:
                self.type_cellule = Cellule.CIEL  # Le frelon meurt et devient ciel
                self.energie = 0
                self.decompte_reproduction = 0

    def manger(self):
        """Le frelon mange une abeille et regagne de l'énergie."""
        if self.type_cellule == Cellule.FRELON:
            self.energie = ENERGIE_FRELON  # Regagne de l'énergie en mangeant

    def maj(self):
        """Met à jour la cellule (énergie et reproduction)."""
        self.maj_energie()
        self.maj_reproduction()

    def est_abeille(self):
        return self.type_cellule == Cellule.ABEILLE

    def est_frelon(self):
        return self.type_cellule == Cellule.FRELON
    
    def est_ciel(self):
        return self.type_cellule == Cellule.CIEL

class Grille:
    def __init__(self, largeur, hauteur):
        self.largeur = largeur
        self.hauteur = hauteur
        self.grille = [[None for _ in range(largeur)] for _ in range(hauteur)]

    def set_cellule(self, x, y, cellule):
        self.grille[y][x] = cellule

    def get_cellule(self, x, y):
        return self.grille[y][x]
    
    def get_voisins(self, x, y):
        """Retourne ule == Cellule.FRELON:
            self.decomsles coordonnées des cellules voisines (haut, bas, gauche, droite)."""
        voisins = []
        voisins.append(((x + self.largeur - 1) % self.largeur, y))  # Gauche
        voisins.append(((x + 1) % self.largeur, y))  # Droite
        voisins.append((x, (y + self.hauteur - 1) % self.hauteur))  # Haut
        voisins.append((x, (y + 1) % self.hauteur))  # Bas
        return voisins
    
    def get_voisins_si(self, x, y, cellule_type):
        """Retourne les coordonnées des cellules voisines d'un type donné."""
        voisins_specifiques = []
        for nx, ny in self.get_voisins(x, y):
            if self.get_cellule(nx, ny).type_cellule == cellule_type:
                voisins_specifiques.append((nx, ny))
        return voisins_specifiques
    
    def get_voisins_libres(self, x, y):
        """Retourne les coordonnées des cellules voisines libres (CIEL)."""
        return self.get_voisins_si(x, y, Cellule.CIEL)

    def initialiser(self, pourcentage_abeilles, pourcentage_frelons):
        """Initialise la grille avec des abeilles et des frelons selon les pourcentages donnés."""
        for y in range(self.hauteur):
            for x in range(self.largeur):
                self.grille[y][x] = Cellule(Cellule.CIEL)
        total_cells = self.largeur * self.hauteur
        num_abeilles = int(total_cells * pourcentage_abeilles)
        num_frelons = int(total_cells * pourcentage_frelons)

        # Placer les abeilles
        for _ in range(num_abeilles):
            x = random.randint(0, self.largeur - 1)
            y = random.randint(0, self.hauteur - 1)
            self.grille[y][x] = Cellule(Cellule.ABEILLE)

        # Placer les frelons
        for _ in range(num_frelons):
            x = random.randint(0, self.largeur - 1)
            y = random.randint(0, self.hauteur - 1)
            self.grille[y][x] = Cellule(Cellule.FRELON)

    def afficher(self, surface :pygame.Surface):
        """Affiche la grille sur la surface donnée."""
        cell_width = surface.get_width() // self.largeur
        cell_height = surface.get_height() // self.hauteur
        for y in range(self.hauteur):
            for x in range(self.largeur):
                cellule = self.grille[y][x]
                if cellule.est_ciel():
                    couleur = pygame.Color('blue')
                elif cellule.est_abeille():
                    couleur = pygame.Color('yellow')
                elif cellule.est_frelon():
                    couleur = pygame.Color('red')
                pygame.draw.rect(surface, couleur, (x * cell_width, y * cell_height, cell_width, cell_height))


    def maj(self):
        """Met à jour toutes les cellules de la grille."""
        for y in range(self.hauteur):
            for x in range(self.largeur):
                self.grille[y][x].maj()

class Simulation:
    def __init__(self, largeur, hauteur, pourcentage_abeilles, pourcentage_frelons):
        self.grille = Grille(largeur, hauteur)
        self.pause  = True
        self.grille.initialiser(pourcentage_abeilles, pourcentage_frelons)

    def afficher(self, surface :pygame.Surface):
        self.grille.afficher(surface)

    def mettre_a_jour(self):
        if not self.pause:
            self.deplacements()
            self.grille.maj()

    def arret(self):
        self.pause = True

    def play(self):
        global FPS
        FPS = 60
        self.pause = False

    def recomencer(self):
        self.grille.initialiser(POURCENTAGE_ABEILLES, POURCENTAGE_FRELONS)

    def deplacer_abeille(self, x, y, grille):
        """Déplace une abeille à une nouvelle position."""
        # Logique de déplacement pour l'abeille : bouge aléatoirement dans une des cellules adjacentes non occupées
        voisins_libres = grille.get_voisins_libres(x, y)
        if voisins_libres:
            nx, ny = random.choice(voisins_libres)
            cellule = grille.get_cellule(x, y)
            grille.set_cellule(nx, ny, cellule)
            grille.set_cellule(x, y, cellule.reproduire())

    def deplacer_frelon(self, x, y, grille):
        """Déplace un frelon à une nouvelle position."""
        # Logique de déplacement pour le frelon : cherche à manger une abeille, puis s'il ne peut pas, bouge aléatoirement dans une des cellules adjacentes non occupées
        abeilles_voisines = grille.get_voisins_si(x, y, Cellule.ABEILLE)
        cellule = grille.get_cellule(x, y)
        if abeilles_voisines:
            nx, ny = random.choice(abeilles_voisines)
            grille.set_cellule(nx, ny, cellule)
            grille.set_cellule(x, y, cellule.reproduire())
            cellule.manger()
        else:
            voisins_libres = grille.get_voisins_libres(x, y)
            if voisins_libres:
                nx, ny = random.choice(voisins_libres)
                grille.set_cellule(nx, ny, cellule)
                grille.set_cellule(x, y, cellule.reproduire())

    def deplacements(self):
        """Met à jour les positions des abeilles et des frelons."""
        for y in range(self.grille.hauteur):
            for x in range(self.grille.largeur):
                cellule = self.grille.get_cellule(x, y)
                if cellule.est_abeille():
                    self.deplacer_abeille(x, y, self.grille)
                elif cellule.est_frelon():
                    self.deplacer_frelon(x, y, self.grille)

class ImageBoutton:
    def __init__(self, x, y, largeur, hauteur, location, action :Callable):
        self.rect = pygame.Rect(x, y, largeur, hauteur)
        self.image = pygame.image.load(location)
        self.action = action

    def dessiner(self, surface):
        surface.blit(self.image, self.rect)

    def est_clique(self, position) -> bool:
        return self.rect.collidepoint(position)
    
    def gerer_clic(self, position):
        if self.est_clique(position):
            self.action()

class Interface:
    def __init__(self, width, height):
        self.width   = width
        self.height  = height
        self.screen  = pygame.display.set_mode((self.width, self.height))
        self.buttons = []
        pygame.display.set_caption("Wa-Tor Simulation")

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
        for bouton in self.buttons:
            bouton.dessiner(surface_boutons)
        # Affiche le nombre de FPS actuel
        font = pygame.font.Font(None, 36)
        fps_text = font.render(f"FPS: {FPS}", True, (0, 0, 0))
        surface_boutons.blit(fps_text, (10, 70))
        self.screen.blit(surface_boutons, (xshift, yshift))

    def decalage_boutons(self):
        return min(self.width, self.height), 0

    def gerer_evenements(self):
        for evenement in pygame.event.get():
            if evenement.type == pygame.QUIT:
                pygame.quit()
                return
            elif evenement.type == pygame.MOUSEBUTTONDOWN:
                position = pygame.mouse.get_pos()
                xshift, yshift = self.decalage_boutons()
                new_position = (position[0] - xshift, position[1] - yshift)
                for bouton in self.buttons:
                    bouton.gerer_clic(new_position)

    def afficher(self, simulation : Simulation):
        # Remplir l'écran avec du blanc
        self.screen.fill((255, 255, 255))
        # Afficher la grille de simulation sur une surface carré contenu dans l'écran
        cote = min(self.width, self.height)
        surface = pygame.Surface((cote, cote))
        surface.fill((255, 255, 255))
        simulation.grille.afficher(surface)
        self.screen.blit(surface, (0, 0))
        self.afficher_boutons(cote, 0)
        pygame.display.flip()


def main() :
    pygame.init()
    horloge = pygame.time.Clock()
    interface = Interface(WINDOW_WIDTH, WINDOW_HEIGHT)
    simulation = Simulation(TAILLE_GRILLE, TAILLE_GRILLE, POURCENTAGE_ABEILLES, POURCENTAGE_FRELONS)
    interface.initialiser_bouttons(simulation)

    while True:
        simulation.mettre_a_jour()
        interface.gerer_evenements()
        interface.afficher(simulation)
        horloge.tick(FPS)

if __name__ == "__main__":
    main()