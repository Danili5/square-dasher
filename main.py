import pygame
import sys
import os

FRAMES = 60
MOVEMENT = 1000
RECTANGLE_X_LENGTH = RECTANGLE_Y_LENGTH = 100

def _resource_path(path):
    try:
        base_path = sys._MEIPASS
    except AttributeError:
        base_path = "."

    return os.path.join(base_path, path)

class Rectangle:
    def __init__(self, color, x_position, y_position, area, rectangle_x_length = RECTANGLE_X_LENGTH, rectangle_y_length = RECTANGLE_Y_LENGTH):
        # Defining the entity
        self.rectangle = pygame.Rect(x_position, y_position, rectangle_x_length, rectangle_y_length)
        self.movement = MOVEMENT
        self.color = color
        self.area = area

    def draw(self, screen):
        # Drawing the entity
        pygame.draw.rect(screen, self.color, self.rectangle)


class Player(Rectangle):
    def motion(self, *, dt):
        keys = pygame.key.get_pressed()
    
        if keys[pygame.K_w]:
            self.rectangle.move_ip(0, -1 * self.movement * dt)
        if keys[pygame.K_s]:
            self.rectangle.move_ip(0, self.movement * dt)
        if keys[pygame.K_a]:
            self.rectangle.move_ip(-1 * self.movement * dt, 0)
        if keys[pygame.K_d]:
            self.rectangle.move_ip(self.movement * dt, 0)


class Obstacle(Rectangle):              
    def motion(self, *, dt):
        if self.rectangle.right >= self.area.right or self.rectangle.left <= self.area.left:
            self.movement = -1 * self.movement
            
        self.rectangle.move_ip(self.movement * dt, 0) 


class Goal(Rectangle):
    def __init__(self, color, x_position, y_position, area):
        super().__init__(color, x_position, y_position, area)
        self.rectangle.bottom = area.bottom


class Game:
    def __init__(self, title, icon):
        # Game setup
        pygame.init()
        pygame.display.set_caption(title)
        pygame.display.set_icon(pygame.image.load(_resource_path(icon)))

        # Window & frames
        self.screen_information = pygame.display.Info()
        self.screen = pygame.display.set_mode((self.screen_information.current_w, self.screen_information.current_h))   
        self.maximum_x_position = self.screen_information.current_w
        self.maximum_y_position = self.screen_information.current_h
        self.clock = pygame.time.Clock()
        self.area = pygame.Rect(0, 0, self.maximum_x_position, self.maximum_y_position)
        self.running = True
        # self.start_position = {"x_position": self.screen_information.current_w * 0.5,
        #                        "y_position": 0}
        self.start_position = (self.screen_information.current_w * 0.5, 0)
        self.dt = 0

        # Entities
        self.player = Player(color = "blue", x_position = self.start_position[0], y_position = self.start_position[1], area = self.area)
        self.obstacles = [Obstacle("red", x_position = self.screen_information.current_w * (index * 0.1) + self.screen_information.current_w * 0.4, y_position = self.screen_information.current_h * 0.5, area = self.area, rectangle_x_length = RECTANGLE_X_LENGTH * 3) for index in range(1)]
        self.goal = Goal(color = "yellow", x_position = self.screen_information.current_w * 0.5, y_position = self.screen_information.current_h * 0.9, area = self.area)

    def update(self, entities):
        for entity in entities:
            if entity != self.goal:
                # Entity motion
                entity.motion(dt = self.dt)

                # Collision against the game border
                entity.rectangle.clamp_ip(self.area)

            # Collision of player with other entities
            if entity is not self.player:
                if entity is not self.goal:
                    if self.player.rectangle.colliderect(entity.rectangle):
                        self.player.rectangle.topleft = self.start_position
                else:
                    if self.player.rectangle.colliderect(entity.rectangle):
                        print("Victory!")

    def run(self):
        # Event, frames, and window management
        while self.running:
            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        self.running = False
                        break

            self.screen.fill("white")

            self.update([self.player, self.goal, *self.obstacles])

            for entity in [self.player, self.goal, *self.obstacles]:
                entity.draw(self.screen)
      
            pygame.display.flip()
            self.dt = self.clock.tick(FRAMES) / 1000

        pygame.quit()


if __name__ == "__main__":         
    Game("Rectangle's Challenge", "assets/player.png").run()