# One Function can call another function

def fun():
    print("Inside Fun")
    
def gun():
    print("Inside gun")
    fun()
    
def main():
    gun()
    
#Starter
if __name__ == "__main__":
    main()
    
    