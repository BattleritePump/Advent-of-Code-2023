from Vectors import Vec3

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

def main(MinValue, MaxValue):
    with open("Input.txt", "r") as file:
        Input = [line.strip() for line in file]

    Hails = []
    for line in Input:
        pos, vel = line.split(" @ ")
        px, py, pz = pos.split(", ")
        vx, vy, vz = vel.split(", ")
        Hails.append(Hail(Vec3(int(px), int(py), int(pz)), Vec3(int(vx), int(vy), int(vz))))

    Count = 0
    for i in range(len(Hails)):
        for j in range(i+1, len(Hails)):
            Intersection = SolveIntersection(Hails[i], Hails[j])
            if MinValue <= Intersection.x <= MaxValue and MinValue <= Intersection.y <= MaxValue:
               # print(Intersection)
                Count += 1

    print(Count)

if __name__ == "__main__":
    main(200000000000000, 400000000000000)
