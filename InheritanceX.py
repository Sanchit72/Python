class Parent:
    def __init__(self):
        print("Inside Parent Constructor")
        self.No1 = 10
        self.No2 = 20
        
    def fun(self):
        print("Inside Fun Method of Parent",self.No1,self.No2)
        
class Child(Parent):
    def __init__(self):
        super().__init__()
        print("Inside Child Constructor")
        self.A = 11
        self.B = 21
        
    def Sun(self):
        print("Inside Sun Method Of Child",self.A,self.B,self.No1,self.No2)
        
cobj = Child()

print(cobj.No1)
print(cobj.No2)

print(cobj.A)
print(cobj.B)

cobj.fun()
cobj.Sun()