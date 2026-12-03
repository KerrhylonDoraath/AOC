##AOC3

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

def isSquare(x1, y1, size, inputList) -> bool:
    if inputList[y1][x1] == "#" and \
    inputList[y1][x1+size] == "#" and \
    inputList[y1+size][x1] == "#" and \
    inputList[y1+size][x1+size] == "#":
        return True
    return False

def isSquarePrime(x1, y1, size, inputList) -> int:
    returnCount = 0
    if inputList[y1][x1] == "#" and \
    inputList[y1][x1+size] == "#" and \
    inputList[y1+size][x1] == "#" and \
    inputList[y1+size][x1+size] == "#":
        returnCount += 1

    ##now to account for rotations
    rotationalOffset = 1
    gridSize = len(inputList)
    while rotationalOffset<size:
        if y1 < gridSize and x1+rotationalOffset < gridSize and \
           y1+rotationalOffset < gridSize and x1+size < gridSize and \
           y1+size-rotationalOffset < gridSize and x1 < gridSize and \
           y1+size < gridSize and x1+size-rotationalOffset < gridSize:
            if inputList[y1][x1+rotationalOffset] == "#" and \
               inputList[y1+rotationalOffset][x1+size] == "#" and \
               inputList[y1+size-rotationalOffset][x1] == "#" and \
               inputList[y1+size][x1+size-rotationalOffset] == "#":
                returnCount += 1
        rotationalOffset += 1
    return returnCount

def AOC3(inputList: str):
    gridWidth = len(inputList[0])
    gridHeight = len(inputList)

    startX = 0
    startY = 0
    offsetAdd = 1
    squareCount = 0
    while offsetAdd < gridWidth:
        squareCountThisFrame = 0
        while startY+offsetAdd < gridHeight:
            while startX+offsetAdd < gridWidth:
                if isSquare(startX, startY, offsetAdd, inputList):
                    squareCountThisFrame += 1
                startX += 1
            startX = 0
            startY += 1
        print(f"{offsetAdd+1}x{offsetAdd+1} squares added: {squareCountThisFrame}")
        offsetAdd += 1
        startY = 0
        squareCount += squareCountThisFrame
    print(squareCount)

def AOC32(inputList: str):
    gridWidth = len(inputList[0])
    gridHeight = len(inputList)

    startX = 0
    startY = 0
    offsetAdd = 1
    squareCount = 0
    while offsetAdd < gridWidth:
        squareCountThisFrame = 0
        while startY+offsetAdd < gridHeight:
            while startX+offsetAdd < gridWidth:
                result = isSquarePrime(startX, startY, offsetAdd, inputList)
                squareCountThisFrame += result
                startX += 1
            startX = 0
            startY += 1
        print(f"{offsetAdd+1}x{offsetAdd+1} squares added: {squareCountThisFrame}")
        offsetAdd += 1
        startY = 0
        squareCount += squareCountThisFrame
    print(squareCount)
inputList = getInput("aoc3.txt")
AOC3(inputList)

inputList = getInput("aoc3.txt")
AOC32(inputList)
