"""Shared look for every menu screen: colours, fonts, rounded boxes and chunky buttons."""

import math

import pygame

from src.paths import ASSETS_DIR, image_path

# Colours taken from the home hub design
INK = (24, 29, 23)
WHITE = (255, 255, 255)
GREEN = (0, 101, 44)
GREEN_SOFT = (21, 128, 61)
MINT = (211, 255, 213)
AMBER = (254, 166, 25)
BROWN = (104, 64, 0)
GOLD = (245, 158, 11)
ROSE = (151, 52, 74)
SURFACE = (240, 245, 236)
SURFACE_2 = (234, 239, 230)
OUTLINE = (190, 202, 188)
MUTED = (63, 73, 63)

_shape_cache: dict[tuple, pygame.Surface] = {}
_font_cache: dict[tuple[str, int], pygame.font.Font] = {}


def font(kind: str, size: int) -> pygame.font.Font:
    """Use the design fonts from assets/fonts if present, else a rounded system font."""
    key = (kind, size)
    if key not in _font_cache:
        filename = {"display": "Boogaloo-Regular.ttf",
                    "body": "Capriola-Regular.ttf",
                    "mono": "SourceCodePro-Bold.ttf"}[kind]
        path = ASSETS_DIR / "fonts" / filename
        if path.exists():
            _font_cache[key] = pygame.font.Font(str(path), size)
        else:
            names = "consolas,couriernew" if kind == "mono" else "comicsansms,trebuchetms,arial"
            _font_cache[key] = pygame.font.SysFont(names, int(size * 0.9), bold=kind != "body")
    return _font_cache[key]


def text(text, kind, size, color, **position) -> pygame.Rect:
    surf = font(kind, size).render(text, True, color)
    rect = surf.get_rect(**position)
    pygame.display.get_surface().blit(surf, rect)
    return rect


def box(rect, fill, border=INK, width=2, radius=999, shadow=0) -> None:
    """Smooth rounded box with a solid 'toy' shadow underneath."""
    rect = pygame.Rect(rect)
    radius = min(radius, rect.height // 2, rect.width // 2)
    key = (rect.size, fill, border, width, radius, shadow)
    if key not in _shape_cache:
        s = 3  # draw large, then shrink, for smooth edges
        big = pygame.Surface((rect.width * s, (rect.height + shadow) * s), pygame.SRCALPHA)
        body = pygame.Rect(0, 0, rect.width * s, rect.height * s)
        if shadow:
            pygame.draw.rect(big, INK, body.move(0, shadow * s), border_radius=radius * s)
        pygame.draw.rect(big, border or fill, body, border_radius=radius * s)
        if border and width:
            inner = body.inflate(-2 * width * s, -2 * width * s)
            pygame.draw.rect(big, fill, inner, border_radius=max(0, radius - width) * s)
        _shape_cache[key] = pygame.transform.smoothscale(big, (rect.width, rect.height + shadow))
    pygame.display.get_surface().blit(_shape_cache[key], rect.topleft)


def button(rect, fill, mouse_pos, pressed, shadow=4) -> tuple[pygame.Rect, bool]:
    """Draw a chunky button. Returns the rect to draw its content on, and hover state."""
    hovered = rect.collidepoint(mouse_pos)
    drop = 0
    if pressed:
        drop = shadow - 1
    elif hovered:
        drop = -2
    face = rect.move(0, drop)
    box(face, fill, shadow=max(1, shadow - drop))
    return face, hovered


def star(center, radius, color, points=4, angle=0.0) -> None:
    cx, cy = center
    verts = []
    for n in range(points * 2):
        r = radius if n % 2 == 0 else radius * (0.32 if points == 4 else 0.48)
        a = angle - math.pi / 2 + n * math.pi / points
        verts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    pygame.draw.polygon(pygame.display.get_surface(), color, verts)


def check(center, color) -> None:
    x, y = center
    pygame.draw.lines(pygame.display.get_surface(), color, False, [(x - 5, y), (x - 1, y + 4), (x + 6, y - 4)], 3)


def image(folder: str, name: str, size: tuple[int, int]) -> pygame.Surface:
    img = pygame.image.load(image_path(folder, name)).convert_alpha()
    return pygame.transform.smoothscale(img, size)


def labelled_button(rect, label, fill, color, mouse_pos, kind="body", size=18) -> bool:
    face, hovered = button(rect, fill, mouse_pos, False)
    text(label, kind, size, color, center=face.center)
    return hovered


def title_pill(label: str, center_x: int, top: int = 14, size: int = 46) -> None:
    pill = pygame.Rect(0, top, font("display", size).size(label)[0] + 64, size + 14)
    pill.centerx = center_x
    box(pill, WHITE, shadow=5)
    text(label, "display", size, GREEN, center=pill.center)


def stat_pill(x: int, y: int, icon: pygame.Surface, value: str) -> None:
    pill = pygame.Rect(x, y, font("mono", 22).size(value)[0] + 68, 42)
    box(pill, WHITE, shadow=4)
    pygame.display.get_surface().blit(icon, icon.get_rect(center=(pill.x + 26, pill.centery)))
    text(value, "mono", 22, INK, midleft=(pill.x + 48, pill.centery))
