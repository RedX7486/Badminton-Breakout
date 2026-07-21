import pygame
import config

class Racket(pygame.sprite.Sprite):
    def __init__(self):
        
        # Initialize the parent Sprite class
        super().__init__()
        
        # Create the visual surface of the racket (width, height)
        self.image = pygame.Surface([100, 15])
        self.image.fill(config.COLOR_RACKET)
        
        # Fetch the rectangle bounding box of the image.
        # Pygame uses this rect to handle all positioning and collision math.
        self.rect = self.image.get_rect()
        
        # Set the starting position
        self.rect.x = (config.WIDTH // 2) - 50
        self.rect.y = config.HEIGHT - 30
        
        # Define how many pixels the racket moves per frame
        self.speed = 7

    def move_left(self):
        self.rect.x -= self.speed
        # Prevent the racket from going off the left side of the screen
        if self.rect.x < 0:
            self.rect.x = 0

    def move_right(self):
        self.rect.x += self.speed

        # Prevent the racket from going off the right side of the screen
        if self.rect.x > config.WIDTH - 100:
            self.rect.x = config.WIDTH - 100