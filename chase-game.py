import pygame

# chasing game?
# player -> Runs through a maze, and only seems the enemy if it are on the same corridor
# advanced idea

pygame.init()
screen = pygame.display.set_mode((640, 480))
clock = pygame.time.Clock()
running = True
dt = 0

PLAYER_SPEED = 300
ENEMY_SPEED = 150

player_pos = pygame.Vector2(screen.get_width() / 2, screen.get_height() / 2)
enemy_pos = pygame.Vector2(screen.get_width() / 4, screen.get_height() / 4)

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill("black")

    pygame.draw.circle(screen, "red", player_pos, 15)
    pygame.draw.circle(screen, "blue", enemy_pos, 20)

    keys = pygame.key.get_pressed()
    if keys[pygame.K_w]:
        player_pos.y -= PLAYER_SPEED * dt
    if keys[pygame.K_s]:
        player_pos.y += PLAYER_SPEED * dt
    if keys[pygame.K_a]:
        player_pos.x -= PLAYER_SPEED * dt
    if keys[pygame.K_d]:
        player_pos.x += PLAYER_SPEED * dt

    if player_pos.__getattribute__("x") > enemy_pos.__getattribute__("x"):
        enemy_pos.x += ENEMY_SPEED * dt
    if player_pos.__getattribute__("x") < enemy_pos.__getattribute__("x"):
        enemy_pos.x -= ENEMY_SPEED * dt
    if player_pos.__getattribute__("y") > enemy_pos.__getattribute__("y"):
        enemy_pos.y += ENEMY_SPEED * dt
    if player_pos.__getattribute__("y") < enemy_pos.__getattribute__("y"):
        enemy_pos.y -= ENEMY_SPEED * dt

    pygame.display.flip()

    dt = clock.tick(60) / 1000

pygame.quit()
