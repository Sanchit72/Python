import gc

class Demo:
    def __init__(self):
        print("Inside Constructor")
        
    def __del__(self):
        print("Inside Distructor")

obj1 = Demo()        #Allocate
obj2 = Demo()

del obj1            #Deallocate
del obj2

gc.collect()

print("End of Application")        