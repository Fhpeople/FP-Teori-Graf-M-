import pygame
import time

N = 8
SIZE = 80
WIDTH = HEIGHT = N * SIZE
FPS = 60

WHITE = (240, 217, 181)
BROWN = (181, 136, 99)
BLUE = (50, 50, 200)
RED = (200, 50, 50)
BLACK = (30, 30, 30)

MOVES = [
    (2, 1), (1, 2), (-1, 2), (-2, 1),
    (-2, -1), (-1, -2), (1, -2), (2, -1)
]

board = [[-1]*N for _ in range(N)]
path = []

def reset_board():
    for i in range(N):
        for j in range(N):
            board[i][j] = -1
    path.clear()

def is_valid(x, y):
    return 0 <= x < N and 0 <= y < N and board[x][y] == -1

def degree(x, y):
    return sum(is_valid(x+dx, y+dy) for dx, dy in MOVES)

def knight_tour(x, y, step):
    board[x][y] = step
    path.append((x, y))

    if step == N*N - 1:
        return True

    moves = sorted(
        [(degree(x+dx, y+dy), x+dx, y+dy)
         for dx, dy in MOVES if is_valid(x+dx, y+dy)]
    )

    for _, nx, ny in moves:
        if knight_tour(nx, ny, step+1):
            return True

    board[x][y] = -1
    path.pop()
    return False

def is_closed_tour():
    sx, sy = path[0]
    ex, ey = path[-1]
    return any(ex+dx == sx and ey+dy == sy for dx, dy in MOVES)

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Knight's Tour - Click & Reset")
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 36)

def draw_board():
    for i in range(N):
        for j in range(N):
            color = WHITE if (i+j)%2==0 else BROWN
            pygame.draw.rect(screen, color, (j*SIZE, i*SIZE, SIZE, SIZE))

def draw_path(steps):
    for i in range(1, steps):
        x1, y1 = path[i-1]
        x2, y2 = path[i]
        pygame.draw.line(
            screen, BLACK,
            (y1*SIZE+SIZE//2, x1*SIZE+SIZE//2),
            (y2*SIZE+SIZE//2, x2*SIZE+SIZE//2), 3
        )

def draw_knight(x, y):
    pygame.draw.circle(
        screen, BLUE,
        (y*SIZE+SIZE//2, x*SIZE+SIZE//2),
        SIZE//3
    )

def draw_step_number(x, y, num):
    text = font.render(str(num), True, RED)
    screen.blit(text, (y*SIZE + 5, x*SIZE + SIZE - text.get_height() - 5))

def draw_text(text):
    label = font.render(text, True, RED)
    screen.blit(label, (10, 10))

running = True
started = False
step = 1
status_text = "Click a square to start"

while running:
    clock.tick(FPS)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN and event.key == pygame.K_r:
            reset_board()
            started = False
            step = 1
            status_text = "Click a square to start"

        if event.type == pygame.MOUSEBUTTONDOWN and not started:
            mx, my = pygame.mouse.get_pos()
            start_y = mx // SIZE
            start_x = my // SIZE

            reset_board()
            knight_tour(start_x, start_y, 0)

            status_text = "CLOSED TOUR" if is_closed_tour() else "OPEN TOUR"
            started = True
            step = 1

    screen.fill((0, 0, 0))
    draw_board()

    if started:
        draw_path(step)

        for i in range(step):
            x, y = path[i]
            draw_step_number(x, y, i + 1)

        x, y = path[min(step-1, len(path)-1)]
        draw_knight(x, y)

        if step < len(path):
            step += 1
            time.sleep(0.15)

    draw_text(status_text)
    pygame.display.update()

pygame.quit()