import gc

class Demo:
    def __init__(self):
        print("Inside Constructor")
        
    def __del__(self):
        print("Inside Distructor")

obj = Demo()        #Allocate

del obj             #Deallocate

gc.collect()

print("End of Application")        