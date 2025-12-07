##AOC PROJECTS

def nextLine(mLine, tachDist, splitCount):
    nextResult = []
    for item in tachDist:
        line = list(mLine)
        if line[item] == ".":
            nextResult.append(item)
        elif line[item] == "^":
            if item-1 >= 0:
                nextResult.append(item-1)
            if item+1 < len(mLine):
                splitCount += 1
                nextResult.append(item+1)
    RESULT = []
    for item in nextResult:
        if item not in RESULT:
            RESULT.append(item)
    return (RESULT, splitCount)

##I over-complicated this.
def nextLine1(mLines, tachLoc, splitCount):
    if len(mLines) == 0:
        return splitCount
    if mLines[0][tachLoc] == ".":
        splitCount = nextLine1(mLines[1:], tachLoc, splitCount)
    elif mLines[0][tachLoc] == "^":
        splitCount += 1
        splitCount = nextLine1(mLines[1:], tachLoc-1, splitCount)
        splitCount = nextLine1(mLines[1:], tachLoc+1, splitCount)
    return splitCount


MSETS = []

def nextLine2(mLine, tachDist, splitCount, tachDups):
    nextResult = []
    tachDupsNext = []
    itemIndex = 0
    for item in tachDist:
        line = list(mLine)
        if line[item] == ".":
                if item not in nextResult:
                    nextResult.append(item)
                    tachDupsNext.append(tachDups[itemIndex])
                else:
                    nextIndex = nextResult.index(item)
                    tachDupsNext[nextIndex] += tachDups[itemIndex]
        elif line[item] == "^":
            splitCount += tachDups[itemIndex]
            if item-1 >= 0:
                if item-1 not in nextResult:
                    nextResult.append(item-1)
                    tachDupsNext.append(tachDups[itemIndex])
                else:
                    nextIndex = nextResult.index(item-1)
                    tachDupsNext[nextIndex] += tachDups[itemIndex]
            if item+1 < len(mLine):
                if item+1 not in nextResult:
                    nextResult.append(item+1)
                    tachDupsNext.append(tachDups[itemIndex])
                else:
                    nextIndex = nextResult.index(item+1)
                    tachDupsNext[nextIndex] += tachDups[itemIndex]
        itemIndex += 1
    return (nextResult, splitCount, tachDupsNext)

def aoc7_1():
    DATA_SET = []
    with open("aoc7.txt", "r") as mFile:
        line = mFile.readline()
        while line != "":
            if line[-1] == "\n":
                line = line[:-1]
            DATA_SET.append(line)
            line = mFile.readline()
    START = DATA_SET[0]
    DATA_SET = DATA_SET[1:]
    tachSet = [START.index("S")]
    splitCount = 1
    lineIndex = 0
    tachDups = [1]
    for line in DATA_SET:
        print(f"Line count: {lineIndex+1}")
        tachSet, splitCount, tachDups = nextLine2(line, tachSet, splitCount, tachDups)
        lineIndex += 1
    print(tachDups)
    print(splitCount)


def aoc7():
    DATA_SET = []
    with open("aoc7.txt", "r") as mFile:
        line = mFile.readline()
        while line != "":
            if line[-1] == "\n":
                line = line[:-1]
            DATA_SET.append(line)
            line = mFile.readline()
    START = DATA_SET[0]
    DATA_SET = DATA_SET[1:]
    tachSet = [START.index("S")]
    splitCount = 0
    for line in DATA_SET:
        tachSet, splitCount = nextLine(line, tachSet, splitCount)
        print(line)
        print(tachSet)
    print(splitCount)

aoc7_1()
