# ==========================================================
# 1. Make a Dog
# Make a class Dog. Each dog has a name.
# Make one dog and print its name.
# Test: print(my_dog.name) -> Rex
#
# 2. The dog can bark
# Add a method bark() to your Dog.
# Test: my_dog.bark() -> Woof! I am Rex
# ==========================================================

class Dog:
    def __init__(self, name):
        self.name = name

    def __repr__(self):
        return self.name

    def bark (self):
        return f"Woof! I am {self.name}"

"""
name = Dog("Rex")
print(f"My dog's name is {name.name}")
print(name.bark())
"""


# ==========================================================
# 3. Rectangle
# Make a class Rectangle with width and height.
# Add a method area() that returns width x height.
# Test: print(Rectangle(3, 4).area()) -> 12
# ==========================================================

class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.height * self.width

"""
r = Rectangle(2, 6)
print(r.area())
"""


# ==========================================================
# 4. Counter
# Make a class Counter. It always starts at 0. You don't pass a number.
# Methods: increment() adds 1, and reset() goes back to 0.
# Test: increment 3 times, print -> 3. Reset, print -> 0.
# ==========================================================

class Counter:
    def __init__(self):
        self.value = 0

    def __repr__(self):
        return str(self.value)

    def increment(self):
        self.value += 1
        return self.value

    def reset(self):
        self.value = 0
        return self.value

"""
b = Counter()
b.increment()
b.increment()
print(b)
b.reset()
print(b)
b.increment()
b.increment()
b.increment()
print(b)
"""


# ==========================================================
# 5. Bank account
# Make a class BankAccount with owner and balance.
# Methods: deposit(amount) and withdraw(amount).
# If there is not enough money, print "Not enough money!"
# and do not change the balance.
# Test: start 100, withdraw 150 -> Not enough money!, balance stays 100.
# ==========================================================

class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance = self.balance + amount
        return f"Total balance = {self.balance}"

    def withdraw(self, amount):
        if amount > self.balance:
            return "Not enough money!"
        else:
            self.balance = self.balance - amount
            return f"Total money is {self.balance}!"

"""
m = BankAccount("Alex", 100)
print(m.deposit(10))
print(m.withdraw(10))
print(m.withdraw(110))
"""


# ==========================================================
# 6. A nice print
# Make a class Book with title and author.
# Make print(book) show nice text.
# Test: print(Book("Dune", "Herbert")) -> Dune by Herbert
# ==========================================================

class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author

    def __str__(self):
        return f"{self.title} by {self.author}"

#print(Book("Dune", "Herbert"))


# ==========================================================
# 7. A library full of books
# Make a class Library. It has a list of Book objects
# (use your class from exercise 6).
# Methods: add_book(book) and show_books(), which prints every book.
# ==========================================================

class Library:
    def __init__(self):
        self.books = []


    def add_book(self, book):
        self.books.append(book)


    def show_books(self):
        for item in self.books:
            print(item)

"""
a = Library()

a.add_book(Book("Dune", "Herbert"))
a.add_book(Book("Harry Potter", "J. K. Rowling"))

a.show_books()
"""


# ==========================================================
# 8. Inheritance: animals
# Make a class Animal with name and a method speak() that prints ...
# Make Cat and Cow that inherit from Animal. Each one changes speak().
# Test: Cat("Tom").speak() -> Tom says Meow
# ==========================================================

class Animal:
    def __init__(self, name):
        self.name = name

    def __str__(self):
        return self.name

    def speak(self):
        print(f"{self.name} says ...")


class Cat(Animal):
    def speak(self):
        print(f"{self.name} says Meow")

class Cow(Animal):
    def speak(self):
        print(f"{self.name} says Moo")

class Dog(Animal):
    pass

"""
Cat("Tom").speak()
Cow("Bella").speak()
Dog("Rex").speak()
"""


# ==========================================================
# 9. super()
# Make a class Person with name and age.
# Make a class Student that inherits from Person and also has school.
# Use super().__init__(...) so you don't write the name/age code again.
# Test: s.name, s.age, s.school all work.
# ==========================================================

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

class Student(Person):
    def __init__(self, name, age, school):
        super().__init__(name, age)
        self.school = school

"""
s = Student("Alex", 20, "TU Wien")
print(s.name, s.age, s.school)   # Alex 20 TU Wien
"""


# ==========================================================
# 10. Mini project: To-do list
# Make two classes:
#   Task: has text and done (starts False). Has a method mark_done().
#   TodoList: has a list of tasks.
#             Methods are add(text), complete(number) and show().
#
# show() prints like this:
#   1. [x] Buy milk
#   2. [ ] Study Python
#
# Hint: TodoList makes the Task objects itself inside add().
# ==========================================================

class Task:
    def __init__(self, text):
        self.text = text
        self.done = False

    def __repr__(self):
        return f"-- > {self.text}"

    def mark_done(self):
        self.done = True



class TodoList:
        def __init__(self):
            self.tasks = []

        def add(self, text):
            self.tasks.append(Task(text))

        def complete(self,number):
            self.tasks[number - 1].mark_done()

        def show(self):
            for i, task in enumerate(self.tasks, 1):
                if task.done is True:
                    print( f"{i} [X] {task.text}")
                else:
                    print(f"{i} [ ]  {task.text}")

"""
todo = TodoList()
todo.add("Buy milk")
todo.add("Study Python")
todo.complete(1)
todo.show()
"""


