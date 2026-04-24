import time
from Vectors import Vec2

def CheckPath(Start, Map, Steps):
    CurrentPointsToCheck = set([Start])
    NextPointsToCheck = set()
    Directions = [Vec2(1,0), Vec2(-1,0), Vec2(0,1), Vec2(0,-1)]

    for i in range(Steps):
        for Point in CurrentPointsToCheck:
            for Dir in Directions:
                NewPoint = Point + Dir
                if 0 <= NewPoint.y < len(Map) and 0 <= NewPoint.x < len(Map[NewPoint.y]) and Map[NewPoint.y][NewPoint.x] != "#":
                    NextPointsToCheck.add(NewPoint)

        CurrentPointsToCheck.clear()
        CurrentPointsToCheck.update(NextPointsToCheck)
        NextPointsToCheck.clear()

    return CurrentPointsToCheck

def FindStartLoc(Map):
    for y in range(len(Map)):
        for x in range(len(Map[y])):
            if Map[y][x] == "S":
                return Vec2(y, x)

def main():
    with open("Input.txt", "r") as file:
        InputArray = [[char for char in line.strip()] for line in file]
    
    StartLoc = FindStartLoc(InputArray)

    Points = CheckPath(StartLoc, InputArray, 64)
    print(len(Points))

if __name__ == "__main__":
    main()
