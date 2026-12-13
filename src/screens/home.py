"""Home hub screen: coins, best score, runner picker, Play, Mini Games and How to Play."""

import math

import pygame

from src.database import get_state, set_state
from src.games import minigames_menu
from src.paths import audio_path, character_image, image_path
from src.screens import levels
from src.theme import (
    AMBER, BROWN, GOLD, GREEN, GREEN_SOFT, INK, MINT, MUTED, OUTLINE, ROSE, SURFACE, SURFACE_2, WHITE,
    box as _box, button as _button, check as _check, font as _font, star as _star, text as _text,
)
from src.ui_helpers import set_window_icon, update_cursor

pygame.init()
pygame.mixer.init()
screen = pygame.display.set_mode((1100, 600))
pygame.display.set_caption("Running Man")
set_window_icon()

WIDTH, HEIGHT = 1100, 600

RUNNERS = {
    "Cat": ("Ginger Cat", "Speedy Meadow Jumper"),
    "Dog": ("Sunny Dog", "Brave Trail Dasher"),
}

CARD = pygame.Rect(390, 92, 320, 404)
STAGE = pygame.Rect(430, 162, 240, 248)

_frame_cache: dict[str, list[pygame.Surface]] = {}


# ---------------------------------------------------------------- helpers

def _walk_frames(runner: str) -> list[pygame.Surface]:
    """Load the 10 walk frames, trim the empty margin and fit them to the stage."""
    if runner not in _frame_cache:
        frames = [
            pygame.image.load(character_image(runner, f"{runner}walk ({n}).png")).convert_alpha()
            for n in range(1, 11)
        ]
        bounds = frames[0].get_bounding_rect()
        bounds.unionall_ip([f.get_bounding_rect() for f in frames[1:]])
        scale = min((STAGE.width - 30) / bounds.width, (STAGE.height - 40) / bounds.height)
        size = (int(bounds.width * scale), int(bounds.height * scale))
        _frame_cache[runner] = [
            pygame.transform.smoothscale(f.subsurface(bounds), size) for f in frames
        ]
    return _frame_cache[runner]


def _image(folder: str, name: str, size: tuple[int, int]) -> pygame.Surface:
    img = pygame.image.load(image_path(folder, name)).convert_alpha()
    return pygame.transform.smoothscale(img, size)


# ---------------------------------------------------------------- sections

def _draw_header(mouse_pos, pressed, coins, best, coin_icon, cup_icon) -> dict:
    x = 24
    for icon, value in ((coin_icon, coins), (cup_icon, best)):
        width = _font("mono", 22).size(value)[0] + 68
        pill = pygame.Rect(x, 22, width, 42)
        _box(pill, WHITE, shadow=4)
        screen.blit(icon, icon.get_rect(center=(pill.x + 26, pill.centery)))
        _text(value, "mono", 22, INK, midleft=(pill.x + 48, pill.centery))
        x = pill.right + 10

    title = pygame.Rect(0, 14, _font("display", 46).size("Running Man")[0] + 64, 60)
    title.centerx = WIDTH // 2
    _box(title, WHITE, shadow=5)
    _text("Running Man", "display", 46, GREEN, center=title.center)

    rects = {"mini": pygame.Rect(848, 22, 168, 44), "help": pygame.Rect(1028, 20, 48, 48)}

    face, _ = _button(rects["mini"], AMBER, mouse_pos, pressed == "mini")
    # game controller icon
    pad = pygame.Rect(face.x + 18, face.centery - 8, 26, 17)
    pygame.draw.rect(screen, BROWN, pad, border_radius=8)
    pygame.draw.line(screen, AMBER, (pad.x + 5, pad.centery), (pad.x + 11, pad.centery), 2)
    pygame.draw.line(screen, AMBER, (pad.x + 8, pad.centery - 3), (pad.x + 8, pad.centery + 3), 2)
    pygame.draw.circle(screen, AMBER, (pad.right - 7, pad.centery), 3)
    _text("Mini Games", "body", 17, BROWN, midleft=(face.x + 52, face.centery))

    face, _ = _button(rects["help"], WHITE, mouse_pos, pressed == "help")
    pygame.draw.circle(screen, GREEN, face.center, 13)
    _text("?", "display", 26, WHITE, center=face.center)
    return rects


