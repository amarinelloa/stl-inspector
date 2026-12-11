class Vector3:
    def __init__(self, x, y, z):
        self.x = x
        self.y = y
        self.z = z

    def __repr__(self):
        return f"Vector3({self.x}, {self.y}, {self.z})"

    def length(self):
        return (self.x**2 + self.y**2 + self.z**2)**0.5

    def __add__(self, other):
        return Vector3(self.x + other.x, self.y + other.y, self.z + other.z)

    def __sub__(self, other):
        return Vector3(self.x - other.x, self.y - other.y, self.z - other.z)

a = Vector3(1, 2, 3)
b = Vector3(1, 1, 1)
c = a + b
d = a - b
e = b - a
print(c)
print(c.length())
print(d)
print(d.length())
print(e)
print(e.length())
