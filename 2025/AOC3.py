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


#I might have to do this recursively

#Bank is 1345678765423456775
#Position 0 = 1
#To get the 12 possible ones after

##This took FAR too long. O(n^2)
def recursivelySearch(position, mString, runningString, currentMax):
    if len(mString) < 12-position:
        return currentMax
    mStringIndex = 1
    for x in mString:
        if position != 11:
            currentMax = recursivelySearch(position+1, mString[mStringIndex:], runningString + x, currentMax)
        
        dummyString = int(runningString + x)
        if dummyString > currentMax:
            currentMax = dummyString
        mStringIndex += 1

    return currentMax

def getEarliestPosition(mString):
    earliestMax = 0
    earliestMaxIndex = 0
    mIndex = 0
    for x in mString:
        if int(x) > earliestMax:
            earliestMax = int(x)
            earliestMaxIndex = mIndex
        mIndex += 1
    return earliestMax, earliestMaxIndex

def minMaxing(position, mString, returnString):
    if position == 13:
        return ""
    earliestMax, earliestMaxIndex = getEarliestPosition(mString[:len(mString)-(12-position)])
    retItem = minMaxing(position+1, mString[earliestMaxIndex+1:], returnString)
    return  str(earliestMax) + retItem

    
def aoc3_1():
    mDataBank = []
    with open("aoc3.txt", "r") as mFile:
        line = mFile.readline()
        while line != "":
            if line[-1] == "\n":
                line = line[:-1]
            mDataBank.append(line)
            line = mFile.readline()
    runningTotal = 0
    maxBank = 0
    for bank in mDataBank:
        #runningTotal += recursivelySearch(0, bank, "", 0)
        runningTotal += int(minMaxing(1, bank, ""))
    print(runningTotal)



aoc3_1()
