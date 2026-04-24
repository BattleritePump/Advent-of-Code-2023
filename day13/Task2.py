def CheckIsReflection_Horizontal(Pattern, ReflectionAxis):
    FoundError = False
    for i in range(ReflectionAxis+1):
        if 2*ReflectionAxis-i+1 >= len(Pattern):
            continue

        for j in range(len(Pattern[ReflectionAxis])):
            if Pattern[i][j] != Pattern[2*ReflectionAxis-i+1][j]:
                if not FoundError:
                    FoundError = True
                else:
                    return False

    return FoundError

def CheckIsReflection_Vertical(Pattern, ReflectionAxis):
    FoundError = False
    for i in range(ReflectionAxis+1):
        if 2*ReflectionAxis-i+1 >= len(Pattern[0]):
            continue

        for j in range(len(Pattern)):
            if Pattern[j][i] != Pattern[j][2*ReflectionAxis-i+1]:

                if not FoundError:
                    FoundError = True
                else:
                    return False

    return FoundError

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
    IsSmudgeFound = False
    for i in range(len(pattern)-1):
        if CheckIsReflection_Horizontal(pattern, i):
            Amount += (i+1)*100
            IsSmudgeFound = True
            break

    if not IsSmudgeFound:
        for i in range(len(pattern[0])-1):
            if CheckIsReflection_Vertical(pattern, i):
                Amount += i+1
                IsSmudgeFound = True
                break
 
print(Amount)
