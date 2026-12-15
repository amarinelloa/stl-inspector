# Week 1 practice: your weak spots

I read `stl_inspector.py`, `tests.py`, `LEARNING.md` and your `exercises.py`.
Your class basics are now good (Dog, Library, TodoList, Garage all work!).
So these exercises train the things that were hard on **Day 3 and Day 4**.

**How to work**
- Make a new file: `practice2.py`. Do NOT change `stl_inspector.py`.
- Do one exercise. Run it. Paste your code in the thread. I review it.
- Then go to the next one. Slow is fine.
- Copilot OFF, please. 🙂
- Every exercise has a 💡 hint. Read it only if you are stuck.

| # | Topic | Your weak spot |
|---|-------|----------------|
| 1 | return vs print, assert | method only prints; print vs assert |
| 2 | Real dunders: `__eq__` | inventing `__dot__`; `==` on objects |
| 3 | Loop over a number | `for i in count:` |
| 4 | line vs words | `line[0]` vs `words[0]` |
| 5 | Objects, not floats | Triangle needs Vector3 |
| 6 | `@classmethod` and `cls` | self vs cls, `Mesh.` vs `cls.` |
| 7 | Read a file, in the right place | read outside the loop / `with` |
| 8 | Bytes vs text | `b"solid"` vs `"solid"` |
| 9 | Find the bugs | copy-paste typos, indentation |
| 10 | Git drill (no code) | gh order, branch names, captions |

---

## 1. Thermometer (return vs print, assert)

**Words:** `assert` = a silent promise. If the promise is true, nothing happens.
If it is false, Python stops with an error. Like a smoke alarm: quiet when all is fine.

**Task:** Make a class `Thermometer` with `celsius`.
Add a method `to_fahrenheit()`. Formula: `celsius * 9 / 5 + 32`.

**Test (use assert, not print):**
```python
t = Thermometer(100)
assert t.to_fahrenheit() == 212
assert Thermometer(0).to_fahrenheit() == 32
print("Exercise 1 OK")
```

**Question:** If `to_fahrenheit()` uses `print` instead of `return`,
what does `t.to_fahrenheit()` give back? Why does the assert fail?

💡 Hint: A method with no `return` gives back `None`. Try it: change `return` to `print` once and see the error.

---

## 2. Money that can compare (real dunders)

**Words:** A dunder is a method with two underscores on each side (`__eq__`).
Python calls it by itself. You can't invent new ones: `__dot__` does nothing.
`__eq__` is the one Python calls when you write `a == b`.

**Part A (no code, just answer):** Which of these are real dunders?
`__add__`, `__dot__`, `__len__`, `__eq__`, `__size__`, `__repr__`, `__cross__`

**Part B:** Make a class `Money` with `amount` and `currency` (like `"EUR"`).
Without `__eq__`, two equal coins are "two different boxes", so `==` is False.
Add `__eq__(self, other)` so that `==` compares amount AND currency.

**Test:**
```python
assert Money(5, "EUR") == Money(5, "EUR")
assert not (Money(5, "EUR") == Money(5, "USD"))
assert not (Money(5, "EUR") == Money(7, "EUR"))
print("Exercise 2 OK")
```

💡 Hint: `__eq__` must **return** True or False. You can use `and` to check two things at once.

---

## 3. Film roll (loop over a number)

**Story:** An old film camera has a roll with 36 photos. You want the names
`"Frame 1"`, `"Frame 2"`, ... `"Frame 36"`.

**Task:** Make a class `FilmRoll` with `count`.
Method `frame_names()` **returns** a list of names.

**Test:**
```python
roll = FilmRoll(3)
assert roll.frame_names() == ["Frame 1", "Frame 2", "Frame 3"]
assert len(FilmRoll(36).frame_names()) == 36
print("Exercise 3 OK")
```

**Question:** Why does `for i in self.count:` give an error?

💡 Hint: A number is not a box of things. `range(...)` makes the box. Where does `range` start? You want to start at 1.

---

## 4. Line vs words (predict, then check)

No class here. **First write your guesses in a comment. Then run it.**

```python
line = "DSC0042.jpg 250 8 100"
words = line.split()

print(line[0])        # guess: ?
print(words[0])       # guess: ?
print(len(line))      # guess: ?
print(len(words))     # guess: ?
print(words[3] + 1)   # guess: ? (careful!)
```

Then fix the last line so it prints `101`.

💡 Hint: `line` is a string, so `line[0]` is one letter. `words` is a list, so `words[0]` is one word. And a word is still text, not a number.

---

## 5. Trip planner (objects, not numbers)

**Task:**
- `City`: has `name` and `km` (distance from home).
- `Trip`: has a list of `City` objects (starts empty).
  - `add(city)` puts a **City object** in the list.
  - `farthest()` **returns the City object** that is farthest.
  - `total_km()` **returns** the sum of all km.

**Test:**
```python
trip = Trip()
trip.add(City("Rome", 900))
trip.add(City("Oslo", 1800))
trip.add(City("Vienna", 250))
assert trip.farthest().name == "Oslo"
assert trip.total_km() == 2950
print("Exercise 5 OK")
```

**Question:** What goes wrong if someone writes `trip.add(900)`?
Which line breaks, and why?

