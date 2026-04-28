import pygame
import sys

# Түстер
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (200, 200, 200)
BLUE = (0, 0, 255)

class Button:
    def __init__(self, text, x, y, w, h, color):
        self.text = text
        self.rect = pygame.Rect(x, y, w, h)
        self.color = color

    def draw(self, screen, font):
        pygame.draw.rect(screen, self.color, self.rect)
        txt_surf = font.render(self.text, True, WHITE)
        screen.blit(txt_surf, (self.rect.x + (self.rect.w - txt_surf.get_width()) // 2, 
                               self.rect.y + (self.rect.h - txt_surf.get_height()) // 2))

    def is_clicked(self, pos):
        return self.rect.collidepoint(pos)

def get_username(screen, font):
    """Ойыншының атын енгізу терезесі"""
    name = ""
    input_active = True
    while input_active:
        screen.fill(BLACK)
        prompt = font.render("Enter Your Name:", True, WHITE)
        name_surf = font.render(name + "|", True, BLUE)
        
        screen.blit(prompt, (100, 200))
        screen.blit(name_surf, (100, 250))
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN and name != "":
                    input_active = False
                elif event.key == pygame.K_BACKSPACE:
                    name = name[:-1]
                else:
                    if len(name) < 10: # Аты тым ұзын болмасын
                        name += event.unicode
        
        pygame.display.flip()
    return name

def draw_main_menu(screen, font):
    """Басты мәзір"""
    screen.fill(BLACK)
    title = font.render("SUPER RACER ARCADE", True, WHITE)
    screen.blit(title, (60, 100))
    
    play_btn = Button("PLAY", 100, 200, 200, 50, BLUE)
    leader_btn = Button("LEADERBOARD", 100, 270, 200, 50, BLUE)
    settings_btn = Button("SETTINGS", 100, 340, 200, 50, BLUE)
    quit_btn = Button("QUIT", 100, 410, 200, 50, (200, 0, 0))
    
    play_btn.draw(screen, font)
    leader_btn.draw(screen, font)
    settings_btn.draw(screen, font)
    quit_btn.draw(screen, font)
    
    return play_btn, leader_btn, settings_btn, quit_btn