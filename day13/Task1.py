def CheckIsReflection_Horizontal(Pattern, ReflectionAxis):
    for i in range(ReflectionAxis+1):
        if 2*ReflectionAxis-i+1 >= len(Pattern):
            continue

        if not all(Pattern[i][j] == Pattern[2*ReflectionAxis - i + 1][j] for j in range(len(Pattern[ReflectionAxis]))):
            return False

    return True

def CheckIsReflection_Vertical(Pattern, ReflectionAxis):
    for i in range(ReflectionAxis+1):
        if 2*ReflectionAxis-i+1 >= len(Pattern[0]):
            continue

        if not all(Pattern[j][i] == Pattern[j][2*ReflectionAxis-i+1] for j in range(len(Pattern))):
            return False

    return True

with open("Input.txt", "r") as file:
    Input = [line.strip() for line in file]

Patterns = []
tmp = []
for line in Input:
    if line == "":
        Patterns.append(tmp)
        tmp = []
        continue

    tmp.append([char for char in line])

if tmp != []:
    Patterns.append(tmp)

Amount = 0
for pattern in Patterns:
    for i in range(len(pattern)-1):
        if CheckIsReflection_Horizontal(pattern, i):
            Amount += (i+1)*100

    for i in range(len(pattern[0])-1):
        if CheckIsReflection_Vertical(pattern, i):
            Amount += i+1
             
print(Amount)
