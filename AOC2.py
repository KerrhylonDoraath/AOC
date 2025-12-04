##AOC PROJECTS
def listify(mInput):
    result = []
    setRes = []
    retString = ""
    for x in mInput:
        if x == "-":
            setRes.append(int(retString))
            retString = ""
        elif x == ",":
            setRes.append(int(retString))
            result.append(setRes)
            setRes = []
            retString = ""
        else:
            retString += x
    return result
            
def aoc2():
    mData = ""
    with open("aoc2.txt") as mFile:
        mData = mFile.readline()
    mList = listify(mData)
    invalid = 0
    for x in mList:
        start = x[0]
        end = x[1]
        while start <= end:
            test = str(start)
            testLen = len(test)
            if testLen %2 != 0:
                start += 1
                continue
            pattern = ""
            for y in range(int(testLen/2)):
                pattern += test[y]
            mSub = test[int(testLen/2):]
            if pattern == mSub:
                invalid += start
            start += 1
        
    print(invalid)

aoc2()
