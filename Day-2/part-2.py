def DistanceTravelled(content):

    pattern = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}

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

def rearangedProgram():
    
    pattern = ['r', 'o', 'y', 'g', 'b', 'v']

    with open('Day-2/input.txt', 'r') as program:
        content = program.read().strip()

    commands = list(content)
    reordedList = []
    totalCommands = len(content)
    prevCommand = 'r'
    furthestDistance = 6

    i = 0
    while i < totalCommands:
        for distance in range(furthestDistance, 0, -1):
            position = (distance + pattern.index(prevCommand)) % 6
            if pattern[position] in commands:
                reordedList.append(pattern[position])
                commands.remove(pattern[position])
                break

        prevCommand = reordedList[-1]
        i += 1

    DistanceTravelled("".join(reordedList))

if __name__ == '__main__':
    rearangedProgram()