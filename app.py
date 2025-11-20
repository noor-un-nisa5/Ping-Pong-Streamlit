import pygame
import sys

pygame.init()

# Fullscreen window
screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
WIDTH, HEIGHT = screen.get_size()

pygame.display.set_caption("Ping Pong Fullscreen with Score")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

# Paddle + Ball settings
PADDLE_WIDTH, PADDLE_HEIGHT = 20, 120
BALL_SIZE = 20

player1 = pygame.Rect(50, HEIGHT//2 - PADDLE_HEIGHT//2, PADDLE_WIDTH, PADDLE_HEIGHT)
player2 = pygame.Rect(WIDTH - 70, HEIGHT//2 - PADDLE_HEIGHT//2, PADDLE_WIDTH, PADDLE_HEIGHT)
ball = pygame.Rect(WIDTH//2 - BALL_SIZE//2, HEIGHT//2 - BALL_SIZE//2, BALL_SIZE, BALL_SIZE)

ball_speed_x = 7
ball_speed_y = 7
paddle_speed = 8

# Scores
score1 = 0
score2 = 0

# Font
font = pygame.font.SysFont("Arial", 50)

clock = pygame.time.Clock()

# Game loop
while True:
    screen.fill(BLACK)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        # ESC to exit
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                pygame.quit()
                sys.exit()

    keys = pygame.key.get_pressed()

    # PLAYER 1 MOVEMENT
    if keys[pygame.K_w] and player1.top > 0:
        player1.y -= paddle_speed
    if keys[pygame.K_s] and player1.bottom < HEIGHT:
        player1.y += paddle_speed

    # PLAYER 2 MOVEMENT
    if keys[pygame.K_i] and player2.top > 0:
        player2.y -= paddle_speed
    if keys[pygame.K_k] and player2.bottom < HEIGHT:
        player2.y += paddle_speed

    # BALL MOVEMENT
    ball.x += ball_speed_x
    ball.y += ball_speed_y

    # Bounce from top/bottom
    if ball.top <= 0 or ball.bottom >= HEIGHT:
        ball_speed_y *= -1

    # Bounce from paddles
    if ball.colliderect(player1) or ball.colliderect(player2):
        ball_speed_x *= -1

    # Score update
    if ball.left <= 0:
        score2 += 1
        ball.center = (WIDTH//2, HEIGHT//2)
        ball_speed_x = 7
        ball_speed_y = 7

    if ball.right >= WIDTH:
        score1 += 1
        ball.center = (WIDTH//2, HEIGHT//2)
        ball_speed_x = -7
        ball_speed_y = 7

    # Drawing paddles and ball
    pygame.draw.rect(screen, WHITE, player1)
    pygame.draw.rect(screen, WHITE, player2)
    pygame.draw.ellipse(screen, WHITE, ball)
    pygame.draw.aaline(screen, WHITE, (WIDTH//2, 0), (WIDTH//2, HEIGHT))

    # Draw scores
    score_text = font.render(f"{score1}    {score2}", True, WHITE)
    screen.blit(score_text, (WIDTH//2 - score_text.get_width()//2, 20))

    pygame.display.flip()
    clock.tick(60)
