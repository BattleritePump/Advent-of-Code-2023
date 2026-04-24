import math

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

    def __mul__(self, other):
        return Vec(self.x * other, self.y * other)

    def __rmul__(self, other):
        return self.__mul__(other)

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

    def GetLength(self):
        return math.sqrt(self.x**2 + self.y**2)

    def IsHorizontal(self):
        return self.x != 0 and self.y == 0
    
    def IsVertical(self):
        return self.x == 0 and self.y != 0

def AnotherCheckInLoop(point, polygon):
    VerticesCount = len(polygon)
    IsInside = False
 
    p1 = polygon[0]
 
    for i in range(1, VerticesCount + 1):
        p2 = polygon[i % VerticesCount]
 
        if point.y > min(p1.y, p2.y):
            if point.y <= max(p1.y, p2.y):
                if point.x <= max(p1.x, p2.x):
                    x_intersection = (point.y - p1.y) * (p2.x - p1.x) / (p2.y - p1.y) + p1.x
 
                    if p1.x == p2.x or point.x <= x_intersection:
                        IsInside = not IsInside
 
        p1 = p2
 
    return IsInside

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

PointsCount = len(Map)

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

LoopPoints = set()
CurrentDirection = RouteStarts[0]
CurrentPoint = StartLocation
LoopPoints.add(StartLocation)
PolygonVertices = []
if RouteStarts[0] != RouteStarts[1].GetFlipped():
    PolygonVertices.append(StartLocation)

while True: 
    CurrentPoint += CurrentDirection
    if CurrentPoint == StartLocation:
        break

    NewDirection = PipesDefinitions[Map[CurrentPoint]][CurrentDirection]
    LoopPoints.add(CurrentPoint)

    if NewDirection != CurrentDirection:
        PolygonVertices.append(CurrentPoint)
    CurrentDirection = NewDirection

Count = 0
PointsChecked = 0
for y in range(len(Input)):
    for x in range(len(Input[y])):
        PointsChecked += 1
        CurrentPoint = Vec(x,y)
        if CurrentPoint not in LoopPoints:
            if AnotherCheckInLoop(CurrentPoint, PolygonVertices):
                Count += 1

        print(f"\rpoint {PointsChecked}/{PointsCount}", end = "")

print(f"\n{Count}")
