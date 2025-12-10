##AOC PROJECTS


def switch(mButton, mToggle):
    if type(mButton) == int:
        if mToggle[mButton] == ".":
            mToggle[mButton] = "#"
        else:
            mToggle[mButton] = "."
    else:
        for button in mButton:
            switch(button, mToggle)

def switchAll(mButtonSet, mToggle):
    for x in mButtonSet:
        if type(x) == list:
            switchAll(x, mToggle)
        switch(x, mToggle)

def LOOP(buttons, buttonList):
    retList = []
    for button in buttons:
        for butt in buttonList:
            if type(butt) == int:
                retList.append([button, butt])
            else:
                addedList = [x for x in butt]
                retList.append([button] + addedList)
    return retList
        
def getButtonList(buttons, passCount, addButtonList=None):
    returnList = []
    if passCount == 1:
        return buttons

    returnList = [x for x in buttons]
    for x in range(passCount-1):
        returnList = LOOP(buttons, returnList)
    return returnList


def pushButtons(buttons, mTarget):
    for x in buttons:
        mToggleWork = ["." for x in range(len(mTarget))]
        if type(x) == list:
            switchAll(x, mToggleWork)
        else:
            switch(x, mToggleWork)
        if mToggleWork == mTarget:
            return True
    return False


def match(mTarget, mState, buttonList):
    for button in buttonList:
        switch(button, mState)
        if mState == mTarget:
            return True
        switch(button, mState)
    return False

def aoc10():
    with open("aoc10.txt", "r") as mFile:
        line = mFile.readline()
        TARGETS = []
        JOLTAGES = []
        BUTTONS = []
        while line != "":
            mLine = line.split(" ")
            TARGETS.append(list(mLine[0][1:-1]))
            mLine = mLine[1:]
            JOLTAGES = mLine[:-1]
            mLine = mLine[:-1]
            mButtons = [eval(button) for button in mLine]
            BUTTONS.append(mButtons)
            line = mFile.readline()

        mIndex = 0
        TOTAL = 0
        for target in TARGETS:
            passes = 1
            mState  =["." for x in range(len(target))]
            if match(target, mState, BUTTONS[mIndex]):
                print("Cool!")
            else:
                passes += 1
                for x in BUTTONS[mIndex]:
                    switch(x, mState)
                    if match(target, mState, BUTTONS[mIndex]):
                        print("Cool")
                        breakpoint()
                    else:
                        switch(x, mState)

##hold on I've been thinking about this all wrong
##This is effectively an XOR system

aoc10()
