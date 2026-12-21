"""
autheur : Bourdinot Thomas
Description:
    Projet POO snake
"""

import pygame

class Entity:
    def update(self, game): 
        pass 
    def draw(self, screen): 
        pass 
    
    
class MovingEntity(Entity): 
    CELL_SIZE = 20 
    DEFAULT_SPEED = 10 

    def __init__(self): 
        self._dx = self.CELL_SIZE 
        self._dy = 0
        

class Snake(MovingEntity): 
    def __init__(self, x, y): 
        super().__init__() 
        self._body = [(x, y)] 
        self._grow_pending = 0

class Food(Entity):
    def __init__(self, x, y):
        super().__init__()
        self._x = x
        self._y = y

    def pos(self):
        pass

    def respawn(self, occupied):
        pass

    def draw(self, screen):
        pass


class Game():
    def __init__(self):
        pygame.init()
        WIDTH = 600
        HEIGHT = 400

    def update(self):
        if not self.game_over:
            for e in self.entities:
                e.update(self)

    def draw(self):
        # Effacer l’image precedente, puis :
        for e in self.entities:
            e.draw(self.screen)
        # Afficher le score et rafraichir la fenetre.


if __name__ == "__main__":
    game = Game()
