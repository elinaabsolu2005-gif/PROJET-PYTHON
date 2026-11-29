import pygame
import math
#Modifié par Savvianna le 26/11: Import BOOST_ACCELERATION
from constants import (
CAR_ACCELERATION, CAR_WIDTH, CAR_HEIGHT, TILE_SIZE, BOOST_ACCELERATION, WINDOW_WIDTH, WINDOW_HEIGHT
)


class Car:

    def __init__(self, start_col: int, start_row: int):
        """
        t_speed: Coefficient d'accélération selon le terrain.
        K:Coefficient d'ajustement de la vitesse à la direction de la voiture.
        slowdown:Coefficient de décélération selon le terrain.
        delay:Variation de la vitesse due à la décélération.
        """
        self.x = start_col * TILE_SIZE + TILE_SIZE // 2
        self.y = start_row * TILE_SIZE + TILE_SIZE // 2
        self.speed: float = 0.0
        self.angle: float = 0.0
        self.sprite = self.build_sprite()
        #modification par Elina le 26/11: Initialisation du nombre des tours de la derniere case
        #modification par Elina le 26/11: fixation de nombre des checkpoints qu'il faut valider
        self.derniere_case=None
        self.tours=0
        self.checkpoints_valides=set()
        #Luna: 27/11
        self.vx: float = 0.0
        self.vy: float = 0.0
        self.delay: float = 0.0
        self.K: float = 0.0
        self.slowdown: float = 0.0
        self.t_speed: float = 0.0

    #ajouté par Luna: Changer des values selon les conditions de terrain
    def cond_terrain(self,terrain) -> None:
        print (terrain)
        if terrain == 0:
            self.K = 0.01
            self.slowdown = -1.0
            self.t_speed = 0.95
        elif terrain == 1:
            self.K = 0.01
            self.slowdown = -0.1
            self.t_speed = 1.0
        elif terrain == 2:
            self.K = 0.05
            self.slowdown = -0.01
            self.t_speed = 1.0
        elif terrain == 3:
            self.K = 0.01
            self.slowdown = -0.8
            self.t_speed = 0.7
        elif terrain == 4:
            self.K = 0.01
            self.slowdown = 0.0
            self.t_speed = 0.9

    #Modifié par Savvianna le 26/11: Quand la voiture passe par un boost elle accélère.
    def boost(self) -> None:
        self.speed += BOOST_ACCELERATION

    def brake(self) -> None:
        self.speed = 0
        #ajouté par Luna : il faut mettre 0 pour vx et vy car ils font speed maintenante.
        self.vx = 0
        self.vy = 0
        
    def accelerate(self) -> None:
        #Modifié par Luna: maximum speed
        print(self.speed)
        if not self.speed > 5:
            self.speed += CAR_ACCELERATION

    def turn_left(self) -> None:
        """25/11 modifier par Luna :augmenter l'angle"""
        if self.angle > -360:
            self.angle -= 2
        else:
            self.angle = 0

    def turn_right(self) -> None:
            """25/11 modifier par Luna :augmenter l'angle"""
            if self.angle < 360:
                self.angle += 2
            else:
                self.angle = 0

    def slow_down(self) -> None:
        #ajouté par Luna 28/11: Recréer la décélération due à la résistance de l'air
        if self.speed > 0 :
            self.delay = self.slowdown * self.speed
        else:
            self.delay = 0.0
        self.speed += self.delay
        print(f"speed: {self.speed}, delay: {self.delay}")

    def update_position(self) -> None:
        #Modifié par Luna 28/11: Ajoute de la conduite en drift
        angle_rad = math.radians(self.angle)

        #calcule target speed
        target_vx = -self.speed * math.sin(angle_rad)
        target_vy = self.speed * math.cos(angle_rad)

        dx = target_vx - self.vx
        dy = target_vy - self.vy

        self.vx += self.K * dx
        self.vy += self.K * dy

        #ajouté par Luna 29/11
        self.vx *= self.t_speed
        self.vy *= self.t_speed

        self.x += self.vx 
        self.y += self.vy 

        #elina 29/11
        self._rester_dans_ecran()


    def build_sprite(self) -> pygame.Surface:
        surf = pygame.Surface((CAR_WIDTH, CAR_HEIGHT), pygame.SRCALPHA)
        pygame.draw.rect(surf, (255, 0, 0), (0, 0, CAR_WIDTH,
                         CAR_HEIGHT), border_radius=5) 
        #modification par Elina le 26/11: pare-brise gris
        pygame.draw.rect(surf,(220 ,240, 255),(5, 30, CAR_WIDTH-10, 10))
        return surf

    def get_rotated_sprite(self) -> tuple[pygame.Surface, pygame.Rect]:
        rotated = pygame.transform.rotate(self.sprite, -self.angle)
        rect = rotated.get_rect(center=(int(self.x), int(self.y)))
        return rotated, rect

    def _rester_dans_ecran(self):

        marge = CAR_WIDTH / 2

        x = max(marge, min(WINDOW_WIDTH - marge, self.x))
        y = max(marge, min(WINDOW_HEIGHT - marge, self.y))

        #modifié par Luna : petit bound
        if x != self.x or y != self.y:
            self.speed -= self.speed * 1.1
            self.vx -= self.vx * 1.1
            self.vy -= self.vy * 1.1

        self.x = x
        self.y = y
