with open('input.txt') as f:
    map = f.readlines()

# PART 1
squares = 0
for y, row in enumerate(map):
    for x, spot in enumerate(row[:-1]):
        if spot == '.':
            continue
        for xp, check in enumerate(row[x+1:min(x+len(map)-y, len(row)-1)]):
            if check == '#' and map[y+xp+1][x] == '#' and map[y+xp+1][x+xp+1] == '#':
                squares+=1
print(squares)

# PART 2
squares = set()
for y, row in enumerate(map):
    for x, val in enumerate(row[:-1]):
        if val != '#':
            continue
        for y_p, row_p in enumerate(map):
            for x_p, val_p in enumerate(row_p[:-1]):
                if val_p != '#':
                    continue
                dx = x_p - x
                dy = y_p - y
                if not dx and not dy:
                    continue
                if dy < 0 or dx < 0:
                    continue
                if y+dx >= len(map) or x-dy < 0 or map[y+dx][x-dy] != '#':
                    continue
                if y+dx+dy >= len(map) or x-dy+dx >= len(map) or x-dy+dx < 0 or map[y+dx+dy][x-dy+dx] != '#':
                    continue
                squares.add(frozenset(((x,y),(x_p,y_p),(x-dy,y+dx),(x-dy+dx,y+dx+dy))))
print(len(squares))
