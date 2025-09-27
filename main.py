from random import *
from pygame import *

init()

win_size = 1200, 800
window = display.set_mode(win_size)
clock = time.Clock()

FPS = 60

player_rect = Rect(150,win_size[1]//2 - 100,100,100) #Rect(x,y,width,height)

def generate_pipes(count, pipe_width=140, gap=280, min_height = 50,
                    max_height = 440, distance = 650):
    pipes = []
    start_x = win_size[0]
    for i in range(count):
        height = randint(min_height,max_height)
        top_pipe = Rect(start_x,0,pipe_width,height)
        bottom_pipe = Rect(start_x, height+gap, pipe_width, win_size[1]-(height+gap))
        pipes.extend([top_pipe,bottom_pipe])
        start_x += distance
    return pipes
    
pipes = generate_pipes(150)
score = 0
lose = False
y_vel = 2


running = True
while running:
    for e in event.get():
        if e .type == QUIT:
            running = False

    window.fill('sky blue')
    draw.rect(window, 'red',player_rect)

    for pipe in pipes[:]:
        if not lose:
            pipe.x -= 10
            draw.rect(window, 'green',pipe)
        if pipe.x <= -10:
            pipes.remove(pipe)
            score += 0.5

        if player_rect.colliderect(pipe):
            lose = True

    if len(pipes) <8:
        pipes += generate_pipes(150)

    clock.tick(FPS)
    display.update()

    keys = key.get_pressed()
    if keys[K_w] and not lose: player_rect.y -= 15
    if keys[K_s] and not lose: player_rect.y += 15
    if keys[K_r] and lose:
        lose = False
        score = 0
        pipes = generate_pipes(150)
        player_rect.y = win_size[1] // 2 - 100
        y_vel = 2
    if player_rect.y > win_size[1] - player_rect.h: lose = False
    if lose:
        player_rect.y += y_vel
        y_vel *= 1.1

quit()