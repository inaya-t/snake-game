import pygame
import sys
import random

pygame.init()  #GAME WINDOW
WIDTH, HEIGHT = 600, 400
score = 0
game = True
window = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("snake game")

snake = [(100, 100), (80, 100), (60, 100)] #SNAKE
direction = "RIGHT"
clock = pygame.time.Clock()

food_x = random.randrange(0, WIDTH, 20)  #FOOD
food_y = random.randrange(0, HEIGHT, 20) 

font = pygame.font.SysFont(None, 36)

while game == True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if event.type == pygame.KEYDOWN: #DIRECTION ASSIGNMENT
            if event.key == pygame.K_RIGHT:
                direction = "RIGHT"
            if event.key == pygame.K_LEFT:
                direction = "LEFT"
            if event.key == pygame.K_UP:
                direction = "UP"
            if event.key == pygame.K_DOWN:
                direction = "DOWN"
                
    head_x, head_y = snake[0]

    if direction == "RIGHT": #SNAKE MOVEMENT
        head_x += 20
    elif direction == "LEFT":
        head_x -= 20
    elif direction == "UP":
        head_y -= 20
    elif direction == "DOWN": 
        head_y += 20

    snake.insert(0, (head_x, head_y))

    # FOOD EAT CHECK
    if head_x == food_x and head_y == food_y:
        food_x = random.randrange(0, WIDTH, 20)
        food_y = random.randrange(0, HEIGHT, 20)
        score = score + 1
    else:
        snake.pop()

    # WALL COLLISION
    if head_x < 0 or head_x >= WIDTH or head_y < 0 or head_y >= HEIGHT:
        game = False

    #SELF COLLISION
    if (head_x, head_y) in snake[1:]:
        game = False

    window.fill((0, 0, 0))
    for segment in snake: #DRAW SNAKE + APPLE
        pygame.draw.rect(window, (0, 255, 0), (segment[0], segment[1], 20, 20))

    pygame.draw.rect(window, (255, 0, 0), (food_x, food_y, 20, 20))

    # SCORE DISPLAY
    score_text = font.render("Score: " + str(score), True, (255, 255, 255))
    window.blit(score_text, (10, 10))

    pygame.display.flip()
    clock.tick(10) #refresh 10 ms

#GAME OVER
window.fill((0, 0, 0))
game_over_text = font.render("Game Over! Score: " + str(score), True, (255, 0, 0))
window.blit(game_over_text, (150, 180))
pygame.display.flip()

pygame.time.delay(3000)
pygame.quit()
sys.exit()
