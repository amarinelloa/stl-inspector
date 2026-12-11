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