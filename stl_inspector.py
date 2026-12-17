import struct
import argparse
import os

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

    def dot(self, other):
        return (self.x * other.x + self.y * other.y + self.z * other.z)

    def cross(self, other):
        return Vector3(
            self.y * other.z - self.z * other.y,
            self.z * other.x - self.x * other.z,
            self.x * other.y - self.y * other.x
        )


class Triangle:
    def __init__(self, a, b, c):
        self.a = a
        self.b = b
        self.c = c

    def __repr__(self):
        return f"Triangle({self.a}, {self.b}, {self.c})"

    def _edge_cross(self):
        ab = self.b - self.a
        ac = self.c - self.a
        return ab.cross(ac)

    def area(self):
        return self._edge_cross().length() / 2

    def normal(self):
        n = self._edge_cross()
        length = n.length()
        if length != 0:
            return Vector3(n.x/length, n.y/length, n.z/length)
        else:
            return Vector3(0, 0, 0)


class Mesh:
    def __init__(self, triangles):
        self.triangles = triangles

    @classmethod
    def from_ascii_stl(cls, path):
        points = []
        triangles = []
        with open(path) as f:
            for line in f:
                words = line.split()
                
                if words[0] == "vertex":
                    points.append(Vector3(float(words[1]), float(words[2]), float(words[3])))

        for i in range (0, len(points),3):
            triangles.append(Triangle(points[i], points[i + 1], points[i + 2]))
        return cls(triangles)
    
    @classmethod
    def from_binary_stl(cls, path):
        triangles = []

        with open(path, "rb") as f:
            f.read(80)
            count = struct.unpack("<I", f.read(4))[0]
            

            for _ in range(count):
                data = struct.unpack("<12fH", f.read(50))

                a = Vector3(data[3], data[4], data[5])
                b = Vector3(data[6], data[7], data[8])
                c = Vector3(data[9], data[10], data[11])

                triangles.append(Triangle(a, b, c))

        return cls(triangles)

    @classmethod
    def load(cls, path):
        with open(path, "rb") as f:
            start = f.read(5)
        if start == b"solid":
            return cls.from_ascii_stl(path)
        else:
            return cls.from_binary_stl(path)
  

    def __len__(self):
        return len(self.triangles)

    def bounding_box(self):
        points = []
        for triangle in self.triangles:
            points.append(triangle.a)
            points.append(triangle.b)
            points.append(triangle.c)
        xs = []
        ys = []
        zs = []
        for p in points:
            xs.append(p.x)
            ys.append(p.y)
            zs.append(p.z)
        min_corner = Vector3(min(xs), min(ys), min(zs))
        max_corner = Vector3(max(xs), max(ys), max(zs))
        return min_corner, max_corner

    def size(self):
        lo, hi = self.bounding_box()
        return hi - lo
    

    def surface_area(self):
        total_area = 0
        for face in self.triangles:
            total_area += face.area()
        return total_area

    def volume(self):
        total_volume = 0 
        for face in self.triangles:
            total_volume += face.a.dot(face.b.cross(face.c)) /6
        return total_volume


def stl_info(mesh, stl_path):
    print(f"File: {os.path.basename(stl_path)}")
    print(f"Triangles: {len(mesh)}")
    stl_size = mesh.size()
    print(f"Size: {stl_size.x:.2f} x {stl_size.y:.2f} x {stl_size.z:.2f}")
    print(f"Area: {mesh.surface_area():.2f}")
    print(f"Volume: {mesh.volume():.2f}")



if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("path", help="Path to the STL file")
    parser.add_argument("--compare", help="Compare two STL files")
    args = parser.parse_args()

    stl = Mesh.load(args.path)
    stl_info(stl, args.path)

    if args.compare:
        print("\n----------------------------\n")

        stl_2 = Mesh.load(args.compare)
        stl_info(stl_2, args.compare)

