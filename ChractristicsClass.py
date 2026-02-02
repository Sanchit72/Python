import gc

class Demo:
    #Class Variable
    No1 = 10
    No2 = 11
    
    def __init__(self):
        print("Inside Constructor")
        
    def __del__(self):
        print("Inside Distructor")

print(Demo.No1)
print(Demo.No2)