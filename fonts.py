import pygame

pygame.init()
fonts = pygame.font.get_fonts()
for i in range(len(fonts)):
    print(f"{i + 1}: {fonts[i]}")
pygame.quit()
