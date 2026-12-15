class Thermometer: 
    def __init__(self, celsius):
        self.celsius = celsius

    def to_fahrenheit(self):
        return self.celsius * 9 / 5 + 32

t = Thermometer(100)
assert t.to_fahrenheit() == 212
assert Thermometer(0).to_fahrenheit() == 32
print("Exercise 1 OK")

"""
Question: If to_fahrenheit() uses print instead of return, 
what does t.to_fahrenheit() give back? Why does the assert fail?

Print do not give out the function any value is only a call to give a message 
with return the user can use the result outside the function enviroment.
"""

class Money:
    def __init__(self, amount, currency):
        self.amount = amount
        self.currency = currency

    def __eq__(self, other):
        if self.amount == other.amount and self.currency == other.currency:
            return True
        else:
            return False



assert Money(5, "EUR") == Money(5, "EUR")
assert not (Money(5, "EUR") == Money(5, "USD"))
assert not (Money(5, "EUR") == Money(7, "EUR"))
print("Exercise 2 OK")

"""
Part A (no code, just answer): Which of these are real dunders? 
__add__, __dot__, __len__, __eq__, __size__, __repr__, __cross__

Result, dot, cross, size
"""


class FilmRoll:
    def __init__(self, count):
        self.count = count

    def frame_names(self):
        film_roll = []
        for i in range (0, self.count, 1):
            film_roll.append(f"Frame {i + 1}")
        return film_roll

roll = FilmRoll(3)
assert roll.frame_names() == ["Frame 1", "Frame 2", "Frame 3"]
assert len(FilmRoll(36).frame_names()) == 36
print("Exercise 3 OK")

"""
line = "DSC0042.jpg 250 8 100"
words = line.split()

print(line[0])        # guess: D
print(words[0])       # guess: DSC0042.jpg
print(len(line))      # guess: 21
print(len(words))     # guess: 4
print(int(words[3]) + 1)   # guess: 101 (careful!)
"""

class City:
    def __init__(self, name, km):
        self.name = name
        self.km = km

    def __str__(self):
        return f"{self.name}, {self.km}"

class Trip:
    def __init__(self):
        self.cities = []

    def add(self, city):
        self.cities.append(city)

    def farthest(self):
        if not self.cities:
            return None
        farthest_city = self.cities[0]
        for city in self.cities:
            if city.km > farthest_city.km:
               farthest_city = city
        return farthest_city

    def total_km(self):
        if not self.cities:
                    return 0
        total = 0
        for city in self.cities:
            total = total + city.km   
        return total
        


trip = Trip()
trip.add(City("Rome", 900))
trip.add(City("Oslo", 1800))
trip.add(City("Vienna", 250))
assert trip.farthest().name == "Oslo"
assert trip.total_km() == 2950
print("Exercise 5 OK")

"""
Question: What goes wrong if someone writes trip.add(900)? Which line breaks, and why?
900.km is not a thing, so Python says AttributeError: 'int' 
object has no attribute 'km'.
"""

class Photo:
    def __init__(self, name, shutter, iso):
        self.name = name
        self.shutter = shutter
        self.iso = iso

    @classmethod
    def from_text(cls, line):
        info = line.split()
        return cls(info[0], int(info[1]), int(info[2]))

p = Photo.from_text("DSC0042.jpg 250 100")
assert p.name == "DSC0042.jpg"
assert p.iso == 100

class RawPhoto(Photo):
    pass

r = RawPhoto.from_text("DSC0099.ARW 500 400")
assert type(r) == RawPhoto      # this is why we use cls!
print("Exercise 6 OK")

"""
Question: If you write return Photo(...) instead of return cls(...), which 
assert fails? Try it and explain.
AssertionError
"""

class Album:
    def __init__(self, photos = None):
        self.photos = photos

    @classmethod
    def from_file(cls, path):
        photos = []
        with open(path, "r") as f:
             for img_info in f:
                line = img_info.strip()
                if line != "" and not line.startswith("#"):
                    photos.append(Photo.from_text(line))
             return cls(photos)

    def __len__(self):
        return len(self.photos) 

    def high_iso(self):
        h_iso = []
        for photo in self.photos:
            if photo.iso >= 800:
                h_iso.append(photo.name)
        return h_iso


album = Album.from_file("Practice/photos.txt")
assert len(album) == 3
assert album.high_iso() == ["DSC0050.jpg", "DSC0051.jpg"]
print("Exercise 7 OK")

"""
print("solid" == b"solid")            # guess: False
print(b"solid" == "solid".encode())   # guess: True
"""

def kind(path):
    with open(path, "rb") as f:
        header = f.read(8)
        if header.startswith(b"\xff\xd8"):
            return "jpeg"
        elif header.startswith(b"\x89PNG"):
            return "png"
        else:
            return "unknown"

assert kind("Practice/photo.png") == "png"
assert kind("Practice/photo.jpg") == "jpeg"     
assert kind("Practice/photos.txt") == "unknown"
print("Exercise 8 OK")

class Box:
    def __init__(self, w, h, d):
        self.w = w
        self.h = h
        self.d = d

    def __str__(self):
        return(f"{self.w}, {self.h}, {self.d}") #6 need the string to read it and test it

    def volume(self):
        return self.w * self.h * self.d  #2. print to return + #3 self.w change self.d

    @classmethod
    def from_line(cls, line):
        words = line.split()
        return cls(float(words[0]), float(words[1]), float(words[2])) #1. Box --> cls #4 float(words[3]


    def total_volume( boxes):                   #6 does not need to be a classmethode
        total = 0
        for b in boxes:
            total = total + b.volume()
        return total                            #5 Indentation 
    

boxes = [Box.from_line("1 2 3"), Box.from_line("2 2 2")]
assert Box.total_volume(boxes) == 14
print("Exercise 9 OK")

