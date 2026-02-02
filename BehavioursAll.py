class Demo:
    No = 10
    
    def __init__(self,A,B):
            self.value1 = A
            self.value2 = B
            
    def fun(self):
        print("Inside Instance Method Fun",self.value1,self.value2)
    
    @classmethod                #Decorator
    def sun(cls):
        print("Inside Class Method Sun",cls.No)
    
    @staticmethod                #Decorator
    def gun():
        print("Inside Static Method gun",Demo.No)
        
        
Demo.sun()
print("Class Variable No ",Demo.No)
    
obj = Demo(11,21)

obj.fun()
print("Instane Variable: ",obj.value1,obj.value2)

Demo.gun()