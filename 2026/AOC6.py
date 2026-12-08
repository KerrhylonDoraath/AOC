##AOC6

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


class Light:
    def __init__(self, num, neighbours=[]):
        self.NUM = num

        self.coordX = 0
        self.coordY = 0
        if len(neighbours) == 1:
            self.n1 = neighbours[0]
            self.n2 = 0
            self.n3 = 0
            self.n4 = 0
        elif len(neighbours) == 2:
            self.n1 = neighbours[0]
            self.n2 = neighbours[1]
            self.n3 = 0
            self.n4 = 0
        elif len(neighbours) == 3:
            self.n1 = neighbours[0]
            self.n2 = neighbours[1]
            self.n3 = neighbours[2]
            self.n4 = 0
        elif len(neighbours) == 4:
            self.n1 = neighbours[0]
            self.n2 = neighbours[1]
            self.n3 = neighbours[2]
            self.n4 = neighbours[3]
        else:
            self.n1 = 0
            self.n2 = 0
            self.n3 = 0
            self.n4 = 0
        
    def addNeighbour(self, num):
        if self.n1 == 0 or self.n1 == num:
            self.n1 = num
        elif self.n2 == 0 or self.n2 == num:
            self.n2 = num
        elif self.n3 == 0 or self.n3 == num:
            self.n3 = num
        else:
            self.n4 = num
            
    def injectNeighbours(self, neighbours):
        for x in neighbours:
            self.addNeighbour(x)
            

    def hasNeighbour(self, search) -> bool:
        if search == self.n1 or \
           search == self.n2 or \
           search == self.n3 or \
           search == self.n4:
            return True
        return False

    def getNeighbours(self):
        returnList = []
        if self.n1 != 0:
            returnList.append(self.n1)
        if self.n2 != 0:
            returnList.append(self.n2)
        if self.n3 != 0:
            returnList.append(self.n3)
        if self.n4 != 0:
            returnList.append(self.n4)
        return returnList

    def eliminateNeighbour(self, neighbour):
        if self.n1 == neighbour:
            self.n1 = 0
        if self.n2 == neighbour:
            self.n2 = 0
        if self.n3 == neighbour:
            self.n3 = 0
        if self.n4 == neighbour:
            self.n4 = 0

    def eliminateNeighbours(self, neighbours):
        for item in neighbours:
            self.eliminateNeighbour(item)

    def getRep(self) -> str:
        return self.NUM

    def __repr__(self) -> str:
        return self.NUM

def reverseNeighbourSearch(searchedNumber, lightString) -> list:
    returnList = []
    for light in lightString:
        if light.hasNeighbour(searchedNumber):
            returnList.append(light.getRep())
    return returnList

def padoutNeighbours(foundMax, light, neighbourList) -> tuple[Light, int]:
    while len(neighbourList) != 0:
            temp = neighbourList.pop(0)
            if int(temp) > foundMax:
                foundMax = int(temp)
            light.addNeighbour(temp)
    return light, foundMax

def parseConnections(inputList: list) -> list[Light]:
    foundMax = 0
    lightSet = []
    for row in inputList:
        workingRow = row.split(",")
        parsedLine = []
        masterConnection = workingRow.pop(0)
        newLight = Light(masterConnection.split("-")[0])
        newLight.addNeighbour(masterConnection.split("-")[1])
        if int(masterConnection[0]) > foundMax:
            foundMax = int(masterConnection.split("-")[0])
        newLight, foundMax = padoutNeighbours(foundMax, newLight, [masterConnection.split("-")[1]] + workingRow)
        lightSet.append(newLight)

    #complete the table
    for light in lightSet:
        light.injectNeighbours(reverseNeighbourSearch(light.getRep(), lightSet))

    originalSet = [y.getRep() for y in lightSet]
    for x in [str(y) for y in range(1, foundMax+1)]:
        if x in originalSet:
            continue
        lightSet.append(Light(x, reverseNeighbourSearch(x, lightSet)))
    
    return lightSet
    
        

def AOC6(inputList: list):

    lightSet = parseConnections(inputList)

    while len(lightSet) > 1:
        neighboursCount = []
        for light in lightSet:
            neighboursCount.append(len(light.getNeighbours()))

        lightIndex = 0    
        while lightIndex < len(lightSet):
            if neighboursCount[lightIndex] <= 2:
                for innerLight in lightSet:
                    innerLight.eliminateNeighbour(lightSet[lightIndex].getRep())
                    
                lightSet.pop(lightIndex)
                neighboursCount.pop(lightIndex)
            else:
                lightIndex += 1
    print(lightSet[0])
    pass

def getNeighboursByID(start, lightSet):
    for light in lightSet:
        if light.getRep() == start:
            return light.getNeighbours()

def AOC62(inputList: list):
    lightSet = parseConnections(inputList)
    print(len(lightSet))
    breakpoint()
    for x in lightSet:
        print(f"light {x} has neighbours {x.getNeighbours()}", end="")
        if x.getRep() == "1":
            x.coordX = 11
            x.coordY = 20
            print(f" and has coordinates ({x.coordX},{x.coordY})")
        elif x.getRep() == "2":
            x.coordX = 10
            x.coordY = 22
            print(f" and has coordinates ({x.coordX},{x.coordY})")
        elif x.getRep() == "3":
            x.coordX = 12
            x.coordY = 20
            print(f" and has coordinates ({x.coordX},{x.coordY})")
        else:
            print()
            
    

inputList = getInput("aoc6.txt")
AOC6(inputList)

inputList = getInput("aoc6.txt")
AOC62(inputList)
