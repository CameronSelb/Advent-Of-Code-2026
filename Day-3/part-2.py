def  rotatedSquareTreePattern():
    with open('Day-3/input.txt', 'r') as map:
        content = map.readlines()
        grid = [list(row.replace('\n','')) for row in content]

    height = len(grid)
    width = len(grid[0])

    squares = set()

    for h in range(height):
        for w in range(width):
            current = grid[h][w]

            if current != '#':
                continue

            distance = max(height, width)

            for i in range(1, distance):
                for rotation in range(-width, width):

                    if not (
                        0 <= h + i < height and
                        0 <= w - rotation < width and
                        0 <= h + rotation < height and
                        0 <= w + i < width and
                        0 <= h + i + rotation < height and
                        0 <= w + i - rotation < width
                    ):
                        continue

                    bottom_left = grid[h + i][w - rotation]
                    top_right = grid[h + rotation][w + i]
                    bottom_right = grid[h + i + rotation][w + i - rotation]

                    if current == bottom_left == top_right == bottom_right:

                        corners = frozenset([
                            (h, w),
                            (h + i, w - rotation),
                            (h + rotation, w + i),
                            (h + i + rotation, w + i - rotation)
                        ])

                        squares.add(corners)

    print(len(squares))

    
if __name__ == '__main__':
    rotatedSquareTreePattern()