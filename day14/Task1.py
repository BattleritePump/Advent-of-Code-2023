with open("Input.txt", "r") as file:
    InputArray = [[val for val in line.strip()] for line in file]

def DebugPrint():
    for line in InputArray:
        tmp = ""
        for val in line:
            tmp += val
        print(tmp)
    print("")

Load = 0
rows = len(InputArray)
cols = len(InputArray[0])

for i in range(1, rows):
    for j in range(cols):
        if InputArray[i][j] == "O":
            k = i - 1
            while k >= 0 and InputArray[k][j] == ".":
                InputArray[k][j] = "O"
                InputArray[k + 1][j] = "."
                k -= 1

Load = sum((rows - i) for i in range(rows) for j in range(cols) if InputArray[i][j] == "O")

DebugPrint()
print(Load)
