class animal:
    def sound(self):
        print("animal make sound")
class mammal(animal):
    def make_sound(self):
        print("mammal makes sound")
class bird:
    def do_sound(self):
        print("birds do the sound")
class bat(mammal,bird):
    pass
obj=bat()
obj.do_sound()
obj.make_sound()
obj.sound()

