def main():
    size = 0
    value = 0
    
    print("Enter the number of Element: ") 
    size = int(input())     
    
    Data = list()  
    
    print("Enter The Element: ")
    for i in range(size):
        value = int(input())
        Data.append(value)
    
    sum = 0
    
    for i in range(size):
        sum = sum + Data[i]
        
    print("Summation is :",sum)
    
if __name__ == "__main__":
    main()