class Vec():
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        return Vec(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        return Vec(self.x - other.x, self.y - other.y)

    def __str__(self):
        return f"({self.x}, {self.y})"

    def __repr__(self):
        return str(self)

    def __hash__(self):
        return hash((self.x, self.y))

    def __eq__(self, other):
        return self.x == other.x and self.y == other.y

    def __ne__(self, other):
        return not(self == other)

    def GetRotatedLeft(self):
        return Vec(self.y, -self.x)

    def GetRotatedRight(self):
        return Vec(-self.y, self.x)

class LightBeam():
    def __init__(self, Pos, Vel):
        self.Pos = Pos
        self.Vel = Vel

    def __str__(self):
        return f"P{self.Pos} V{self.Vel}"

    def __repr__(self):
        return str(self)

    def Step(self):
        self.Pos += self.Vel

def CalculateBeamState(Beam, Point):
    if Point == "/":
        return [LightBeam(Beam.Pos, Vec(-Beam.Vel.y, -Beam.Vel.x))]

    elif Point == "\\":
        return [LightBeam(Beam.Pos, Vec(Beam.Vel.y, Beam.Vel.x))]

    elif (Point == "|" and Beam.Vel.x != 0) or (Point == "-" and Beam.Vel.y != 0):
        return [LightBeam(Beam.Pos, Beam.Vel.GetRotatedRight()), LightBeam(Beam.Pos, Beam.Vel.GetRotatedLeft())]

    else:
        return [LightBeam(Beam.Pos, Beam.Vel)]

with open("Input.txt", "r") as file:
    Input = [[val for val in line.strip()] for line in file]

Map = {Vec(j,i):Input[i][j] for i in range(len(Input)) for j in range(len(Input[i]))}

Length = len(Input[0])
Height = len(Input)
StartBeams = []
for i in range(Height):
    Pos1 = Vec(-1, i)
    Vel1 = Vec(1, 0)
    Pos2 = Vec(Length, i)
    Vel2 = Vec(-1, 0)
    StartBeams.append(LightBeam(Pos1, Vel1))
    StartBeams.append(LightBeam(Pos2, Vel2))

Results = []
for i in range(Length):
    Pos1 = Vec(i, -1)
    Vel1 = Vec(0, 1)
    Pos2 = Vec(i, Height)
    Vel2 = Vec(0, -1)
    StartBeams.append(LightBeam(Pos1, Vel1))
    StartBeams.append(LightBeam(Pos2, Vel2))

Count = 0
for StartBeam in StartBeams:
    VisitedPoints = set()
    ActiveBeams = [StartBeam]
    while len(ActiveBeams) > 0:
        NewBeams = []
        for beam in ActiveBeams:
            beam.Step()
            if beam.Pos not in Map or tuple((beam.Pos, beam.Vel)) in VisitedPoints:
                continue

            VisitedPoints.add(tuple((beam.Pos, beam.Vel)))
            NewBeams += CalculateBeamState(beam, Map[beam.Pos])

        ActiveBeams = NewBeams[::1]

    EnergizedPoints = {pos for pos,_ in VisitedPoints}

    Results.append(len(EnergizedPoints))
    Count += 1
    print(f"Processed {Count}/{len(StartBeams)}", end="\r")

print()
print(max(Results))
