autheur : Bourdinot Thomas

lancer le jeu:
python3 snake.py

lancer les tests :
python snake_test.py

Direction en jeu:
flèches directionelles pour tourner
echap pour quitter
touche r pour relancer la partie

Questions :

1. La class Snake permet de créer le serpent, de gérer sa taille ainsi que de gérer s'il est en vie au prochain mouvement ou non et le dessine sur l'interface. Food initialise la nourriture, l'endroit où elle réaparait et la dessine sur l'interface . Game initialise pygame, les paramètres de partie, gère les inputs de l'utilisateur et permet de lancer la partie.

2.Si un objet modifie \_body, cela peut casser le serpent, pour cela il doit donc passer par snake pour éviter de modifier directement body.
3.Food et Snake partagent Entity. Le polymorphisme est dans Game.
4.Food.update existe car comme Snake elle est traité par Game de la meme façon. Il est possible cependant de faire sans
5.Les entités qui se déplacent sur la grille sont factorisés par movingEntity
6.Cell_size et Default_speed sont des attributs de classe car cela permet d'y accéder indépendant de si le serpent est créé
7.Les nombres inférieur a 5, supérieur a 50, qui ne sont pas des entiers : 1, 67, 10.5
8.Oui mais cela compliquerait la lisibilité du code et dupliquerait plusieurs parties de celui-ci

Documentation utilisée:
https://www.geeksforgeeks.org/python/
https://www.pygame.org/docs/
https://stackoverflow.com/questions/37800894/what-is-the-surface-blit-function-in-pygame-what-does-it-do-how-does-it-work
https://openclassrooms.edu/forum/sujet/pygame-ecrire-dans-la-fenetre-pygame
https://www.geeksforgeeks.org/python/pygame-event-handling/

Prompt ia (sans génération de code):
-Voici le tp que je dois faire, dans le fichier snake.py, dit moi ce qui est bien, ce qui ne l'est pas et ce que je dois faire ensuite

Aide IA (avec génération de code) :
Les corrections suivantes ont été demandées explicitement et sont signalées dans snake.py par ####### CODE IA ####### :

- Snake.update(self, game)
- self.clock (horloge utilisable dans run)

Le fichier snake_test.py a ete entierement redige avec l'aide d'une IA.
Il est indexe par ####### CODE IA #######.
