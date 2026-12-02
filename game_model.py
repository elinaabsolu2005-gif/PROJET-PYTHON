from constants import GameState, GRID_ROWS, GRID_COLS, TILE_SIZE #ajouté par Luna 28/11
from model.car import Car
from model.circuit import Circuit
from model.road_tile import RoadTile
import math

circuit_1 =[
    # 25/11 ajouté par Luna
    # 0:herbe, 1:road, 2:glace, 3:terre, 4:vide
    #modifié le 25/11 par Savvianna: Modifications de valeurs à l'interieur du circuit1
    #modifié le 2/12 par Luna: élargir la route pour faciliter le déparage
        [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
        [0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0],
        [0,1,2,1,1,1,1,1,1,1,1,1,1,2,1,0],
        [0,1,2,2,0,0,0,0,0,0,0,0,0,2,1,0],
        [0,1,2,2,0,0,0,3,0,0,0,0,0,2,1,0],
        [0,1,2,2,0,0,3,3,3,0,0,0,0,2,1,0],
        [0,1,2,0,0,0,3,3,3,0,0,0,0,2,1,0],
        [0,1,2,0,0,0,0,0,4,4,4,4,0,2,1,0],
        [0,1,2,0,0,0,0,0,4,4,4,4,0,2,1,0],
        [0,1,2,1,1,1,1,1,1,1,1,1,1,2,1,0],
        [0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0],
        [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
    ]

#modifié le 28/11 par Elina : design du circuit 2 
circuit_2 = [
    [4,4,0,0,0,0,0,0,0,0,0,0,0,0,4,4],
    [4,0,0,0,0,0,0,0,0,0,0,0,0,0,0,4],
    [0,0,1,1,0,0,0,0,0,0,0,1,1,0,0,0],
    [0,0,1,2,1,0,0,0,0,0,1,2,1,0,0,0],
    [0,0,1,1,0,0,0,0,0,0,0,1,1,0,0,0],
    [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,3,3,3,3,3,3,0,0,0,0,0],
    [0,0,0,0,0,0,3,3,3,3,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,3,3,0,0,0,0,0,0,0],
    [4,0,0,0,0,0,0,0,0,0,0,0,0,0,0,4],
    [4,4,0,0,0,0,0,0,0,0,0,0,0,0,4,4],
    [4,4,4,0,0,0,0,0,0,0,0,0,0,4,4,4]
]


class GameModel:
    """25/11 modifié par Luna(avec terrain)"""

    def __init__(self):

        self.state = GameState.MENU
        #les 2 voitures n'existent pas encore, ils sont crées au lancement d'une course. De même pour le circuit
        self.car1 = None
        self.car2 = None

        self.circuit = None
        self.circuits = []

        self.circuits_choisi = 0

        self.vainqueur = None #c'est pour la voiture gagnante pour l'instant: None

        self.creer_circuit() #construire les 2 circuits qu démarrage

    def creer_circuit(self):
        """Transformer les 2 tableaux des ciruits en vrai objets"""
        grilles = []
        # pour chacun de tableau, creation d'une grille de Roadtile
        for circuit_data in [circuit_1, circuit_2]:

            grille = []

            for row in range(GRID_ROWS):
                ligne = []

                for col in range(GRID_COLS):
                    terrain = circuit_data[row][col]
                    ligne.append(RoadTile(col, row, terrain=terrain))

                grille.append(ligne)

            grilles.append(grille)

        # Positions des checkpoints pour chaque circuit
        definitions = [
            [(4, 3), (6, 5)],
            [(3, 3), (5, 5)]
        ]

        self.circuits = []

        for index, grille in enumerate(grilles):

            # Ajouter les checkpoints
            for numero, (col, row) in enumerate(definitions[index]):

                grille[row][col] = RoadTile(
                    col, row,
                    terrain=0, #la case devient de l'herbe
                    type="checkpoint",
                    checkpoint_id=numero
                )

            # Ajouter les cases d'arrivée
            for col in (7, 8):

                grille[1][col] = RoadTile(
                    col, 1,
                    terrain=0,
                    type="finish"
                )

            self.circuits.append(Circuit(grille, 3)) # le joueur fasse 3 tours pour pouvoir gagner
        
    # pour pouvoir choisir le circuit, elle est appelé par le contrôleur en appuyant sur le flèche gauche et droite:
    def choisir_circuit(self,num):
        self.circuits_choisi=num

    #Modifié par Savvianna le 26/11: ajoute des deux blocs boost au circuit choisi et ajoute des cases de départ des 2 joueurs
    def load_circuit(self) -> None: 
        self.circuit = self.circuits[self.circuits_choisi]
        self.circuit.get_tile(5, 3).block = 'boost'
        self.circuit.get_tile(8, 6).block = 'boost'
        self.circuit.get_tile(7, 1).block = '1'
        self.circuit.get_tile(8, 1).block = '2'
        self.spawn_car()
        # modifié par Elina le 28/11
        self.vainqueur = None
        self.state = GameState.RACING
        
    #pour créer les 2 nouvelles voitures et les placer sur leur positions de départ:
    def spawn_car(self) -> None:
        #Luna:
        self.car1 = Car(7, 1)
        self.car2 = Car(8, 1)


    def verifier_bloc(self, car, tile):
        """ Verifier si une voiture passe par un checkpoint ou sur la ligne d'arrivée pour pouvoir mettre à jour sa progression"""
    #Verification s'il existe une case
        if tile is None: 
            return
    #Verification si la voiture passe par un checkpoint
        if tile.type == "checkpoint":

            car.checkpoints_valides.add(tile.checkpoint_id)

    #Verification si la voiture passe par une ligne d'arrivé
        elif tile.type == "finish":
        #Verification que tout les checkpoints ont été validées
            tous_valides = set(
                self.circuit.checkpoints
            ).issubset(car.checkpoints_valides)
            #si tous les checkpoints validées, augmentation du nombre des tours
            if tous_valides:

                car.tours += 1

                car.checkpoints_valides.clear() # repartir du zéro pour le tour suivant
                #Verification si les tours totals a été atteint
                if car.tours >= self.circuit.nombre_tours:
                    self.vainqueur = car #si la voiture a fait 3 tours et a passé par les checkpoints a gagné

    # Indentée : c'est bien une méthode de GameModel
    def update(self):
        """ Mettre à jour les positions des voitures, les effets des terrains et la validation des cases traversées"""
        if self.state != GameState.RACING or self.circuit is None:
            return
            
        #Modifié le 26/11 par Savvianna: regarder si le cas est un boost, la voiture accélère
        #Pour récupérer la case située sous la première voiture:
        tile = self.circuit.get_tile_at_pixel(self.car1.x, self.car1.y)
        if tile is not None and tile.block == 'boost':
            self.car1.boost()
        #Pour récupérer la case située sous la deuxième voiture  
        tile = self.circuit.get_tile_at_pixel(self.car2.x, self.car2.y)
        if tile is not None and tile.block == 'boost':
            self.car2.boost()
        #modifié par Elina le 28/11
        #Pour parcourir les deux voitures et mettre à jour leur position:
        for car in [self.car1, self.car2]:
            if car is None:
                continue
            if self.vainqueur is not None:
                return
            #Enregistrement de l'ancienne position de la voiture
            ancienne_x = car.x
            ancienne_y = car.y

            # Ajouté par Luna : appliquer les conditions du terrain du circuit sélectionné
            tile = self.circuit.get_tile_at_pixel(car.x, car.y)

            if tile is not None:
                car.cond_terrain(tile.terrain)

            car.update_position()

            # Calcul de la distance entre la nouvelle et l'ancienne position de la voiture
            distance = math.hypot(
                car.x - ancienne_x,
                car.y - ancienne_y
            )

            nombre_etapes = max(1, int(distance / 5))
            for i in range(1, nombre_etapes + 1):
                ratio = i / nombre_etapes
                x = ancienne_x + (car.x - ancienne_x) * ratio
                y = ancienne_y + (car.y - ancienne_y) * ratio
                tile = self.circuit.get_tile_at_pixel(x, y)
                if tile is None:
                    continue
                position_case = (tile.col, tile.row)
                if position_case != car.derniere_case:
                    car.derniere_case = position_case
                    self.verifier_bloc(car, tile)
