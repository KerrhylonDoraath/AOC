##AOC PROJECTS

def getNeighbours(xCoord, yCoord, maxX, maxY):
    returnSet = []
    if yCoord > 0:
        if xCoord > 0:
            returnSet.append([xCoord-1, yCoord-1])
        if xCoord >= 0:
            returnSet.append([xCoord+0, yCoord-1])
        if xCoord != maxX:
            returnSet.append([xCoord+1, yCoord-1])
    if yCoord >= 0:
        if xCoord > 0:
            returnSet.append([xCoord-1, yCoord+0])
        if xCoord != maxX:
            returnSet.append([xCoord+1, yCoord+0])
    if yCoord != maxY:
        if xCoord > 0:
            returnSet.append([xCoord-1, yCoord+1])
        if xCoord >= 0:
            returnSet.append([xCoord+0, yCoord+1])
        if xCoord != maxX:
            returnSet.append([xCoord+1, yCoord+1])
    return returnSet

def aoc4():
    GRID = []
    with open("aoc4.txt", "r") as mFile:
        line = mFile.readline()
        while line != "":
            if line[-1] == "\n":
                line = line[:-1]
            lineList = []
            for x in line:
                lineList.append(x)
            GRID.append(lineList)
            line = mFile.readline()
    indexY = 0
    MAX_X = len(GRID[0])-1
    MAX_Y = len(GRID)-1
    RESULT = 0
    for x in GRID:
        indexX = 0
        for y in x:
            mRolls = 0
            if GRID[indexY][indexX] == "@":
                neighbourList = getNeighbours(indexX, indexY, MAX_X, MAX_Y)
                for neighbour in neighbourList:
                    if GRID[neighbour[1]][neighbour[0]] == "@":
                        mRolls += 1
                if mRolls < 4:
                    RESULT += 1
            indexX += 1
        indexY += 1
    print(RESULT)

def aoc4_1():
    GRID = []
    with open("aoc4.txt", "r") as mFile:
        line = mFile.readline()
        while line != "":
            if line[-1] == "\n":
                line = line[:-1]
            lineList = []
            for x in line:
                lineList.append(x)
            GRID.append(lineList)
            line = mFile.readline()
    MAX_X = len(GRID[0])-1
    MAX_Y = len(GRID)-1
    RESULT = 1
    MASTER_RESULT = 0
    while RESULT != 0:
        updateIndex = []
        RESULT = 0
        indexY = 0
        for x in GRID:
            indexX = 0
            for y in x:
                mRolls = 0
                if GRID[indexY][indexX] == "@":
                    neighbourList = getNeighbours(indexX, indexY, MAX_X, MAX_Y)
                    for neighbour in neighbourList:
                        if GRID[neighbour[1]][neighbour[0]] == "@":
                            mRolls += 1
                    if mRolls < 4:
                        RESULT += 1
                        updateIndex.append((indexY, indexX))
                indexX += 1
            indexY += 1
        MASTER_RESULT += RESULT
        for item in updateIndex:
            GRID[item[0]][item[1]] = "."
    print(MASTER_RESULT)
aoc4_1()
