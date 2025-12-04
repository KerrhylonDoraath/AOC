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
    setRes.append(int(retString))
    result.append(setRes)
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

#we have a sequence...
#Lets say 11352054... This is valid
#This is because...
# pattern 1 is repeated, but the string is not empty
# pattern 11 is not repeated

def patternMatch(mString):
    stringPointer = -1
    initialText = ""
    while stringPointer != len(mString)-1:
        stringPointer += 1
        initialText += mString[stringPointer]
        if len(mString) % len(initialText) != 0:
            continue
        locationIndex = 0
        while locationIndex != len(mString):
            subStr = mString[locationIndex:locationIndex+len(initialText)]
            if subStr == initialText:
                locationIndex += len(initialText)
                continue
            break
        if locationIndex == len(mString) and len(mString) != len(initialText):
            return False
    return True

     
def aoc2_1():
    mData = ""
    with open("aoc2.txt") as mFile:
        mData = mFile.readline()
    mList = listify(mData)
    invalid = 0
    for x in mList:
        start = x[0]
        end = x[1]
        while start <= end:
            if not patternMatch(str(start)):
                invalid += start
            start += 1
        
    print(invalid)


aoc2_1()
