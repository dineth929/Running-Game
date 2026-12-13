import math
import pygame
import time
from src import kid_fx
from src.level_data import LEVELS, TOTAL_LEVELS, progress, tip
from src.database import get_state, set_level_unlock, set_state
from src.paths import audio_path, character_image, image_path
from src.theme import (
    AMBER, BROWN, GOLD, GREEN, GREEN_SOFT, INK, MINT, ROSE, SURFACE, WHITE,
    box, button, font, star, stat_pill, text,
)
from src.ui_helpers import (
    blit_interactive,
    draw_ground_shadow,
    draw_rounded_panel,
    draw_text_with_shadow,
    request_quit,
    set_window_icon,
    update_cursor,
)

pygame.init()
pygame.mixer.init()
screen = pygame.display.set_mode((1100,600))
pygame.display.set_caption("Running")
set_window_icon()
background_number = get_state("bg_select")
background = pygame.image.load(image_path("backgrounds", f"background ({background_number}).png")).convert_alpha()
background = pygame.transform.smoothscale(background, (1100,600))
clock = pygame.time.Clock()
running_1 = True
run,jump,up,running_worker,jumping_worker,speed,display_on,random_number,fire,level_details_show = 1,1,338,0,0,6,0,0,1,True
bg_x1,fire_start = 0,1
fire_x1,fire_x2,fire_x3,fire_x4=background.get_width()-650,background.get_width()-300,background.get_width()-100,background.get_width()+200
bg_x2,dead_number,k1,k2,score_count,i= background.get_width(),1,1,1,0,0
high_score_x,high_score_y =  background.get_width()/2,background.get_height()/2
hurt_number,peuse_condition,speed_key,peuse_y,current_score = 1,0,False,-300,0
last_time = time.time()
is_dead,level_unlock_saved,out_music_key,pause_started,resume_jump = False,False,True,0,False
level_pass = True
firework_no,firework_round = 1,0
game_retry_image__click = pygame.Rect(0,0,0,0)
paused = pygame.image.load(image_path("ui", "paused.png")).convert_alpha()
paused = pygame.transform.smoothscale(paused, (350,150))
reseum = pygame.image.load(image_path("ui", "resume.png")).convert_alpha()
reseum = pygame.transform.smoothscale(reseum, (200,150))
exit_image = pygame.image.load(image_path("ui", "exit.png")).convert_alpha()
exit_image = pygame.transform.smoothscale(exit_image, (200,140))
peuse = pygame.image.load(image_path("ui", "peuse.png")).convert_alpha()
peuse = pygame.transform.smoothscale(peuse, (50,50))
peuse_click = peuse.get_rect(topleft=(1030,10))
reseum_click = reseum.get_rect(topleft=(650,peuse_y+120))
pause_exit_click = exit_image.get_rect(topleft=(650,peuse_y+220))
score_bar = pygame.image.load(image_path("ui", "score_bar.png")).convert_alpha()
score_bar = pygame.transform.smoothscale(score_bar, (100,30))
gold_bar_hud = pygame.image.load(image_path("ui", "gold_bar.png")).convert_alpha()
gold_bar_hud = pygame.transform.smoothscale(gold_bar_hud, (500,100))
cup_hud = pygame.image.load(image_path("ui", "cup.png")).convert_alpha()
cup_hud = pygame.transform.smoothscale(cup_hud, (45,45))
animal = get_state("runner")
score_jumping_image = pygame.image.load(character_image(animal, animal+"jump (8).png")).convert_alpha()
score_jumping_image = pygame.transform.smoothscale(score_jumping_image, (50,50))
level = get_state("level_select")
topic_font = pygame.font.SysFont("courier new", 82 , bold=True)
target_font = pygame.font.SysFont("comic sans ms", 42, bold=True)
level_font = pygame.font.SysFont("comic sans ms", 28 , bold=True)
level_topic = topic_font.render(f"... Level 0{level} ..." , True, (11,61,145))
target_text = target_font.render("Target" , True, (185, 28, 28))
target_underline = target_font.render("_______" ,True , (185, 28, 28))
level_01_text = level_font.render("\u2022 Jump 15 times over the fire without fail" , True , (15,23,42))
level_02_text = level_font.render("\u2022 Play 1 minute and 30 second without fail" , True , (15,23,42))
level_03_text = level_font.render("\u2022 Play until the score is 2000000" , True , (15,23,42))
level_04_text_01 = level_font.render("\u2022 Play until the score is 2000000 and jump 20 times" , True ,(15,23,42))
level_04_text_02 = level_font.render("over the fire" , True ,(15,23,42))
level_05_text = level_font.render("\u2022 Play 2 minutes without fail" , True, (15,23,42))
start_button = pygame.image.load(image_path("ui", "game_start_button.png")).convert_alpha()
start_button = pygame.transform.smoothscale(start_button, (230,200))
start_button_click = start_button.get_rect(topleft=(450,320))
if background_number=="1": runner_y,up = 338,338
if background_number=="2": runner_y,up = 354,354
if background_number=="3": runner_y,up = 332,332
if background_number=="4": runner_y,up = 326,326
if background_number=="5": runner_y,up = 388,388
game_over_x = background.get_width()
game_back_image = pygame.image.load(image_path("ui", "game_back.png")).convert_alpha()
game_back_image = pygame.transform.smoothscale(game_back_image, (220,100))
game_back_image_click = game_back_image.get_rect(topleft=(game_over_x+60,460))

