##AOC PROJECTS

def turnTrackRight(start, turn, ZERO_COUNT):
    for x in range(turn):
        start += 1
        if start == 100:
            start = 0
    if start == 0:
        ZERO_COUNT += 1
    return ZERO_COUNT, start


def turnTrackLeft(start, turn, ZERO_COUNT):
    for x in range(turn):
        start -= 1
        if start < 0:
            start += 100
    if start == 0:
            ZERO_COUNT += 1
    return ZERO_COUNT, start

def turnTrackRight1_1(start, turn, ZERO_COUNT):
    for x in range(turn):
        start += 1
        if start == 100:
            start = 0
            ZERO_COUNT += 1
    return ZERO_COUNT, start


def turnTrackLeft1_1(start, turn, ZERO_COUNT):
    for x in range(turn):
        start -= 1
        if start == 0:
            ZERO_COUNT += 1
        if start < 0:
            start += 100
    return ZERO_COUNT, start
            

def adv1():
    with open("input.txt", "r") as mFile:
        line = mFile.readline()
        ZERO_COUNT = 0
        start = 50
        MDOE = "ADD"
        while line != "":
            line = list(line)
            char1 = line[0]
            if char1 == "L":
                MODE = "SUB"
            else:
                MODE = "ADD"
            first = True
            retStr = ""
            for x in line:
                if first:
                    first = False
                    continue
                retStr += x
            if len(retStr) == 0:
                line = mFile.readline()
                continue
            if retStr[-1] == "\n":
                retStr = retStr[:-1]
            retStr = int(retStr)
            if MODE == "ADD":
                ZERO_COUNT, start = turnTrackRight(start, retStr, ZERO_COUNT)
                #print(f"Rotating right by {retStr} to get to {start}") 
                
            else:
                ZERO_COUNT, start = turnTrackLeft(start, retStr, ZERO_COUNT)
                #print(f"Rotating left by {retStr} to get to {start}")
            line = mFile.readline()
            
        print(ZERO_COUNT)

def adv1_1():
    with open("input.txt", "r") as mFile:
        line = mFile.readline()
        ZERO_COUNT = 0
        start = 50
        MDOE = "ADD"
        while line != "":
            line = list(line)
            char1 = line[0]
            if char1 == "L":
                MODE = "SUB"
            else:
                MODE = "ADD"
            first = True
            retStr = ""
            for x in line:
                if first:
                    first = False
                    continue
                retStr += x
            if len(retStr) == 0:
                line = mFile.readline()
                continue
            if retStr[-1] == "\n":
                retStr = retStr[:-1]
            retStr = int(retStr)
            if MODE == "ADD":
                ZERO_COUNT, start = turnTrackRight1_1(start, retStr, ZERO_COUNT)
                #print(f"Rotating right by {retStr} to get to {start}") 
                
            else:
                ZERO_COUNT, start = turnTrackLeft1_1(start, retStr, ZERO_COUNT)
                #print(f"Rotating left by {retStr} to get to {start}")
            line = mFile.readline()
            
        print(ZERO_COUNT)

    
if __name__ == "__main__":
    adv1()
    adv1_1()
