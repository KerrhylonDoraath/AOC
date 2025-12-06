##AOC PROJECTS

def transpose(groupArr):
    COLUMNS = [[] for x in range(len(groupArr[0]))]
    yIndex = 0
    for row in groupArr:
        xIndex = 0
        for item in row:
            COLUMNS[xIndex].append(item)
            xIndex += 1
    return COLUMNS

def breakLine(line):
    RESULT = []
    mIndex = 0
    for _ in range(len(line[0])):
        stringy = ""
        for item in line:
            stringy += item[mIndex]
        RESULT.append(stringy)
        mIndex += 1
    return RESULT

def aoc6_1():
    DAT_LINES = []
    with open("aoc6.txt", "r") as mFile:
        line = mFile.readline()
        while line != "":
            if line[-1] == "\n":
                line = line[:-1]
            DAT_LINES.append(line)
            line = mFile.readline()
        OPERATIONS = list(DAT_LINES[-1])
        COLUMN_COUNT = []
        mItem = OPERATIONS[0]
        for x in OPERATIONS[1:]:
            if x == " ":
                mItem += x
            else:
                COLUMN_COUNT.append(len(mItem[:-1]))
                mItem = x
        COLUMN_COUNT.append(len(mItem))
        dataRows = []
        for row in DAT_LINES:
            resultRow = []
            minCount = 0
            mNumber = ""
            skipOne = False
            colIndex = 0
            for x in list(row):
                if skipOne:
                    skipOne = False
                    continue
                mNumber += x
                minCount += 1
                if minCount == COLUMN_COUNT[colIndex]:
                    resultRow.append(mNumber)
                    mNumber = ""
                    skipOne = True
                    minCount = 0
                    colIndex += 1
            dataRows.append(resultRow)
        mDataSet = transpose(dataRows)
        RESULT = []
        for x in mDataSet:
            res = breakLine(x[:-1])
            if "*" in x[-1]:
                start = int(res[0])
                for y in res[1:]:
                    start *= int(y)
            else:
                start = int(res[0])
                for y in res[1:]:
                    start += int(y)
            RESULT.append(start)
        TOTAL = 0
        for item in RESULT:
            TOTAL += item
        print(TOTAL)
                    
        
                    
            


def aoc6():
    DAT_LINES = []
    with open("aoc6.txt", "r") as mFile:
        line = mFile.readline()
        while line != "":
            if line[-1] == "\n":
                line = line[:-1]
            DAT_LINES.append(line.split(" "))
            line = mFile.readline()
        dataLines = []
        for x in DAT_LINES:
            resList = []
            for y in x:
                if y == "":
                    continue
                resList.append(y)
            dataLines.append(resList)
        
        mDataSet = transpose(dataLines)
        mResults = []
        for row in mDataSet:
            op = row[-1]
            start = int(row[0])
            row = row[1:-1]
            if op == "*":
                for item in row:
                    start *= int(item)
                mResults.append(start)
            elif op == "+":
                for item in row:
                    start += int(item)
                mResults.append(start)
        print(mResults)
        TOTAL = 0
        for x in mResults:
            TOTAL += x
        print(TOTAL)
                    



aoc6_1()
