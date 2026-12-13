"""Scrolling level map for 100 levels. Drag, use the mouse wheel, arrows or world buttons."""

import math

import pygame

from src import kid_fx
from src.database import get_level_unlock, get_state, set_state
from src.games import runner_game
from src.level_data import TOTAL_LEVELS, tip
from src.paths import character_image, image_path
from src.screens import backgrounds
from src.theme import (
    AMBER, BROWN, GOLD, GREEN, INK, OUTLINE, ROSE, SURFACE, WHITE,
    box, labelled_button, star, text, title_pill,
)
from src.ui_helpers import request_quit, set_window_icon, update_cursor

pygame.init()
COLORS = ((34, 197, 94), (59, 130, 246), (168, 85, 247), (236, 72, 153), (239, 68, 68))
SPACING = 170
MAX_SCROLL = 150 + (TOTAL_LEVELS - 1) * SPACING - 950


def _spot(n: int) -> tuple[int, int]:
    """Position of a level on the long map."""
    return 150 + (n - 1) * SPACING, int(305 + 105 * math.sin(n * 0.9))


def _clamp(value: float) -> float:
    return max(0, min(MAX_SCROLL, value))


def _open_window():
    screen = pygame.display.set_mode((1100, 600))
    pygame.display.set_caption("Running Man - Levels")
    set_window_icon()
    return screen


def _draw_node(n, x, y, selected, unlocked, done, hover, t):
    if unlocked:
        y += int(math.sin(t * 3 + n) * 4)
    if selected:
        for i in range(8):
            a = t * 1.5 + i * math.tau / 8
            star((x + math.cos(a) * 56, y + math.sin(a) * 56), 9, GOLD, points=5)
    r = 44 if hover and unlocked else 38
    box((x - r, y - r, r * 2, r * 2), COLORS[(n - 1) % 5] if unlocked else OUTLINE, width=5, shadow=6)
    if unlocked:
        text(str(n), "display", 40, WHITE, center=(x, y))
    else:  # padlock
        screen = pygame.display.get_surface()
        pygame.draw.lines(screen, INK, False, [(x - 9, y - 2), (x - 9, y - 16), (x + 9, y - 16), (x + 9, y - 2)], 5)
        pygame.draw.rect(screen, INK, pygame.Rect(x - 15, y - 4, 30, 23), border_radius=6)
    if done:
        star((x + 30, y + 26), 20, INK, points=5)
        star((x + 30, y + 26), 15, GOLD, points=5)
    box((x - 48, y + 54, 96, 28), WHITE, shadow=3)
    text(f"Level {n}", "body", 15, INK, center=(x, y + 68))


