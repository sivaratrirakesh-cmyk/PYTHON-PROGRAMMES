class dog:
    attr1 = "puppy"
    attr2 = "snoopy"
    def display(self):
        print("this is", self.attr1)
        print("this is", self.attr2)
tommy = dog()
print(tommy.attr1)
tommy.display()