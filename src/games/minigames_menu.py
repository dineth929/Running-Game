import pygame
from src.paths import image_path
from src.games import bubble_shooter
from src.theme import AMBER, BROWN, GREEN, INK, ROSE, WHITE, box, image, labelled_button, text, title_pill
from src.ui_helpers import request_quit, set_window_icon, update_cursor

pygame.font.init()


def _open_snakes_ladders() -> None:
    """Run the Tk-based Snakes & Ladders game (it builds its window at import time, so reload on re-entry)."""
    import importlib
    import sys
    name = "src.games.snakes_ladders"
    if name in sys.modules:
        importlib.reload(sys.modules[name])
    else:
        importlib.import_module(name)


def _open_window():
    screen = pygame.display.set_mode((1100, 600))
    pygame.display.set_caption("Mini Games")
    set_window_icon()
    return screen


def mini_bg():
    screen = _open_window()
    background = pygame.image.load(image_path("backgrounds", "home.png")).convert()
    background = pygame.transform.smoothscale(background, (1100, 600))
    games = (
        ("Bubble Shooter", image("minigames/menu", "mini_02_bg.png", (150, 150))),
        ("Snakes & Ladders", image("minigames/menu", "home_mini_2.png", (150, 150))),
    )
    cards = [pygame.Rect(x, 128, 360, 350) for x in (165, 575)]
    plays = [pygame.Rect(card.centerx - 90, card.bottom - 74, 180, 50) for card in cards]
    back = pygame.Rect(475, 516, 150, 50)
    clock = pygame.time.Clock()
    running = True
    while running:
        mouse_pos = pygame.mouse.get_pos()
        screen.blit(background, (0, 0))
        title_pill("Mini Games", 550, 22)
        hovered = False
        for i, (name, icon) in enumerate(games):
            card = cards[i]
            box(card, WHITE, width=4, radius=28, shadow=7)
            screen.blit(icon, icon.get_rect(center=(card.centerx, card.y + 108)))
            text(name, "display", 32, INK, center=(card.centerx, card.y + 224))
            hovered |= labelled_button(plays[i], "Play", GREEN, WHITE, mouse_pos)
        hovered |= labelled_button(back, "Back", ROSE, WHITE, mouse_pos)
        update_cursor(hovered)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                request_quit()
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if plays[0].collidepoint(event.pos):
                    update_cursor(False)
                    if bubble_shooter.start() == "home":
                        running = False
                    else:
                        screen = _open_window()
                elif plays[1].collidepoint(event.pos):
                    update_cursor(False)
                    _open_snakes_ladders()
                    screen = _open_window()
                elif back.collidepoint(event.pos):
                    running = False
        pygame.display.flip()
        clock.tick(30)
    update_cursor(False)
