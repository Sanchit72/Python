import os

def Factorial(No):
    
    Fact = 1
    
    for i in range(1,No+1):
        Fact = Fact * i
        
    return Fact

def main():
    
    Value = int(input("Enter Number: "))
    
    result = 0
    
    result = Factorial(Value)
    
    print("Factorial is : ",result)

    
if __name__ == "__main__":
    main()