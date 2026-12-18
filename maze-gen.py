import pygame

pygame.init()

pygame.display.set_caption("Maze Generation")
running = True
clock = pygame.time.Clock()
dt = 0

# Map setting
MAP = [
    "##########",
    "#  #   # #",
    "#  #   # #",
    "#      # #",
    "#  ##### #",
    "#        #",
    "#  #######",
    "#  #  O  #",
    "#        #",
    "##########"
]

WALL_WIDTH = 20
WIDTH_S = len(MAP[0]) * WALL_WIDTH
HEIGHT_S = len(MAP) * WALL_WIDTH

PLAYER_SPEED = 250


screen = pygame.display.set_mode((WIDTH_S, HEIGHT_S))

walls = []
player = None
for y, line in enumerate(MAP):
    for x, cell in enumerate(line):
        if cell == "#":
            rect = pygame.Rect((x * WALL_WIDTH, y * WALL_WIDTH), (WALL_WIDTH, WALL_WIDTH))
            walls.append(rect)
        if cell == "O":
            player = pygame.Rect((x * WALL_WIDTH, y * WALL_WIDTH), (WALL_WIDTH / 2, WALL_WIDTH / 2))
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill((0,0,0))

    

    keys = pygame.key.get_pressed()

    dx = (keys[pygame.K_a] - keys[pygame.K_d]) * PLAYER_SPEED * dt
    dy = (keys[pygame.K_w] - keys[pygame.K_s]) * PLAYER_SPEED * dt

    if type(player) is pygame.Rect:
        player.x -= dx
        for wall in walls:
            if player.colliderect(wall):
                if dx > 0:
                    player.left = wall.right
                elif dx < 0:
                    player.right = wall.left

        player.y -= dy
        for wall in walls:    
            if player.colliderect(wall):
                if dy > 0:
                    player.top = wall.bottom
                elif dy < 0:
                    player.bottom = wall.top

        pygame.draw.rect(screen, (150, 20, 20), player)
    
    for wall in walls:
        pygame.draw.rect(screen, (230, 230, 230), wall)

    pygame.display.flip()
    dt = clock.tick(60) / 1000

pygame.quit()
