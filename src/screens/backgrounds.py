"""Background shop: pick a scene or unlock it with coins."""

import pygame

from src.database import get_background_unlock, get_state, set_background_unlock, set_state
from src.paths import image_path
from src.theme import (
    AMBER, BROWN, GOLD, GREEN_SOFT, INK, MINT, ROSE, SURFACE_2, WHITE,
    box, image, labelled_button, stat_pill, title_pill,
)
from src.ui_helpers import request_quit, set_window_icon, update_cursor

COSTS = {1: 0, 2: 35, 3: 50, 4: 70, 5: 100}
CARDS = {n: pygame.Rect(x, y, 240, 184) for n, (x, y) in
         enumerate(((120, 100), (380, 100), (640, 100), (250, 308), (510, 308)), start=1)}


def background_run():
    screen = pygame.display.set_mode((1000, 600))
    pygame.display.set_caption("Running Man - Backgrounds")
    set_window_icon()
    backdrop = pygame.image.load(image_path("backgrounds", "background_backgroung.png")).convert()
    backdrop = pygame.transform.smoothscale(backdrop, (1000, 600))
    previews = {n: image("backgrounds", f"background ({n}).png", (216, 116)) for n in CARDS}
    coin_icon = image("ui", "coins.png", (30, 30))
    back = pygame.Rect(400, 522, 200, 50)
    clock = pygame.time.Clock()
    warn_until = 0
    running = True
    while running:
        mouse_pos = pygame.mouse.get_pos()
        chosen, coins = get_state("bg_select"), int(get_state("score"))
        screen.blit(backdrop, (0, 0))
        title_pill("Backgrounds", 500)
        stat_pill(24, 22, coin_icon, str(coins))
        hovered = False
        buttons = {}
        for n, card in CARDS.items():
            selected = chosen == str(n)
            unlocked = get_background_unlock(n) == "1"
            box(card, WHITE, border=GOLD if selected else INK, width=5 if selected else 3, radius=24, shadow=6)
            screen.blit(previews[n], (card.x + 12, card.y + 12))
            buttons[n] = pygame.Rect(card.x + 12, card.y + 136, 216, 36)
            if selected:
                label, fill, color = "Selected", GREEN_SOFT, MINT
            elif unlocked:
                label, fill, color = "Select", SURFACE_2, INK
            else:
                label, fill, color = f"Unlock: {COSTS[n]} coins", AMBER, BROWN
            hovered |= labelled_button(buttons[n], label, fill, color, mouse_pos, size=16)
        hovered |= labelled_button(back, "Back", ROSE, WHITE, mouse_pos)
        if pygame.time.get_ticks() < warn_until:
            labelled_button(pygame.Rect(720, 522, 250, 50), "Not enough coins", WHITE, ROSE, (-1, -1))
        update_cursor(hovered)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                request_quit()
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if back.collidepoint(event.pos):
                    running = False
                for n, rect in buttons.items():
                    if not rect.collidepoint(event.pos):
                        continue
                    if get_background_unlock(n) == "1":
                        set_state("bg_select", str(n))
                    elif coins >= COSTS[n]:
                        set_background_unlock(n, "1")
                        set_state("score", coins - COSTS[n])
                    else:
                        warn_until = pygame.time.get_ticks() + 2000
        pygame.display.flip()
        clock.tick(30)
    update_cursor(False)
