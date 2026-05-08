class carname:
    def __init__(self, model, cost, color):
        self.model = model
        self.color = color
        self.cost = cost

    def display(self): 
        print("model:", self.model)
        print("color:", self.color)
        print("cost:", self.cost)

c1 = carname("BMW", "black", 500000)
c1.display()