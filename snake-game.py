"""Игра «Змейка» на Python + pygame.
Проект-пример для лабораторной работы №1.
"""
import random
import sys

import pygame

# --- Настройки ---
WIDTH, HEIGHT = 600, 600
CELL = 20
FPS = 10

# Цвета
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GREEN = (0, 200, 0)
DARK_GREEN = (0, 150, 0)
RED = (220, 40, 40)

def random_food(snake):
    """Случайная позиция еды, не занятая змейкой."""
    while True:
        pos = (
            random.randrange(0, WIDTH, CELL),
            random.randrange(0, HEIGHT, CELL),
        )
        if pos not in snake:
            return pos

def draw_grid(screen):
    for x in range(0, WIDTH, CELL):
        pygame.draw.line(screen, (30, 30, 30), (x, 0), (x, HEIGHT))
    for y in range(0, HEIGHT, CELL):
        pygame.draw.line(screen, (30, 30, 30), (0, y), (WIDTH, y))

def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Snake — лабораторная работа №2")
    clock = pygame.time.Clock()
    font = pygame.font.SysFont("Arial", 24)

    snake = [(WIDTH // 2, HEIGHT // 2)]
    direction = (CELL, 0)
    food = random_food(snake)
    score = 0
    running = True
    game_over = False

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN and not game_over:
                if event.key == pygame.K_UP and direction != (0, CELL):
                    direction = (0, -CELL)
                elif event.key == pygame.K_DOWN and direction != (0, -CELL):
                    direction = (0, CELL)
                elif event.key == pygame.K_LEFT and direction != (CELL, 0):
                    direction = (-CELL, 0)
                elif event.key == pygame.K_RIGHT and direction != (-CELL, 0):
                    direction = (CELL, 0)
            elif event.type == pygame.KEYDOWN and game_over:
                if event.key == pygame.K_r:
                    snake = [(WIDTH // 2, HEIGHT // 2)]
                    direction = (CELL, 0)
                    food = random_food(snake)
                    score = 0
                    game_over = False

        if not game_over:
            head = (snake[0][0] + direction[0], snake[0][1] + direction[1])

            # Проверка столкновений
            if (
                head[0] < 0 or head[0] >= WIDTH
                or head[1] < 0 or head[1] >= HEIGHT
                or head in snake
            ):
                game_over = True
            else:
                snake.insert(0, head)
                if head == food:
                    score += 1
                    food = random_food(snake)
                else:
                    snake.pop()

        # --- Отрисовка ---
        screen.fill(BLACK)
        draw_grid(screen)

        # Еда
        pygame.draw.rect(screen, RED, (*food, CELL, CELL))

        # Змейка
        for i, segment in enumerate(snake):
            color = GREEN if i == 0 else DARK_GREEN
            pygame.draw.rect(screen, color, (*segment, CELL - 1, CELL - 1))

        # Счёт
        score_text = font.render(f"Счёт: {score}", True, WHITE)
        screen.blit(score_text, (10, 10))

        if game_over:
            over_text = font.render("Игра окончена! R — рестарт", True, WHITE)
            rect = over_text.get_rect(center=(WIDTH // 2, HEIGHT // 2))
            screen.blit(over_text, rect)

        pygame.display.flip()
        clock.tick(FPS)

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()