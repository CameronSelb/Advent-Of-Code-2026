import math

def findMostCommon():
    with open('Day-1/input.txt', 'r') as idList:
        content = idList.read().split()
        count = {v : content.count(v) for v in content}

    topThree = []

    for i in range(max(count.values()), 0, -1):
        if len(topThree) >= 3:
            break

        for key in count:
            if count[key] == i:
                topThree.append(int(key))

    total = math.prod(topThree)
    print(total)

if __name__ == '__main__':
    findMostCommon()