"""Cheerful animations for the run screen: balloons, dust, praise pops, sun rays and confetti."""

import math

import pygame

from src.theme import AMBER, GOLD, INK, WHITE, font, star

COLORS = ((239, 68, 68), (59, 130, 246), (34, 197, 94), AMBER, (168, 85, 247), (236, 72, 153))
PRAISE = ("Great!", "Super!", "Wow!", "Yay!", "Awesome!")
_last_jumps, _cheer_at = 0, -10.0


def reset() -> None:
    global _last_jumps, _cheer_at
    _last_jumps, _cheer_at = 0, -10.0


def sky(t: float) -> None:
    """Balloons drifting across the sky."""
    screen = pygame.display.get_surface()
    for i in range(3):
        x = 1180 - (t * (28 + i * 9) + i * 430) % 1300
        y = 135 + i * 34 + math.sin(t * 1.6 + i) * 12
        pygame.draw.line(screen, INK, (x, y + 24), (x + math.sin(t * 3 + i) * 6, y + 62), 2)
        pygame.draw.ellipse(screen, COLORS[i * 2], pygame.Rect(int(x) - 20, int(y) - 26, 40, 50))
        pygame.draw.circle(screen, WHITE, (int(x) - 8, int(y) - 12), 5)


def dust(t: float, ground: int) -> None:
    screen = pygame.display.get_surface()
    for i in range(4):
        age = (t * 2.2 + i / 4) % 1
        pygame.draw.circle(screen, (245, 236, 214), (int(95 - 70 * age), int(ground - 16 * age)), int(9 * (1 - age)) + 2)


def cheer(jumps: int, t: float, runner_top: int) -> None:
    """Pop a praise word and a star burst after each fire is cleared."""
    global _last_jumps, _cheer_at
    if jumps > _last_jumps:
        _last_jumps, _cheer_at = jumps, t
    age = t - _cheer_at
    if age > 1.1:
        return
    x, y = 190, int(runner_top - 20 - age * 50)
    for i in range(8):
        a = i * math.tau / 8 + age * 2
        star((x + math.cos(a) * (30 + age * 90), y + math.sin(a) * (30 + age * 60)),
             12 * (1.1 - age), COLORS[i % 6], points=5)
    word = PRAISE[(jumps - 1) % len(PRAISE)]
    for dx, color in ((3, INK), (0, GOLD)):
        surf = font("display", 52).render(word, True, color)
        pygame.display.get_surface().blit(surf, surf.get_rect(center=(x + dx, y + dx)))


def rays(t: float, center: tuple[int, int]) -> None:
    layer = pygame.Surface((1100, 600), pygame.SRCALPHA)
    cx, cy = center
    for i in range(12):
        a = t * 0.4 + i * math.tau / 12
        pygame.draw.polygon(layer, (254, 240, 138, 75), [
            (cx, cy), (cx + 900 * math.cos(a), cy + 900 * math.sin(a)),
            (cx + 900 * math.cos(a + 0.26), cy + 900 * math.sin(a + 0.26))])
    pygame.display.get_surface().blit(layer, (0, 0))


def confetti(t: float) -> None:
    screen = pygame.display.get_surface()
    for i in range(90):
        x = (i * 137) % 1100 + math.sin(t * 2 + i) * 22
        y = (i * 67 + t * (80 + i % 7 * 18)) % 660 - 30
        a = t * (3 + i % 4) + i
        dx, dy = math.cos(a) * 8, math.sin(a) * 8
        pygame.draw.polygon(screen, COLORS[i % 6], [(x - dx, y - dy), (x + dy / 2, y - dx / 2),
                                                    (x + dx, y + dy), (x - dy / 2, y + dx / 2)])
