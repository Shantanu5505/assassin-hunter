import pygame
import random
from queue import PriorityQueue

pygame.init()

WIDTH = 600
ROWS = 20
WIN = pygame.display.set_mode((WIDTH, WIDTH))
pygame.display.set_caption("🔪 A* Assassin - Improved")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BLUE = (0, 200, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
GRAY = (200, 200, 200)

CELL_SIZE = WIDTH // ROWS
DIRS = [(-1, 0), (1, 0), (0, -1), (0, 1)]

class Node:
    def __init__(self, row, col):
        self.row = row
        self.col = col
        self.x = col * CELL_SIZE
        self.y = row * CELL_SIZE
        self.color = WHITE
        self.neighbors = []
        self.wall = False

    def get_pos(self):
        return self.row, self.col

    def draw(self, win):
        pygame.draw.rect(win, self.color, (self.x, self.y, CELL_SIZE, CELL_SIZE))

    def update_neighbors(self, grid):
        self.neighbors = []
        for d in DIRS:
            r, c = self.row + d[0], self.col + d[1]
            if 0 <= r < ROWS and 0 <= c < ROWS:
                if not grid[r][c].wall:
                    self.neighbors.append(grid[r][c])

def heuristic(a, b):
    return abs(a.row - b.row) + abs(a.col - b.col)

def a_star(grid, start, goal):
    count = 0
    open_set = PriorityQueue()
    open_set.put((0, count, start))
    came_from = {}
    g_score = {node: float("inf") for row in grid for node in row}
    f_score = {node: float("inf") for row in grid for node in row}
    g_score[start] = 0
    f_score[start] = heuristic(start, goal)
    open_set_hash = {start}

    while not open_set.empty():
        current = open_set.get()[2]
        open_set_hash.remove(current)

        if current == goal:
            path = []
            while current in came_from:
                path.append(current)
                current = came_from[current]
            path.reverse()
            return path

        for neighbor in current.neighbors:
            temp_g = g_score[current] + 1
            if temp_g < g_score[neighbor]:
                came_from[neighbor] = current
                g_score[neighbor] = temp_g
                f_score[neighbor] = temp_g + heuristic(neighbor, goal)
                if neighbor not in open_set_hash:
                    count += 1
                    open_set.put((f_score[neighbor], count, neighbor))
                    open_set_hash.add(neighbor)
    return []

def make_grid():
    return [[Node(i, j) for j in range(ROWS)] for i in range(ROWS)]

def draw_grid(win, grid):
    win.fill(WHITE)
    for row in grid:
        for node in row:
            node.draw(win)
    for i in range(ROWS):
        pygame.draw.line(win, GRAY, (0, i * CELL_SIZE), (WIDTH, i * CELL_SIZE))
        pygame.draw.line(win, GRAY, (i * CELL_SIZE, 0), (i * CELL_SIZE, WIDTH))

def get_clicked_pos(pos):
    x, y = pos
    return y // CELL_SIZE, x // CELL_SIZE

def draw_text(win, text, size, color, x, y):
    font = pygame.font.SysFont('Arial', size)
    label = font.render(text, True, color)
    win.blit(label, (x, y))

def reset_level(grid, level):
    for row in grid:
        for node in row:
            node.color = WHITE
            node.wall = False

    enemy_count = min(level + 2, 10)
    wall_count = min(level * 15, ROWS * ROWS // 3)

    assassin_pos = (0, 0)
    assassin_node = grid[assassin_pos[0]][assassin_pos[1]]
    assassin_node.color = BLUE

    walls = set()
    while len(walls) < wall_count:
        r = random.randint(0, ROWS - 1)
        c = random.randint(0, ROWS - 1)
        if (r, c) != assassin_pos:
            walls.add((r, c))
    for (r, c) in walls:
        grid[r][c].wall = True
        grid[r][c].color = BLACK

    enemies = []
    empty_cells = [(r, c) for r in range(ROWS) for c in range(ROWS)
                   if (r, c) != assassin_pos and (r, c) not in walls]
    random.shuffle(empty_cells)
    enemies_pos = empty_cells[:enemy_count]
    for (r, c) in enemies_pos:
        grid[r][c].color = RED
        enemies.append(grid[r][c])

    for row in grid:
        for node in row:
            node.update_neighbors(grid)

    return assassin_node, enemies

def main():
    grid = make_grid()
    level = 8  # Start at level 8
    max_level = 10
    assassin, enemies = reset_level(grid, level)

    path = []
    target_enemy = None
    clock = pygame.time.Clock()
    game_over = False
    victory = False

    while True:
        clock.tick(30)
        WIN.fill(WHITE)
        draw_grid(WIN, grid)
        draw_text(WIN, f"Level: {level}", 24, BLACK, 10, 10)

        if game_over:
            draw_text(WIN, "GAME OVER", 64, RED, WIDTH // 3, WIDTH // 3)
            pygame.display.update()
            continue

        if victory:
            draw_text(WIN, "YOU WIN!", 64, GREEN, WIDTH // 3, WIDTH // 3)
            pygame.display.update()
            continue

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return

            if pygame.mouse.get_pressed()[2]:
                pos = pygame.mouse.get_pos()
                r, c = get_clicked_pos(pos)
                node = grid[r][c]
                if node != assassin and node not in enemies:
                    node.wall = not node.wall
                    node.color = BLACK if node.wall else WHITE
                    for row in grid:
                        for n in row:
                            n.update_neighbors(grid)

            if pygame.mouse.get_pressed()[0]:
                pos = pygame.mouse.get_pos()
                r, c = get_clicked_pos(pos)
                clicked_node = grid[r][c]
                if clicked_node in enemies:
                    target_enemy = clicked_node
                    path = a_star(grid, assassin, target_enemy)

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r and target_enemy:
                    path = a_star(grid, assassin, target_enemy)
                if event.key == pygame.K_SPACE and enemies:
                    # Auto-target nearest reachable enemy
                    reachable = [(enemy, a_star(grid, assassin, enemy)) for enemy in enemies]
                    reachable = [(e, p) for e, p in reachable if p]
                    if reachable:
                        target_enemy, path = min(reachable, key=lambda x: len(x[1]))

        if path:
            next_node = path.pop(0)
            assassin.color = WHITE
            assassin = next_node
            assassin.color = BLUE

            if target_enemy and assassin == target_enemy:
                target_enemy.color = GREEN
                enemies.remove(target_enemy)
                target_enemy = None
                path = []

        if not enemies and not victory:
            if level < max_level:
                level += 1
                assassin, enemies = reset_level(grid, level)
                path = []
                target_enemy = None
            else:
                victory = True

        pygame.display.update()

main()
