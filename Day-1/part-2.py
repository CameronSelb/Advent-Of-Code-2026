import math

def findLeastCommon():
    with open('Day-1/input.txt', 'r') as idList:
        content = idList.read().split()
        count = {v : content.count(v) for v in content}

    bottomThree = []
    smallest = min(count.values())

    while len(bottomThree) < 3 :

        for key in count:
            if count[key] == smallest:
                bottomThree.append(int(key))

        smallest += 1

    total = math.prod(bottomThree)
    print(total)

if __name__ == '__main__':
    findLeastCommon()