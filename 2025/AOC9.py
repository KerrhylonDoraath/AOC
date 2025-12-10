##AOC PROJECTS
import threading
import time

def computeArea(pointOne, pointTwo):
    x = 0
    y = 0
    pointOne[0] = int(pointOne[0])
    pointOne[1] = int(pointOne[1])
    pointTwo[0] = int(pointTwo[0])
    pointTwo[1] = int(pointTwo[1])
    if pointOne[0] > pointTwo[0]:
        x = pointOne[0]-pointTwo[0]+1
    else:
        x = pointTwo[0]-pointOne[0]+1
    if pointOne[1] > pointTwo[1]:
        y = pointOne[1]-pointTwo[1]+1
    else:
        y = pointTwo[1]-pointOne[1]+1
    return [x*y, pointOne, pointTwo]

def aoc9():
    datSet = []
    with open ("aoc9.txt", "r") as mFile:
        line = mFile.readline()
        while line != "":
            if line[-1] == "\n":
                line = line[:-1]
            datSet.append(line.split(","))
            line = mFile.readline()
    results = []
    for x in datSet:
        for y in datSet:
            results.append(computeArea(x, y)[0])
    locMax = 0
    for item in results:
        if item > locMax:
            locMax = item
    print(locMax)

def consHorizontal(dataSet):
    ret = []
    for x in range(len(dataSet)-1):
        if dataSet[x][1] == dataSet[x+1][1]:
            ret.append([min([dataSet[x][0], dataSet[x+1][0]]), max([dataSet[x][0], dataSet[x+1][0]]), dataSet[x][1]])
    return ret

def consVertical(dataSet):
    ret = []
    for x in range(len(dataSet)-1):
        if dataSet[x][0] == dataSet[x+1][0]:
            ret.append([min([dataSet[x][1], dataSet[x+1][1]]), max([dataSet[x][1], dataSet[x+1][1]]), dataSet[x][0]])
    return ret

def aoc9_1():
    datSet = []
    with open ("aoc9.txt", "r") as mFile:
        line = mFile.readline()
        while line != "":
            if line[-1] == "\n":
                line = line[:-1]
            datSet.append(line.split(","))
            line = mFile.readline()

    maxY = 0
    maxX = 0
    for y in datSet:
        if int(y[1]) > maxY:
            maxY = int(y[1])
        if int(y[0]) > maxX:
            maxX = int(y[0])
    results = []
    for x in range(len(datSet)):
        for y in datSet[x:]:
            if x != y:
                results.append(computeArea(datSet[x], y))
                
    mHORIZONTALS = consHorizontal(datSet)
    mVERTICALS = consVertical(datSet)
    VALID = []
    count = 0
    for square in results:
        count += 1
        CORNERS = []
        CORNERS.append([min(square[1][0], square[2][0]), min(square[1][1], square[2][1])])
        CORNERS.append([max(square[1][0], square[2][0]), min(square[1][1], square[2][1])])
        CORNERS.append([min(square[1][0], square[2][0]), max(square[1][1], square[2][1])])
        CORNERS.append([max(square[1][0], square[2][0]), max(square[1][1], square[2][1])])
        valid = True
        for corner in CORNERS:
            if corner in datSet:
                continue
            N = False
            S = False
            E = False
            W = False
            NCount = 0
            SCount = 0
            ECount = 0
            WCount = 0
            for x in mHORIZONTALS:
                if corner[1] >= x[2] and corner[0] >= x[0] and corner[0] <= x[1]:
                    N = True
                    NCount += 1
                if corner[1] <= x[2] and corner[0] >= x[0] and corner[0] <= x[1]:
                    S = True
                    SCount += 1
            if NCount > 1:
                if NCount % 2 == 0:
                    N = False
            if SCount > 1:
                if SCount % 2 == 0:
                    S = False
            if not N or not S:
                valid = False
                break
            for x in mVERTICALS:
                if corner[0] >= x[2] and corner[1] >= x[0] and corner[1] <= x[1]:
                    W = True
                    WCount += 1
                if corner[0] <= x[2] and corner[1] >= x[0] and corner[1] <= x[1]:
                    E = True
                    ECount += 1
            if ECount > 1:
                if ECount % 2 == 0:
                    E = False
            if WCount > 1:
                if WCount % 2 == 0:
                    W = False
            if not W or not E:
                valid = False
                break

        if valid:
            VALID.append(square[0])

    maxX = 0
    for x in VALID:
        if x > maxX:
            maxX = x
    print(maxX)
    ##Wait a minute...
    ##Two opposite corners MUST be red tiles.
    ##Therefore if we determine all four corners...
    ##We then have to determine if all corners are IN bounds or not!
    ##If all four are not, game over!



            
    #Now we have all possible areas, we need to determine
    #Exactly where the bounding is

aoc9_1()
