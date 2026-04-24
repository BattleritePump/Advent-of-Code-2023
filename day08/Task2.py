import re, math

def GetDirectionIndex(Direction):
    return 0 if Direction == "L" else 1

def main():
    with open("Input.txt", "r") as file:
        Input = [line.strip() for line in file]

    Map = {}
    Directions = []

    for i in range(len(Input)):
        line = Input[i]
        if i == 0:
            Directions = [x for x in line]
        elif i == 1:
            continue
        else:
            tmp = re.findall(r"[A-Z0-9]{3}", line)
            Map[tmp[0]] = [tmp[1], tmp[2]]

    StartLocations = [x for x in Map if x.endswith("A")]
    AllPaths = []

    for StartLocation in StartLocations:
        CurrentPoint = StartLocation
        VisitedPoints = set()
        CurrentDirectionIndex = 0
        Route = [tuple((StartLocation, Directions[CurrentDirectionIndex]))]
    #    CurrentDirectionIndex += 1
        while True:
            Direction = Directions[CurrentDirectionIndex]
            CurrentPoint = Map[CurrentPoint][GetDirectionIndex(Direction)]

            if tuple((CurrentPoint, CurrentDirectionIndex)) in VisitedPoints:
                PeriodPartLength = len(Route) - Route.index(tuple((CurrentPoint, Directions[CurrentDirectionIndex]))) -1
                for i in range(len(Route)):
                    if Route[i][0].endswith("Z"):
                        EndPointIndex = i
                        break
                AllPaths.append(tuple((PeriodPartLength, EndPointIndex)))
                break

            VisitedPoints.add(tuple((CurrentPoint, CurrentDirectionIndex)))

            CurrentDirectionIndex += 1
            if CurrentDirectionIndex >= len(Directions):
                CurrentDirectionIndex = 0
            Route.append(tuple((CurrentPoint, Direction)))

    print(math.lcm(*[path[0] for path in AllPaths]))

if __name__ == "__main__":
    main()
