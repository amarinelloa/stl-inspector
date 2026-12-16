# =====================================================================
#  Week 1 practice, set 3 (after Day 5)
#  Put this file in:  stl-inspector/Practice/practice3.py
#
#  How to work:
#   - Do ONE exercise at a time. Write your code under "YOUR CODE HERE".
#   - When an exercise is ready, remove the "# " in front of its tests.
#   - RUN the file:  python3 Practice/practice3.py
#   - Paste your code + the output in the thread.
#   - Copilot OFF, please. :)
#   - Hints are in week1-practice-set3.md. Read them only if you are stuck.
# =====================================================================

import math


# ---------------------------------------------------------------------
#  EXERCISE 1: Cutter or cookie?
# ---------------------------------------------------------------------
# The class is the cookie CUTTER. An object is one COOKIE.
# This class is given. Don't change it.

class Lens:
    def __init__(self, name, focal, weight):
        self.name = name
        self.focal = focal
        self.weight = weight      # grams (used in exercise 3)

    def is_wide(self):
        return self.focal < 35


zoom = Lens("FE 28-70", 28, 295)
prime = Lens("FE 85", 85, 371)

print(zoom.focal)           # ok
#print(Lens.focal)          # The cutter has no focal length o only cookies (zoom, prime) have it.
print(prime.is_wide())      # ok 
#print(Lens.is_wide())      # Error which object not mention
print(Lens.is_wide(prime))  #ok
print(zoom.name)            #ok



# QUESTION: Lens.is_wide(prime) works. Why do we still write prime.is_wide()?
# YOUR ANSWER:We write prime.is_wide() because it is shorter and easier to read. 
#               Python automatically passes prime as self. Both Lens.is_wide(prime) 
#               and prime.is_wide() do exactly the same thing.


# ---------------------------------------------------------------------
#  EXERCISE 2: Floats are not exact
# ---------------------------------------------------------------------

total = 0
for _ in range(10):
    total += 0.1
print("Exercise 2, total =", total)

# QUESTION 1: what did you expect? what did you get?
# YOUR ANSWER: I expected 1 as 0.1 * 10 = 1 but we got 0.9999period

# QUESTION 2: write two asserts that check that total is 1.
# One with ==, one with math.isclose. Run. Which one fails?
# Keep only the good one.
# YOUR CODE HERE
assert math.isclose(total, 1)

# QUESTION 3: round(total, 2) == 1 also works here.
# Why is math.isclose still better for tests? (Remember 999.6!)
# YOUR ANSWER: 
# round(0.6, 1)  # 0.6
# round(0.6, 2)  # 0.6
# round(0.6, 0)  # 1 
# there is more marging of error



# ---------------------------------------------------------------------
#  EXERCISE 3: My camera bag (add it all up, with objects)
# ---------------------------------------------------------------------
# Make a class Bag that holds a LIST of Lens objects. It needs:
#   - __len__         -> how many lenses
#   - total_weight()  -> sum of all weights
#   - wide_lenses()   -> a LIST with only the lenses where is_wide() is True

# YOUR CODE HERE
class Bag:
    def __init__(self, lenses):
        self.lenses = lenses

    def __len__(self):
        return len(self.lenses)
    
    def total_weight(self):
        weight = 0
        for item in self.lenses:
            weight += item.weight
        return weight

    def wide_lenses(self):
        wide = []
        for item in self.lenses:
            if item.is_wide():
                wide.append(item)
        return wide


# Tests: remove the "# " when your Bag is ready.
bag = Bag([
     Lens("FE 28-70", 28, 295),
     Lens("FE 85", 85, 371),
     Lens("FE 20", 20, 373),
 ])
assert len(bag) == 3
assert bag.total_weight() == 1039
assert len(bag.wide_lenses()) == 2
print("Exercise 3 OK")

# QUESTION: inside total_weight(), do you write Lens.weight or lens.weight? Why?
# YOUR ANSWER: lens.weight because we need the value inside the object 


# ---------------------------------------------------------------------
#  EXERCISE 4: A hike with ups and downs (signed numbers)
# ---------------------------------------------------------------------
# Up is +, down is -. Make a class Hike with a list of steps (metres):
#   - net_height()   -> sum of all steps (ups and downs cancel out)
#   - total_climb()  -> only the UP steps added together

# YOUR CODE HERE
class Hike:
    def __init__(self, steps):
        self.steps = steps

    def net_height(self):
        return sum(self.steps)

    def total_climb(self):
        sum_climb = 0
        for step in self.steps:
            if step > 0:
                sum_climb += step
        return sum_climb
    


# Tests: remove the "# " when your Hike is ready.
h = Hike([100, -30, 50, -120, 20])
assert h.net_height() == 20
assert h.total_climb() == 170
print("Exercise 4 OK")

# QUESTION: you end only 20 m higher, but you climbed 170 m.
# Where did the other 150 m go? What are the "ups" and "downs" in volume()?
# YOUR ANSWER: sum of going down = -30 -120 = -150 therfore the net is 20.
# Comes from the idea that the volumes of the pyramids outside the shape are substacted

# ---------------------------------------------------------------------
#  EXERCISE 5: Git drill, a conflict all alone (no Python!)
# ---------------------------------------------------------------------
# Do this in the terminal, in the stl-inspector folder.
# READ every answer from git.
#
#  1. Start from a fresh main (2 commands).
#  2. Make branch drill-a. Change the LAST line of README.md.
#     Commit with a caption that says WHAT changed (not "Modify README").
#  3. Back to main. Make branch drill-b. Change the SAME last line
#     differently. Commit.
#  4. Go to drill-a. Merge drill-b into it.
#  5. Fix the conflict BY HAND (no VS Code buttons!): keep a line that
#     mixes both versions, and delete the 3 marker lines.
#  6. Finish the merge (2 commands). Check with: git log --oneline -4
#  7. Go back to main. Try to delete drill-a with -d. Read the error.
#     Then delete both branches for real.
#  8. End with git branch and git status: only main, "nothing to commit".
#
# QUESTION: which 3 marker lines did you delete? What does each one mean?
# YOUR ANSWER:
#
# QUESTION: why did -d refuse?
# YOUR ANSWER:


# ---------------------------------------------------------------------
#  When all 5 are done: commit practice3.py on a branch, PR, merge. :)
# ---------------------------------------------------------------------
