from Vectors import Vec3
import numpy as np
from Equations import GaussianElimination
import pprint
from decimal import *

class Hail():
    def __init__(self, pos, vel):
        self.pos = pos
        self.vel = vel

def SolveIntersection(hail1, hail2):
    if ((hail1.vel.y / hail1.vel.x) - (hail2.vel.y / hail2.vel.x)) == 0:
        return Vec3(-1, -1, -1)

    x = (hail2.pos.y - hail1.pos.y + (hail1.vel.y / hail1.vel.x)*hail1.pos.x - (hail2.vel.y / hail2.vel.x)*hail2.pos.x) / ((hail1.vel.y / hail1.vel.x) - (hail2.vel.y / hail2.vel.x))
    y = hail1.pos.y + (hail1.vel.y / hail1.vel.x) * (x - hail1.pos.x)

    if (x - hail1.pos.x)/hail1.vel.x < 0 or (y - hail1.pos.y)/hail1.vel.y < 0 or (x - hail2.pos.x)/hail2.vel.x < 0 or (y - hail2.pos.y)/hail2.vel.y < 0:
        return Vec3(-1, -1, -1)

    return Vec3(x, y, 0)

def ToVector(Array):
    return Vec3(*[float(x) for x in Array])

def ToArray(Vector):
    return [Vector.x, Vector.y, Vector.z]

def main(MinValue, MaxValue):
    getcontext().prec = 100
    with open("Input.txt", "r") as file:
        Input = [line.strip() for line in file]

    Hails = []
    for line in Input:
        pos, vel = line.split(" @ ")
        px, py, pz = pos.split(", ")
        vx, vy, vz = vel.split(", ")
        Hails.append(Hail(Vec3(int(px), int(py), int(pz)), Vec3(int(vx), int(vy), int(vz))))
    
    Hail1 = Hails[0]
    Hail2 = Hails[1]
    Hail3 = Hails[2]
    
    Cross1 = ToVector(np.cross(ToArray(Hail1.pos), ToArray(Hail1.vel)))
    Cross2 = ToVector(np.cross(ToArray(Hail2.pos), ToArray(Hail2.vel)))
    Cross3 = ToVector(np.cross(ToArray(Hail3.pos), ToArray(Hail3.vel)))
    C1 = Cross1-Cross2
    C2 = Cross1-Cross3

    VelDiff12 = Hail1.vel - Hail2.vel
    VelDiff13 = Hail1.vel - Hail3.vel
    PosDiff12 = Hail1.pos - Hail2.pos
    PosDiff13 = Hail1.pos - Hail3.pos

    System = [[0, VelDiff12.z, -VelDiff12.y, 0, -PosDiff12.z, PosDiff12.y, C1.x],
              [-VelDiff12.z, 0, VelDiff12.x, PosDiff12.z, 0, -PosDiff12.x, C1.y],
              [VelDiff12.y, -VelDiff12.x, 0, -PosDiff12.y, PosDiff12.x, 0, C1.z],
              [0, VelDiff13.z, -VelDiff13.y, 0, -PosDiff13.z, PosDiff13.y, C2.x],
              [-VelDiff13.z, 0, VelDiff13.x, PosDiff13.z, 0, -PosDiff13.x, C2.y],
              [VelDiff13.y, -VelDiff13.x, 0, -PosDiff13.y, PosDiff13.x, 0, C2.z]]

#    System = [[Decimal(x) for x in eq] for eq in System]
    a = np.array([eq[0:len(eq)-1] for eq in System])
    b = np.array([eq[-1] for eq in System])
    x = np.linalg.solve(a,b)
    print(x)
    print(x[0] + x[1] + x[2])
    
    Answers = GaussianElimination(System)
    print(Answers)
    print(Answers[0]+Answers[1]+Answers[2])



main(0,0)