def _draw_card(mouse_pos, pressed, shown, saved, tick, swap_tick) -> dict:
    name, trait = RUNNERS[shown]
    is_saved = shown == saved
    pop = min(1.0, (tick - swap_tick) / 8)  # short bounce-in after switching

    _box(CARD, WHITE, width=4, radius=32, shadow=8)
    _text(name, "display", 32, INK, topleft=(CARD.x + 22, CARD.y + 14))
    _text(trait, "body", 15, MUTED, topleft=(CARD.x + 22, CARD.y + 48))

    if is_saved:
        badge = pygame.Rect(CARD.right - 132, CARD.y + 18, 112, 30)
        _box(badge, GREEN_SOFT)
        pygame.draw.circle(screen, MINT, (badge.x + 17, badge.centery), 9)
        _check((badge.x + 17, badge.centery), GREEN_SOFT)
        _text("Selected", "body", 15, MINT, midleft=(badge.x + 32, badge.centery))

    _box(STAGE, SURFACE, border=OUTLINE, radius=24)
    bob = (1 - math.cos(tick * math.tau / 66)) / 2  # 2.2 s loop at 30 fps

    shadow = pygame.Surface((int(130 - 20 * bob), 16), pygame.SRCALPHA)
    pygame.draw.ellipse(shadow, (*INK, int(90 - 40 * bob)), shadow.get_rect())
    screen.blit(shadow, shadow.get_rect(center=(STAGE.centerx, STAGE.bottom - 18)))

    frames = _walk_frames(shown)
    sprite = frames[(tick // 3) % len(frames)]
    if pop < 1:
        scale = 0.88 + 0.12 * pop
        sprite = pygame.transform.smoothscale(
            sprite, (int(sprite.get_width() * scale), int(sprite.get_height() * scale))
        )
    screen.blit(sprite, sprite.get_rect(midbottom=(STAGE.centerx, STAGE.bottom - 18 - 8 * bob)))

    button = pygame.Rect(CARD.x + 22, CARD.bottom - 68, CARD.width - 44, 46)
    fill = SURFACE_2 if is_saved else AMBER
    face, _ = _button(button, fill, mouse_pos, pressed == "select")
    label = "Ready to Run!" if is_saved else "Pick Me!"
    color = INK if is_saved else BROWN
    rect = _text(label, "body", 17, color, center=(face.centerx + 14, face.centery))
    icon = (rect.x - 18, face.centery)
    if is_saved:
        pygame.draw.circle(screen, GREEN, icon, 11)
        _check(icon, WHITE)
    else:
        _star(icon, 11, BROWN, points=5)

    # twinkles
    pulse = (math.sin(tick * math.tau / 72) + 1) / 2
    _star((CARD.right + 4, CARD.y - 2), 10 + 5 * pulse, GOLD, angle=0.2 * pulse)
    _star((CARD.x - 12, CARD.y + 92), 14 - 4 * pulse, GREEN, points=5, angle=0.2 * pulse)

    rects = {
        "select": button,
        "prev": pygame.Rect(CARD.x - 92, CARD.centery - 28, 56, 56),
        "next": pygame.Rect(CARD.right + 36, CARD.centery - 28, 56, 56),
    }
    for key, direction in (("prev", -1), ("next", 1)):
        face, _ = _button(rects[key], WHITE, mouse_pos, pressed == key, shadow=5)
        cx, cy = face.center
        pygame.draw.lines(
            screen, INK, False,
            [(cx - 5 * direction, cy - 10), (cx + 5 * direction, cy), (cx - 5 * direction, cy + 10)], 4,
        )
    return rects


def _draw_footer(mouse_pos, pressed) -> dict:
    rects = {"exit": pygame.Rect(32, 524, 128, 46), "play": pygame.Rect(836, 508, 236, 66)}

    face, _ = _button(rects["exit"], ROSE, mouse_pos, pressed == "exit")
    x, y = face.x + 34, face.centery
    pygame.draw.lines(screen, WHITE, False, [(x, y - 10), (x - 9, y - 10), (x - 9, y + 10), (x, y + 10)], 3)
    pygame.draw.line(screen, WHITE, (x - 3, y), (x + 9, y), 3)
    pygame.draw.lines(screen, WHITE, False, [(x + 4, y - 5), (x + 9, y), (x + 4, y + 5)], 3)
    _text("Exit", "body", 18, WHITE, midleft=(face.x + 60, y))

    face, _ = _button(rects["play"], GREEN, mouse_pos, pressed == "play", shadow=6)
    x, y = face.x + 34, face.centery
    pygame.draw.polygon(screen, WHITE, [(x, y - 14), (x, y + 14), (x + 22, y)])
    _text("Play Run!", "display", 36, WHITE, midleft=(face.x + 68, y))
    return rects


def _draw_help(mouse_pos, pressed) -> dict:
    veil = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
    veil.fill((*INK, 110))
    screen.blit(veil, (0, 0))

    modal = pygame.Rect(320, 108, 460, 370)
    _box(modal, WHITE, width=4, radius=32, shadow=8)
    _text("How to Play", "display", 38, GREEN, topleft=(modal.x + 32, modal.y + 22))
    _text("Quick tips for your adventure.", "body", 15, MUTED, topleft=(modal.x + 32, modal.y + 68))

    tips = (
        ("Press SPACE to jump over fires", "and collect coins!"),
        ("Switch between Cat and Dog, beat 5", "levels, and unlock 5 backgrounds."),
    )
    for index, lines in enumerate(tips):
        row = pygame.Rect(modal.x + 28, modal.y + 104 + index * 88, modal.width - 56, 76)
        _box(row, SURFACE, border=OUTLINE, radius=24)
        _star((row.x + 30, row.centery), 13, GREEN if index == 0 else GOLD, points=5)
        for n, line in enumerate(lines):
            _text(line, "body", 15, INK, midleft=(row.x + 58, row.centery - 11 + n * 22))

    rects = {
        "close": pygame.Rect(modal.right - 64, modal.y + 22, 40, 40),
        "done": pygame.Rect(modal.right - 148, modal.bottom - 68, 120, 44),
    }
    face, _ = _button(rects["close"], SURFACE_2, mouse_pos, pressed == "close", shadow=2)
    cx, cy = face.center
    pygame.draw.line(screen, INK, (cx - 6, cy - 6), (cx + 6, cy + 6), 3)
    pygame.draw.line(screen, INK, (cx - 6, cy + 6), (cx + 6, cy - 6), 3)

    face, _ = _button(rects["done"], GREEN, mouse_pos, pressed == "done")
    _text("Got It!", "body", 17, WHITE, center=face.center)
    return rects


# ---------------------------------------------------------------- main loop

def _open_window() -> None:
    """(Re)create the home window and restart its music."""
    global screen
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Running Man")
    set_window_icon()
    pygame.mixer.music.load(audio_path("main_music.mp3"))
    pygame.mixer.music.play(-1)


def _load_progress() -> tuple[str, str, str]:
    runner = get_state("runner")
    if runner not in RUNNERS:
        runner = "Cat"
    return runner, str(get_state("score")), str(get_state("distance"))


def run():
    _open_window()
    saved, coins, best = _load_progress()
    shown = saved

    background = pygame.image.load(image_path("backgrounds", "home.png")).convert()
    background = pygame.transform.smoothscale(background, (WIDTH, HEIGHT))
    tint = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
    tint.fill((246, 251, 242, 38))
    background.blit(tint, (0, 0))
    coin_icon = _image("ui", "coins.png", (30, 30))
    cup_icon = _image("ui", "cup.png", (28, 28))

    clock = pygame.time.Clock()
    tick, swap_tick = 0, -100
    help_open = False
    pressed = None  # button held down; it acts when released over the same button
    running = True

    while running:
        mouse_pos = pygame.mouse.get_pos()
        hover_pos = (-1, -1) if help_open else mouse_pos

        screen.blit(background, (0, 0))
        rects = _draw_header(hover_pos, pressed, coins, best, coin_icon, cup_icon)
        rects.update(_draw_card(hover_pos, pressed, shown, saved, tick, swap_tick))
        rects.update(_draw_footer(hover_pos, pressed))
        if help_open:
            rects = _draw_help(mouse_pos, pressed)
        update_cursor(any(r.collidepoint(mouse_pos) for r in rects.values()))

        action = None
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                pressed = next((k for k, r in rects.items() if r.collidepoint(event.pos)), None)
            elif event.type == pygame.MOUSEBUTTONUP and event.button == 1:
                if pressed in rects and rects[pressed].collidepoint(event.pos):
                    action = pressed
                pressed = None
            elif event.type == pygame.KEYDOWN:
                if help_open and event.key == pygame.K_ESCAPE:
                    help_open = False
                elif not help_open and event.key == pygame.K_LEFT:
                    action = "prev"
                elif not help_open and event.key == pygame.K_RIGHT:
                    action = "next"

        if action in ("prev", "next"):
            shown = "Dog" if shown == "Cat" else "Cat"
            swap_tick = tick
        elif action == "select":
            saved = shown
            set_state("runner", saved)
        elif action == "help":
            help_open = True
        elif action in ("close", "done"):
            help_open = False
        elif action == "exit":
            running = False
        elif action in ("play", "mini"):
            update_cursor(False)
            pygame.mixer.music.stop()
            if action == "play":
                levels.level_run()
            else:
                minigames_menu.mini_bg()
            _open_window()
            saved, coins, best = _load_progress()
            shown = saved

        pygame.display.flip()
        tick += 1
        clock.tick(30)

    update_cursor(False)
    pygame.mixer.music.stop()
