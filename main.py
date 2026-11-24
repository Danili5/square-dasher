import pygame
import math

pygame.init()
pygame.display.set_caption("Knight's Challenge")
pygame.display.set_icon(pygame.image.load('knight.png'))

screen = pygame.display.set_mode((500, 500))
clock = pygame.time.Clock()
degrees = 0
arrow_state = 'ready'
dt = 0

player_image = pygame.image.load('knight.png')
player_coordinates = [200, 10]

opponent_image = pygame.image.load('opponent.png')
opponent_coordinates = [250, 150]

arrow_coordinates = [player_coordinates[0], player_coordinates[1]]

def player():
    screen.blit(player_image, (player_coordinates[0], player_coordinates[1]))

def opponent():
    screen.blit(opponent_image, (opponent_coordinates[0], opponent_coordinates[1]))

def arrow():
    screen.blit(pygame.image.load('arrow.png'), (player_coordinates[0] + 20, arrow_coordinates[1] + 20))

while True:
    screen.fill("green")
    screen.blit(pygame.image.load('background.jpg'), (0, 0))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            raise SystemExit

    keys = pygame.key.get_pressed()
    if keys[pygame.K_w]:
        if player_coordinates[1] > 10:
            player_coordinates[1] -= 300 * dt
    if keys[pygame.K_s]:
        if player_coordinates[1] < 390:
            player_coordinates[1] += 300 * dt
    if keys[pygame.K_a]:
        if player_coordinates[0] > 10:
            player_coordinates[0] -= 300 * dt
    if keys[pygame.K_d]:
        if player_coordinates[0] < 390:
            player_coordinates[0] += 300 * dt
    if keys[pygame.K_SPACE]:
        arrow_state = 'fire'
        arrow_coordinates[0], arrow_coordinates[1] = player_coordinates[0], player_coordinates[1]

    if arrow_state == 'fire':
        arrow()

        arrow_coordinates[1] += 10

        if arrow_coordinates[1] >= 500:
            arrow_state = 'ready'
    if arrow_state == 'ready':
        arrow_coordinates[0], arrow_coordinates[1] = player_coordinates[0], player_coordinates[1]

    if abs(opponent_coordinates[0] - arrow_coordinates[0]) < 40 and abs(opponent_coordinates[1] - arrow_coordinates[1]) < 40 and arrow_state == 'fire':
        opponent_coordinates = [250, 150]

    if abs(player_coordinates[0] - opponent_coordinates[0]) < 40 and abs(player_coordinates[1] - opponent_coordinates[1]) < 40:
        player_coordinates = [200, 10]
    
    opponent_coordinates[0] += math.cos(math.radians(degrees)) * 2
    opponent_coordinates[1] += math.sin(math.radians(degrees)) * 2
    degrees += 1
                
    player() 
    opponent()

    pygame.display.flip()
    dt = clock.tick(60) / 1000