def level_run():
    screen = _open_window()
    backdrop = pygame.image.load(image_path("backgrounds", "level_background.png")).convert()
    backdrop = pygame.transform.smoothscale(backdrop, (1100, 600))
    tiles = (backdrop, pygame.transform.flip(backdrop, True, False))  # mirrored pair joins without a seam
    animal = get_state("runner")
    frames = [pygame.transform.smoothscale(
        pygame.image.load(character_image(animal, f"{animal}walk ({i}).png")).convert_alpha(), (90, 90))
        for i in range(1, 11)]
    unlocked = {n: n == 1 or get_level_unlock(n) == "1" for n in range(1, TOTAL_LEVELS + 2)}
    level = max(1, min(TOTAL_LEVELS, int(get_state("level_select"))))
    target = scroll = _clamp(_spot(level)[0] - 550)
    start, moved_at, locked_at, locked_number = _spot(level), -10.0, -10.0, 0
    press = None  # (mouse x, scroll) while the button is held
    dragged = False

    play = pygame.Rect(420, 512, 270, 62)
    shop = pygame.Rect(874, 522, 200, 48)
    home = pygame.Rect(958, 20, 116, 44)
    left, right = pygame.Rect(14, 272, 56, 56), pygame.Rect(1030, 272, 56, 56)
    worlds = [pygame.Rect(370 + i * 96, 22, 88, 40) for i in range(5)]
    clock = pygame.time.Clock()
    tick = 0
    running = True
    while running:
        t = tick / 30
        mouse = pygame.mouse.get_pos()
        scroll += (target - scroll) * 0.2
        shift = scroll * 0.3  # the scenery moves slower than the levels
        for i in range(int(shift // 1100), int(shift // 1100) + 2):
            screen.blit(tiles[i % 2], (int(i * 1100 - shift), 0))
        kid_fx.sky(t)

        for n in range(1, TOTAL_LEVELS):
            (x1, y1), (x2, y2) = _spot(n), _spot(n + 1)
            if x2 - scroll < -20 or x1 - scroll > 1120:
                continue
            for i in range(1, 7):
                f = (i + ((t * 1.2) % 1 if unlocked[n + 1] else 0)) / 7
                point = (int(x1 + (x2 - x1) * f - scroll), int(y1 + (y2 - y1) * f))
                pygame.draw.circle(screen, INK, point, 8)
                pygame.draw.circle(screen, GOLD if unlocked[n + 1] else OUTLINE, point, 6)

        nodes = {}
        for n in range(1, TOTAL_LEVELS + 1):
            x, y = _spot(n)
            x = int(x - scroll)
            if not -80 < x < 1180:
                continue
            if n == locked_number and t - locked_at < 0.5:
                x += int(math.sin(t * 40) * 8)
            nodes[n] = pygame.Rect(x - 40, y - 40, 80, 80)
            _draw_node(n, x, y, n == level, unlocked[n], unlocked[n + 1], nodes[n].collidepoint(mouse), t)

        step = min(1.0, t - moved_at)
        goal = _spot(level)
        x = start[0] + (goal[0] - start[0]) * step - scroll
        y = start[1] + (goal[1] - start[1]) * step - 76
        hop = abs(math.sin(step * math.pi * 3)) * 26 if step < 1 else 0
        screen.blit(frames[int(t * 10) % 10], (int(x) - 45, int(y - hop) - 45))

        title_pill("Pick a level!", 180)
        hovered = any(unlocked[n] and r.collidepoint(mouse) for n, r in nodes.items())
        current = int((scroll + 550 - 150) / SPACING) // 20
        for i, rect in enumerate(worlds):
            hovered |= labelled_button(rect, f"{i * 20 + 1}-{i * 20 + 20}", GOLD if i == current else SURFACE,
                                       INK, mouse, size=15)
        pulse = int(4 + 4 * math.sin(t * 5))
        hovered |= labelled_button(play.inflate(pulse * 2, pulse), f"Play Level {level}", GREEN, WHITE,
                                   mouse, "display", 32)
        hovered |= labelled_button(shop, "Backgrounds", AMBER, BROWN, mouse)
        hovered |= labelled_button(home, "Home", ROSE, WHITE, mouse)
        hovered |= labelled_button(left, "<", WHITE, INK, mouse, "display", 36)
        hovered |= labelled_button(right, ">", WHITE, INK, mouse, "display", 36)
        box((20, 524, 364, 46), WHITE, shadow=4)
        text(tip(level), "body", 15, INK, center=(202, 547))
        if t - locked_at < 1.8:
            box((340, 76, 420, 56), WHITE, border=ROSE, width=5, shadow=6)
            text(f"Finish Level {locked_number - 1} first!", "display", 32, ROSE, center=(550, 104))
        update_cursor(hovered)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                request_quit()
            elif event.type == pygame.MOUSEWHEEL:
                target = _clamp(target - (event.y - event.x) * 120)
            elif event.type == pygame.KEYDOWN and event.key in (pygame.K_LEFT, pygame.K_RIGHT):
                target = _clamp(target + (SPACING if event.key == pygame.K_RIGHT else -SPACING))
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                press, dragged = (event.pos[0], scroll), False
            elif event.type == pygame.MOUSEMOTION and press:
                if abs(event.pos[0] - press[0]) > 8:
                    dragged = True
                    target = scroll = _clamp(press[1] - (event.pos[0] - press[0]))
            elif event.type == pygame.MOUSEBUTTONUP and event.button == 1 and press:
                press = None
                if dragged:
                    continue
                pos = event.pos
                if play.collidepoint(pos):
                    update_cursor(False)
                    running = False
                    runner_game.game_run()
                elif shop.collidepoint(pos):
                    update_cursor(False)
                    backgrounds.background_run()
                    screen = _open_window()
                elif home.collidepoint(pos):
                    running = False
                elif left.collidepoint(pos):
                    target = _clamp(target - SPACING * 4)
                elif right.collidepoint(pos):
                    target = _clamp(target + SPACING * 4)
                elif any(r.collidepoint(pos) for r in worlds):
                    world = next(i for i, r in enumerate(worlds) if r.collidepoint(pos))
                    target = _clamp(_spot(world * 20 + 1)[0] - 150)
                else:
                    for n, rect in nodes.items():
                        if not rect.collidepoint(pos):
                            continue
                        if unlocked[n]:
                            start, moved_at, level = _spot(level), t, n
                            set_state("level_select", str(n))
                        else:
                            locked_number, locked_at = n, t
        pygame.display.flip()
        tick += 1
        clock.tick(30)
    update_cursor(False)
