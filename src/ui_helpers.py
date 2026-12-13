"""Shared visual polish helpers for Pygame screens (shadows, rounded panels, hover states)."""

import pygame
from src.paths import image_path

_LAST_CURSOR_HAND: bool | None = None


def set_window_icon() -> None:
    """Apply a consistent game icon to the active Pygame window."""
    try:
        icon = pygame.image.load(image_path("ui", "coins.png")).convert_alpha()
        pygame.display.set_icon(icon)
    except pygame.error:
        pass


def draw_rounded_panel(
    surface: pygame.Surface,
    rect: pygame.Rect | tuple[int, int, int, int],
    fill_color: tuple[int, int, int, int],
    border_color: tuple[int, int, int, int] | None = None,
    border_width: int = 2,
    radius: int = 18,
    shadow_offset: int = 4,
) -> None:
    """Draw a semi-transparent rounded panel with an optional drop shadow and border."""
    r = pygame.Rect(rect)
    if shadow_offset > 0:
        shadow_surf = pygame.Surface((r.width, r.height), pygame.SRCALPHA)
        pygame.draw.rect(
            shadow_surf,
            (0, 0, 0, 85),
            shadow_surf.get_rect(),
            border_radius=radius,
        )
        surface.blit(shadow_surf, (r.x + shadow_offset, r.y + shadow_offset))

    panel_surf = pygame.Surface((r.width, r.height), pygame.SRCALPHA)
    pygame.draw.rect(
        panel_surf,
        fill_color,
        panel_surf.get_rect(),
        border_radius=radius,
    )
    if border_color is not None and border_width > 0:
        pygame.draw.rect(
            panel_surf,
            border_color,
            panel_surf.get_rect(),
            width=border_width,
            border_radius=radius,
        )
    surface.blit(panel_surf, (r.x, r.y))


def draw_text_with_shadow(
    surface: pygame.Surface,
    font: pygame.font.Font,
    text: str,
    color: tuple[int, int, int],
    pos: tuple[int, int],
    shadow_color: tuple[int, int, int] = (20, 20, 20),
    offset: tuple[int, int] = (2, 2),
    center: bool = False,
) -> None:
    """Render text with a subtle drop shadow for readability."""
    shadow_surf = font.render(text, True, shadow_color)
    main_surf = font.render(text, True, color)
    if center:
        shadow_rect = shadow_surf.get_rect(center=(pos[0] + offset[0], pos[1] + offset[1]))
        main_rect = main_surf.get_rect(center=pos)
    else:
        shadow_rect = shadow_surf.get_rect(topleft=(pos[0] + offset[0], pos[1] + offset[1]))
        main_rect = main_surf.get_rect(topleft=pos)
    surface.blit(shadow_surf, shadow_rect)
    surface.blit(main_surf, main_rect)


def draw_ground_shadow(
    surface: pygame.Surface,
    center_x: int,
    center_y: int,
    width: int,
    height: int,
    alpha: int = 90,
) -> None:
    """Draw a soft elliptical shadow beneath a character or object."""
    shadow = pygame.Surface((max(2, width), max(2, height)), pygame.SRCALPHA)
    pygame.draw.ellipse(shadow, (0, 0, 0, alpha), shadow.get_rect())
    surface.blit(shadow, (center_x - width // 2, center_y - height // 2))


def blit_interactive(
    surface: pygame.Surface,
    image: pygame.Surface,
    rect: pygame.Rect,
    mouse_pos: tuple[int, int],
    hover_scale: float = 1.07,
) -> bool:
    """Blit a button image with a gentle hover scale-up and return hover state."""
    hovered = rect.collidepoint(mouse_pos)
    if hovered:
        new_w = max(1, int(rect.width * hover_scale))
        new_h = max(1, int(rect.height * hover_scale))
        scaled = pygame.transform.smoothscale(image, (new_w, new_h))
        scaled_rect = scaled.get_rect(center=rect.center)
        surface.blit(scaled, scaled_rect)
    else:
        surface.blit(image, rect)
    return hovered


def update_cursor(any_hovered: bool) -> None:
    """Switch between hand and arrow cursors cleanly when hover state changes."""
    global _LAST_CURSOR_HAND
    if _LAST_CURSOR_HAND == any_hovered:
        return
    try:
        cursor = pygame.SYSTEM_CURSOR_HAND if any_hovered else pygame.SYSTEM_CURSOR_ARROW
        pygame.mouse.set_cursor(cursor)
        _LAST_CURSOR_HAND = any_hovered
    except pygame.error:
        pass


def request_quit() -> None:
    """Re-post a QUIT event so the parent screen also shuts down after a child screen closes."""
    pygame.event.post(pygame.event.Event(pygame.QUIT))
