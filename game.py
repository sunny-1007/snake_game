import pygame
from snake import Snake
from food import Food

class Game:
    def __init__(self, width=600, height=400, block_size=20):
        self.width = width
        self.height = height
        self.block_size = block_size
        self.snake = Snake(width // 2, height // 2, block_size)
        self.food = Food(block_size, width, height)
        self.score = 0
        self.running = True

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    self.snake.change_direction((0, -1))
                elif event.key == pygame.K_DOWN:
                    self.snake.change_direction((0, 1))
                elif event.key == pygame.K_LEFT:
                    self.snake.change_direction((-1, 0))
                elif event.key == pygame.K_RIGHT:
                    self.snake.change_direction((1, 0))

    def update(self):
        self.snake.move()
        if self.snake.body[0] == self.food.position:
            self.snake.grow()
            self.food.respawn()
            self.score += 1
        if self.snake.check_collision(self.width, self.height):
            self.running = False

    def draw(self, screen):
        screen.fill((0, 0, 0))
        self.snake.draw(screen)
        self.food.draw(screen)
        pygame.display.flip()

    def run(self):
        pygame.init()
        screen = pygame.display.set_mode((self.width, self.height))
        pygame.display.set_caption("Змейка")
        clock = pygame.time.Clock()

        while self.running:
            self.handle_events()
            self.update()
            self.draw(screen)
            clock.tick(10)  # скорость змейки

        pygame.quit()
        print(f"Игра окончена! Ваш счёт: {self.score}")