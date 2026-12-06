def DistanceTravelled():


    pattern = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}

    with open('Day-2/input.txt', 'r') as program:
        content = program.read().strip()

    totalDistance = 0
    prevLight = 'r'

    for command in content:

        prevDistance = pattern[prevLight]
        nextDistance = pattern[command]

        distance = (nextDistance - prevDistance) % 6

        if distance == 0:
            distance = 6

        totalDistance += distance

        prevLight = command

    print(totalDistance)

if __name__ == '__main__':
    DistanceTravelled()