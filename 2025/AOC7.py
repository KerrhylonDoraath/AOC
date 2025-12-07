##AOC PROJECTS

def nextLine(mLine, tachDist, splitCount):
    nextResult = []
    for item in tachDist:
        line = list(mLine)
        if line[item] == ".":
            nextResult.append(item)
        elif line[item] == "^":
            splitCount += 1
            if item-1 >= 0:
                nextResult.append(item-1)
            if item+1 < len(mLine):
                nextResult.append(item+1)
    RESULT = []
    for item in nextResult:
        if item not in RESULT:
            RESULT.append(item)
    return (RESULT, splitCount)
            ##TODO: FILL REST OF THE CASES

def nextLine1(mLines, tachLoc, splitCount):
    if len(mLines) == 0:
        return splitCount
    if mLines[0][tachLoc] == ".":
        splitCount = nextLine1(mLines[1:], tachLoc, splitCount)
    elif mLines[0][tachLoc] == "^":
        splitCount += 1
        splitCopy = splitCount
        splitCount = nextLine1(mLines[1:], tachLoc-1, splitCount)
        if splitCount == 1:
            print("HALF SORTED")
        splitCount = nextLine1(mLines[1:], tachLoc+1, splitCount)
    return splitCount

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
    tachSet = START.index("S")
    splitCount = nextLine1(DATA_SET, tachSet, 1)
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
