from Vectors import Vec2

class Instruction():
    def __init__(self, Color):
        self.Direction, self.Distance = self.GetDirAndDist(Color)

    def GetDirAndDist(self, string):
        tmp = string.split("#")[1].split(")")[0]
        Dist = int(tmp[0:5], 16)
        Dir = tmp[-1]
        DirVector = None
        match Dir:
            case "1":
                DirVector = Vec2(0, 1)
            case "3":
                DirVector = Vec2(0, -1)
            case "0":
                DirVector = Vec2(1, 0)
            case "2":
                DirVector = Vec2(-1, 0)

        return DirVector, Dist

def CalculateArea(Vertices, BoundaryPointsCount):
    n = len(Vertices)
    GeometricArea = 0

    for i in range(n - 1):
        vert1 = Vertices[i]
        vert2 = Vertices[i + 1]
        GeometricArea += vert1.x * vert2.y - vert2.x * vert1.y

    GeometricArea = abs(GeometricArea) / 2
    
    Area = GeometricArea + BoundaryPointsCount / 2 + 1
    return int(Area)

def main():
    with open("Input.txt", "r") as file:
        Input = [line.strip() for line in file]

    Instructions = []
    for line in Input:
        direction, length, color = line.split(" ")
        Instructions.append(Instruction(color))

    CurrentLocation = Vec2(0,0)
    Vertices = [CurrentLocation]
    BoundaryPointsCount = 0
    for i in range(len(Instructions)):
        inst = Instructions[i]
        DirectionVector = inst.Direction * inst.Distance
        CurrentLocation += DirectionVector
        Vertices.append(CurrentLocation)
        BoundaryPointsCount += abs(DirectionVector.x + DirectionVector.y)

    print(CalculateArea(Vertices, BoundaryPointsCount))

if __name__ == "__main__":
    main()
