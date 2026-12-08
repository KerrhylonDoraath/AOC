##AOC5


NUMERIC = "0123456789"

TOK_NUM = 0
TOK_MUL = 1
TOK_DIV = 2
TOK_REPL = 3
TOK_OCT = 4
TOK_BKSP = 5

def zipper(pair: str, setList: list[str | list]) -> list[str]:
    returnList = []
    for item in setList:
        if type(item) == list:
            returnList.append([pair] + item)
        else:
            returnList.append([pair, item])
    return returnList

def copyList(listA: list) -> list:
    return [x for x in listA]

def constructPowset(maxLength: int, inSet: list) -> list:
    workingList = copyList(inSet)
    returnList = copyList(inSet)
    iterator = 1
    while iterator < maxLength:
        cutoffLength = len(workingList)
        positioner = 0
        while positioner < len(inSet):
            returnList += zipper(inSet[positioner], workingList)
            positioner += 1
        workingList = returnList[cutoffLength:]
        iterator += 1
    return returnList
    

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

def isNumeric(item: str) -> bool:
    for x in item:
        if x in NUMERIC:
            continue
        else:
            return False
    return True

def removeBrackets(line: str) -> str:
    representation = ""
    add = False
    for item in line:
        if item == "]":
            add = False
        elif add:
            representation += item
        elif item == "[":
            add = True
    if len(representation) == 0:
        return line
    return representation

def getRepr(inputSet: list):
    item = ""
    numbers = []
    actions = []
    for item in inputSet:
        parsed = removeBrackets(item)
        if len(parsed) == 1:
            numbers.append(parsed)
        else:
            actions.append(parsed)        
    powsetMax = 2
    possibleActions = constructPowset(powsetMax, numbers+actions)
    
    finishedSet = []
    for item in numbers:
        finishedSet += [[item]]
        finishedSet += zipper(item, possibleActions)
    print(len(finishedSet))
    for item in finishedSet:
        print(item)
    return finishedSet
    
def replace(entryString: str, itemToReplace: str, replacement: str) -> str:
    doneString = ""
    for item in entryString:
        if item == itemToReplace:
            doneString += replacement
        else:
            doneString += item
    return doneString

        
def AOC5(inputList: list):
    tokenSet = inputList[0].split(" ")
    parsedSet = getRepr(tokenSet)
    largeTotal = 0
    foundSet = []
    for item in parsedSet:
        total = ""
        for entry in item:
            if len(entry) == 1:
                total += entry
            elif entry[0] == "*":
                nextValue = int(total) * int(entry[1])
                total = str(nextValue)
            elif entry[0] == "/":
                nextValue = int(int(total) / int(entry[1]))
                total = str(nextValue)
            elif entry[1:3] == "->":
                total = replace(total, entry[0], entry[3])
            elif entry == "oct":
                total = oct(int(total))[2:]
            elif entry == "bksp":
                total = total[:-1]
                if total == "":
                    total = "0"
            else:
                pass
        while len(total) > 1:
            if total[0] == "0":
                total = total[1:]
            else:
                break

        print(f"{item} -> {total}")

        """if str(total) not in foundSet:
            foundSet.append(total)
            largeTotal += int(total)"""
        largeTotal += int(total, base=10)

            
    print(sorted([int(x) for x in foundSet]))
    print(sum(sorted([int(x) for x in foundSet])))
    print(largeTotal)

def AOC52(inputList: list):
    pass

inputList = getInput("aoc51.txt")
AOC5(inputList)

inputList = getInput("aoc51.txt")
AOC52(inputList)
