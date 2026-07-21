import pygame
import config
from racket import Racket

class Shuttle(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        
        # Create a square surface for the shuttlecock
        self.image = pygame.Surface([16, 16])

        # Make the background of this square completely transparent
        # We fill it with black and then tell Pygame to treat black as invisible
        self.image.fill((0, 0, 0))
        self.image.set_colorkey((0, 0, 0))
        
        # Draw a circle onto our transparent surface
        # Arguments: (surface, color, center_coordinates [x, y], radius)
        pygame.draw.circle(self.image, config.COLOR_SHUTTLE, (8, 8), 8)
        
        # Fetch the rectangular bounding box for collision math
        self.rect = self.image.get_rect()
        
        # Start it right in the middle of the screen
        self.rect.x = config.WIDTH // 2
        self.rect.y = config.HEIGHT // 2
        
        # Set the velocity [x_speed, y_speed]
        # Positive X moves right, Positive Y moves DOWN
        self.velocity = [4, 4]

    def update(self):
        # Apply the velocity to the position
        self.rect.x += self.velocity[0]
        self.rect.y += self.velocity[1]
        
        # Collision: 
        # Bounce off the left and right walls
        if self.rect.x <= 0 or self.rect.x >= config.WIDTH - 16:
            # Reverse the X velocity
            self.velocity[0] = -self.velocity[0]
            
        # Bounce off the ceiling
        if self.rect.y <= 0:
            # Reverse the Y velocity
            self.velocity[1] = -self.velocity[1]


        