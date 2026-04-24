import re, math

result = 1

Time = ""
Dist = ""

InputFile = open("Input.txt", "r")

InputArray = [re.split(" ", line.strip()) for line in InputFile]

Times = InputArray[0]
Distances = InputArray[1]

for i in range(len(Times) - 1, -1, -1):
    if not Times[i].isnumeric():
        Times.pop(i)
    else:
        Time = Times[i] + Time

for i in range(len(Distances) - 1, -1, -1):
    if not Distances[i].isnumeric():
        Distances.pop(i)
    else:
        Dist = Distances[i] + Dist

MinTime = math.ceil((-int(Time) + math.sqrt(int(Time)*int(Time) - (4*int(Dist))))/-2)
MaxTime = math.floor((-int(Time) - math.sqrt(int(Time)*int(Time) - (4*int(Dist))))/-2)
result *= MaxTime - MinTime + 1

print(result)
