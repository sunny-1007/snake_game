import random
import pygame

class Food:
    def __init__(self, block_size, width, height):
        self.block_size = block_size
        self.width = width
        self.height = height
        self.position = self.random_position()

    def random_position(self):
        x = random.randrange(0, self.width, self.block_size)
        y = random.randrange(0, self.height, self.block_size)
        return (x, y)

    def respawn(self):
        self.position = self.random_position()

    def draw(self, screen):
        pygame.draw.rect(screen, (255, 0, 0), (*self.position, self.block_size, self.block_size))