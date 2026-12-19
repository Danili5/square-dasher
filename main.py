import pygame
import sys
import os

FRAMES = 60
PLAYER_MOVEMENT = OBSTACLE_MOVEMENT = 1000
RECTANGLE_X_LENGTH = RECTANGLE_Y_LENGTH = 100

def _resource_path(path):
    try:
        base_path = sys._MEIPASS
    except AttributeError:
        base_path = "."

    return os.path.join(base_path, path)

class Rectangle:
    def __init__(self, color, x_position, y_position):
        # Entity defining
        self.rectangle = pygame.Rect(x_position, y_position, RECTANGLE_X_LENGTH, RECTANGLE_Y_LENGTH)
        self.color = color

    def draw(self, screen):
        # Entity drawing
        pygame.draw.rect(screen, self.color, self.rectangle)


class Player(Rectangle):
    def __init__(self, color, x_position, y_position):
        super().__init__(color, x_position, y_position)

    def motion(self, dt):
        keys = pygame.key.get_pressed()
                
        if keys[pygame.K_w]:
            self.rectangle.move_ip(0, -1 * PLAYER_MOVEMENT * dt)
        if keys[pygame.K_s]:
            self.rectangle.move_ip(0, PLAYER_MOVEMENT * dt)
        if keys[pygame.K_a]:
            self.rectangle.move_ip(-1 * PLAYER_MOVEMENT * dt, 0)
        if keys[pygame.K_d]:
            self.rectangle.move_ip(PLAYER_MOVEMENT * dt, 0)


class Obstacle(Rectangle):
    def __init__(self, color, x_position, y_position):
        super().__init__(color, x_position, y_position)
        self.movement = OBSTACLE_MOVEMENT

    def motion(self, dt, screen):
        if self.rectangle.x + RECTANGLE_X_LENGTH > screen.current_w or self.rectangle.x < 0:
            self.movement = -1 * self.movement
            
        self.rectangle.move_ip(self.movement * dt, 0) 


class Goal(Rectangle):
    pass


class Game:
    def __init__(self, title, icon):
        # Game setup
        pygame.init()
        pygame.display.set_caption(title)
        pygame.display.set_icon(pygame.image.load(_resource_path(icon)))

        # Window & frames
        self.screen_information = pygame.display.Info()
        self.screen = pygame.display.set_mode((self.screen_information.current_w, self.screen_information.current_h))   
        self.clock = pygame.time.Clock()
        self.running = True
        self.dt = 0
    
        # Entities
        self.player = Player("blue", self.screen_information.current_w * 0.5, 0)
        self.obstacles = [Obstacle("red", self.screen_information.current_w * (index * 0.1) + self.screen_information.current_w * 0.4, self.screen_information.current_h * 0.5) for index in range(5)]
        self.goal = Goal("yellow", self.screen_information.current_w * 0.5, self.screen_information.current_h * 0.9)

    def update(self):
        self.player.motion(self.dt)        
        for obstacle in self.obstacles:
            obstacle.motion(self.dt, self.screen_information)
        
    def run(self):
        # Event, frames, and window management
        while self.running:
            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        self.running = False

            self.screen.fill("white")

            self.update()
            
            for entity in [self.player, self.goal, *self.obstacles]:
                entity.draw(self.screen)
 
            pygame.display.flip()
            self.dt = self.clock.tick(FRAMES) / 1000

        pygame.quit()


if __name__ == "__main__":         
    Game("Rectangle's Challenge", "assets/player.png").run()