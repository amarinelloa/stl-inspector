from stl_inspector import Vector3, Triangle, Mesh
import math

a = Vector3(1,0, 0)
b = Vector3(0, 1, 0)
c = Vector3(0, 0, 0)
d = Vector3(1,2, 3)
e = Vector3(4, 5, 6)


t = Triangle(a, b, c)
n = t.normal()
assert math.isclose(t.area(), 0.5)
assert math.isclose(d.dot(e), 32)
assert math.isclose(n.x, 0.0, abs_tol=1e-9)
assert math.isclose(n.y, 0.0, abs_tol=1e-9)
assert math.isclose(n.z, 1.0)


m = Mesh([t, t])
assert len(m) == 2

lo, hi = m.bounding_box()
assert math.isclose(lo.x, 0, abs_tol=1e-9)
assert math.isclose(lo.y, 0, abs_tol=1e-9)
assert math.isclose(lo.z, 0, abs_tol=1e-9)
assert math.isclose(hi.x, 1)
assert math.isclose(hi.y, 1)
assert math.isclose(hi.z, 0, abs_tol=1e-9)

box = m.size()
assert math.isclose(box.x, 1)
assert math.isclose(box.y, 1)
assert math.isclose(box.z, 0, abs_tol=1e-9)

stl_text = Mesh.from_ascii_stl("test_box.stl")
assert len(stl_text) == 12
box_s = stl_text.size()
assert math.isclose(box_s.x, 20.0)
assert math.isclose(box_s.y, 10.0)
assert math.isclose(box_s.z, 5.0)

stl_binary = Mesh.from_binary_stl("cube_binary.stl")
assert len(stl_binary) == 12
box_b = stl_binary.size()
assert math.isclose(box_b.x, 2.0)
assert math.isclose(box_b.y, 2.0)
assert math.isclose(box_b.z, 2.0)

box_test = Mesh.load("test_box.stl")
box_test_b = Mesh.load("cube_binary.stl")
assert len(box_test_b) == 12
assert len(box_test) == 12

assert math.isclose(box_test.surface_area(), 700)
assert math.isclose(box_test_b.surface_area(), 24)
assert math.isclose(box_test.volume(), 1000)
assert math.isclose(box_test_b.volume(), 8)