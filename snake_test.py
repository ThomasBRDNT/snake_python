"""
Tests du TP04 Snake.

####### CODE IA #######
Ce fichier a ete redige avec l'aide d'une IA, a la demande de l'etudiant.
Il verifie les cas listes dans le sujet : mouvement, nourriture, collisions,
demi-tour, grille pleine, GAME OVER et fermeture.
####### CODE IA #######

Lancement :
    python snake_test.py
"""

import os
import threading
import unittest

# Fenetre minimale : les tests ne doivent pas ouvrir le jeu en plein ecran.
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")

import pygame

import snake
from snake import HEIGHT, WIDTH, Food, Game, MovingEntity, Snake


CELL = MovingEntity.CELL_SIZE


def occupy_body(target, positions):
    """Place un corps de test sans passer par l'interface publique."""
    target._body = list(positions)


def snake_cells(serpent):
    """Retourne les positions du serpent via body(), comme demande par le TP."""
    cells = serpent.body()
    if cells is None:
        raise AssertionError(
            "Snake.body() doit renvoyer un tuple de positions, pas None."
        )
    return cells


class FakeGame:
    """Objet minimal pour appeler Snake.update sans lancer toute la fenetre."""

    def __init__(self, food):
        self.food = food
        self.score = 0
        self.game_over = False
        self.won = False


