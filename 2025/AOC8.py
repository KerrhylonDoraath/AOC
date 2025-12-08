##AOC PROJECTS
import math

def getDistance(mDict1, mDict2):
    sqX = (mDict1["x"] - mDict2["x"]) ** 2
    sqY = (mDict1["y"] - mDict2["y"]) ** 2
    sqZ = (mDict1["z"] - mDict2["z"]) ** 2
    return math.sqrt(sqX + sqY + sqZ)

def partition(mArr, low, high):
    mPivot = mArr[high]["dist"]
    i = low -1
    
    j = low
    while j <= high-1:
        if mArr[j]["dist"] < mPivot:
            i += 1
            temp = mArr[i]
            mArr[i] = mArr[j]
            mArr[j] = temp
        j += 1
    temp = mArr[i+1]
    mArr[i+1] = mArr[high]
    mArr[high] = temp
    return i+1

def quickSort(mArr, low, high):
    if low < high:
        mPart = partition(mArr, low, high)
        quickSort(mArr, low, mPart-1)
        quickSort(mArr, mPart+1, high)

def consCombos(GREATEST_DICT):
    index = 1
    DISTANCES = []
    for startItem in GREATEST_DICT:
        if index == len(GREATEST_DICT):
            break
        for comp in GREATEST_DICT[index:]:
            DISTANCES.append({"dist": getDistance(startItem, comp), "box1": startItem, "box2": comp})
        index += 1

    ##bubble sort them
    ##holy fudge don't bubble sort them!
    """edited = True
    print("Calculated, now sorting")
    while edited:
        edited = False
        mIndex = 0
        for item in DISTANCES[1:]:
            if item["dist"] < DISTANCES[mIndex]["dist"]:
                temp = item
                DISTANCES[mIndex+1] = DISTANCES[mIndex]
                DISTANCES[mIndex] = temp
                edited = True
            mIndex += 1
    """

    ##Selection sort
    ##Not good... oh well
    """
    newList = []
    print("Sorting...")
    while DISTANCES != []:
        index = 0
        mini = -1
        store = 0
        for item in DISTANCES:
            if item["dist"] < mini or mini == -1:
                mini = item["dist"]
                store = index
            index += 1
        newList.append(DISTANCES[store])
        DISTANCES.pop(store)
        if len(DISTANCES) % 100 == 0:
            print(len(DISTANCES))
    print("Sorted")
    return newList
    """
    
    """
    ##Insertion sort
    holdIndex = 0
    tracker = 1
    walker = tracker
    for i in range(len(DISTANCES)-1):
        i += 1
        j = i-1
        if i%1000 == 0:
            print(i)
        key = DISTANCES[i]
        while j >= 0 and DISTANCES[j]["dist"] > key["dist"]:
            DISTANCES[j+1] = DISTANCES[j]
            j -= 1
        DISTANCES[j+1] = key
    print("Sorted")
    return DISTANCES
    """

    ##no good
    ##Okay lets see if quicksort really is quick...
    quickSort(DISTANCES, 0, len(DISTANCES)-1)
    LIM = 100
    count = 0
    return DISTANCES
    
        
    
 
def compBoxes(boxOne, boxTwo):
    return boxOne["x"] == boxTwo["x"] and boxOne["y"] == boxTwo["y"] and boxOne["z"] == boxTwo["z"]
        

def aoc8():
    D = []
    DICTS = []
    with open("aoc8.txt", "r") as mFile:
        line = mFile.readline()
        while line != "":
            if line[-1] == "\n":
                line = line[:-1]
            line = line.split(",")
            D.append({"x": int(line[0]), "y": int(line[1]), "z": int(line[2])})
            DICTS.append([{"x": int(line[0]), "y": int(line[1]), "z": int(line[2])}])
            line = mFile.readline()
    COMBOS = consCombos(D)

    ##Okay at this point everything is on its own circuit
    #Now let's find the next closest circuits

    LIMIT = 1000
    count = 0
    while count < LIMIT:
        print(f"Pass {count + 1}")
        testBox1 = 0
        testBox2 = 0
        for circuit in DICTS:
            for box in circuit:
                if compBoxes(box, COMBOS[0]["box1"]):
                    testBox1 = DICTS.index(circuit)
                if compBoxes(box, COMBOS[0]["box2"]):
                    testBox2 = DICTS.index(circuit)
        if testBox1 != testBox2:
            DICTS[testBox1] = DICTS[testBox1] + DICTS[testBox2]
            DICTS.pop(testBox2)
        COMBOS = COMBOS[1:]
        count += 1

    PROD = 1
    LIM = 3
    count = 0
    sizes = []
    for x in DICTS:
        sizes.append(len(x))
    while count < LIM:
        maxLoc = -1
        for item in sizes:
            if item > maxLoc or maxLoc == -1:
                maxLoc = item
        PROD *= maxLoc
        sizes.pop(sizes.index(maxLoc))
        count += 1
        
    print(PROD)
    ##Lets find a new way...
    

    """
    #FIND THE COMBINATIONS
    for combo in COMBOS:
        present = False
        for x in CONNECTED:
            if combo["box1"] in x:
                if combo["box2"] not in x:
                    x.append(combo["box2"])
                else:
                    count -= 1
                present = True
                break
            elif combo["box2"] in x:
                if combo["box1"] not in x:
                    x.append(combo["box1"])
                else:
                    count -= 1
                present = True
                break
        if not present:
            CONNECTED.append([combo["box1"], combo["box2"]])
        if count == LIMIT:
            break
        count += 1

    sizes = [len(x) for x in CONNECTED]
    for x in sizes:
        print(x)
    LIM = 3
    count = 0
    PROD = 1
    while count < LIM:
        locMax = 0
        count += 1
        for x in sizes:
            if x > locMax:
                locMax = x
        sizes[sizes.index(locMax)] = 0
        PROD *= locMax
    print(PROD)
    """


def aoc8_1():
    D = []
    DICTS = []
    with open("aoc8.txt", "r") as mFile:
        line = mFile.readline()
        while line != "":
            if line[-1] == "\n":
                line = line[:-1]
            line = line.split(",")
            D.append({"x": int(line[0]), "y": int(line[1]), "z": int(line[2])})
            DICTS.append([{"x": int(line[0]), "y": int(line[1]), "z": int(line[2])}])
            line = mFile.readline()
    COMBOS = consCombos(D)

    ##Okay at this point everything is on its own circuit
    #Now let's find the next closest circuits

    finalOne = None
    finalTwo = None
    while len(DICTS) != 1:
        if len(COMBOS) % 1000 == 0:
            print(len(COMBOS))
        testBox1 = 0
        testBox2 = 0
        F1 = False
        F2 = False
        for circuit in DICTS:
            for box in circuit:
                if compBoxes(box, COMBOS[0]["box1"]):
                    testBox1 = DICTS.index(circuit)
                    F1 = True
                if compBoxes(box, COMBOS[0]["box2"]):
                    testBox2 = DICTS.index(circuit)
                    F2 = True
                if F1 and F2:
                    break
            if F1 and F2:
                break
        if testBox1 != testBox2:
            DICTS[testBox1] = DICTS[testBox1] + DICTS[testBox2]
            DICTS.pop(testBox2)
        finalOne = COMBOS[0]["box1"]
        finalTwo = COMBOS[0]["box2"]
        COMBOS = COMBOS[1:]

    print("ALL TOGETHER")
    print(finalOne["x"] * finalTwo["x"])
            
aoc8_1()
