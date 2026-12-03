w, h = map(int, input().split())
route = input().strip()
ast_x = list(map(int, input().split()))
ast_y = list(map(int, input().split()))

asteroids = list(zip(ast_x, ast_y))
x, y = 0, 0

for move in route:
    dx, dy = 0, 0
    if move == 'U': dy = 1
    elif move == 'D': dy = -1
    elif move == 'R': dx = 1
    elif move == 'L': dx = -1

    if 0 <= x + dx <= w and 0 <= y + dy <= h and (x + dx, y + dy) not in asteroids:
        x, y = x + dx, y + dy
    elif 0 <= x - dx <= w and 0 <= y - dy <= h and (x - dx, y - dy) not in asteroids:
        x, y = x - dx, y - dy

print(x, y)
