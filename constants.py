WINDOW_WIDTH = 1024
WINDOW_HEIGHT = 768
FPS = 60

TILE_SIZE = 64
GRID_COLS = 16
GRID_ROWS = 12

CAR_ACCELERATION = 0.05
CAR_WIDTH = 30
CAR_HEIGHT = 50
#modifié par Elina le 28/11
BOOST_ACCELERATION=0.5

class GameState:
    """Classe pour pouvoir distinguer le menu principal, le choix du circuit et la course"""
    MENU = "menu"
    #25/11 ajoute choix circuit par Luna
    CHOIX_CIRCUIT = "choix_circuit"
    RACING = "racing"


# --- Couleurs UI ---
COLOR_BG = (15, 15, 25)
COLOR_TEXT = (240, 240, 240)
COLOR_ACCENT = (255, 200, 0)
COLOR_PANEL = (30, 30, 50)
COLOR_PANEL_BORDER = (60, 60, 100)
