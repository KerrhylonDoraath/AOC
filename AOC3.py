##AOC PROJECTS

def reverse(mInput):
    mOutput = ""
    top = len(mInput)-1
    while top != -1:
        mOutput += mInput[top]
        top -= 1
    return mOutput

def aoc3():
    mDataBank = []
    with open("aoc3.txt", "r") as mFile:
        line = mFile.readline()
        while line != "":
            if line[-1] == "\n":
                line = line[:-1]
            mDataBank.append(line)
            line = mFile.readline()
    runningTotal = 0
    for bank in mDataBank:
        xIndex = 0
        maxBank = 0
        for x in bank:
            yIndex = 0
            for y in bank:
                if yIndex <= xIndex:
                    yIndex += 1
                    continue
                resultString = ""
                resultString += bank[xIndex]
                resultString += bank[yIndex]
                if int(resultString) > maxBank:
                    maxBank = int(resultString)
                yIndex += 1
            xIndex += 1
        runningTotal += maxBank
    print(runningTotal)


aoc3()
