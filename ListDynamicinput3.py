def Summation(Arr):
    sum = 0
    for i in range(len(Arr)):
        sum = sum + Arr[i]   
    return sum
   
def main():
    size = 0
    value = 0
    ret = 0
    
    print("Enter the number of Element: ")
    size = int(input())
    
    Data = list()
    
    print("Enter The Element: ")
    for i in range(size):
        value = int(input())
        Data.append(value)
        
    ret = Summation(Data)
    print("Summation is :",ret)
    
if __name__ == "__main__":
    main()