# ##########################################################
#  THINGS TO PRACTICE MORE
# ##########################################################
#
# A. NEW object or EXISTING object?
#    - Dog("Carl").bark() made a NEW dog instead of using Rex.
#    - In complete() you wrote Task(number) and Task(), which make
#      NEW cards instead of taking the card that is already in the list.
#    Rule: ClassName(...) always makes a NEW object.
#          To use one you already have, use its variable or the list.
#
# B. Lists: ( ) vs [ ], item vs position, and =
#    - self.tasks(...) tried to RUN the list. Use [ ] to take an item.
#    - self.book[item]: in "for item in list", item is already the thing,
#      not a number.
#    - Positions start at 0, so the user's 1 means [number - 1].
#    - self.tasks[number] = ... REPLACES the item. Calling a method
#      (.mark_done()) CHANGES the item that is already there.
#
# C. return vs print
#    - return inside a for loop stops the loop after the first item.
#    - __repr__ / __str__ must RETURN TEXT (not a list).
#    Rule: return = give a value back and leave the method.
#          print  = show something on the screen and keep going.
#
# D. Names must exist
#    - self.task (but you saved self.text), {text} inside show(),
#      "elf" instead of "self", a missing f before the string.
#    Rule: every self.something must be created in __init__ first.
#          Inside { } you can only use names that exist right there.
#
# E. "is a" vs "has a"
#    - TodoList inherited from Task, but a list is not a task.
#    Rule: "is a"  -> inheritance:  class Cat(Animal)
#          "has a" -> a list inside: self.tasks = []
#
# (Small: spelling of names, like BankAcount / withraw, and choosing
#  clear parameter names, like "number" for a number.)


# ##########################################################
#  3 NEW EXERCISES
# ##########################################################

# ==========================================================
# 11. Playlist  (practices A + B)
# Make a class Song with title and liked (starts False).
#   Method: like() sets liked to True.
# Make a class Playlist with a list of songs.
#   add(title)    -> makes the Song itself and puts it in the list
#   like(number)  -> likes the EXISTING song at that number
#                    (the user starts counting at 1!)
#   first()       -> RETURNS the title of the first song
#
# Test:
#   p = Playlist()
#   p.add("Song A")
#   p.add("Song B")
#   p.like(2)
#   print(p.songs[1].liked)   # True
#   print(p.songs[0].liked)   # False
#   print(p.first())          # Song A
#
# Careful: no Song(...) inside like(), and no = in like()!
# ==========================================================

class Song:
    def __init__(self, title):
        self.title = title
        self.liked = False

    def __repr__(self):
        return f"{self.title} like {self.liked}"

    def like(self):
        self.liked = True

class Playlist:
    def __init__(self):
        self.songs = []

    def add(self,song):
        self.songs.append(Song(song))

    def like(self, number):
        self.songs[number - 1].like()

    def first(self):
        return self.songs[0].title

"""
p = Playlist()
p.add("Song A")
p.add("Song B")
p.like(2)
print(p.songs[1].liked)   # True
print(p.songs[0].liked)   # False
print(p.first())          # Song A  
"""


# ==========================================================
# 12. Grades  (practices C + D)
# Make a class Student with name and a list grades (starts empty).
#   add_grade(grade) -> puts a number in the list
#   average()        -> RETURNS the average (do not print it!)
#   report()         -> PRINTS every grade on its own line, like:
#                         Grade 1: 8
#                         Grade 2: 6
#                       and at the end:
#                         Ana's average: 7.0
#   __str__          -> RETURNS the text "Student Ana"
#
# Test:
#   s = Student("Ana")
#   s.add_grade(8)
#   s.add_grade(6)
#   print(s.average())   # 7.0
#   s.report()
#   print(s)             # Student Ana
#
# Hint: report() can use average(). Think: return or print?
# ==========================================================

class Student:
    def __init__(self, name):
        self.name = name
        self.grades = []

    def __str__(self):
        return f"Student {self.name}"

    def add_grade(self, grade):
        self.grades.append(grade)

    def average(self):
        avg = sum(self.grades)/len(self.grades)
        return avg

    def report(self):
        avg = self.average()
        for count, grade in enumerate(self.grades, start = 1):
            print(f"Grade {count}: {grade}")

        print(f"{self.name}'s average: {avg}")
        

"""
s = Student("Ana")    
s.add_grade(8)
s.add_grade(6)
print(s.average())   # 7.0
s.report()
print(s)         
"""
# ==========================================================
# 13. Garage  (practices E, and a bit of everything)
# Before you code, answer in a comment: "is a" or "has a"?
#   - An ElectricCar is a Car?
#   - A Garage has Cars?
#
# Car:          has brand. Method info() RETURNS "Car: <brand>"
# ElectricCar:  is a Car, and also has battery.
#               Use super(). Its info() RETURNS
#               "Electric car: <brand>, <battery> kWh"
# Garage:       has a list of cars.
#               park(car)    -> puts a car object in the list
#               show()       -> PRINTS "1. Car: Fiat" etc. (numbers from 1)
#
# Test:
#   g = Garage()
#   g.park(Car("Fiat"))
#   g.park(ElectricCar("Tesla", 75))
#   g.show()
#   -> 1. Car: Fiat
#   -> 2. Electric car: Tesla, 75 kWh
#
# Question for you: does Garage need an if to know which
# info() to use? (Remember the Cat and the Cow.)
# ==========================================================

class Car():
    def __init__(self, brand):
        self.brand = brand

    def info(self):
        return f" Car: {self.brand}"

class ElectricCar(Car):
    def __init__ (self, brand, battery):
        super().__init__(brand)
        self.battery = battery

    def info(self):
            return f" ElectricCar: {self.brand}, {self.battery} kWh"

class Garage:
    def __init__(self):
        self.cars = []

    def park(self, car):
        self.cars.append(car)

    def show(self):
        for count, car in enumerate(self.cars, start = 1):
            print(f"{count}. {car.info()}")

g = Garage()
g.park(Car("Fiat"))
g.park(ElectricCar("Tesla", 75))
g.show()
