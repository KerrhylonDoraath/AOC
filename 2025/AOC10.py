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


def switchForward(mButton, mToggle, targetJolt):
    if type(mButton) == int:
        if mToggle[mButton] == ".":
            mToggle[mButton] = "#"
        else:
            mToggle[mButton] = "."
        targetJolt[mButton] += 1
    else:
        for button in mButton:
            switchForward(button, mToggle, targetJolt)

def switchBackward(mButton, mToggle, targetJolt):
    if type(mButton) == int:
        if mToggle[mButton] == ".":
            mToggle[mButton] = "#"
        else:
            mToggle[mButton] = "."
        targetJolt[mButton] -= 1
    else:
        for button in mButton:
            switchBackward(button, mToggle, targetJolt)


def match(mTarget, mState, buttonList, targetJolt, reachJolt):
    for button in buttonList:
        switchForward(button, mState, targetJolt)
        if mState == mTarget and targetJolt == reachJolt:
            switchBackward(button, mState, targetJolt)
            return True
        switchBackward(button, mState, targetJolt)
    return False

def depthTest(depth, mState, mButtons, mTarget, targetJolt, reachJolt):
    if depth != 0:
        for button in mButtons:
            switchForward(button, mState, targetJolt)
            if depthTest(depth-1, mState, mButtons, mTarget, targetJolt, reachJolt):
                return True
            switchBackward(button, mState, targetJolt)
    if match(mTarget, mState, mButtons, targetJolt, reachJolt):
        return True
    return False

def aoc10_1():
    with open("aoc10.txt", "r") as mFile:
        line = mFile.readline()
        TARGETS = []
        JOLTAGES = []
        BUTTONS = []
        while line != "":
            if line[-1] == "\n":
                line = line[:-1]
            mLine = line.split(" ")
            TARGETS.append(list(mLine[0][1:-1]))
            mLine = mLine[1:]
            jolt = list(mLine[-1])
            mJolt = ""
            for x in jolt:
                if x == "{":
                    mJolt += "["
                elif x == "}":
                    mJolt += "]"
                else:
                    mJolt += x
            JOLTAGES.append(eval(mJolt))
            mLine = mLine[:-1]
            mButtons = [eval(button) for button in mLine]
            BUTTONS.append(mButtons)
            line = mFile.readline()

        mIndex = 0
        TOTAL = 0
        for target in TARGETS:
            mState = ["." for x in target]
            passes = 0
            joltTest = [0 for x in JOLTAGES[mIndex]]
            while not depthTest(passes, mState, BUTTONS[mIndex], target, joltTest, JOLTAGES[mIndex]):
                passes += 1
                print(passes)
            mIndex += 1
            passes += 1
            TOTAL += passes
        print(TOTAL)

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
            mState = ["." for x in target]
            passes = 0
            while not depthTest(passes, mState, BUTTONS[mIndex], target):
                passes += 1
            mIndex += 1
            passes += 1
            TOTAL += passes
        print(TOTAL)


"""
WAIT THIS IS A LINEAR COMBINATION
"""


"""

##hold on I've been thinking about this all wrong
##This is effectively an XOR system

aoc10_1()
