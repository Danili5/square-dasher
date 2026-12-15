import tkinter
import pygame
import sys
import os

def _resource_path(path):
    try:
        base_path = sys._MEIPASS
    except AttributeError:
        base_path = "."

    return os.path.join(base_path, path)

class Game:
    def __init__(self, title, icon):
        pygame.init()
        pygame.display.set_caption(title)
        pygame.display.set_icon(pygame.image.load(_resource_path(icon)))

        self.screen = pygame.display.set_mode((pygame.display.Info().current_w, pygame.display.Info().current_h))        
        self.clock = pygame.time.Clock()
        self.dt = 0

    def run(self):
        while True:
            self.screen.fill("white")

            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        pygame.quit()
                        return
            
            pygame.display.flip()
            self.dt = self.clock.tick(60) / 1000


if __name__ == "__main__":         
    Game("Square's Challenge", "assets/player.png").run()