import pygame
import config

class Block(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        
        # Create the visual block
        self.image = pygame.Surface([60, 20])
        self.image.fill(config.COLOR_BLOCK)
        
        # Set its exact starting position based on the provided x and y
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y