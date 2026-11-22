import pygame

pygame.init()
pygame.display.set_caption("Knight's Challenge")
pygame.display.set_icon(pygame.image.load('knight.png'))

screen = pygame.display.set_mode((500,500))
clock = pygame.time.Clock()


while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            raise SystemExit

    screen.fill("white")

    pygame.display.flip()
    clock.tick(60)