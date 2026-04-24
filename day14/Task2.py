def RollNorth(CurrentState):
    out = CurrentState[::1]
    for i in range(len(out)):
        for j in range(len(out[i])):
            if out[i][j] == "O":
                k = i
                while k >= 0:
                    if k-1 < 0 or not out[k-1][j] == ".":
                        out[i][j] = "."
                        out[k][j] = "O"
                        break
                    k -= 1
    return out

def RollWest(CurrentState):
    out = CurrentState[::1]
    for i in range(len(out)):
        for j in range(len(out[i])):
            if out[i][j] == "O":
                k = j
                while k >= 0:
                    if k-1 < 0 or not out[i][k-1] == ".":
                        out[i][j] = "."
                        out[i][k] = "O"
                        break
                    k -= 1

    return out

def RollSouth(CurrentState):
    out = CurrentState[::1]
    for i in range(len(out)-1, -1, -1):
        for j in range(len(out[i])):
            if out[i][j] == "O":
                k = i
                while k < len(out):
                    if k+1 >= len(out) or not out[k+1][j] == ".":
                        out[i][j] = "."
                        out[k][j] = "O"
                        break
                    k += 1

    return out

def RollEast(CurrentState):
    out = CurrentState[::1]
    for i in range(len(out)):
        for j in range(len(out[i])-1, -1, -1):
            if out[i][j] == "O":
                k = j
                while k < len(out[i]):
                    if k+1 >= len(out[i]) or not out[i][k+1] == ".":
                        out[i][j] = "."
                        out[i][k] = "O"
                        break
                    k += 1

    return out

def DoIter(CurrentState):
    NewState = RollNorth(CurrentState)
    NewState = RollWest(NewState)
    NewState = RollSouth(NewState)
    NewState = RollEast(NewState)

    return NewState

def GetLoad(State):
    return sum((len(State) - i) for i in range(len(State)) for j in range(len(State[i])) if State[i][j] == "O")

def ConvertToString(State):
    out = ""
    for line in State:
        out += "".join([char for char in line])

    return out

def ConvertToState(String, RowLength):
    StringArray = [char for char in String]
    out = []
    tmp = []
    for i in range(len(StringArray)):
        tmp.append(StringArray[i])
        if i % RowLength == RowLength - 1:
            out.append(tmp)
            tmp = []

    return out

with open("Input.txt", "r") as file:
    Input = [[val for val in line.strip()] for line in file]

Count = 0
CurrentState = Input[::1]
States = {ConvertToString(CurrentState): 0}
LoopBeginning = 0
PeriodLength = 0

for i in range(1_000_000_000):
    Count += 1
    CurrentState = DoIter(CurrentState)
    StringState = ConvertToString(CurrentState)
    if StringState in States:
        LoopBeginning = States[StringState]
        PeriodLength = Count - States[StringState]
        break

    States[StringState] = Count

LoopStates = []
for key, value in States.items():
    if value >= LoopBeginning:
        LoopStates.append(key)

StateIndex = (1_000_000_000 - LoopBeginning) % PeriodLength
print(GetLoad(ConvertToState(LoopStates[StateIndex], len(Input[0]))))
