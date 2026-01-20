import time

def Factorial(No):
    
    Fact = 1
    
    for i in range(1,No+1):
        Fact = Fact * i
        
    return Fact

def main():
    
    Value = int(input("Enter Number: "))
    
    result = 0
    
    star_time = time.time()
    
    result = Factorial(Value)
    
    end_time = time.time()
    
    print("Factorial is : ",result)

    print("total Execution is: ",end_time - star_time)
if __name__ == "__main__":
    main()