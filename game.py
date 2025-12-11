import pygame
import random
import os

# Initialize Pygame
pygame.init()

# Game variables
SCREEN_WIDTH, SCREEN_HEIGHT = 400, 600
BIRD_WIDTH, BIRD_HEIGHT = 50, 35
PIPE_WIDTH, PIPE_HEIGHT = 70, 500
PIPE_GAP = 150
GRAVITY = 0.5
JUMP_HEIGHT = -8
PIPE_SPEED = 5

# Colors
WHITE = (255, 255, 255)
GREEN = (0, 200, 0)
BLUE = (0, 0, 255)
RED = (255, 0, 0)
BLACK = (0, 0, 0)

# Set up the screen
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption('Flappy Bird')

# Load assets
bg_img = pygame.image.load('background.png')
bg_img = pygame.transform.scale(bg_img, (SCREEN_WIDTH, SCREEN_HEIGHT))

bird_img = pygame.image.load('bird.png')
bird_img = pygame.transform.scale(bird_img, (BIRD_WIDTH, BIRD_HEIGHT))

# Load sound effects
jump_sound = pygame.mixer.Sound('jump.wav')
crash_sound = pygame.mixer.Sound('crash.wav')

# Load Big Shoulders Stencil font
FONT_PATH = 'BigShouldersStencil-Bold.ttf'
font_big = pygame.font.Font(FONT_PATH, 50)
font_small = pygame.font.Font(FONT_PATH, 28)

# High score file
HIGH_SCORE_FILE = 'high_score.txt'

def get_high_score():
    if os.path.exists(HIGH_SCORE_FILE):
        with open(HIGH_SCORE_FILE, 'r') as file:
            try:
                return int(file.read())
            except ValueError:
                return 0
    return 0

def save_high_score(score):
    high_score = get_high_score()
    if score > high_score:
        with open(HIGH_SCORE_FILE, 'w') as file:
            file.write(str(score))

def draw_bird(bird_rect):
    screen.blit(bird_img, (bird_rect.x, bird_rect.y))

def draw_pipe(pipe_top_rect, pipe_bottom_rect):
    pygame.draw.rect(screen, GREEN, pipe_top_rect)
    pygame.draw.rect(screen, GREEN, pipe_bottom_rect)

def show_score(score, high_score):
    score_text = font_small.render(f'Score: {score}', True, BLACK)
    high_score_text = font_small.render(f'High Score: {high_score}', True, RED)

    # Positioning
    screen.blit(score_text, (SCREEN_WIDTH - 150, 20))
    screen.blit(high_score_text, (SCREEN_WIDTH - 170, 60))

def show_game_over(score, high_score):
    game_over_text = font_big.render('GAME OVER!', True, RED)
    final_score_text = font_small.render(f'Score: {score}', True, BLUE)
    high_score_text = font_small.render(f'High Score: {high_score}', True, RED)
    restart_text = font_small.render('Press R to Restart or ESC to Exit', True, BLACK)

    # Center alignment
    screen.blit(game_over_text, (SCREEN_WIDTH // 2 - game_over_text.get_width() // 2, SCREEN_HEIGHT // 2 - 120))
    screen.blit(final_score_text, (SCREEN_WIDTH // 2 - final_score_text.get_width() // 2, SCREEN_HEIGHT // 2 - 60))
    screen.blit(high_score_text, (SCREEN_WIDTH // 2 - high_score_text.get_width() // 2, SCREEN_HEIGHT // 2 - 20))
    screen.blit(restart_text, (SCREEN_WIDTH // 2 - restart_text.get_width() // 2, SCREEN_HEIGHT // 2 + 40))

def main():
    clock = pygame.time.Clock()
    
    # Bird setup
    bird_rect = pygame.Rect(100, SCREEN_HEIGHT // 2, BIRD_WIDTH, BIRD_HEIGHT)
    bird_velocity = 0
    
    # Pipe setup
    pipe_x = SCREEN_WIDTH
    pipe_height = random.randint(150, 400)
    pipe_top_rect = pygame.Rect(pipe_x, 0, PIPE_WIDTH, pipe_height)
    pipe_bottom_rect = pygame.Rect(pipe_x, pipe_height + PIPE_GAP, PIPE_WIDTH, PIPE_HEIGHT)
    
    # Game variables
    score = 0
    high_score = get_high_score()
    running = True
    game_over = False
    paused = False
    
    while running:
        if not game_over:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_SPACE and not paused:
                        bird_velocity = JUMP_HEIGHT
                        jump_sound.play()
                    if event.key == pygame.K_ESCAPE:
                        running = False
                    if event.key == pygame.K_p:
                        paused = not paused  # Pause/Resume the game

            if not paused:
                # Bird movement
                bird_velocity += GRAVITY
                bird_rect.y += bird_velocity
                
                # Pipe movement
                pipe_top_rect.x -= PIPE_SPEED
                pipe_bottom_rect.x -= PIPE_SPEED
                
                # Check if pipe passed the bird
                if pipe_top_rect.right < 0:
                    pipe_x = SCREEN_WIDTH
                    pipe_height = random.randint(150, 400)
                    pipe_top_rect = pygame.Rect(pipe_x, 0, PIPE_WIDTH, pipe_height)
                    pipe_bottom_rect = pygame.Rect(pipe_x, pipe_height + PIPE_GAP, PIPE_WIDTH, PIPE_HEIGHT)
                    score += 1
                
                # Collision detection
                if bird_rect.colliderect(pipe_top_rect) or bird_rect.colliderect(pipe_bottom_rect):
                    crash_sound.play()
                    game_over = True
                    save_high_score(score)
                
                # Check if bird hits ground or goes out of bounds
                if bird_rect.top <= 0 or bird_rect.bottom >= SCREEN_HEIGHT:
                    crash_sound.play()
                    game_over = True
                    save_high_score(score)
                
                # Draw background
                screen.blit(bg_img, (0, 0))
                
                # Draw bird and pipes
                draw_bird(bird_rect)
                draw_pipe(pipe_top_rect, pipe_bottom_rect)
                show_score(score, high_score)

        else:
            # Show game over screen
            show_game_over(score, get_high_score())
            
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        running = False
                    if event.key == pygame.K_r:
                        main()  # Restart game if 'R' is pressed
        
        pygame.display.update()
        clock.tick(30)
    
    pygame.quit()

if __name__ == '__main__':
    main()