💡 Hint: In `farthest()`, keep one "best so far" City. Loop and compare `city.km` with `best.km`. Return the City, not its km.

---

## 6. Photo from text (@classmethod and cls)

**Words:** A classmethod is a "second door" to make an object.
`self` = one cookie that already exists. `cls` = the cookie cutter itself.

**Task:** Make a class `Photo` with `name`, `shutter`, `iso`.
Add a classmethod `from_text(cls, line)`. It gets a line like
`"DSC0042.jpg 250 100"`, splits it, and **returns a new Photo**.
`shutter` and `iso` must be `int`.

**Test:**
```python
p = Photo.from_text("DSC0042.jpg 250 100")
assert p.name == "DSC0042.jpg"
assert p.iso == 100

class RawPhoto(Photo):
    pass

r = RawPhoto.from_text("DSC0099.ARW 500 400")
assert type(r) == RawPhoto      # this is why we use cls!
print("Exercise 6 OK")
```

**Question:** If you write `return Photo(...)` instead of `return cls(...)`,
which assert fails? Try it and explain.

💡 Hint: Inside `from_text`, it is 3 steps: split the line, turn 2 words into int, `return cls(...)`. No `self` anywhere.

---

## 7. Album from a file (read in the right place)

**Setup:** make a file `photos.txt` with this text:
```
# my best photos
DSC0042.jpg 250 100

DSC0050.jpg 1000 800
DSC0051.jpg 60 3200
```
Careful: one line is a comment (`#`), and one line is empty.

**Task:** Make a class `Album` with a list of `Photo` objects (from exercise 6).
- `@classmethod from_file(cls, path)` reads the file and returns an Album.
  Skip empty lines and lines that start with `#`.
- `__len__` returns how many photos.
- `high_iso()` **returns** a list of names with iso 800 or more.

**Test:**
```python
album = Album.from_file("photos.txt")
assert len(album) == 3
assert album.high_iso() == ["DSC0050.jpg", "DSC0051.jpg"]
print("Exercise 7 OK")
```

💡 Hint 1: `for line in f:` must be **inside** `with open(...)`. One line per loop turn.
💡 Hint 2: An empty line gives `line.split() == []`. Check that before you look at `words[0]`.
💡 Hint 3: You can call `Photo.from_text(line)` here. Album is a different class, so `Photo.` is correct here!

---

## 8. What kind of file? (bytes vs text)

**Words:** Text is for people: `"solid"`. Bytes are raw numbers on the disk: `b"solid"`.
They look the same, but Python says `"solid" == b"solid"` is **False**.
Every JPEG starts with the bytes `b"\xff\xd8"`. Every PNG starts with `b"\x89PNG"`.

**Part A (guess, then run):**
```python
print("solid" == b"solid")            # guess: ?
print(b"solid" == "solid".encode())   # guess: ?
```

**Part B:** Write a function `kind(path)` that returns `"jpeg"`, `"png"` or `"unknown"`.
Test it with one real photo from your Sony, plus `photos.txt`.

```python
assert kind("my_photo.jpg") == "jpeg"     # use your own file name
assert kind("photos.txt") == "unknown"
print("Exercise 8 OK")
```

💡 Hint: Open with `"rb"`. Read only the first few bytes. A PNG needs 4 bytes, a JPEG needs 2. You can read 4 and use `start[:2]` for JPEG.

---

## 9. Find the bugs (no running first!)

This code has **5 bugs**. Read it slowly. For each bug, write:
the line, what is wrong, and the fix. Only then run it.

```python
class Box:
    def __init__(self, w, h, d):
        self.w = w
        self.h = h
        self.d = d

    def volume(self):
        print(self.w * self.h * self.w)

    @classmethod
    def from_line(cls, line):
        words = line.split()
        return Box(float(words[0]), float(words[1]), float(words[1]))

    @classmethod
    def total_volume(cls, boxes):
        total = 0
        for b in boxes:
            total = total + b.volume()
            return total
```

Test after fixing:
```python
boxes = [Box.from_line("1 2 3"), Box.from_line("2 2 2")]
assert Box.total_volume(boxes) == 14
print("Exercise 9 OK")
```

💡 Hint: Look for: 1 return problem, 2 copy-paste problems, 1 indentation problem, 1 `cls` problem.

---

## 10. Git drill (write commands, no code)

**Part A.** Write the commands in the right order for this story:
1. Go to main and get the newest code.
2. Make a new branch named `practice-week1`.
3. Add `practice2.py` and commit it with a good caption.
4. Push the branch for the first time.
5. Make a pull request.
6. Squash-merge PR number 9 and delete the branch.
7. Go back to main and get the newest code.

**Part B.** Rewrite these bad captions:
- `stuff`
- `fixed`
- `added the thing for the file reading and also tests and some notes`

**Part C.** You typed `git checkout -b practice_week1`, but later
`git push -u origin practice-week1` fails. Why?

💡 Hint: For `gh pr merge`, the **number comes first**, then the flags: `gh pr merge 9 --...`. A good caption starts with a verb: Add, Fix, Remove, Update.

---

When all 10 are done, you have trained every Day 3 + Day 4 weak spot. 🎉
