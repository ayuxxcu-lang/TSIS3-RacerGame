import pygame
import sys
import random
from racer import Enemy, PowerUp
from ui import Button, get_username, draw_main_menu
from persistence import load_json, save_json, add_to_leaderboard

# 1. Инициализация
pygame.init()
pygame.mixer.init()

WIDTH, HEIGHT = 400, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("TSIS 3: Super Racer Arcade")
clock = pygame.time.Clock()
font = pygame.font.SysFont("Verdana", 20)

# 2. Дыбыстарды жүктеу
try:
    engine_sound = pygame.mixer.Sound("assets/engine.mp3")
    crash_sound = pygame.mixer.Sound("assets/crash.wav")
    powerup_sound = pygame.mixer.Sound("assets/powerup.wav")
    coin_sound = pygame.mixer.Sound("assets/coin.wav")
    engine_sound.set_volume(0.2)
except:
    engine_sound = crash_sound = powerup_sound = coin_sound = None

# Ойын айнымалылары
SPEED = 5
SCORE = 0
DISTANCE = 0
USERNAME = ""

def reset_game():
    global SPEED, SCORE, DISTANCE
    SPEED = 5
    SCORE = 0
    DISTANCE = 0

def game_loop():
    global SPEED, SCORE, DISTANCE, USERNAME
    
    # Суреттерді жүктеу
    player_img = pygame.image.load("assets/player.png")
    player_img = pygame.transform.scale(player_img, (45, 85))
    road_img = pygame.image.load("assets/road.png")
    road_img = pygame.transform.scale(road_img, (WIDTH, HEIGHT))
    
    player_rect = player_img.get_rect(center=(200, 500))
    
    enemies = pygame.sprite.Group()
    powerups = pygame.sprite.Group()
    
    # Қалқан мен Нитро таймерлері
    active_shield = False
    nitro_timer = 0
    
    if engine_sound: engine_sound.play(-1)

    running = True
    while running:
        # 1. Фонды (жолды) салу
        screen.blit(road_img, (0, 0))

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        # 2. Басқару
        keys = pygame.key.get_pressed()
        move_speed = 10 if nitro_timer > 0 else 7
        if keys[pygame.K_LEFT] and player_rect.left > 0: player_rect.x -= move_speed
        if keys[pygame.K_RIGHT] and player_rect.right < WIDTH: player_rect.x += move_speed

        # 3. Difficulty Scaling & Spawning
        DISTANCE += 0.1
        SPEED = 5 + (int(DISTANCE) // 50) # Әр 50 метр сайын жылдамдық артады

        if random.randint(1, 90) == 1 and len(enemies) < 3:
            new_enemy = Enemy(SPEED)
            enemies.add(new_enemy)
        
        if random.randint(1, 150) == 1:
            new_pu = PowerUp(SPEED)
            powerups.add(new_pu)

        # 4. Жаңарту (Update)
        enemies.update()
        powerups.update()
        if nitro_timer > 0: nitro_timer -= 1

        # 5. Соқтығысу (Collisions)
        # Жаумен соқтығысу
        player_sprite = pygame.sprite.Sprite()
        player_sprite.rect = player_rect
        if pygame.sprite.spritecollide(player_sprite, enemies, False):
            if active_shield:
                active_shield = False
                if powerup_sound: powerup_sound.play()
                for e in enemies:
                    if player_rect.colliderect(e.rect): e.rect.top = -100
            else:
                if engine_sound: engine_sound.stop()
                if crash_sound: crash_sound.play()
                pygame.time.delay(1000)
                add_to_leaderboard(USERNAME, int(SCORE + DISTANCE), DISTANCE)
                return "GAME_OVER"

        # Бонустарды жинау
        hit_pu = pygame.sprite.spritecollide(player_sprite, powerups, True)
        for pu in hit_pu:
            if pu.type == "nitro":
                nitro_timer = 180 
                if powerup_sound: powerup_sound.play()
            elif pu.type == "shield":
                active_shield = True
                if powerup_sound: powerup_sound.play()
            elif pu.type == "repair":
                SCORE += 100
                if coin_sound: coin_sound.play()

        # 6. Экранға шығару (Drawing)
        enemies.draw(screen)
        powerups.draw(screen)
        screen.blit(player_img, player_rect)
        
        # Shield эффектісі
        if active_shield:
            pygame.draw.circle(screen, (0, 255, 255), player_rect.center, 50, 3)

        # Интерфейс
        s_txt = font.render(f"Score: {int(SCORE + DISTANCE)}", True, (255, 255, 255))
        d_txt = font.render(f"Dist: {int(DISTANCE)}m", True, (255, 255, 255))
        screen.blit(s_txt, (10, 10))
        screen.blit(d_txt, (10, 40))
        
        if nitro_timer > 0:
            n_txt = font.render("!!! NITRO !!!", True, (255, 250, 0))
            screen.blit(n_txt, (WIDTH - 140, 10))

        pygame.display.flip()
        clock.tick(60)

def main():
    global USERNAME
    while True:
        # Басты мәзірді шығару
        play, leader, settings, quit_btn = draw_main_menu(screen, font)
        pygame.display.flip()
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                pos = pygame.mouse.get_pos()
                if play.is_clicked(pos):
                    USERNAME = get_username(screen, font)
                    reset_game()
                    game_loop()
                if quit_btn.is_clicked(pos):
                    pygame.quit()
                    sys.exit()

if __name__ == "__main__":
    main()