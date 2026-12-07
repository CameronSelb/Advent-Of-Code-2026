def squareTreePattern():
    with open('Day-3/input.txt', 'r') as map:
        content = map.readlines()
        grid = [list(row.replace('\n','')) for row in content]


    height = len(grid)
    width = len(grid[0])

    total = 0

    for h in range(height):
        for w in range(width):
            current = grid[h][w]
            if current != '#':
                continue

            distance = width - w - 1
            for i in range(distance, 0, -1):
                if h + i >= height or w + i >= width:
                    continue
                total = total + 1 if (current == grid[h + i][w] == grid[h][w + i] == grid[h + i][w + i]) else total

    print(total)


if __name__ == '__main__':
    squareTreePattern()