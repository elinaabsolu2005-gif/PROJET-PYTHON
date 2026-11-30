
import pygame
from constants import TILE_SIZE

class RoadTile:
    """Classe qui représente une case du circuit"""
    """25/11 commit par Luna"""

    def __init__(self, col: int, row: int, terrain: int,
                 block=None, type=None, checkpoint_id=None):
        """Initialise la position et les caractéristiques de la case"""
        self.col = col
        self.row = row
        self.sprite = None
        self.terrain = terrain
        self.block = block
        self.type = type
        self.checkpoint_id = checkpoint_id

    def get_sprite(self, tile_size: int = TILE_SIZE) -> pygame.Surface:
        """Crée et renvoie l'image de la case"""
        #vérification si l'image existe déjà dans la bonne taile et si oui réutilisation
        if self.sprite and self.sprite.get_width() == tile_size:
            return self.sprite
        
        surface = pygame.Surface((tile_size, tile_size))

        # Couleur selon le terrain
        couleurs = {
            0: (50, 150, 70),    # Herbe
            1: (80, 80, 90),     # Route
            2: (165, 215, 240),  # Glace
            3: (160, 110, 65),   # Terre
            4: (20, 20, 30)      # Vide
        }

        couleur = couleurs.get(self.terrain, (80, 80, 90))

        # Couleur selon le type de case
        if self.type == "finish":
            couleur = (220, 190, 30)

        # On remplit la surface AVANT de dessiner
        surface.fill(couleur)

        # Dessin des lettres et chiffres
        police = pygame.font.SysFont(None, 36)

        if self.block == 'boost':
            lettre = police.render('B', True, (255, 255, 255))
            surface.blit(lettre, (24, 20))

        elif self.block in ('1', '2'):
            chiffre = police.render(self.block, True, (255, 255, 255))
            surface.blit(chiffre, (24, 20))

        if self.type == "checkpoint":
            lettre = police.render('C', True, (255, 255, 255))
            rect = lettre.get_rect(center=(tile_size // 2, tile_size // 2))
            surface.blit(lettre, rect)

        # Bordure
        pygame.draw.rect(surface, (60, 60, 70), surface.get_rect(), 2)

        #enregistrement de l'image créée
        self.sprite = surface
        return self.sprite