_sprite_cache: dict[tuple, pygame.Surface] = {}
_scrim_surf: pygame.Surface | None = None


def _get_scrim(alpha: int = 120) -> pygame.Surface:
    global _scrim_surf
    if _scrim_surf is None or _scrim_surf.get_size() != screen.get_size():
        _scrim_surf = pygame.Surface(screen.get_size(), pygame.SRCALPHA)
    _scrim_surf.fill((10, 15, 30, alpha))
    return _scrim_surf


def _get_char_sprite(anim: str, kind: str, idx: int, size: tuple[int, int]) -> pygame.Surface:
    key = ("char", anim, kind, idx, size)
    if key not in _sprite_cache:
        fname = f"{anim}{kind} ({idx}).png"
        img = pygame.image.load(character_image(anim, fname)).convert_alpha()
        _sprite_cache[key] = pygame.transform.smoothscale(img, size)
    return _sprite_cache[key]


def _get_effect_sprite(folder: str, prefix: str, idx: int, ext: str, size: tuple[int, int]) -> pygame.Surface:
    key = ("fx", folder, idx, size)
    if key not in _sprite_cache:
        fname = f"{prefix} ({idx}).{ext}"
        img = pygame.image.load(image_path("effects", folder, fname)).convert_alpha()
        _sprite_cache[key] = pygame.transform.smoothscale(img, size)
    return _sprite_cache[key]


won_at = None
dead_at = 0.0


def _panel(title, line, rect, color=GREEN):
    screen.blit(_get_scrim(110), (0, 0))
    box(rect, WHITE, width=5, radius=40, shadow=9)
    text(title, "display", 62, color, center=(rect.centerx, rect.y + 52))
    text(line, "body", 20, INK, center=(rect.centerx, rect.y + 108))


def _big_button(rect, label, fill, mouse_pos, color=WHITE):
    face, hovered = button(rect, fill, mouse_pos, False, shadow=6)
    text(label, "display", 30, color, center=face.center)
    return hovered


def level_funtion(mouse_pos=(0, 0)):
    global start_button_click
    t = time.time()
    card = pygame.Rect(240, 120, 620, 390)
    _panel(f"Level {level}", tip(int(level)), card)
    frame = _get_char_sprite(animal, "walk", int(t * 10) % 10 + 1, (170, 170))
    screen.blit(frame, (300, 250 + int(math.sin(t * 4) * 5)))
    key_drop = 5 if t % 1 < 0.3 else 0
    box((540, 278 + key_drop, 210, 52), SURFACE, border=INK, radius=14, shadow=7 - key_drop)
    text("SPACE", "display", 32, INK, center=(645, 304 + key_drop))
    text("or click to jump!", "body", 18, INK, center=(645, 362))
    grow = int(4 + 4 * math.sin(t * 5))
    start_button_click = pygame.Rect(450, 424, 200, 62).inflate(grow * 2, grow)
    return _big_button(start_button_click, "GO!", GREEN, mouse_pos)


def pause_menu(mouse_pos=(0, 0)):
    global reseum_click, pause_exit_click
    _panel("Taking a break", "Ready when you are!", pygame.Rect(320, 140, 460, 320))
    reseum_click = pygame.Rect(410, 290, 280, 62)
    pause_exit_click = pygame.Rect(410, 372, 280, 58)
    hovered = _big_button(reseum_click, "Keep Going", GREEN, mouse_pos)
    return _big_button(pause_exit_click, "Home", ROSE, mouse_pos) or hovered


