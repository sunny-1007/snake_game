import pygame

class Snake:
    def __init__(self, x, y, block_size):
        self.block_size = block_size
        self.body = [(x, y)]
        self.direction = (1, 0)  # начальное направление — вправо

    def move(self):
        head_x, head_y = self.body[0]
        dx, dy = self.direction
        new_head = (head_x + dx * self.block_size, head_y + dy * self.block_size)
        self.body = [new_head] + self.body[:-1]

    def grow(self):
        self.body.append(self.body[-1])

    def change_direction(self, direction):
        # Запрет поворота на 180 градусов
        if (direction[0] * -1, direction[1] * -1) != self.direction:
            self.direction = direction

    def draw(self, screen):
        for segment in self.body:
            pygame.draw.rect(screen, (0, 255, 0), (*segment, self.block_size, self.block_size))

    def check_collision(self, width, height):
        head = self.body[0]
        # Столкновение со стеной
        if not (0 <= head[0] < width and 0 <= head[1] < height):
            return True
        # Столкновение с собой
        if head in self.body[1:]:
            return True
        return False