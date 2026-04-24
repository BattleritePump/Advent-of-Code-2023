import re

InputArray = []
NumCords = []

Sum = 0

value = ""
x = 0
y = 0

def CheckCord(x, y):
    if x >= 0 and y >= 0: 
        if y < len(InputArray) and x < len(InputArray[y]): 
            if InputArray[y][x] != "." and InputArray[y][x] != "":
                return True


def CheckNumCord(NumCord):
    for i in range(0, NumCord[3]):
        curx = NumCord[1] + i
        cury = NumCord[2]

        if CheckCord(curx + 1, cury + 1) or CheckCord(curx, cury + 1) or CheckCord(curx - 1, cury + 1) or CheckCord(curx - 1, cury - 1) or CheckCord(curx, cury - 1) or CheckCord(curx + 1, cury - 1) or (i == 0 and CheckCord(curx - 1, cury)) or (i == NumCord[3] - 1 and CheckCord(curx + 1, cury)):
            return True



with open("Input.txt", "r") as InputFile:
    InputArray = [line.strip() for line in InputFile]


for i in range(0, len(InputArray)):
    for j in range(0, len(InputArray[i])):
        if InputArray[i][j].isnumeric():
            if not value:
                x = j
                y = i
            value += InputArray[i][j]
        else:
            if value:
                NumCords.append(tuple((value, x, y, len(value))))
            value = ""
            x = 0
            y = 0
    if value:
        NumCords.append(tuple((value, x, y, len(value))))
        value = ""
        x = 0
        y = 0

for NumCord in NumCords:
    if(CheckNumCord(NumCord)):
        Sum += int(NumCord[0])
            
print(Sum)
