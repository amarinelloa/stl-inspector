# STL Inspector

A Python command-line tool and library for inspecting and comparing ASCII and binary STL mesh files.

## What it does
* **Auto-detects STL formats:** Automatically identifies and parses both ASCII (`solid ...`) and binary STL files using Python's built-in `struct` module.
* **Computes mesh measurements:** Calculates triangle count, size (`X × Y × Z`), surface area, and volume.
* **Compares two meshes:** Inspects a primary STL file and optionally prints a report for a second STL file below it using `--compare`.
* **Provides classes for other scripts:** You can import `Vector3`, `Triangle`, and `Mesh` into your own Python scripts.

## How to use

### Prerequisites
* Tested with Python 3.15.3 (uses only the Python standard library—no external packages required).

### Clone the repository
```bash
git clone https://github.com/amarinelloa/stl-inspector.git
cd stl-inspector
```

### Inspect a single STL file
```bash
python3 stl_inspector.py test_box.stl
```

### Compare two STL files
```bash
python3 stl_inspector.py test_box.stl --compare cube_binary.stl
```

### Run the tests
From the stl-inspector folder, run:":
```bash
python3 tests.py
```

## Example output

Running `python3 stl_inspector.py test_box.stl --compare cube_binary.stl` produces:

```text
File: test_box.stl
Triangles: 12
Size: 20.00 x 10.00 x 5.00
Area: 700.00
Volume: 1000.00

----------------------------

File: cube_binary.stl
Triangles: 12
Size: 2.00 x 2.00 x 2.00
Area: 24.00
Volume: 8.00
```

## Known issues
* A binary STL file whose header starts with `solid` may be mistaken for an ASCII file and fail to load ([#14](https://github.com/amarinelloa/stl-inspector/issues/14)).
* If a mesh has holes, unusual edges, or triangles pointing inward, the program may show a wrong volume without an error.
* Blank lines in an ASCII STL may make the program stop with an error ([#13](https://github.com/amarinelloa/stl-inspector/issues/13)).
* The tests need `test_box.stl` and `cube_binary.stl` in the folder where you run `python3 tests.py`.