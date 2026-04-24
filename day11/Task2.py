import time

class Vec():
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def Dist(self, other):
        return abs(self.x - other.x) + abs(self.y - other.y)

    def __hash__(self):
        return hash((self.x, self.y))

    def __eq__(self, other):
        return self.x == other.x and self.y == other.y

    def __str__(self):
        return f"({self.x}, {self.y})"

    def __repr__(self):
        return str(self)

s = time.time()
with open("Input.txt", "r") as file:
    Input = [[char for char in line.strip()] for line in file]

EmptyRows = set()
EmptyCollumns = set()

for i in range(len(Input)):
    if all(char == "." for char in Input[i]):
        EmptyRows.add(i)

for i in range(len(Input[0])):
    if all(Input[j][i] == "." for j in range(len(Input))):
        EmptyCollumns.add(i)

Galaxies = []
for i in range(len(Input)):
    for j in range(len(Input[i])):
        if Input[i][j] == "#":
            Galaxies.append(Vec(j, i))

Count = 0
ProcessedPairs = 0
PairsCount = int(len(Galaxies) * (len(Galaxies) - 1) * 0.5)
for i in range(len(Galaxies)):
    for j in range(i+1, len(Galaxies)):
        Count += Galaxies[i].Dist(Galaxies[j])
        for k in range(min(Galaxies[i].x, Galaxies[j].x) + 1, max(Galaxies[i].x, Galaxies[j].x)):
            if k in EmptyCollumns:
                Count += 999999
        for k in range(min(Galaxies[i].y, Galaxies[j].y) + 1, max(Galaxies[i].y, Galaxies[j].y)):
            if k in EmptyRows:
                Count += 999999
        ProcessedPairs += 1
        print(f"Processed {ProcessedPairs}/{PairsCount}", end="\r")

print()
print(Count)
print(time.time() - s)
