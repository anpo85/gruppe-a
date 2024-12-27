import sys

import pytmx

import pyscroll

import pygame

# pygame initialisieren
pygame.init()


# Classe game
class Game:
    def __init__(self):

        breite = 800
        hohe   = 600

        #screen erstellen
        self.screen = pygame.display.set_mode((breite, hohe))
        pygame.display.set_caption("GUERILLA")

        #creer la carte
        tmx_data = pytmx.util_pygame.load_pygame('carte.tmx')
        map_data = pyscroll.






    def run(self):


        #Boucle principale
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    sys.exit()



        pygame.quit()