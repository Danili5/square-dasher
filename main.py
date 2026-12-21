import pygame
import math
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
    def motion(self, *, dt, degrees):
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
    def motion(self, *, dt, degrees):
        if self.rectangle.top >= self.area.topright[1] or self.rectangle.bottom <= self.area.bottomleft[1]:
            self.movement = -1 * self.movement
        
        if self.rectangle.height == 100:
            self.rectangle.move_ip(math.cos(math.radians(degrees)) * 1000 * dt, math.sin(math.radians(degrees)) * 1000 * dt) 
        else:
            self.rectangle.move_ip(0, self.movement * dt)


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
        self.maximum_x_position = self.screen_information.current_w
        self.maximum_y_position = self.screen_information.current_h
        self.clock = pygame.time.Clock()
        self.area = pygame.Rect(0, 100, self.maximum_x_position, self.maximum_y_position - 100)
        self.start_position = (0, self.area.centery)
        self.running = True
        self.dt = 0
        self.degrees = 0

        # Status
        self.hp = 3
        self.ammo = 10
        self.score = 0

        self.obstacle_groups = dict()
        self.obstacles = list()
        
        # Entities
        # simplify and clean up to fix the bugs before completing the features
        self.player = Player(color = "blue", x_position = self.start_position[0], y_position = self.start_position[1], area = self.area)
        self.obstacles_1 = [Obstacle("red", x_position = self.area.topright[0], y_position = self.area.centery, area = self.area, rectangle_y_length = RECTANGLE_X_LENGTH * 2) for index in range(1)]
        self.obstacles_2 = [Obstacle("red", x_position = self.area.topright[0], y_position = self.area.centery, area = self.area, rectangle_x_length = RECTANGLE_X_LENGTH) for index in range(1)]
        self.obstacles_3 = [Obstacle("red", x_position = self.area.topright[0], y_position = self.area.centery, area = self.area, rectangle_y_length= RECTANGLE_Y_LENGTH * 3) for index in range(1)]
        self.goal = Goal(color = "yellow", x_position = self.area.topright[0] - RECTANGLE_X_LENGTH, y_position = self.area.centery, area = self.area)

        for obstacle in self.obstacles_1:
            self.obstacles.append(obstacle)

        for obstacle in self.obstacles_2:
            self.obstacles.append(obstacle)

        for obstacle in self.obstacles_3:
            self.obstacles.append(obstacle)
        
        self.obstacle_groups["group_1"] = self.obstacles_1
        self.obstacle_groups["group_2"] = self.obstacles_2
        self.obstacle_groups["group_3"] = self.obstacles_3

    def update(self, entities):
        for entity in entities:
            if entity != self.goal:
                # Entity motion
                entity.motion(dt = self.dt, degrees = self.degrees)
                self.degrees += 1

                # Collision against the game border
                entity.rectangle.clamp_ip(self.area)

            # Collision of player with other entities
            if entity is not self.player:
                if self.player.rectangle.colliderect(entity.rectangle):
                    self.player.rectangle.topleft = self.start_position

                    if entity is self.goal:
                        self.score += 1
                    else:
                        self.hp -= 1

    def status(self):
        # refactor to avoid repitation
        self.screen.blit(pygame.image.load(_resource_path("assets/heart.png")), (self.area.topright[0] * 0.2, 0))
        self.screen.blit(pygame.font.Font("freesansbold.ttf", 32).render(str(self.hp) + "/3", True, "red"), (self.area.topright[0] * 0.3, 25))
        
        self.screen.blit(pygame.image.load(_resource_path("assets/star.png")), (self.area.centerx, 0))
        self.screen.blit(pygame.font.Font("freesansbold.ttf", 32).render(str(self.score) + "/3", True, "green"), (self.area.topright[0] * 0.6, 25))
        
        self.screen.blit(pygame.image.load(_resource_path("assets/energy.png")), (self.area.topright[0] * 0.8, 0))
        self.screen.blit(pygame.font.Font("freesansbold.ttf", 32).render(str(self.ammo) + "/10", True, "blue"), (self.area.topright[0] * 0.9, 25))

        if self.score >= 3:
            print("You won!")

        if self.hp <= 3:
            print("Game over!")

    def run(self):
        # Event, frames, and window management
        while self.running:
            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        self.running = False

            self.screen.fill("white")

            self.update([self.player, self.goal, *self.obstacles])

            for entity in [self.player, self.goal, *self.obstacles]:
                entity.draw(self.screen)

            self.status()
      
            pygame.display.flip()
            self.dt = self.clock.tick(FRAMES) / 1000

        pygame.quit()


if __name__ == "__main__":         
    Game("Rectangle's Challenge", "assets/player.png").run()