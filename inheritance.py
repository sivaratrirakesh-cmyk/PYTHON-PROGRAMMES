()

# structuring classes with inheritance & polymorphism

class vechicles:
    def move(self):
        print("vechicles are moves")
class car(vechicles):
    def drive(self):
        print("drive from one place to another")
class bike(vechicles):
    def ride(self):
        print("bike rides")

c=car()
b=bike()
c.drive()
c.ride()
b.drive()
b.ride()