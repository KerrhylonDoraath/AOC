##AOC2

def getInput(entry: str) -> list:
    returnList = []
    with open(entry, "r") as mFile:
        fileString = mFile.readline()
        while fileString != "":
            if fileString[-1] == "\n":
                fileString = fileString[:-1]
            returnList.append(fileString)
            fileString = mFile.readline()
    return returnList

def AOC2(inputList: list):
    cycle=["r", "o", "y", "g", "b", "v"]
    distance = 0
    start = 0
    for item in inputList[0]:
        while True:
            start = (start + 1) % len(cycle)
            distance += 1
            if cycle[start] == item:
                break
    print(distance)
    
def AOC22(inputList: str):
    idealOrdering = ["r", "v", "b", "g", "y", "o"]
    itemCount = [0, 0, 0, 0, 0, 0]
    for item in inputList[0]:
        if item == "r":
            itemCount[0] += 1
        elif item == "v":
            itemCount[1] += 1
        elif item == "b":
            itemCount[2] += 1
        elif item == "g":
            itemCount[3] += 1
        elif item == "y":
            itemCount[4] += 1
        elif item == "o":
            itemCount[5] += 1
    newInput = []
    for x in range(len(idealOrdering)):
        newInput += [idealOrdering[x] for _ in range(itemCount[x])]
    cycle=["r", "o", "y", "g", "b", "v"]
    distance = 0
    start = 0
    for item in newInput:
        while True:
            start = (start + 1) % len(cycle)
            distance += 1
            if cycle[start] == item:
                break
    print(distance)

inputList = getInput("aoc2.txt")
AOC2(inputList)

inputList = getInput("aoc2.txt")
AOC22(inputList)
