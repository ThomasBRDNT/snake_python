"""
autheur : Bourdinot Thomas
Description:
    Projet POO snake
"""

import random
import pygame
airbus = "assets/airbus.png"
redbull = "assets/redbull.png"
adrien = "assets/adrien.jpg"
WIDTH : int = 600
HEIGHT : int = 400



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

    @classmethod     
    def set_cell_size(cls, size):
        if size < 5 or size > 50 :
            raise ValueError("La taille de la cellule doit etre entre 5 et 50")
        cls.CELL_SIZE = size

    @classmethod
    def set_default_speed(cls, speed):
        if speed < 1 and speed > 30 or not isinstance(speed, int):
            raise ValueError("La vitesse doit etre entre 1 et 30")
        cls.DEFAULT_SPEED = speed


    def set_direction(self, dx, dy):
        if dx == -self._dx and dy == -self._dy:
            return
        self._dx = dx
        self._dy = dy

class Snake(MovingEntity): 
    def __init__(self, x, y): 
        super().__init__() 
        self._body = [(x, y)] 
        self._grow_pending = 0
        self.adrien = pygame.image.load(adrien).convert_alpha()
        self.adrien = pygame.transform.scale(self.adrien, (MovingEntity.CELL_SIZE, MovingEntity.CELL_SIZE))

    def head(self):
        return self._body[0]
    
    def body(self):
        pass

    def grow(self):
        self._grow_pending += 1

    # ####### CODE IA #######
    def update(self, game):
        x, y = self.head()
        next_head = (x + self._dx, y + self._dy)

        # ####### CODE IA #######
        if next_head[0] >= WIDTH or next_head[1] >= HEIGHT or next_head[0] < 0 or next_head[1] < 0:
            game.game_over = True
            return
        if next_head in self._body:
            game.game_over = True
            return
        if next_head == game.food.pos():
            game.score += 1
            self.grow()
            game.food.respawn(self._body)
        self._body.insert(0, next_head)
        if self._grow_pending > 0:
            self._grow_pending -= 1
        else:
            self._body.pop()

    def draw(self, screen):
        for x, y in self._body:
            if x == self.head()[0] and y == self.head()[1]:
                screen.blit(self.adrien, (x, y))
            else:
                pygame.draw.rect(screen, (0, 0, 0), [x, y, MovingEntity.CELL_SIZE, MovingEntity.CELL_SIZE])

class Food(Entity):
    """Food définit les redbull que boit adrien"""
    def __init__(self, x, y):
        super().__init__()
        self._x = x
        self._y = y
        self.image = pygame.image.load(redbull).convert_alpha()
        self.image = pygame.transform.scale(self.image, (MovingEntity.CELL_SIZE, MovingEntity.CELL_SIZE))


    def pos(self):
        return self._x, self._y

    def respawn(self, occupied): # l'ia a rajouté cell car la nourriture pouvait apparaitre entre les cases
        cell = MovingEntity.CELL_SIZE
        self._x = random.randrange(0, WIDTH, cell)
        self._y = random.randrange(0, HEIGHT, cell)
        while (self._x, self._y) in occupied:
            self._x = random.randrange(0, WIDTH, cell)
            self._y = random.randrange(0, HEIGHT, cell)
        return True
    def draw(self, screen):
        screen.blit(self.image, (self._x, self._y))


class Game():

    def __init__(self):
        pygame.init()
        self.game_over = False
        self.score = 0
        self.won = False

        """Code d'initialisation de la fenetre pygame, code récupéré sur la documentation de pygame."""
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Snake Escourrou")

        # fond d'ecran theme adrien
        self.fond = pygame.image.load(airbus).convert_alpha()
        self.fond = pygame.transform.scale(self.fond, (WIDTH, HEIGHT))
        self.screen.blit(self.fond, (0, 0))
        # ####### CODE IA #######
        self.clock = pygame.time.Clock()
        # ####### CODE IA #######
        cell_size = MovingEntity.CELL_SIZE
        self.start_x = (WIDTH // 2 // cell_size) * cell_size
        self.start_y = (HEIGHT // 2 // cell_size) * cell_size

        self.snake = Snake(self.start_x, self.start_y)
        self.food = Food(0, 0)
        # ####### CODE IA #######
        self.food.respawn(self.snake._body)
        # ####### CODE IA #######

        # L'ordre et l'interface commune sont ceux demandes dans le sujet.
        self.entities = [self.food, self.snake]



    def game_over_screen(self):
        self.screen.blit(self.fond, (0, 0))
        font=pygame.font.Font(None, 96)
        text = font.render("Game Over",1,(255,0,0))
        self.screen.blit(text, (WIDTH/2 - text.get_width()/2, HEIGHT/4 - text.get_height()/2))
        font_2 = pygame.font.Font(None, 36)
        text_restart = font_2.render("Appuyez sur R pour rejouer",1,(255,0,0))
        self.screen.blit(text_restart, (WIDTH/2 - text_restart.get_width()/2, HEIGHT/2.5 - text_restart.get_height()/2))



    def update(self):
        if not self.game_over:
            for e in self.entities:
                e.update(self)


    def draw(self):
        if self.game_over == True:
            self.game_over_screen()
            return
        self.screen.blit(self.fond, (0, 0))
        # Effacer l’image precedente, puis :
        for e in self.entities:
            e.draw(self.screen)
        # Afficher le score et rafraichir la fenetre.
        font=pygame.font.Font(None, 36)
        text = font.render("Score: " + str(self.score),1,(255,0,0))
        self.screen.blit(text, (10, 10))


    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.game_over = True
                self.running = False
                pygame.quit()
                return
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    self.snake.set_direction(-MovingEntity.CELL_SIZE, 0)
                if event.key == pygame.K_RIGHT:
                    self.snake.set_direction(MovingEntity.CELL_SIZE, 0)
                if event.key == pygame.K_UP:
                    self.snake.set_direction(0, -MovingEntity.CELL_SIZE)
                if event.key == pygame.K_DOWN:
                    self.snake.set_direction(0, MovingEntity.CELL_SIZE)
                if event.key == pygame.K_r:
                    self.game_over = False
                    self.score = 0
                    self.snake = Snake(self.start_x, self.start_y)
                    self.food = Food(0, 0)
                    self.food.respawn(self.snake._body)
                    self.entities = [self.food, self.snake]

                if event.key == pygame.K_ESCAPE:
                    self.running = False
                    pygame.quit()
                    return

    def run(self):
        self.running = True
        while self.running:

            self.handle_events()
            self.update()
            self.draw()
            # flip() the display to put your work on screen
            pygame.display.flip()

            # ####### CODE IA #######
            self.clock.tick(MovingEntity.DEFAULT_SPEED)
            # ####### CODE IA #######
        pygame.quit()

if __name__ == "__main__":
    game = Game()
    game.run()