_hud_icons: dict[str, pygame.Surface] = {}


def _hud_icon(name: str) -> pygame.Surface:
    if not _hud_icons:
        coin = pygame.image.load(image_path("ui", "coins.png")).convert_alpha()
        _hud_icons["coin"] = pygame.transform.smoothscale(coin, (30, 30))
        man = pygame.Surface((30, 30), pygame.SRCALPHA)
        pygame.draw.circle(man, GREEN, (19, 5), 4)
        for points in (((17, 10), (13, 18)), ((13, 18), (19, 22), (17, 29)), ((13, 18), (9, 24), (3, 24)),
                       ((8, 14), (13, 10), (18, 11), (21, 16), (26, 16))):
            pygame.draw.lines(man, GREEN, False, points, 3)
        _hud_icons["run"] = man
    return _hud_icons[name]


def time_score(mouse_pos=(0, 0)):
    """Draw the top bar: coins, distance, level goal and pause button."""
    global score_count,score,peuse_click
    score_count += speed*100
    score = int(score_count)

    stat_pill(24, 18, _hud_icon("coin"), get_state("score"))
    second_x = 24 + font("mono", 22).size(get_state("score"))[0] + 68 + 10
    stat_pill(second_x, 18, _hud_icon("run"), str(score))

    card = pygame.Rect(330, 12, 440, 54)
    box(card, WHITE, shadow=5)
    chip = pygame.Rect(card.x + 28, card.y + 11, 84, 32)
    box(chip, GREEN_SOFT, border=INK)
    text(f"Level {level}", "body", 15, MINT, center=chip.center)

    title, progress_text, fraction, _ = progress(int(level), current_score, time.time() - last_time, int(score_count))
    left, right = chip.right + 18, card.right - 28
    text(title, "body", 15, INK, topleft=(left, card.y + 6))
    text(progress_text, "mono", 15, GREEN, topright=(right, card.y + 8))
    track = pygame.Rect(left, card.y + 33, right - left, 14)
    box(track, SURFACE, border=INK)
    fill = int((track.width - 4) * fraction)
    if fill > 0:
        box((track.x + 2, track.y + 2, max(10, fill), 10), AMBER, border=None)

    peuse_click = pygame.Rect(1022, 12, 54, 54)
    face, hovered = button(peuse_click, AMBER, mouse_pos, False, shadow=5)
    for dx in (-8, 3):
        pygame.draw.rect(screen, BROWN, (face.centerx + dx, face.centery - 9, 6, 18), border_radius=2)

    score_write_read()
    return hovered


def score_write_read():
    """Save a new best distance and show a small badge under the distance pill."""
    if int(get_state("distance")) < score:
        set_state("distance", score)
        badge = pygame.Rect(24, 74, 120, 30)
        box(badge, GOLD, shadow=3)
        text("New best!", "body", 15, INK, center=badge.center)


def run_worker(mouse_pos=(0, 0)):
    global run,bg_x1,bg_x2
    draw_ground_shadow(screen, 122, runner_y + 136, 94, 18, alpha=95)
    run_man = _get_char_sprite(animal, "run", run, (150,150))
    screen.blit(run_man, (50,runner_y))
    run += 1
    if run ==9: run=1
    return time_score(mouse_pos)


def jump_worker(mouse_pos=(0, 0)):
    global jump,running_worker,jumping_worker,up,current_score
    pygame.mixer.music.stop()
    height_above_ground = max(0, runner_y - up)
    shadow_w = max(44, 94 - int(height_above_ground * 0.65))
    shadow_alpha = max(35, 95 - int(height_above_ground * 0.8))
    draw_ground_shadow(screen, 122, runner_y + 136, shadow_w, 14, alpha=shadow_alpha)

    jump_man = _get_char_sprite(animal, "jump", jump, (150,150))
    screen.blit(jump_man, (50,up))
    if 1<=jump<=8 : up -= 8
    if 8<jump : up += 8
    jump += 1
    if jump==17:
        pygame.mixer.music.play(-1)
        running_worker,jumping_worker,jump = 1,0,1           
    if jump==8 and (30<fire_x1<100 or 30<fire_x2<100 or 30<fire_x3<100 or 30<fire_x4<100): 
        current_score += 1
        all_score = int(get_state("score"))
        all_score += 1
        set_state("score", all_score)
    return time_score(mouse_pos)


