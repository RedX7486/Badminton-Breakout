import pygame
import sys
import config
from block import Block
from racket import Racket
from shuttle import Shuttle


# A helper function to quickly draw centered text on the screen.
def draw_text(surface, text, size, x, y, color = (255, 255, 255)):
    # None == default Pygame font
    font = pygame.font.Font(None, size) 
    text_surface = font.render(text, True, color)
    text_rect = text_surface.get_rect(center = (x, y))
    surface.blit(text_surface, text_rect)

def main():
    # Initialize Pygame modules
    pygame.init()
    
    # Setup the graphics canvas and game clock
    screen = pygame.display.set_mode((config.WIDTH, config.HEIGHT))
    pygame.display.set_caption("Badminton Breakout")
    clock = pygame.time.Clock()
    
    # Pygame uses "Groups" to efficiently update and draw multiple sprites at once
    all_sprites = pygame.sprite.Group()
    blocks_group = pygame.sprite.Group()
    
    # Instantiate our player racket and add it to the group
    player_racket = Racket()
    all_sprites.add(player_racket)

    # Instantiate the shuttle and add it to the group
    shuttle = Shuttle()
    all_sprites.add(shuttle)

    
    # Load the cake image from the file
    cake_image = pygame.image.load("cake.jpg")

    # Scale the image so it doesn't take up the whole screen
    cake_image = pygame.transform.scale(cake_image, (config.WIDTH, config.HEIGHT))

    # Get the rect so we can center it
    cake_rect = cake_image.get_rect()
    cake_rect.center = (config.WIDTH // 2, config.HEIGHT // 2)



    # Generate a grid of blocks
    for row in range(0):
        for col in range(10):
            # Calculate the X and Y coordinates with spacing
            block_x = col * 70 + 50
            block_y = row * 30 + 50
            
            block = Block(block_x, block_y)
            all_sprites.add(block)
            blocks_group.add(block)

    STATE_MENU = 0
    STATE_COUNTDOWN = 1
    STATE_PLAYING = 2
    STATE_WIN = 3

    current_state = STATE_MENU
    countdown_start_time = 0

    lives = 3
    running = True
    while running:
        clock.tick(config.FPS)
        
        
        for event in pygame.event.get():
            
            # Stops the game
            if event.type == pygame.QUIT:
                running = False
            
            # If a key is pressed down the countdown will start and then the game will start
            if event.type == pygame.KEYDOWN:
                
                # If we are on the menu screen, pressing SPACE starts the countdown
                if current_state == STATE_MENU and event.key == pygame.K_SPACE:
                    current_state = STATE_COUNTDOWN
                    
                    # Record the exact time the spacebar was pressed
                    countdown_start_time = pygame.time.get_ticks()
                
        # Input Handling
        # Get a dictionary of all keys currently being pressed down
        if current_state == STATE_PLAYING or current_state == STATE_COUNTDOWN:
            
            keys = pygame.key.get_pressed()
            if keys[pygame.K_LEFT] or keys[pygame.K_a]:
                player_racket.move_left()

            if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
                player_racket.move_right()
            
        # Game Logic Update only if playing
        if current_state == STATE_PLAYING:
            # This calls the update() method on every sprite in the group
            all_sprites.update()

            # Collision:
            # If the shuttle and the racket touch, trigger a bounce
            if pygame.sprite.collide_rect(shuttle, player_racket):
                # We use negative absolute value to force the shuttle to always travel UPWARD 
                shuttle.velocity[1] = -abs(shuttle.velocity[1])

                # Calculate where the shuttle hit the racket
                offset = shuttle.rect.centerx - player_racket.rect.centerx

                # Change the X velocity based on the hit location
                shuttle.velocity[0] = offset // 8
            
            for block in blocks_group:
                if shuttle.rect.colliderect(block.rect):
                    
                    # Check if it hit the left or right side
                    if shuttle.rect.centerx < block.rect.left or shuttle.rect.centerx > block.rect.right:
                        shuttle.velocity[0] *= -1  # Reverse X velocity
                    else:
                        # Otherwise, it hit the top or bottom
                        shuttle.velocity[1] *= -1  # Reverse Y velocity
                        
                    # Destroy the block and break the loop to prevent double-hits
                    block.kill()
                    break

            # If there is no blocks the player wins
            if len(blocks_group) == 0 and current_state != STATE_WIN:
                current_state = STATE_WIN
                win_text_index = 0

            if shuttle.rect.top >= config.HEIGHT:
                lives -= 1
                if lives > 0:
                    shuttle.rect.x = config.WIDTH // 2
                    shuttle.rect.y = config.HEIGHT // 2
                    shuttle.velocity = [4, 4]
                    player_racket.rect.centerx = config.WIDTH // 2
                    
                    # Pause the game and trigger the countdown
                    current_state = STATE_COUNTDOWN
                    countdown_start_time = pygame.time.get_ticks()

                else:
                    draw_text("You did not get your price, sorry", 64, config.WIDTH // 2, config.HEIGHT // 2)
                    running = False
            
        # Drawing
        screen.fill(config.COLOR_BG)

        # Only draw the sprites if we haven't won yet
        if current_state != STATE_WIN:
            all_sprites.draw(screen)
        
        if current_state == STATE_MENU:
            # Draw the Happy Birthday message and instructions
            draw_text(screen, "Win for a secret message", 64, config.WIDTH // 2, config.HEIGHT // 2 - 50, (255, 215, 0)) 
            draw_text(screen, "Press SPACE to Play", 36, config.WIDTH // 2, config.HEIGHT // 2 + 50)
            
        elif current_state == STATE_COUNTDOWN:
            # Calculate how many seconds have passed
            current_time = pygame.time.get_ticks()
            time_elapsed_ms = current_time - countdown_start_time
            time_elapsed_sec = time_elapsed_ms / 1000
            
            # 3 seconds minus the time elapsed gives us the countdown number
            time_left = 3 - int(time_elapsed_sec)
            
            if time_left > 0:
                draw_text(screen, str(time_left), 100, config.WIDTH // 2, config.HEIGHT // 2)
                
            else:
                # Countdown finished, switch to playing!
                current_state = STATE_PLAYING

        elif current_state == STATE_WIN:
            # Clear the screen to background color
            screen.fill(config.COLOR_BG)
            
            # Draw the cake first
            screen.blit(cake_image, cake_rect)

            draw_text(screen, "YOU WIN!", 70, config.WIDTH // 2, config.HEIGHT // 2 - 80, (50, 255, 50))

            messages = [
                "Happy Birthday!",
                "I wish you always the best",
                "thank you for being my friend"
            ]

            # Calculate total letters across all lines so the counter knows when to stop
            total_chars = sum(len(line) for line in messages)
            
            # Increase the index slowly
            if win_text_index < total_chars:
                win_text_index += 0.3 
                
            # Use the index as a "budget" for how many characters we can draw right now
            chars_left_to_draw = int(win_text_index)
            y_offset = 30  # Starting Y position for the first line
            
            for line in messages:
                # If we've run out of characters to draw, stop looking at the remaining lines
                if chars_left_to_draw <= 0:
                    break 
                    
                # Figure out how much of THIS specific line we are allowed to draw
                amount_to_draw = min(len(line), chars_left_to_draw)
                current_text = line[:amount_to_draw]
                
                # Draw the sliced text
                draw_text(screen, current_text, 40, config.WIDTH // 2, config.HEIGHT // 2 + y_offset)
                
                # Subtract the letters we just drew from our budget before moving to the next line
                chars_left_to_draw -= len(line)
                
                # Move the Y position down by 30 pixels for the next line
                y_offset += 40

        # Draw Lives
        if current_state == STATE_PLAYING or current_state == STATE_COUNTDOWN:
            draw_text(screen, "Lives: " + str(lives), 24, 50, 20)

        pygame.display.flip()

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()