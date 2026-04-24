import re, math

result = 1

InputFile = open("Input.txt", "r")

InputArray = [re.split(" ", line.strip()) for line in InputFile]

Times = InputArray[0]
Distances = InputArray[1]

for i in range(len(Times) - 1, -1, -1):
    if not Times[i].isnumeric():
        Times.pop(i)

for i in range(len(Distances) - 1, -1, -1):
    if not Distances[i].isnumeric():
        Distances.pop(i)

for i in range(0, len(Times)):
    MinTime = math.ceil((-int(Times[i]) + math.sqrt(int(Times[i])*int(Times[i]) - (4*int(Distances[i]))))/-2)
    MaxTime = math.floor((-int(Times[i]) - math.sqrt(int(Times[i])*int(Times[i]) - (4*int(Distances[i]))))/-2)
    result *= MaxTime - MinTime + 1

print(result)
