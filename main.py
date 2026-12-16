import pygame
import sys
import os

FRAMES = 60
RECTANGLE_X_LENGTH = 100
RECTANGLE_Y_LENGTH = 100

def _resource_path(path):
    try:
        base_path = sys._MEIPASS
    except AttributeError:
        base_path = "."

    return os.path.join(base_path, path)

class Rectangle:
    def __init__(self, color, x_position, y_position):
        self.rectangle = pygame.Rect(x_position, y_position, RECTANGLE_X_LENGTH, RECTANGLE_Y_LENGTH)
        self.color = color

    def draw(self, screen):
        pygame.draw.rect(screen, self.color, self.rectangle)


class Player(Rectangle):
    pass


class Obstacle(Rectangle):
    pass 


class Goal(Rectangle):
    pass


class Game:
    def __init__(self, title, icon):
        pygame.init()
        pygame.display.set_caption(title)
        pygame.display.set_icon(pygame.image.load(_resource_path(icon)))

        self.screen_information = pygame.display.Info()
        self.screen = pygame.display.set_mode((self.screen_information.current_w, self.screen_information.current_h))   
        self.clock = pygame.time.Clock()
        self.running = True
        self.dt = 0

        self.player = Player("blue", self.screen_information.current_w * 0.5, 0)
        self.obstacles = [Obstacle("red", self.screen_information.current_w * (_ * 0.1) + self.screen_information.current_w * 0.4, self.screen_information.current_h * 0.5) for _ in range(3)]
        self.goal = Goal("yellow", self.screen_information.current_w * 0.5, self.screen_information.current_h * 0.9)

    def run(self):
        while self.running:
            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        self.running = False    

            self.screen.fill("white")
            for entity in [self.player, self.goal, *self.obstacles]:
                entity.draw(self.screen)

            pygame.display.flip()
            self.dt = self.clock.tick(FRAMES) / 1000

        pygame.quit()


if __name__ == "__main__":         
    Game("Rectangle's Challenge", "assets/player.png").run()