def fire_style_start():
    global fire_x1,fire,fire_x2,fire_x3,fire_x4
    fire1 = _get_effect_sprite("fire", "fire", fire, "gif", (120,120))
    screen.blit(fire1, (fire_x1,runner_y+37))
    screen.blit(fire1, (fire_x2,runner_y+37))
    screen.blit(fire1, (fire_x3,runner_y+37))
    screen.blit(fire1, (fire_x4,runner_y+37))
    fire += 1
    if fire==15: fire = 1
    fire_x1 -= speed
    fire_x2 -= speed
    fire_x3 -= speed
    fire_x4 -= speed
    if fire_x1 < 0 : fire_x1 = background.get_width()
    if fire_x2 < 0 : fire_x2 = background.get_width()
    if fire_x3 < 0 : fire_x3 = background.get_width()
    if fire_x4 < 0 : fire_x4 = background.get_width()


def dead_worker(mouse_pos=(0, 0)):
    global k1, dead_at, game_retry_image__click, game_back_image_click
    pygame.mixer.music.stop()
    if k1 == 1:
        k1, dead_at = 0, time.time()
    _panel("Oops!", "Good try! You can do it!", pygame.Rect(440, 130, 520, 340), AMBER)
    frame = min(10, 1 + int((time.time() - dead_at) * 12))
    screen.blit(_get_char_sprite(animal, "Dead", frame, (300, 300)), (110, 150))
    game_retry_image__click = pygame.Rect(560, 280, 280, 66)
    game_back_image_click = pygame.Rect(560, 368, 280, 58)
    hovered = _big_button(game_retry_image__click, "Try Again", GREEN, mouse_pos)
    return _big_button(game_back_image_click, "Home", ROSE, mouse_pos) or hovered


def level_pass_cong():
    """Start the winner celebration and unlock the next level."""
    global won_at, level_pass, running_worker, jumping_worker, fire_start, display_on, speed_key, jump, up
    won_at, level_pass = time.time(), False
    running_worker, jumping_worker, fire_start, display_on, speed_key = 0, 0, 0, 0, False
    jump, up = 1, runner_y
    pygame.mixer.music.stop()
    set_level_unlock(int(level) + 1, 1)  # 101 records that the last level is finished


win_buttons: dict[str, pygame.Rect] = {}


