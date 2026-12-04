##AOC4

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

def isRepeatingPattern(inputString, test, sanity=False) -> bool:
    maxComparison = len(test)
    iteratingComparison = 0
    
    for item in inputString:
        if sanity:
            print(f"iterative check: {item} and {test[iteratingComparison]}")
        if item == test[iteratingComparison] or item == "?":
            iteratingComparison = (iteratingComparison + 1)%maxComparison
            continue
        return False
    return True

def stringify(listToString):
    returnString = ""
    for item in listToString:
        returnString += item
    return returnString

def questionPass(wordInput: list) -> list:
    options = ["r", "o", "y", "g", "b", "v"]
    returnSet = []
    for line in wordInput:
        wordList = list(line)
        indexer = 0
        
        while indexer != len(wordList):
            if wordList[indexer] == "?":
                for option in options:
                    wordList[indexer] = option
                    returnSet.append(stringify(wordList))
                break
            indexer += 1
    if len(returnSet) == 0:
        returnSet = wordInput

    #search for ?s
    item = returnSet[0]
    for x in item:
        if x == "?":
            return questionPass(returnSet)
    return returnSet


def pruneReturnSet(wordInput, returnSet) -> list:
    print(wordInput)
    print(returnSet)
    breakpoint()

def questionPassP(wordInput: list) -> list:
    options = ["r", "o", "y", "g", "b", "v"]
    returnSet = []
    for line in wordInput:
        wordList = list(line)
        indexer = 0
        
        while indexer != len(wordList):
            if wordList[indexer] == "?":
                for option in options:
                    wordList[indexer] = option
                    returnSet.append(stringify(wordList))
                break
            indexer += 1
    if len(returnSet) == 0:
        returnSet = wordInput

    #search for ?s
    item = returnSet[0]
    #pruneReturnSet(wordInput, returnSet)
    return returnSet
    
def AOC4(inputList: list):
    #Read the original string
    total = 0
    for string in inputList:
        complete = False
        #Take the powerset
        listSplice = 1
        while listSplice <= len(string):
            splice = string[0:listSplice]
            for item in questionPass([splice]):
                if isRepeatingPattern(string, item):
                    total += len(item)
                    
                    complete = True
                    break
            if complete:
                break
            listSplice += 1
        
    
    print(total)

def matchString(template, contender) -> tuple[str, bool]:
    indexer = 0
    template = list(template)
    while indexer != len(contender):
        if template[indexer] == contender[indexer] or contender[indexer] == "?":
            pass
        elif template[indexer] == "?":
            template[indexer] = contender[indexer]
        else:
            return "", False
        indexer += 1
        
    
    return stringify(template), True

def AOC42(inputList: list):

    ##new method

    ##Create a partition, e.g 1
    ##take that partition from the master
    ##if it is not equal then discard, take a larger partition
    ##if the first partition is a question mark, we can ignore


    ##5 part example
    ##o??by exists

    ##or?by new entry

    ##or?by overlay

    ##ob?by new one. doesn't fit so move on

    string = stringify(inputList)
    success = False
    partition = 1
    successPhrase = 0
    lastPhase = False
    while not success:
        start = 0
        phrase = string[start:start+partition]
        while start+partition < len(string):
            start += partition
            contender = string[start:start+partition]
            if len(contender) < len(phrase):
                lastPhase = True

            prePhrase = phrase
            phrase, accept = matchString(phrase, contender)
            if not accept:
                break
            else:
                print(f"Accepted {prePhrase} against {contender}, resulting in {phrase}")
                if lastPhase:
                    success = True
                    successPhrase = len(prePhrase)
        partition += 1
    print(successPhrase)
    
    
    """
    string = stringify(inputList)
    print(len(string))
    breakpoint()
    #Read the original string
    total = 0
    complete = False
    #Take the powerset
    listSplice = 0
    previousList = [""]
    while listSplice < len(string):
        for x in range(len(previousList)):
            previousList[x] += string[listSplice]
        previousList = questionPassP(previousList)
        for item in previousList:
            if len(item) == 20:
                print(item)
                breakpoint()
            if isRepeatingPattern(string, item):
                total += len(item)
                
                complete = True
                break
        if complete:
            print(total)
        listSplice += 1
    """

inputList = getInput("aoc4.txt")
AOC4(inputList)

inputList = getInput("aoc4.txt")
AOC42(inputList)
