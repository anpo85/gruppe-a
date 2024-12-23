import  pygame

import sys

pygame.init()

pygame.font.init()
police_score = pygame.font.SysFont('comic sans MS', 30)


class score(pygame.sprite.Sprite):
    def __init__(self):
        super(self, score).__init__()
        self.scorecourant = 0
        self.setText()


    def setText(self):
        self.surf = police_score.render(
            'score :' + str(self.scorecourant),False,(255,255,255)
        self.rect = self.surf.get_rect(
            center = (breite/2,15)

        )

    def update(self):
            self.setText()

