class person:
    def __init__(self,name):
        print("constructor called",self.name)
    def __del__(self):
        print      