class SnakeTestCase(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        pygame.init()
        pygame.display.set_mode((WIDTH, HEIGHT))

    @classmethod
    def tearDownClass(cls):
        pygame.quit()

    def setUp(self):
        MovingEntity.CELL_SIZE = 20
        MovingEntity.DEFAULT_SPEED = 10
        if not pygame.display.get_init() or pygame.display.get_surface() is None:
            pygame.init()
            pygame.display.set_mode((WIDTH, HEIGHT))

    def _food_away_from(self, position):
        food = Food(0, 0)
        occupied = [position]
        food.respawn(occupied)
        self.assertNotEqual(food.pos(), position)
        return food


class TestMouvement(SnakeTestCase):
    def test_avance_d_une_case_vers_la_droite(self):
        serpent = Snake(100, 100)
        food = self._food_away_from((120, 100))
        game = FakeGame(food)

        serpent.update(game)

        self.assertEqual(serpent.head(), (120, 100))
        self.assertFalse(game.game_over)

    def test_changement_de_direction(self):
        serpent = Snake(100, 100)
        food = self._food_away_from((100, 80))
        game = FakeGame(food)

        accepted = serpent.set_direction(0, -CELL)
        serpent.update(game)

        self.assertTrue(accepted)
        self.assertEqual(serpent.head(), (100, 80))


class TestNourriture(SnakeTestCase):
    def test_manger_augmente_score_et_longueur(self):
        serpent = Snake(100, 100)
        food = Food(120, 100)
        game = FakeGame(food)

        serpent.update(game)

        self.assertEqual(game.score, 1)
        self.assertEqual(len(snake_cells(serpent)), 2)
        self.assertEqual(serpent.head(), (120, 100))
        self.assertNotEqual(food.pos(), (120, 100))

    def test_nourriture_jamais_sur_le_corps(self):
        food = Food(0, 0)
        occupied = [(x, 0) for x in range(0, 200, CELL)]

        for _ in range(40):
            ok = food.respawn(occupied)
            self.assertTrue(ok)
            self.assertIsNotNone(food.pos())
            self.assertNotIn(food.pos(), occupied)
            self.assertEqual(food.pos()[0] % CELL, 0)
            self.assertEqual(food.pos()[1] % CELL, 0)

    def test_grille_pleine_sans_boucle_infinie(self):
        food = Food(0, 0)
        occupied = [
            (x, y)
            for y in range(0, HEIGHT, CELL)
            for x in range(0, WIDTH, CELL)
        ]
        result = {"value": None, "error": None}

        def call_respawn():
            try:
                result["value"] = food.respawn(occupied)
            except Exception as exc:  # pragma: no cover
                result["error"] = exc

        worker = threading.Thread(target=call_respawn, daemon=True)
        worker.start()
        worker.join(timeout=2)

        self.assertFalse(
            worker.is_alive(),
            "respawn() boucle encore alors que la grille est pleine.",
        )
        if result["error"] is not None:
            raise result["error"]
        self.assertFalse(result["value"])
        self.assertIsNone(food.pos())


class TestCollisions(SnakeTestCase):
    def test_collision_mur_droit(self):
        serpent = Snake(WIDTH - CELL, 100)
        food = self._food_away_from((WIDTH - CELL, 100))
        game = FakeGame(food)

        serpent.update(game)

        self.assertTrue(game.game_over)
        self.assertEqual(serpent.head(), (WIDTH - CELL, 100))

    def test_collision_corps(self):
        serpent = Snake(100, 100)
        occupy_body(
            serpent,
            [(100, 100), (80, 100), (80, 120), (100, 120), (120, 120)],
        )
        serpent._dx = 0
        serpent._dy = CELL
        food = self._food_away_from((100, 120))
        game = FakeGame(food)

        serpent.update(game)

        self.assertTrue(game.game_over)

    def test_case_de_queue_liberee_autorisee(self):
        serpent = Snake(100, 100)
        occupy_body(serpent, [(100, 100), (100, 120), (120, 120), (120, 100)])
        serpent._dx = CELL
        serpent._dy = 0
        food = self._food_away_from((120, 100))
        game = FakeGame(food)

        serpent.update(game)

        self.assertFalse(game.game_over)
        self.assertEqual(serpent.head(), (120, 100))


class TestDirection(SnakeTestCase):
    def test_demi_tour_refuse_si_plusieurs_segments(self):
        serpent = Snake(100, 100)
        occupy_body(serpent, [(100, 100), (80, 100)])

        accepted = serpent.set_direction(-CELL, 0)

        self.assertFalse(accepted)
        self.assertEqual(serpent._dx, CELL)
        self.assertEqual(serpent._dy, 0)

    def test_direction_invalide_leve_value_error(self):
        serpent = Snake(100, 100)
        with self.assertRaises(ValueError):
            serpent.set_direction(CELL, CELL)


class TestGameOverEtFenetre(SnakeTestCase):
    def test_etat_stable_apres_game_over(self):
        game = Game()
        try:
            game.snake._dx = CELL
            game.snake._dy = 0
            occupy_body(game.snake, [(WIDTH - CELL, game.start_y)])
            game.food._x, game.food._y = 0, 0

            game.update()
            self.assertTrue(game.game_over)
            head_after_crash = game.snake.head()
            score_after_crash = game.score

            game.update()
            game.update()

            self.assertTrue(game.game_over)
            self.assertEqual(game.snake.head(), head_after_crash)
            self.assertEqual(game.score, score_after_crash)
        finally:
            pygame.display.quit()
            pygame.display.init()
            pygame.display.set_mode((WIDTH, HEIGHT))

    def test_fermeture_propre_quit(self):
        game = Game()
        game.running = True
        pygame.event.post(pygame.event.Event(pygame.QUIT))

        game.handle_events()

        self.assertFalse(game.running)


class TestReglages(SnakeTestCase):
    def test_set_cell_size_refuse_valeur_invalide(self):
        with self.assertRaises(ValueError):
            MovingEntity.set_cell_size(7)
        with self.assertRaises(ValueError):
            MovingEntity.set_cell_size(4)
        with self.assertRaises(ValueError):
            MovingEntity.set_cell_size(20.0)

    def test_set_default_speed_refuse_valeur_invalide(self):
        with self.assertRaises(ValueError):
            MovingEntity.set_default_speed(0)
        with self.assertRaises(ValueError):
            MovingEntity.set_default_speed(31)


if __name__ == "__main__":
    unittest.main()
