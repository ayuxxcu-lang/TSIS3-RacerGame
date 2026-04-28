import pygame
import random

WIDTH, HEIGHT = 400, 600

class Enemy(pygame.sprite.Sprite):
    def __init__(self, speed):
        super().__init__()
        # enemy.png суретін жүктеу
        self.image = pygame.image.load("assets/enemy.png")
        self.image = pygame.transform.scale(self.image, (40, 80))
        self.rect = self.image.get_rect()
        self.rect.center = (random.randint(40, WIDTH-40), -100)
        self.speed = speed

    def update(self):
        self.rect.move_ip(0, self.speed)
        if self.rect.top > HEIGHT:
            self.rect.top = -100
            self.rect.center = (random.randint(40, WIDTH-40), -100)

class PowerUp(pygame.sprite.Sprite):
    def __init__(self, speed):
        super().__init__()
        # Түрлеріне қарай суреттерді таңдау
        self.type = random.choice(["nitro", "shield", "repair"])
        
        # Папкадағы файл аттарымен сәйкестендіру:
        if self.type == "nitro": img_file = "assets/bolt.png"
        elif self.type == "shield": img_file = "assets/shield.png"
        else: img_file = "assets/coin.png" # repair үшін coin.png қолданамыз
        
        self.image = pygame.image.load(img_file)
        self.image = pygame.transform.scale(self.image, (30, 30))
        self.rect = self.image.get_rect()
        self.rect.center = (random.randint(40, WIDTH-40), -50)
        self.speed = speed

    def update(self):
        self.rect.move_ip(0, self.speed)
        if self.rect.top > HEIGHT:
            self.kill()