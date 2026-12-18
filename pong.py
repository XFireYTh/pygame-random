import pygame

# first configuration
pygame.init()

screen = pygame.display.set_mode((1280, 720))
pygame.display.set_caption("Pong Test - By Th")

running = True
playing = False
clock = pygame.time.Clock()
dt = 0

# Constants
SIZE_BAR = (20, 150)
SPEED_BAR = 250
COLOR_BAR = (200,200,200)
BAR_INIT_POS_Y = screen.get_height() / 2 - SIZE_BAR[1] / 2
BALL_SIZE = 10
BALL_SPEED_BASE = [320, 320]
WIDTH_S = screen.get_width()
HEIGHT_S = screen.get_height()
CONSOLAS_FONT = pygame.font.SysFont('consolas', 30)

# Ball Position Class
class ballpos:
    def __init__(self, ball_size: int, ball_class_pygame: pygame.Vector2):
        self.LEFT = ball_class_pygame.x - ball_size
        self.RIGHT = ball_class_pygame.x + ball_size
        self.TOP = ball_class_pygame.y - ball_size
        self.BOTTOM = ball_class_pygame.y + ball_size

# Principal Entities (players and ball)
player_rect = pygame.Rect((5, BAR_INIT_POS_Y), SIZE_BAR)
ball = pygame.Vector2(screen.get_width() / 2, screen.get_height() / 2)
bot_rect = pygame.Rect((screen.get_width() - SIZE_BAR[0] - 5, BAR_INIT_POS_Y), SIZE_BAR)

# scoreboard
player_points = 0
bot_points = 0

# reset
def reset(player: pygame.Rect, bot: pygame.Rect, ball: pygame.Vector2, screen: pygame.Surface):
    RECT_BASE_HEIGHT = (screen.get_height() / 2) - SIZE_BAR[1] / 2
    player.y = int(RECT_BASE_HEIGHT)
    bot.y = int(RECT_BASE_HEIGHT)
    ball.x = screen.get_width() / 2
    ball.y = screen.get_height() / 2

# ball start change
def ball_change_start(ball_speed: list[int]):
    ball_speed[0] *= -1
    ball_speed[1] *= -1

while running:
    # Process Killer
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Rendering objects
    screen.fill("black")

    pygame.draw.rect(screen, COLOR_BAR, player_rect)
    pygame.draw.rect(screen, COLOR_BAR, bot_rect)
    pygame.draw.circle(screen, COLOR_BAR, ball, BALL_SIZE)

    fps = CONSOLAS_FONT.render(f"FPS: {clock.get_fps():.2f}", False, (255,255,255))
    screen.blit(fps, (0, 0))
    placar = CONSOLAS_FONT.render(f"{player_points} : {bot_points}", False, (255,255,255))
    screen.blit(placar, ((WIDTH_S / 2) - (placar.get_width() / 2), 170))

    # Ball Position Class
    BALL_POS = ballpos(BALL_SIZE, ball)

    # Keys event get
    keys = pygame.key.get_pressed()
    if not playing:
        if player_points >= 9:
            # Textos finais
            win_text = CONSOLAS_FONT.render("Você venceu!", False, (255, 255, 255))
            reset_text = CONSOLAS_FONT.render("Pressione Espaço para Reiniciar", False, (255, 255, 255))
            close_text = CONSOLAS_FONT.render("Ou pressione ESC / X para Fechar", False, (255, 255, 255))
            
            screen.blit(win_text,  ((WIDTH_S / 2) - (start_text.get_width() / 2), HEIGHT_S / 2))
            screen.blit(reset_text,  ((WIDTH_S / 2) - (start_text.get_width() / 2), HEIGHT_S / 2 + 40))
            screen.blit(close_text,  ((WIDTH_S / 2) - (start_text.get_width() / 2), HEIGHT_S / 2 + 80))

            # Verifica as chaves pro reset
            if keys[pygame.K_SPACE]:
                bot_points = 0
                player_points = 0
                playing = True

            if keys[pygame.K_ESCAPE]:
                running = False

        elif bot_points >= 9:
            # Textos finais
            win_text = CONSOLAS_FONT.render("Você perdeu!", False, (255, 255, 255))
            reset_text = CONSOLAS_FONT.render("Pressione Espaço para Reiniciar", False, (255, 255, 255))
            close_text = CONSOLAS_FONT.render("Ou pressione ESC / X para Fechar", False, (255, 255, 255))
            
            screen.blit(win_text,  ((WIDTH_S / 2) - (start_text.get_width() / 2), HEIGHT_S / 2))
            screen.blit(reset_text,  ((WIDTH_S / 2) - (start_text.get_width() / 2), HEIGHT_S / 2 + 40))
            screen.blit(close_text,  ((WIDTH_S / 2) - (start_text.get_width() / 2), HEIGHT_S / 2 + 80))
            
            # Verifica as chaves pro reset            
            if keys[pygame.K_SPACE]:
                bot_points = 0
                player_points = 0
                playing = True


            if keys[pygame.K_ESCAPE]:
                running = False
        else: 
            start_text = CONSOLAS_FONT.render("Pressione Espaço para Começar", False, (255, 255, 255))
            screen.blit(start_text, ((WIDTH_S / 2) - (start_text.get_width() / 2), HEIGHT_S / 2))
            if keys[pygame.K_SPACE]:
                playing = True
    else:

        # Player Movement Configuration
        if keys[pygame.K_w] or keys[pygame.K_UP]:
            if player_rect.top > 15:
                player_rect.y -= SPEED_BAR * dt
        if keys[pygame.K_s] or keys[pygame.K_DOWN]:
            if player_rect.bottom < HEIGHT_S - 15:
                player_rect.y += SPEED_BAR * dt

        # Bot Movement configuration
        if bot_rect.center[1] > ball.y:
            if bot_rect.top > 15:
                bot_rect.y -= SPEED_BAR * dt

        if bot_rect.center[1] < ball.y:
            if bot_rect.bottom < HEIGHT_S - 15:
                bot_rect.y += SPEED_BAR * dt

        if BALL_POS.LEFT <= player_rect.right and BALL_POS.RIGHT >= player_rect.right + BALL_SIZE and ball.y >= player_rect.top and ball.y <= player_rect.bottom:
            BALL_SPEED_BASE[0] *= -1

        if BALL_POS.RIGHT >= bot_rect.left and BALL_POS.LEFT <= bot_rect.left - BALL_SIZE and ball.y >= bot_rect.top and ball.y <= bot_rect.bottom:
            BALL_SPEED_BASE[0] *= -1

        if BALL_POS.TOP <= 15 or BALL_POS.BOTTOM >= HEIGHT_S - 15:
            BALL_SPEED_BASE[1] *= -1

        if BALL_POS.LEFT <= 5:
            reset(player_rect, bot_rect, ball, screen)
            ball_change_start(BALL_SPEED_BASE)
            bot_points += 1
            playing = False

        if BALL_POS.RIGHT >= WIDTH_S:
            reset(player_rect, bot_rect, ball, screen)
            ball_change_start(BALL_SPEED_BASE)
            player_points += 1
            playing = False

        ball.x += BALL_SPEED_BASE[0] * dt
        ball.y += BALL_SPEED_BASE[1] * dt   

        if player_points >= 9 or bot_points >= 9:
            playing = False
        


    pygame.display.flip()
    dt = clock.tick(60) / 1000

pygame.quit()
