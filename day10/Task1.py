import pprint, math

class Vec():
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        return Vec(self.x + other.x, self.y + other.y)

    def __str__(self):
        return f"({self.x}, {self.y})"

    def __repr__(self):
        return str(self)

    def RotateRight(self):
        x = self.x
        y = self.y
        self.x = -y
        self.y = x

    def GetRotatedRight(self):
        return Vec(-self.y, self.x)

    def RotateLeft(self):
        x = self.x
        y = self.y
        self.x = y
        self.y = -x

    def GetRotatedLeft(self):
        return Vec(self.y, -self.x)

    def Flip(self):
        x = self.x
        y = self.y
        self.x = -x
        self.y = -y

    def GetFlipped(self):
        return Vec(-self.x, -self.y)

    def __eq__(self, other):
        return self.x == other.x and self.y == other.y

    def __hash__(self):
        return hash((self.x, self.y))

def ConvertToArray(Map):
    out = []
    MapLength = len(Map)
    for key, value in Map.items():
        out.insert(key.x + key.y * MapLength, value)
    return out

PipesDefinitions = {
        "-": {Vec(1,0): Vec(1,0), Vec(-1,0): Vec(-1,0)},
        "|": {Vec(0,1): Vec(0,1), Vec(0,-1): Vec(0,-1)},
        "7": {Vec(1,0): Vec(0,1), Vec(0,-1): Vec(-1,0)},
        "J": {Vec(1,0): Vec(0,-1), Vec(0,1): Vec(-1,0)},
        "L": {Vec(-1,0): Vec(0,-1), Vec(0,1): Vec(1,0)},
        "F": {Vec(0,-1): Vec(1,0), Vec(-1,0): Vec(0,1)}
    }

with open("Input.txt", "r") as file:
    Input = [line.strip() for line in file]
    Map = {Vec(x,y):Input[y][x] for y in range(len(Input)) for x in range(len(Input[y]))}

StartLocation = None
for key, val in Map.items():
    if val == "S":
        StartLocation = key

RouteStarts = []
dirs = [Vec(1,0), Vec(0,1), Vec(-1,0), Vec(0,-1)]
for d in dirs:
    point = StartLocation + d
    if point in Map and Map[point] in PipesDefinitions and d in PipesDefinitions[Map[point]]:
        RouteStarts.append(d)

ScoreMap = {key:None for key, _ in Map.items()}
for RouteStart in RouteStarts:
    CurrentDirection = RouteStart
    CurrentPoint = StartLocation
    Counter = 1
    while True:
        CurrentPoint += CurrentDirection
        if Map[CurrentPoint] == "S":
            break
        CurrentDirection = PipesDefinitions[Map[CurrentPoint]][CurrentDirection]
        if not ScoreMap[CurrentPoint]:
            ScoreMap[CurrentPoint] = Counter
        elif ScoreMap[CurrentPoint] == Counter:
            print(ScoreMap)
            print(Counter)
            break
        Counter += 1

'''
x = int(math.sqrt(len(Map)))
a = ConvertToArray(ScoreMap)
for i in range(len(a)):
    if i%x == 0:
        print()
    print(a[i] if a[i] else 0, end=" ")
print()
'''
