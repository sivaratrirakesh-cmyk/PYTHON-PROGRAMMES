class a:
    def one (self):
        print("this is base class")
class b(a):    
    def two(self):
        print("this is derived class")
obj=b()
obj.one()
obj.two()

