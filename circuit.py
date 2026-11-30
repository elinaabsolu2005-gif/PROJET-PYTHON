from road_tile import RoadTile
from constants import TILE_SIZE


class Circuit:
    
    def __init__(self,  grid: list[list[RoadTile]],nombre_tours=3):
        """Initialise le circuit avec sa grille et son nombre de tours"""
        self.grid = grid
        self.rows = len(grid)
        self.cols = len(grid[0]) if grid else 0
        self.grid = grid
        self.nombre_tours = nombre_tours

        #Initialisation des checkpoints et de la ligne d'arrivée
        self.checkpoints = []
        self.ligne_arrivee = None

        #Pour parcourir toutes les cases du circuit
        for row in self.grid:

            for tile in row:

                if tile.type == "checkpoint":

                    self.checkpoints.append(
                        tile.checkpoint_id
                    )

                elif tile.type == "finish":

                    self.ligne_arrivee = tile

    def get_tile(self, col: int, row: int) -> RoadTile | None:
        """Renvoie la case située aux coordonnées données"""
        #verifications que les coordonnées données appartient à la grille
        if 0 <= row < self.rows and 0 <= col < self.cols:
            return self.grid[row][col]
        return None

    def get_tile_at_pixel(self, px: float, py: float) -> RoadTile | None:
        """Renvoie la case du circuit mais à partir d'une position en pixels"""
        col = int(px // TILE_SIZE)
        row = int(py // TILE_SIZE)
        return self.get_tile(col, row)

    def pixel_width(self) -> int:
        """Renvoie la largeur totale du circuit en pixels"""
        return self.cols * TILE_SIZE

    def pixel_height(self) -> int:
        """Renvoie la hauteur totale du circuit en pixels"""
        return self.rows * TILE_SIZE
