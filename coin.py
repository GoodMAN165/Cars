import pygame

class Coin:
    def __init__(self, center, size, color):
        self.color = color
        self.radius = size // 2
        self.rect = pygame.Rect(0, 0, size, size)
        self.rect.center = center

    def draw(self, surface):
        pygame.draw.circle(surface, self.color, self.rect.center, self.radius)
        pygame.draw.circle(surface, (200, 150, 0), self.rect.center, self.radius, 2)