## Week 1, Day 1 (11 Dec 2026)
- Learned: a class is a cookie cutter, an object is a cookie. __init__ fills the object's attributes (self.x), methods are actions. Dunders (__repr__, __add__, __sub__) are called by Python automatically.
- Built: Vector3 with __init__, __repr__, length(), __add__, __sub__. Merged in PR #1.
- Git: init, add, commit, --amend (only before push!), push -u, gh repo create, gh pr create, gh pr merge.
- Hard: why self.x and not x; why __add__ must return a new Vector3 (not a tuple); writing clear commit captions.
- Next: Day 2. Start with: git checkout main → git pull → git checkout -b day2-...

## Week 1, Day 2 (11 Dec 2026)
- Learned: dot (same direction? 0 = 90°) and cross (new arrow, order matters). An object can hold other objects (Triangle holds 3 Vector3). Dot paths (t.b.x) and chaining (ab.cross(ac).length()). Refactoring + DRY with a _helper method. assert = a silent promise.
- Built: Vector3.dot/cross, Triangle with area(), normal(), _edge_cross(). tests.py with asserts. Merged in PR #3.
- Git: git show, git diff, git restore, gh pr edit. Push -u = first push of a branch, not of the day.
- Hard: don't invent dunders; == on objects compares "same box", not values; test lines in commits; file names (tests.py!).
- Next: Day 3, Mesh + reading ASCII STL. Maybe __eq__ for Vector3. Replace the Copilot one-liner in normal() with your own if.

## Week 1, Day 3 (13 Dec 2026)
- Learned: class = cutter, object = cookie. @classmethod gets `cls` (the class), not `self`, so it can build a new object: `Mesh.from_ascii_stl(path)` returns `cls(triangles)`. Also `__len__`, `open()` + `split()`, `float()`, `range(0, n, 3)`, unpacking `lo, hi = ...`.
- Built: Mesh with `__len__`, `bounding_box()` (2 Vector3), `size()`, `from_ascii_stl()`; `test_box.stl` (20x10x5, 12 triangles) + asserts. PR #5 squash-merged.
- Stopped: on `main`, all tests pass.
- Hard: `self` vs `cls`; `line` vs `words` after split; copy-paste bugs (x instead of z); where a line lives (indentation); print vs assert.
- Next: Day 4 from the plan. Warm-up: replace the Copilot one-liner in `normal()` with my own `if`.

## Week 1, Day 4 (13 Dec 2026)
- Learned: 2 types of STL (ASCII text vs binary). Binary = header 80 + count 4 + 50 bytes per triangle. Open with "rb", f.read(n), struct.unpack("<I") and ("<12fH"). Bytes vs text: b"solid" != "solid".
- Built: Mesh.from_binary_stl (loop count times, 3 Vector3 -> 1 Triangle, return cls), Mesh.load (peek 5 bytes, call cls.from_...). cube_binary.stl from Blender (684 bytes, 12 triangles). PR #7 squash-merged.
- Stopped: on main, all tests pass.
- Hard: read() must be inside the loop; can't loop over a number (use range); Triangle needs 3 Vector3, not floats; return cls.from_...(), not cls(Mesh...).
- Next: Day 5 from the plan. Warm-up: replace the Copilot one-liner in normal() with my own if.

## Week 1, Day 5 (15 Dec 2026)
- Learned: surface area = sum of all triangle areas. Volume = sum of signed pyramids (tetrahedra) from (0,0,0): a.dot(b.cross(c)) / 6. The sign (+/-) cancels the "outside air", so any point works (table story: 15 - 5 = 10). Floats are not exact (999.9999999999999): never use == on floats, use math.isclose().
- Built: Mesh.surface_area() and Mesh.volume() + tests with math.isclose (box: 700 / 1000, Blender cube: 24 / 8). PR #11 squash-merged.
- Git: my first merge conflict! <<<<<<< / ======= / >>>>>>> markers, fix, git add, git commit closes "merge mode". git merge, git log --oneline, git branch -d (safe) vs -D (force), git branch -m (rename), git diff, uncommitted changes travel with you between branches.
- Hard: I renamed main by accident (checkout -b never ran: no answer from git = warning!). Cutter vs cookie again (Triangle.area(face), Triangle.a → face.area(), face.a). Running the tests, not only writing them. Same caption on two commits.
- Next: Day 6, command-line tool with argparse + --compare + GitHub Issues. Decide: do the normal() warm-up, or remove it from the list.

## Week 1, Day 6 (15–16 Dec)
- **Learned:** `if __name__ == "__main__":` (import runs the whole file), argparse (positional `path`, optional `--compare`, `help=`, free `-h`), `None` when an option is missing, `:.2f` number format, moving code into a function, writing GitHub Issues (What / Steps / Expected / Actual).
- **Built:** `python3 stl_inspector.py <file> [--compare <file2>]` prints a report (triangles, size, area, volume). Opened Issues #13 and #14. PR #15 merged.
- **Where I stopped:** on clean `main`, Day 6 done. Bugs #13 and #14 written down, not fixed yet.
- **Hard:** don't name variables `min`/`max`/`sum`; a function must use only its inputs (my `stl` bug worked by luck); copy-paste bugs (`stl` vs `stl_2`); read my output and caption before I send.
- **Next:** Day 7: tag + GitHub Release for STL Inspector v1.0.

## Week 1, Day 7 (16–17 Dec)
- **Learned:** git tags (a fixed label on one commit, pushed with `git push origin v1.0`), GitHub Releases (a GitHub page built on a tag, with notes + zip), `origin/main` is only my Mac's old photo of GitHub (`git pull`, `git fetch --prune`), `git diff --cached`, `ZeroDivisionError`, `math.isclose` needs `abs_tol` when comparing with 0.
- **Built:** README in my own words (PR #18, typo fixes #19, #20), tag `v1.0` + Release STL Inspector v1.0. Then PR #21: `normal()` rewritten with my own `if`, unused `header` removed, float tests fixed.
- **Where I stopped:** Week 1 done, on clean `main`. Issues #13 and #14 still open.
- **Hard:** reading a diff letter by letter (the `":` typo survived 2 diffs); only writing words I can explain (AI README had words I couldn't explain); not running commands in one paste before reading the output.
- **Next:** optional bonus: fix #13. Then Week 2: Shape Factory (inheritance).