def win_screen(mouse_pos):
    age = time.time() - won_at
    screen.blit(_get_scrim(140), (0, 0))
    kid_fx.rays(age, (550, 270))
    for n, pos in enumerate(((10, 60), (790, 60))):
        frame = int(age * 10 + n * 5) % 11 + 1
        screen.blit(_get_effect_sprite("fireworks", "fireworks", frame, "png", (300, 300)), pos)
    drop = int(max(0, 1 - age * 2) ** 2 * -500)  # the card falls into place
    card = pygame.Rect(270, 96 + drop, 560, 450)
    box(card, WHITE, border=GOLD, width=8, radius=44, shadow=10)
    for i, (x, y, size) in enumerate(((430, 92, 46), (550, 66, 62), (670, 92, 46))):
        pop = min(1.0, max(0.0, age - 0.5 - i * 0.35) * 3)
        if pop:
            bounce = pop + math.sin(pop * math.pi) * 0.35
            star((x, y + drop), size * bounce + 6, INK, points=5)
            star((x, y + drop), size * bounce, GOLD, points=5)
    title = "You did it!" if int(level) < TOTAL_LEVELS else "Champion!"
    text(title, "display", 74, GREEN, center=(550, 185 + drop))
    note = f"Level {int(level) + 1} is now open!" if int(level) < TOTAL_LEVELS else "You finished every level!"
    text(note, "body", 20, INK, center=(550, 240 + drop))
    hop = int(abs(math.sin(age * 5)) * 26)
    dancer = _get_char_sprite(animal, "walk", int(age * 14) % 10 + 1, (180, 180))
    screen.blit(dancer, (460, 252 - hop + drop))
    screen.blit(pygame.transform.smoothscale(cup_hud, (90, 90)), (320, 330 - hop // 2 + drop))
    screen.blit(pygame.transform.smoothscale(cup_hud, (90, 90)), (690, 330 - hop // 2 + drop))

    win_buttons.clear()
    hovered = False
    if age > 1.2:  # short wait so a jump click cannot press a button by accident
        win_buttons["next"] = pygame.Rect(285, 456, 205, 62)
        win_buttons["more"] = pygame.Rect(500, 456, 205, 62)
        win_buttons["home"] = pygame.Rect(715, 456, 105, 62)
        hovered |= _big_button(win_buttons["next"], "Next Level" if int(level) < TOTAL_LEVELS else "Play Again", GREEN, mouse_pos)
        hovered |= _big_button(win_buttons["more"], "Keep Going", AMBER, mouse_pos, INK)
        hovered |= _big_button(win_buttons["home"], "Home", ROSE, mouse_pos)
    kid_fx.confetti(age)
    return hovered


def _reset_game():
    """Reset every piece of per-run state so the game can be played again (retry / re-entry)."""
    global running_1,run,jump,up,running_worker,jumping_worker,speed,display_on,random_number,fire
    global level_details_show,bg_x1,fire_start,fire_x1,fire_x2,fire_x3,fire_x4,bg_x2,dead_number,k1,k2
    global score_count,score,i,high_score_x,high_score_y,hurt_number,peuse_condition,speed_key,peuse_y
    global current_score,game_over_x,game_back_image_click,game_retry_image__click,is_dead,level_pass
    global firework_no,firework_round,level_unlock_saved,out_music_key,pause_started,resume_jump
    global reseum_click,pause_exit_click,_scrim_surf
    global won_at
    won_at = None
    kid_fx.reset()
    width = background.get_width()
    running_1 = True
    up = runner_y
    run,jump,running_worker,jumping_worker,speed,display_on,random_number,fire = 1,1,0,0,6,0,0,1
    level_details_show = True
    bg_x1,bg_x2,fire_start = 0,width,1
    fire_x1,fire_x2,fire_x3,fire_x4 = width-650,width-300,width-100,width+200
    dead_number,k1,k2,score_count,score,i = 1,1,1,0,0,0
    high_score_x,high_score_y = width/2,background.get_height()/2
    hurt_number,peuse_condition,speed_key,peuse_y,current_score = 1,0,False,-300,0
    game_over_x = width
    game_back_image_click = game_back_image.get_rect(topleft=(game_over_x+60,460))
    game_retry_image__click = pygame.Rect(game_over_x+60,350,220,100)
    reseum_click = reseum.get_rect(topleft=(650,peuse_y+120))
    pause_exit_click = exit_image.get_rect(topleft=(650,peuse_y+220))
    is_dead = False
    level_pass = True
    firework_no,firework_round = 1,0
    level_unlock_saved = False
    out_music_key = True
    pause_started = 0
    resume_jump = False
    _scrim_surf = None


def _begin_play():
    """Leave the level-details overlay and start running."""
    global level_details_show,running_worker,display_on,speed_key,last_time,speed
    pygame.mixer.music.play(-1)
    speed = LEVELS[int(level)]["speed"]
    level_details_show = False
    running_worker = 1
    display_on = 1
    speed_key = True
    last_time = time.time()


def game_run():
    global running_1,display_on,running_worker,jumping_worker,peuse_condition
    global level_details_show,speed,speed_key,random_number,bg_x1,bg_x2
    global fire_start,k2,screen,background_number,level,animal,background
    global won_at,fire_x1,fire_x2,fire_x3,fire_x4
    global last_time,score_jumping_image,level_topic,runner_y,up,level_pass
    global firework_no,firework_round,is_dead,out_music_key,pause_started,resume_jump,peuse_y
    screen = pygame.display.set_mode((1100,600))
    pygame.display.set_caption("Running Man")
    set_window_icon()
    background_number = get_state("bg_select")
    background = pygame.image.load(image_path("backgrounds", f"background ({background_number}).png")).convert_alpha()
    background = pygame.transform.smoothscale(background, (1100,600))
    animal = get_state("runner")
    score_jumping_image = pygame.image.load(character_image(animal, animal+"jump (8).png")).convert_alpha()
    level = get_state("level_select")
    level_topic = topic_font.render(f"... Level 0{level} ...", True, (11,61,145))
    ground = {"1": 338, "2": 354, "3": 332, "4": 326, "5": 388}.get(background_number, 338)
    runner_y = up = ground
    score_jumping_image = pygame.transform.smoothscale(score_jumping_image, (50,50))
    jump_music = pygame.mixer.Sound(audio_path("jumping.mp3"))
    out_music = pygame.mixer.Sound(audio_path("out.mp3"))
    pygame.mixer.music.load(audio_path("running.mp3"))
    _reset_game()
    last_time = time.time()
    leave_game = False

    def jump_now():
        global jumping_worker, running_worker, display_on, speed_key
        jump_music.play()
        jumping_worker, running_worker, display_on, speed_key = 1, 0, 1, True

    while running_1:
        mouse_pos = pygame.mouse.get_pos()
        any_hovered = False
        if display_on==1:
            bg_x1 -= speed
            bg_x2 -= speed
            if bg_x1 <= -background.get_width(): bg_x1 += 2*background.get_width()
            if bg_x2 <= -background.get_width(): bg_x2 += 2*background.get_width()
            screen.blit(background, (int(bg_x1),0))
            screen.blit(background, (int(bg_x2),0))
            if fire_start==1:
                fire_style_start()
            kid_fx.sky(time.time())
        if display_on==0:screen.blit(background, (0,0))
        if running_worker==1:
            kid_fx.dust(time.time(), runner_y + 136)
            any_hovered |= bool(run_worker(mouse_pos))
        if jumping_worker==1:
            any_hovered |= bool(jump_worker(mouse_pos))
        if (40<fire_x1<90 or 40<fire_x2<90 or 40<fire_x3<90 or 40<fire_x4<90) and jumping_worker==0 and speed_key:
            running_worker=0
            fire_start=0
            display_on=0
            k2=0
            is_dead = True
            if out_music_key:
                out_music.play()
                out_music_key = False
        if running_worker==1 or jumping_worker==1:
            kid_fx.cheer(current_score, time.time(), up)
        if is_dead:
            any_hovered |= bool(dead_worker(mouse_pos))
        if peuse_condition==1:
            any_hovered |= bool(pause_menu(mouse_pos))
        if level_details_show :
            any_hovered |= bool(level_funtion(mouse_pos))
        playing = (not level_details_show) and (not is_dead) and peuse_condition!=1 and won_at is None
        if playing and level_pass:
            if progress(int(level), current_score, time.time() - last_time, int(score_count))[3]:
                level_pass_cong()
        if won_at is not None:
            any_hovered |= bool(win_screen(mouse_pos))
        update_cursor(any_hovered)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running_1 = False
                leave_game = True
            elif event.type == pygame.KEYDOWN:
                if event.key in (pygame.K_SPACE, pygame.K_UP) and playing and running_worker==1 and jumping_worker==0 and k2==1:
                    jump_now()
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if won_at is not None:
                    choice = next((k for k, r in win_buttons.items() if r.collidepoint(event.pos)), None)
                    if choice == "home":
                        running_1 = False
                    elif choice == "next":
                        level = str(min(int(level) + 1, TOTAL_LEVELS))
                        set_state("level_select", level)
                        _reset_game()
                    elif choice == "more":
                        width = background.get_width()
                        fire_x1, fire_x2, fire_x3, fire_x4 = width, width + 350, width + 550, width + 850
                        won_at, running_worker, fire_start, display_on, speed_key = None, 1, 1, 1, True
                        pygame.mixer.music.play(-1)
                elif level_details_show:
                    if start_button_click.collidepoint(event.pos):
                        _begin_play()
                elif is_dead:
                    if game_retry_image__click.collidepoint(event.pos):
                        update_cursor(False)
                        _reset_game()
                        _begin_play()
                    elif game_back_image_click.collidepoint(event.pos):
                        running_1 = False
                elif peuse_condition==1:
                    if reseum_click.collidepoint(event.pos):
                        pygame.mixer.music.play(-1)
                        last_time += time.time() - pause_started   # do not count paused time
                        display_on,k2,fire_start = 1,1,1
                        if resume_jump:
                            jumping_worker = 1
                        else:
                            running_worker = 1
                        speed_key = True
                        peuse_condition = 0
                        peuse_y = -300
                    elif pause_exit_click.collidepoint(event.pos):
                        running_1 = False
                elif peuse_click.collidepoint(event.pos) and (running_worker==1 or jumping_worker==1):
                    pygame.mixer.music.stop()
                    pause_started = time.time()
                    resume_jump = (jumping_worker==1)
                    peuse_condition,running_worker,fire_start,display_on,k2,jumping_worker = 1,0,0,0,0,0
                    speed_key = False
                elif playing and running_worker==1 and jumping_worker==0 and k2==1:
                    jump_now()
        pygame.display.flip()
        clock.tick(speed if running_worker==1 or jumping_worker==1 else 30)
        if speed_key : speed += 0.008
        random_number += 1
    update_cursor(False)
    pygame.mixer.music.stop()
    if leave_game:
        request_quit()
