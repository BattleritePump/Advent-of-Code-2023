import re

InputArray = []
GearCords = []
CordsAround = [
        tuple((1, 0)), 
        tuple((1, 1)), 
        tuple((0, 1)),
        tuple((-1, 1)),
        tuple((-1, 0)),
        tuple((-1, -1)),
        tuple((0, -1)),
        tuple((1, -1))]

Sum = 0

def CheckForNumbers(InCord):
    NumericCords = []
    for Cord in CordsAround:
        MovedCord = tuple((InCord[0] + Cord[0], InCord[1] + Cord[1]))
        if InputArray[MovedCord[0]][MovedCord[1]].isnumeric():
            NumericCords.append(MovedCord)

    return NumericCords

def GetNumValue(InCord):
    i = 0
    while InCord[1] - i >= 0 and InputArray[InCord[0]][InCord[1] - i].isnumeric():
        i += 1

    i -= 1
    j = 0
    StrNumCords = []

    while InCord[1] - i + j < len(InputArray[InCord[0]]) and InputArray[InCord[0]][InCord[1] - i + j].isnumeric():
        StrNumCords.append(tuple((InCord[0], InCord[1] - i + j)))
        j += 1

    return StrNumCords



with open("Input.txt", "r") as InputFile:
    InputArray = [line.strip() for line in InputFile]

for y in range(0, len(InputArray)):
    for x in range(0, len(InputArray[y])):
        if InputArray[y][x] == "*":
            GearCords.append(tuple((y, x)))


for GearCord in GearCords:
    AllNumCords = []
    MultiValue = 1
    NumCords = CheckForNumbers(GearCord)
    for i in range(len(NumCords) - 1, - 1, -1):
        if NumCords[i] in AllNumCords:
            del NumCords[i]
        else:
            AllNumCords += GetNumValue(NumCords[i])
    if len(NumCords) == 2:
        for NumCord in NumCords:
            strnum = ""
            for Cord in GetNumValue(NumCord):
                strnum += InputArray[Cord[0]][Cord[1]]
            MultiValue *= int(strnum)
        Sum += MultiValue

print(Sum)



