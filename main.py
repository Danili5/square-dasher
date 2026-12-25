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
        self.rectangle = pygame.Rect(x_position, y_position, rectangle_x_length, rectangle_y_length)
        self.movement = MOVEMENT
        self.color = color 
        self.area = area
        self.degree = 0

    def draw(self, screen):
        pygame.draw.rect(screen, self.color, self.rectangle)


class Player(Rectangle):
    def motion(self, dt, keys):
        if keys[pygame.K_w]:
            self.rectangle.move_ip(0, -1 * self.movement * dt)
        if keys[pygame.K_s]:
            self.rectangle.move_ip(0, self.movement * dt)
        if keys[pygame.K_a]:
            self.rectangle.move_ip(-1 * self.movement * dt, 0)
        if keys[pygame.K_d]:
            self.rectangle.move_ip(self.movement * dt, 0)


class Obstacle(Rectangle):
    def motion(self, dt, obstacle_group_one, obstacle_group_two, obstacle_group_three):
        self.degree += 0.1

        if self in obstacle_group_one:
            self.rectangle.move_ip(math.cos(self.degree) * self.movement * dt, math.sin(self.degree) * self.movement * dt)
        elif self in obstacle_group_two:
            self.rectangle.move_ip(0, math.sin(self.degree) * self.movement * dt)
        elif self in obstacle_group_three:             
            self.rectangle.move_ip(math.cos(self.degree) * self.movement * dt, 0)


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
        self.area = pygame.Rect(0, 100, self.screen_information.current_w, self.screen_information.current_h - 100)
        self.health_value = 3
        self.bullet_value = 10
        self.score_value = 0
        self.heart_image = pygame.image.load(_resource_path("assets/heart.png"))
        self.bullet_image = pygame.image.load(_resource_path("assets/bullet.png"))
        self.score_image = pygame.image.load(_resource_path("assets/score.png"))
        self.status_font = pygame.font.Font("freesansbold.ttf", 32)
        self.regular_font = pygame.font.Font("freesansbold.ttf", 50)
        self.conclusion_font = pygame.font.Font("freesansbold.ttf", 100)
        self.player = Player(color = "blue", x_position = 0, y_position = self.area.centery, area = self.area)
        self.goal = Goal(color = "yellow", x_position = self.area.topright[0] - RECTANGLE_X_LENGTH, y_position = self.area.centery, area = self.area)
        self.obstacles = []
        self.obstacles_one = [Obstacle(color = "red", x_position = self.area.centerx + (i * 100) , y_position = self.area.centery - (i * 100), area = self.area) for i in range(4)]
        self.obstacles_two = [Obstacle(color = "red", x_position = self.area.centerx + (i * 100) , y_position = self.area.centery - (i * 100), area = self.area) for i in range(4)]
        self.obstacles_three = [Obstacle(color = "red", x_position = self.area.centerx + (i * 100) , y_position = self.area.centery - (i * 100), area = self.area) for i in range(4)]

        self.obstacles.extend(self.obstacles_one)
        self.obstacles.extend(self.obstacles_two)
        self.obstacles.extend(self.obstacles_three)
        
    def status(self, keys):
        self.screen.blit(self.heart_image, (self.area[2] * 0.1 - 50, 0))
        self.screen.blit(self.status_font.render(f"{self.health_value}/3", True, "red"), (self.area[2] * 0.1, 0))
        
        self.screen.blit(self.bullet_image, (self.area[2] * 0.2 - 50, 0))
        self.screen.blit(self.status_font.render(f"{self.bullet_value}/10", True, "blue"), (self.area[2] * 0.2, 0))

        self.screen.blit(self.score_image, (self.area[2] * 0.3 - 50, 0)) 
        self.screen.blit(self.status_font.render(f"{self.score_value}/3", True, "green"), (self.area[2] * 0.3, 0))

        if self.score_value >= 3 or self.health_value <= 0:
            self.end_game()

            if keys[pygame.K_r]:
                self.score_value = 0
                self.health_value = 3
                self.bullet_value = 10

    def end_game(self):
        if self.health_value > 0:
            self.screen.blit(self.conclusion_font.render("Victory!", True, "green"), (self.area.centerx - 200, self.area.centery - 150))
        else:
            self.screen.blit(self.conclusion_font.render("Game Over!", True, "red"), (self.area.centerx - 200, self.area.centery - 150))

        self.screen.blit(self.regular_font.render("Press r to replay", True, "blue"), (self.screen_information.current_w * 0.5 - 50, self.screen_information.current_h * 0.5 - 150))

    def run(self):
        while self.running:
            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        self.running = False

            keys = pygame.key.get_pressed()

            self.screen.fill("white")

            if self.score_value < 3 and self.health_value > 0:
                self.movement([self.player, *self.obstacles], keys)
            self.collision([self.goal, *self.obstacles])

            for entity in [self.player, *self.obstacles, self.goal]:
                entity.draw(self.screen)

            self.status(keys)

      
            pygame.display.flip()
            self.dt = self.clock.tick(FRAMES) / 1000

        pygame.quit()
    
    def movement(self, entities, keys):
        for entity in entities:
            if entity is self.player:
                entity.motion(self.dt, keys)
            else:
                entity.motion(self.dt, self.obstacles_one, self.obstacles_two, self.obstacles_three)
            
            entity.rectangle.clamp_ip(self.area)

    def collision(self, entities):    
        for entity in entities:
            if self.player.rectangle.colliderect(entity.rectangle):
                if entity is self.goal:
                    self.score_value += 1
                else:
                    self.health_value -= 1

                self.player.rectangle.topleft = (0, self.area.centery)

if __name__ == "__main__":         
    Game("Rectangle's Challenge", "assets/player.png").run()