##AOC PROJECTS

def explodeRange(mInput):
    mItem = mInput.split("-")
    start = int(mItem[0])
    end = int(mItem[1])
    return [f"s{start}", f"e{end}"]
        
def aoc5():
    MODE = "SCAN"
    RANGES = []
    FULL_RANGE = []
    FRESH = 0
    with open("aoc5.txt", "r") as mFile:
        line = mFile.readline()
        while line != "":
            if MODE == "SCAN" and line != "\n":
                if line[-1] == "\n":
                    line = line[:-1]
                RANGES.append(line)
            elif MODE == "SCAN" and line == "\n":
                MODE = "DETECT"
                for x in RANGES:
                    FULL_RANGE.append(explodeRange(x))
            elif MODE == "DETECT":
                if line[-1] == "\n":
                    line = line[:-1]
                for item in FULL_RANGE:
                    if item[1] - int(line) >= 0 and int(line) - item[0] >= 0:
                        FRESH += 1
                        break
            line = mFile.readline()
        print(FRESH)

def stripLead(item):
    return int(item[1:])

def bubbleSort(datRange):
    updated = True
    while updated:
        updated = False
        for x in range(len(datRange)):
            if x == 0:
                continue
            if stripLead(datRange[x]) < stripLead(datRange[x-1]):
                hold = datRange[x]
                datRange[x] = datRange[x-1]
                datRange[x-1] = hold
                updated = True
    return datRange

            
def aoc5_1():
    MODE = "SCAN"
    RANGES = []
    FULL_RANGE = []
    FRESH = 0
    ENTERED_LIST = []
    with open("aoc5.txt", "r") as mFile:
        line = mFile.readline()
        while line != "":
            if MODE == "SCAN" and line != "\n":
                if line[-1] == "\n":
                    line = line[:-1]
                RANGES.append(line)
            elif MODE == "SCAN" and line == "\n":
                MODE = "DETECT"
                for x in RANGES:
                    FULL_RANGE += explodeRange(x)
                ##condense it!
                FULL_RANGE = bubbleSort(FULL_RANGE)
                nextList = []
                stack = 0
                start = 0
                end = 0
                for item in FULL_RANGE:
                    if item[0] == "s":
                        stack += 1
                        if stack == 1:
                            print(f"Start:   {item}")
                            start = stripLead(item)
                        else:
                            print(f"F Start: {item}")
                        continue
                    if item[0] == "e":
                        stack -= 1
                        if stack == 0:
                            end = stripLead(item)
                            print(f"End:     {item}")
                            if start not in ENTERED_LIST:
                                ENTERED_LIST.append(start)
                            else:
                                FRESH -= 1
                            if end not in ENTERED_LIST:
                                ENTERED_LIST.append(end)
                            else: FRESH -= 1
                            if start == end:
                                FRESH += 1  #Result in no change
                            FRESH += end - start + 1
                        else:
                            print(f"F End:   {item}")
                        continue
                break
            line = mFile.readline()
        print(FRESH)

aoc5_1()
