import pygame
from src.paths import image_path
from src.screens import home
from src.theme import AMBER, GREEN, INK, SURFACE, WHITE, box, text, title_pill
from src.ui_helpers import set_window_icon


def run_loading():
    pygame.init()
    screen = pygame.display.set_mode((1100,600))
    pygame.display.set_caption("Running Man")
    set_window_icon()
    loading_image_1= pygame.image.load(image_path("loading", "loding_1.jpg")).convert_alpha()
    loading_image_1 = pygame.transform.smoothscale(loading_image_1, (1100,600))
    loading_image_2= pygame.image.load(image_path("loading", "loding_2.jpg")).convert_alpha()
    loading_image_2 = pygame.transform.smoothscale(loading_image_2, (1100,600))
    loading_image_3= pygame.image.load(image_path("loading", "loding_3.jpg")).convert_alpha()
    loading_image_3 = pygame.transform.smoothscale(loading_image_3, (1100,600))
    main_number = 0
    speed = 20
    clock = pygame.time.Clock()
    running = True
    while running:
        if 0<=main_number<=25 or 75<main_number<=100: screen.blit(loading_image_1, (0,0))
        if 25<main_number<=50 : screen.blit(loading_image_2, (0,0))
        if 50<main_number<=75 : screen.blit(loading_image_3, (0,0))
        if 0<=main_number<91 : speed = 20
        if 90<=main_number<=100 : speed = 10

        title_pill("Running Man", 550, 26, 58)
        if main_number <= 100:
            box((260, 476, 580, 96), WHITE, width=4, radius=32, shadow=7)
            text("Loading...", "display", 32, GREEN, topleft=(290, 488))
            text(f"{main_number}%", "mono", 24, INK, topright=(810, 494))
            box((288, 532, 524, 26), SURFACE, border=INK)
            if main_number:
                box((292, 536, max(18, 516 * main_number // 100), 18), AMBER, border=None)
        main_number += 1
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        clock.tick(speed)
        pygame.display.flip()
        if running and main_number == 102:
            home.run()
            running = False
    pygame.quit()


if __name__ == "__main__":
    run_loading()
