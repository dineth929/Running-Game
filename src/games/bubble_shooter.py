import pygame
import time
import random
from src.paths import image_path
from src.ui_helpers import blit_interactive, draw_rounded_panel, draw_text_with_shadow, request_quit, update_cursor

_bubble_cache: dict[str, pygame.Surface] = {}
retry_btton_click = pygame.Rect(0, 0, 0, 0)
home_button_click = pygame.Rect(0, 0, 0, 0)
stopwatch = "00:00:00"


def _get_bubble(filename: str, size: tuple[int, int]) -> pygame.Surface:
    if filename not in _bubble_cache:
        img = pygame.image.load(image_path("minigames", "bubble_shooter", filename)).convert_alpha()
        _bubble_cache[filename] = pygame.transform.smoothscale(img, size)
    return _bubble_cache[filename]


def start():
    """Run the Bubble Shooter. Returns "home" if the player chose Home, otherwise None."""
    global screen,start_time,clock,x,n,speed,y,space_press,score,k1,k2,k3,k4
    pygame.font.init()
    screen = pygame.display.set_mode((900,600))
    pygame.display.set_caption("Bubble Shooter")
    welcome_font = pygame.font.SysFont("arial", 58, bold=True)
    enter_font = pygame.font.SysFont("arial", 30, bold=True)
    background = pygame.image.load(image_path("minigames", "bubble_shooter", "background_mini_1.png")).convert()
    background = pygame.transform.smoothscale(background, (900,600))
    shooter = pygame.image.load(image_path("minigames", "bubble_shooter", "shoot.png")).convert_alpha()
    shooter = pygame.transform.smoothscale(shooter, (120,120))
    pygame.display.set_icon(shooter)
    clock = pygame.time.Clock()
    running = True
    go_home = False
    start_time = time.time()
    x,y,n,speed,space_press,score,k1,k2,hide,start_game,k3,k4 = 900,442,1,2.5,0,0,1,1,1,1,1,1
    while running:
        mouse_pos = pygame.mouse.get_pos()
        screen.blit(background, (0,0))
        screen.blit(shooter, (173,480))
        any_hovered = False
        if k3 == 0 and (k2== 0 or k1==0):
            k1,k2,k3,k4,x,y,score,space_press,speed = 1,1,1,0,900,442,0,0,2.5
            start_time = time.time()
        if hide == 1:
            draw_rounded_panel(screen, (85, 130, 730, 180), (15, 23, 42, 190), (251, 191, 36, 220), 3, 24)
            draw_text_with_shadow(screen, welcome_font, "Welcome to Bubble Shooter", (254, 240, 138), (450, 190), center=True)
            draw_text_with_shadow(screen, enter_font, "Press S key to start", (255, 255, 255), (450, 260), center=True)
        elif hide == 2:
            game_body()
            any_hovered |= bool(play_game(mouse_pos))
        if space_press == 1:
            any_hovered |= bool(black_move(mouse_pos))
        update_cursor(any_hovered)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                request_quit()
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_s and hide == 1:
                    hide = 2
                    start_time = time.time()
            if event.type == pygame.MOUSEBUTTONDOWN and (k1 == 0 or k2 == 0):
                # buttons only exist on the Game Over panel
                if retry_btton_click.collidepoint(event.pos):
                    k3=0
                elif home_button_click.collidepoint(event.pos):
                    update_cursor(False)
                    running = False
                    go_home = True
            if hide == 2:
                if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_SPACE and space_press == 0 and k1 == 1 and k2 == 1:
                            space_press = 1
        pygame.display.flip()
        clock.tick(60)
    update_cursor(False)
    return "home" if go_home else None


def game_body():
    global stopwatch
    if k1 == 1:
        time_font = pygame.font.SysFont("arial", 22, bold=True)
        elapsed_time = time.time() - start_time
        stopwatch = time.strftime("%H:%M:%S" , time.gmtime(elapsed_time))

        draw_rounded_panel(screen, (255, 6, 390, 32), (15, 23, 42, 160), (255, 255, 255, 90), 1, 12, shadow_offset=2)
        draw_text_with_shadow(screen, time_font, "Press Space key to shoot bubbles", (241, 245, 249), (450, 22), center=True)

        draw_rounded_panel(screen, (430, 560, 160, 34), (255, 255, 255, 210), (15, 23, 42, 150), 2, 12, shadow_offset=2)
        score_type = time_font.render(f"Score: {score}", True , (15,23,42))
        screen.blit(score_type, (450,566))

        draw_rounded_panel(screen, (695, 560, 190, 34), (255, 255, 255, 210), (15, 23, 42, 150), 2, 12, shadow_offset=2)
        time_watch = time_font.render(f"Time: {stopwatch}", True , (15,23,42))
        screen.blit(time_watch, (713,566))


def play_game(mouse_pos=(0, 0)):
    global x,n,speed,k1,k2,k4
    if k1 == 1:
        blue = _get_bubble("blue.png", (55,55))
        green = _get_bubble("green_ball.png", (55,55))
        red = _get_bubble("red.png", (55,55))
        x -= speed
        if n == 1: screen.blit(red, (x,80))
        elif n == 2: screen.blit(green, (x,80))
        else: screen.blit(blue, (x,80))
    if x<0 : 
        k1,k2,k4 = 0,0,1
        return game_over(mouse_pos)
    return False


def black_move(mouse_pos=(0, 0)):
    global y,space_press,score,x,n,speed,k1,k2,k4
    if k2 == 1:
        black = _get_bubble("black.png", (42,42))
        y -= 3
        screen.blit(black, (217 , y))
        if 174<=x<=250 and 36<=y<=124:
            x,y = 900,442
            score += 10
            space_press = 0
            n = random.randint(1,3)
            speed = speed + 0.2
    if y<80 and not (174<=x<=250 and 36<=y<=124):
        k1,k2,k4 = 0,0,1
        return game_over(mouse_pos)
    return False


def game_over(mouse_pos=(0, 0)):
    global k4,retry_btton,retry_btton_click,home_button,home_button_click
    if k4==1:
        draw_rounded_panel(screen, (90, 140, 720, 340), (15, 23, 42, 205), (251, 191, 36, 220), 3, 28, shadow_offset=6)
        retry_btton = pygame.image.load(image_path("ui", "game_retry.png")).convert_alpha()
        retry_btton = pygame.transform.smoothscale(retry_btton, (170,80))
        retry_btton_click = retry_btton.get_rect(topleft=(200,380))
        home_button = pygame.image.load(image_path("minigames", "bubble_shooter", "mini_game_01_home.png")).convert_alpha()
        home_button = pygame.transform.smoothscale(home_button, (170,70))
        home_button_click = home_button.get_rect(topleft=(450,380))
        hovered = False
        hovered |= blit_interactive(screen, home_button, home_button_click, mouse_pos)
        hovered |= blit_interactive(screen, retry_btton, retry_btton_click, mouse_pos)
        game_re_font = pygame.font.SysFont("arial", 82, bold=True)
        draw_text_with_shadow(screen, game_re_font, "Game Over!", (254, 240, 138), (450, 210), center=True)
        time_font = pygame.font.SysFont("arial", 28, bold=True)
        draw_text_with_shadow(screen, time_font, f"Your Score:  {score}", (255, 255, 255), (200, 275))
        draw_text_with_shadow(screen, time_font, f"Played Time:  {stopwatch}", (203, 213, 225), (200, 320))
        return hovered
    return False
