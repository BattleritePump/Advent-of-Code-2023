import math

class Vec2():
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __str__(self):
        return f"({self.x}, {self.y})"

    def __repr__(self):
        return str(self)

    def __eq__(self, other):
        return self.x == other.x and self.y == other.y

    def __ne__(self, other):
        return not(self == other)

    def __hash__(self):
        return hash((self.x, self.y))

    def __add__(self, other):
        return Vec2(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        return Vec2(self.x - other.x, self.y - other.y)

    def __mul__(self, other):
        if isinstance(other, int) or isinstance(other, float):
            return Vec2(self.x * other, self.y * other)

    def __rmul__(self, other):
        return self*other

    def __truediv__(self, other):
        if isinstance(other, float) or isinstance(other, int):
            return Vec2(self.x / other, self.y / other)

    def GetLength(self):
        return math.sqrt(self.x**2 + self.y**2)

    def Normalize(self):
        length = self.GetLength()

        self.x = self.x / length
        self.y = self.y / length
    
    def GetNormalized(self):
        length = self.GetLength()

        return Vec2(self.x / length, self.y / length)

class Vec3():
    def __init__(self, x, y, z):
        self.x = x
        self.y = y
        self.z = z

    def __str__(self):
        return f"({self.x}, {self.y}, {self.z})"

    def __repr__(self):
        return str(self)

    def __eq__(self, other):
        return self.x == other.x and self.y == other.y and self.z == other.z

    def __ne__(self, other):
        return not (self == other)

    def __hash__(self):
        return hash((self.x, self.y, self.z))

    def __add__(self, other):
        return Vec3(self.x + other.x, self.y + other.y, self.z + other.z)

    def __sub__(self, other):
        return Vec3(self.x - other.x, self.y - other.y, self.z - other.z)

    def __mul__(self, other):
        if isinstance(other, int) or isinstance(other, float):
            return Vec3(self.x * other, self.y * other, self.z * other)
        
    def __rmul__(self, other):
        return self * other

    def __truediv__(self, other):
        if isinstance(other, float) or isinstance(other, int):
            return Vec3(self.x / other, self.y / other, self.z / other)

    def GetLength(self):
        return math.sqrt(self.x**2 + self.y**2 + self.z**2)

    def Normalize(self):
        length = self.GetLength()

        self.x = self.x / length
        self.y = self.y / length
        self.z = self.z / length

    def GetNormalized(self):
        length = self.GetLength()

        return Vec3(self.x / length, self.y / length, self.z / length)
