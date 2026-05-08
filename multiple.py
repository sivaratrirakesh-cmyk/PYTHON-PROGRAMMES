class mother:
    def parent (self):
        print("this is  class")
class b(a):    
    def two(self):
        print("this is derived class")
class c(b):
    def three(self):
        print("this is another class")        
obj=c()
obj.two()
obj.three()