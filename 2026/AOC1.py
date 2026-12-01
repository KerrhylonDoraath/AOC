##AOC1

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


def AOC1(inputList):
    collectedIDs = []
    complete = False
    while inputList != []:
        searcher = 0
        foundCount = 1
        while inputList[searcher] == -1:
            searcher += 1
            if searcher >= len(inputList):
                complete = True
                break
        if complete:
            break
        item = inputList[searcher]
        inputList[searcher] = -1
        searcher += 1
        while searcher < len(inputList):
            if inputList[searcher] == item:
                foundCount += 1
                inputList[searcher] = -1
            searcher += 1
        collectedIDs.append((item, foundCount))
                
    iterations = 3
    currentIteration = 0
    total = 1
    while currentIteration < 3:
        currentIteration += 1
        searchIndex = 0
        currentMax = 0
        while searchIndex < len(collectedIDs):
            if collectedIDs[searchIndex][1] > collectedIDs[currentMax][1]:
                currentMax = searchIndex
            searchIndex += 1
        total *= int(collectedIDs[currentMax][0])
        collectedIDs.pop(currentMax)
    print(total)

def AOC12(inputList):
    collectedIDs = []
    complete = False
    while inputList != []:
        searcher = 0
        foundCount = 1
        while inputList[searcher] == -1:
            searcher += 1
            if searcher >= len(inputList):
                complete = True
                break
        if complete:
            break
        item = inputList[searcher]
        inputList[searcher] = -1
        searcher += 1
        while searcher < len(inputList):
            if inputList[searcher] == item:
                foundCount += 1
                inputList[searcher] = -1
            searcher += 1
        collectedIDs.append((item, foundCount))
                
    iterations = 3
    currentIteration = 0
    total = 1
    while currentIteration < 3:
        currentIteration += 1
        searchIndex = 0
        currentMin = 0
        while searchIndex < len(collectedIDs):
            if collectedIDs[searchIndex][1] < collectedIDs[currentMin][1]:
                currentMin = searchIndex
            searchIndex += 1
        total *= int(collectedIDs[currentMin][0])
        collectedIDs.pop(currentMin)
    print(total)

inputList = getInput("aoc1.txt")
AOC1(inputList)

inputList = getInput("aoc1.txt")
AOC12(inputList)
