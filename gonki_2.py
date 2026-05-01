import pygame
import sys
import random  # Импортируем модуль для случайных чисел

# Настройки
WIDTH, HEIGHT = 800, 400
FPS = 60
FINISH_LINE_X = WIDTH - 50

# Цвета
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)        # Игрок
BLUE = (0, 0, 255)       # Бот 1
GREEN = (0, 200, 0)      # Бот 2
YELLOW = (255, 255, 0)   # Бот 3

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("2D Гонки — Управление с клавиатуры")
clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 24)

class Car:
    def __init__(self, color, y, is_player=False):
        self.color = color
        self.x = 50
        self.y = y
        self.speed = 0
        self.max_speed = 5 if is_player else random.uniform(1.5, 3.0)
        self.acceleration = 0.3
        self.deceleration = 0.1
        self.finished = False
        self.is_player = is_player

    def move(self):
        if self.finished:
            return

        if self.is_player:
            keys = pygame.key.get_pressed()
            if keys[pygame.K_RIGHT]:
                self.speed += self.acceleration
            if keys[pygame.K_LEFT]:
                self.speed -= self.acceleration

            # Торможение при отпускании газа
            if not (keys[pygame.K_RIGHT] or keys[pygame.K_LEFT]):
                if self.speed > 0:
                    self.speed -= self.deceleration
                elif self.speed < 0:
                    self.speed += self.deceleration

            # Ограничение скорости
            self.speed = max(-self.max_speed, min(self.speed, self.max_speed))
        else:
            # Боты едут с постоянной скоростью
            self.speed = self.max_speed

        self.x += self.speed

        if self.x >= FINISH_LINE_X:
            self.finished = True

    def draw(self):
        pygame.draw.rect(screen, self.color, (self.x, self.y, 40, 20))

# Создаём машины: игрок + боты
cars = [
    Car(RED, 100, is_player=True),      # Игрок
    Car(BLUE, 150),                     # Бот 1
    Car(GREEN, 200),                    # Бот 2
    Car(YELLOW, 250),                   # Бот 3
]

winner_text = ""
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    if not winner_text:
        for car in cars:
            car.move()
            if car.finished and not winner_text:
                winner_text = f"Победа! {'Игрок' if car.is_player else 'Бот'} на {car.color} машине!"

    screen.fill(WHITE)
    pygame.draw.line(screen, BLACK, (FINISH_LINE_X, 0), (FINISH_LINE_X, HEIGHT), 3)
    for car in cars:
        car.draw()

    if winner_text:
        text_surface = font.render(winner_text, True, BLACK)
        screen.blit(text_surface, (WIDTH // 2 - text_surface.get_width() // 2, HEIGHT // 2))

    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
sys.exit()