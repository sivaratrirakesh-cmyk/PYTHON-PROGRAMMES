class a:
    def one (self):
        print("this is base class")
class b(a):    
    def two(self):
        print("this is derived class")
class c(b):
    def three(self):
        print("this is another class")        
obj=c()
obj.two()
obj.three()